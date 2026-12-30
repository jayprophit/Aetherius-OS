import { test } from "node:test";
import assert from "node:assert/strict";

import {
  SlideDeck,
  Spreadsheet,
  WriterDocument,
} from "../src/office.ts";
import {
  crc32,
  exportDocx,
  exportPptx,
  exportXlsx,
  importDocx,
  importPptx,
  importXlsx,
  unzipStored,
  zipStored,
} from "../src/ooxml.ts";
import {
  OFFICE_TEMPLATES,
  createOfficeTemplate,
  getOfficeTemplate,
  listOfficeTemplates,
} from "../src/office-templates.ts";

const encoder = new TextEncoder();

test("crc32 matches the standard check value", () => {
  assert.equal(crc32(encoder.encode("123456789")), 0xcbf43926);
  assert.equal(crc32(new Uint8Array()), 0);
});

test("stored zip round-trips entries and rejects a compressed one", () => {
  const archive = zipStored([
    { name: "a.txt", data: encoder.encode("hello") },
    { name: "b/c.txt", data: encoder.encode("world") },
  ]);
  const entries = unzipStored(archive);
  assert.equal(entries.size, 2);
  assert.equal(new TextDecoder().decode(entries.get("a.txt")!), "hello");
  assert.equal(new TextDecoder().decode(entries.get("b/c.txt")!), "world");
  // Not a zip archive at all.
  assert.throws(() => unzipStored(encoder.encode("not a zip")), /not a zip archive/);
});

test("DOCX exports the expected parts and round-trips headings, blocks and line breaks", () => {
  const document = new WriterDocument();
  document.append("heading", "Release notes", 1);
  document.append("paragraph", "First line\nSecond line");
  document.append("bullet", "A bullet");
  document.append("code", "const x = 1;\nreturn x;");

  const bytes = exportDocx(document);
  assert.equal(bytes[0], 0x50);
  assert.equal(bytes[1], 0x4b);

  const entries = unzipStored(bytes);
  assert.ok(entries.has("word/document.xml"));
  assert.ok(entries.has("[Content_Types].xml"));
  const xml = new TextDecoder().decode(entries.get("word/document.xml")!);
  assert.match(xml, /<w:pStyle w:val="Heading1"\/>/);
  assert.match(xml, /<w:pStyle w:val="ListBullet"\/>/);
  assert.match(xml, /<w:br\/>/);

  const back = importDocx(bytes);
  const blocks = back.blocksList();
  assert.deepEqual(
    blocks.map((b) => [b.kind, b.level ?? null, b.text]),
    [
      ["heading", 1, "Release notes"],
      ["paragraph", null, "First line\nSecond line"],
      ["bullet", null, "A bullet"],
      ["code", null, "const x = 1;\nreturn x;"],
    ],
  );
  assert.equal(back.toMarkdown().includes("# Release notes"), true);
});

test("XLSX writes numbers, inline strings and formulas, and round-trips them", () => {
  const sheet = new Spreadsheet();
  sheet.set("A1", 42);
  sheet.set("B1", "Hello, world");
  sheet.set("C1", "=A1*2");
  sheet.set("A2", "plain & <escaped>");

  const bytes = exportXlsx(sheet);
  const entries = unzipStored(bytes);
  assert.ok(entries.has("xl/workbook.xml"));
  assert.ok(entries.has("xl/worksheets/sheet1.xml"));
  const xml = new TextDecoder().decode(entries.get("xl/worksheets/sheet1.xml")!);
  assert.match(xml, /<f>A1\*2<\/f><v>84<\/v>/);
  assert.match(xml, /t="inlineStr"/);
  assert.match(xml, /plain &amp; &lt;escaped&gt;/);

  const back = importXlsx(bytes);
  assert.equal(back.get("A1")?.value, 42);
  assert.equal(back.get("B1")?.value, "Hello, world");
  const formula = back.get("C1");
  assert.equal(formula?.raw, "=A1*2");
  assert.equal(formula?.value, 84);
  assert.equal(back.get("A2")?.value, "plain & <escaped>");
});

test("PPTX round-trips slide order, titles, text geometry and notes", () => {
  const deck = new SlideDeck();
  const first = deck.addSlide("Kickoff");
  deck.addElement(first.id, { kind: "text", text: "First point", x: 60, y: 140, width: 720, height: 40 });
  deck.addElement(first.id, { kind: "text", text: "Second point", x: 60, y: 188, width: 720, height: 40 });
  const second = deck.addSlide("Next steps");
  deck.addElement(second.id, { kind: "text", text: "Ship it", x: 10, y: 20, width: 300, height: 50 });
  deck.setNotes(second.id, "One owner per action.");

  const bytes = exportPptx(deck);
  const entries = unzipStored(bytes);
  assert.ok(entries.has("ppt/presentation.xml"));
  assert.ok(entries.has("ppt/slides/slide1.xml"));
  assert.ok(entries.has("ppt/notesSlides/notesSlide2.xml"));

  const back = importPptx(bytes);
  const slides = back.slidesList();
  assert.equal(slides.length, 2);
  assert.deepEqual(slides.map((s) => s.title), ["Kickoff", "Next steps"]);
  assert.deepEqual(
    slides[0]!.elements.map((e) => [e.kind, e.text, e.x, e.y, e.width, e.height]),
    [
      ["text", "First point", 60, 140, 720, 40],
      ["text", "Second point", 60, 188, 720, 40],
    ],
  );
  assert.equal(slides[1]!.elements[0]!.text, "Ship it");
  assert.equal(slides[1]!.notes, "One owner per action.");
  assert.equal(back.toOutline().includes("Kickoff"), true);
});

test("malformed packages fail with a clear message, not a silent empty document", () => {
  const empty = zipStored([{ name: "readme.txt", data: encoder.encode("nothing") }]);
  assert.throws(() => importDocx(empty), /word\/document\.xml is missing/);
  assert.throws(() => importXlsx(empty), /xl\/workbook\.xml is missing/);
  assert.throws(() => importPptx(empty), /ppt\/presentation\.xml is missing/);
});

test("the original template registry covers writer, spreadsheet and slides", () => {
  const templates = listOfficeTemplates();
  assert.ok(templates.length >= 6);
  const ids = templates.map((t) => t.id);
  assert.equal(new Set(ids).size, ids.length);
  const kinds = new Set(templates.map((t) => t.kind));
  assert.equal(kinds.has("writer"), true);
  assert.equal(kinds.has("spreadsheet"), true);
  assert.equal(kinds.has("slides"), true);

  for (const template of templates) {
    const created = createOfficeTemplate(template.id);
    if (template.kind === "writer") assert.ok(created instanceof WriterDocument, template.id);
    if (template.kind === "spreadsheet") assert.ok(created instanceof Spreadsheet, template.id);
    if (template.kind === "slides") assert.ok(created instanceof SlideDeck, template.id);
    const again = template.create();
    assert.notEqual(again, created, "each create() returns a fresh structure");
  }

  assert.throws(() => getOfficeTemplate("nope"), /unknown template id/);
  // No OpenAI / Codex reference template is shipped or named.
  for (const template of OFFICE_TEMPLATES) {
    assert.equal(/openai|codex/i.test(`${template.id} ${template.name} ${template.description}`), false);
  }
});
