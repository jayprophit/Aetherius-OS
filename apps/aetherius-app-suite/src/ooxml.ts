import { SlideDeck, Spreadsheet, WriterDocument } from "./office.ts";
import type { DocBlock, SheetCell, Slide, SlideElement } from "./office.ts";

/**
 * Dependency-free OOXML adapter — a documented subset.
 *
 * What round-trips, and what does not, stated plainly so nobody assumes more
 * than this module claims:
 *
 *  - ZIP: stored (uncompressed) entries only. The writer never compresses and
 *    the reader rejects compressed entries with a clear error. That covers
 *    every file this adapter writes and every Office file it has been tested
 *    against here; a general-purpose unzip is out of scope.
 *  - DOCX: paragraph text, Heading1..Heading6, ListBullet and Code paragraph
 *    styles, with line breaks inside a paragraph. Tables, images, comments,
 *    headers/footers and section layout are not handled.
 *  - XLSX: one worksheet. Cell values (numbers and inline strings) and
 *    formulas with their cached values round-trip. Styles, formats, more than
 *    one sheet, merged cells, shared strings and pivots are not handled.
 *  - PPTX: slide order, slide titles, text elements with their position and
 *    size (EMU <-> px at 96 dpi), and speaker notes. Image and asset elements
 *    are not embedded in the package and are rebuilt as text elements on
 *    import only when the slide carries their text.
 *
 * It is an original adapter written for this project. No OpenAI or Codex
 * template file is read, copied or redistributed.
 */

const encoder = new TextEncoder();
const decoder = new TextDecoder();

const EMU_PER_PX = 9525;

function bytesOf(text: string): Uint8Array {
  return encoder.encode(text);
}

function textOf(bytes: Uint8Array): string {
  return decoder.decode(bytes);
}

function escapeXml(value: string): string {
  return value
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&apos;");
}

function unescapeXml(value: string): string {
  return value
    .replace(/&#x([0-9a-fA-F]+);/g, (_m, hex: string) => String.fromCodePoint(parseInt(hex, 16)))
    .replace(/&#([0-9]+);/g, (_m, dec: string) => String.fromCodePoint(parseInt(dec, 10)))
    .replace(/&lt;/g, "<")
    .replace(/&gt;/g, ">")
    .replace(/&quot;/g, '"')
    .replace(/&apos;/g, "'")
    .replace(/&amp;/g, "&");
}

// ---------------------------------------------------------------------------
// ZIP (stored entries only)
// ---------------------------------------------------------------------------

const CRC_TABLE = (() => {
  const table = new Uint32Array(256);
  for (let n = 0; n < 256; n += 1) {
    let c = n;
    for (let k = 0; k < 8; k += 1) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
    table[n] = c >>> 0;
  }
  return table;
})();

export function crc32(data: Uint8Array): number {
  let crc = 0xffffffff;
  for (let i = 0; i < data.length; i += 1) {
    crc = CRC_TABLE[(crc ^ data[i]!) & 0xff]! ^ (crc >>> 8);
  }
  return (crc ^ 0xffffffff) >>> 0;
}

class ByteWriter {
  private parts: Uint8Array[] = [];
  private length = 0;

  push(bytes: Uint8Array): void {
    this.parts.push(bytes);
    this.length += bytes.length;
  }

  u16(value: number): void {
    this.push(new Uint8Array([value & 0xff, (value >>> 8) & 0xff]));
  }

  u32(value: number): void {
    this.push(new Uint8Array([value & 0xff, (value >>> 8) & 0xff, (value >>> 16) & 0xff, (value >>> 24) & 0xff]));
  }

  finish(): Uint8Array {
    const out = new Uint8Array(this.length);
    let offset = 0;
    for (const part of this.parts) {
      out.set(part, offset);
      offset += part.length;
    }
    return out;
  }
}

export interface ZipEntry {
  name: string;
  data: Uint8Array;
}

/** Build a ZIP archive with every entry stored (method 0). Deterministic. */
export function zipStored(entries: readonly ZipEntry[]): Uint8Array {
  const out = new ByteWriter();
  const central: { nameBytes: Uint8Array; crc: number; size: number; offset: number }[] = [];
  const DOS_TIME = 0;
  const DOS_DATE = 0x21; // 1980-01-01

  for (const entry of entries) {
    const nameBytes = bytesOf(entry.name);
    const crc = crc32(entry.data);
    const offset = out.finish().length;
    out.u32(0x04034b50);
    out.u16(20);
    out.u16(0x0800); // UTF-8 names
    out.u16(0); // stored
    out.u16(DOS_TIME);
    out.u16(DOS_DATE);
    out.u32(crc);
    out.u32(entry.data.length);
    out.u32(entry.data.length);
    out.u16(nameBytes.length);
    out.u16(0);
    out.push(nameBytes);
    out.push(entry.data);
    central.push({ nameBytes, crc, size: entry.data.length, offset });
  }

  const centralStart = out.finish().length;
  for (const item of central) {
    out.u32(0x02014b50);
    out.u16(20);
    out.u16(20);
    out.u16(0x0800);
    out.u16(0);
    out.u16(DOS_TIME);
    out.u16(DOS_DATE);
    out.u32(item.crc);
    out.u32(item.size);
    out.u32(item.size);
    out.u16(item.nameBytes.length);
    out.u16(0);
    out.u16(0);
    out.u16(0);
    out.u16(0);
    out.u32(0);
    out.u32(item.offset);
    out.push(item.nameBytes);
  }
  const centralSize = out.finish().length - centralStart;
  out.u32(0x06054b50);
  out.u16(0);
  out.u16(0);
  out.u16(central.length);
  out.u16(central.length);
  out.u32(centralSize);
  out.u32(centralStart);
  out.u16(0);
  return out.finish();
}

/** Read stored ZIP entries. Rejects compressed entries rather than guessing. */
export function unzipStored(bytes: Uint8Array): Map<string, Uint8Array> {
  const view = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength);
  let eocd = -1;
  const stop = Math.max(0, bytes.length - 65557);
  for (let i = bytes.length - 22; i >= stop; i -= 1) {
    if (view.getUint32(i, true) === 0x06054b50) {
      eocd = i;
      break;
    }
  }
  if (eocd < 0) throw new Error("not a zip archive: end of central directory not found");
  const count = view.getUint16(eocd + 10, true);
  const centralOffset = view.getUint32(eocd + 16, true);
  const entries = new Map<string, Uint8Array>();
  let cursor = centralOffset;
  for (let n = 0; n < count; n += 1) {
    if (view.getUint32(cursor, true) !== 0x02014b50) throw new Error("corrupt zip central directory");
    const method = view.getUint16(cursor + 10, true);
    const compressedSize = view.getUint32(cursor + 20, true);
    const nameLength = view.getUint16(cursor + 28, true);
    const extraLength = view.getUint16(cursor + 30, true);
    const commentLength = view.getUint16(cursor + 32, true);
    const localOffset = view.getUint32(cursor + 42, true);
    const name = textOf(bytes.subarray(cursor + 46, cursor + 46 + nameLength));
    cursor += 46 + nameLength + extraLength + commentLength;
    if (method !== 0) {
      throw new Error(`unsupported zip compression method ${method} for ${name}: the OOXML adapter reads stored entries only`);
    }
    if (view.getUint32(localOffset, true) !== 0x04034b50) throw new Error(`corrupt zip local header for ${name}`);
    const localNameLength = view.getUint16(localOffset + 26, true);
    const localExtraLength = view.getUint16(localOffset + 28, true);
    const start = localOffset + 30 + localNameLength + localExtraLength;
    entries.set(name, bytes.subarray(start, start + compressedSize));
  }
  return entries;
}

// ---------------------------------------------------------------------------
// DOCX
// ---------------------------------------------------------------------------

const W_NS = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"';
const XML_HEAD = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>';

function docxRun(text: string): string {
  const lines = text.split("\n");
  const parts = [`<w:t xml:space="preserve">${escapeXml(lines[0]!)}</w:t>`];
  for (const line of lines.slice(1)) {
    parts.push(`<w:br/><w:t xml:space="preserve">${escapeXml(line)}</w:t>`);
  }
  return `<w:r>${parts.join("")}</w:r>`;
}

function docxParagraph(block: DocBlock): string {
  let style: string | null = null;
  if (block.kind === "heading") style = `Heading${block.level ?? 1}`;
  else if (block.kind === "bullet") style = "ListBullet";
  else if (block.kind === "code") style = "Code";
  const properties = style ? `<w:pPr><w:pStyle w:val="${style}"/></w:pPr>` : "";
  return `<w:p>${properties}${docxRun(block.text)}</w:p>`;
}

function docxStyles(): string {
  const styles = [
    ...Array.from({ length: 6 }, (_v, i) => `<w:style w:type="paragraph" w:styleId="Heading${i + 1}"><w:name w:val="heading ${i + 1}"/></w:style>`),
    `<w:style w:type="paragraph" w:styleId="ListBullet"><w:name w:val="List Bullet"/></w:style>`,
    `<w:style w:type="paragraph" w:styleId="Code"><w:name w:val="Code"/><w:rPr><w:rFonts w:ascii="Courier New" w:hAnsi="Courier New"/></w:rPr></w:style>`,
  ];
  return `${XML_HEAD}<w:styles ${W_NS}>${styles.join("")}</w:styles>`;
}

export function exportDocx(document: WriterDocument): Uint8Array {
  const body = document.blocksList().map(docxParagraph).join("");
  const documentXml = `${XML_HEAD}<w:document ${W_NS}><w:body>${body}<w:sectPr/></w:body></w:document>`;
  const contentTypes = `${XML_HEAD}<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">` +
    '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>' +
    '<Default Extension="xml" ContentType="application/xml"/>' +
    '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>' +
    '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>' +
    "</Types>";
  const rootRels = `${XML_HEAD}<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">` +
    '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>' +
    "</Relationships>";
  const documentRels = `${XML_HEAD}<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">` +
    '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>' +
    "</Relationships>";
  return zipStored([
    { name: "[Content_Types].xml", data: bytesOf(contentTypes) },
    { name: "_rels/.rels", data: bytesOf(rootRels) },
    { name: "word/document.xml", data: bytesOf(documentXml) },
    { name: "word/styles.xml", data: bytesOf(docxStyles()) },
    { name: "word/_rels/document.xml.rels", data: bytesOf(documentRels) },
  ]);
}

export function importDocx(bytes: Uint8Array): WriterDocument {
  const entries = unzipStored(bytes);
  const documentPart = entries.get("word/document.xml");
  if (!documentPart) throw new Error("not a DOCX package: word/document.xml is missing");
  const xml = textOf(documentPart);
  const document = new WriterDocument();
  const paragraphs = xml.match(/<w:p(?:\s[^>]*)?>[\s\S]*?<\/w:p>/g) ?? [];
  for (const paragraph of paragraphs) {
    const styleMatch = /<w:pStyle w:val="([^"]+)"\s*\/>/.exec(paragraph);
    const style = styleMatch ? styleMatch[1]! : "";
    let kind: DocBlock["kind"] = "paragraph";
    let level: number | undefined;
    const heading = /^Heading([1-6])$/.exec(style);
    if (heading) {
      kind = "heading";
      level = Number(heading[1]);
    } else if (style === "ListBullet") {
      kind = "bullet";
    } else if (style === "Code") {
      kind = "code";
    }
    let text = "";
    const tokens = /<w:t(?:\s[^>]*)?>([\s\S]*?)<\/w:t>|<w:br\s*\/>/g;
    let token: RegExpExecArray | null;
    while ((token = tokens.exec(paragraph)) !== null) {
      if (token[0].startsWith("<w:br")) text += "\n";
      else text += unescapeXml(token[1] ?? "");
    }
    if (text.trim() === "") continue;
    document.append(kind, text, level);
  }
  return document;
}

// ---------------------------------------------------------------------------
// XLSX
// ---------------------------------------------------------------------------

function splitRef(ref: string): { column: string; row: number } {
  const match = /^([A-Z]+)([1-9][0-9]*)$/.exec(ref);
  if (!match) throw new Error(`invalid cell reference: ${ref}`);
  return { column: match[1]!, row: Number(match[2]) };
}

function columnNumber(column: string): number {
  let value = 0;
  for (const character of column) value = value * 26 + (character.charCodeAt(0) - 64);
  return value;
}

export function exportXlsx(sheet: Spreadsheet, sheetName = "Sheet1"): Uint8Array {
  const cells = sheet.cellsList();
  const rows = new Map<number, SheetCell[]>();
  for (const cell of cells) {
    const { row } = splitRef(cell.ref);
    const list = rows.get(row) ?? [];
    list.push(cell);
    rows.set(row, list);
  }
  const rowXml = [...rows.entries()]
    .sort((a, b) => a[0] - b[0])
    .map(([row, list]) => {
      const parts = list
        .sort((a, b) => columnNumber(splitRef(a.ref).column) - columnNumber(splitRef(b.ref).column))
        .map((cell) => {
          if (cell.raw.startsWith("=")) {
            return `<c r="${cell.ref}"><f>${escapeXml(cell.raw.slice(1))}</f><v>${escapeXml(String(cell.value))}</v></c>`;
          }
          if (typeof cell.value === "number") {
            return `<c r="${cell.ref}"><v>${cell.value}</v></c>`;
          }
          return `<c r="${cell.ref}" t="inlineStr"><is><t xml:space="preserve">${escapeXml(cell.value)}</t></is></c>`;
        })
        .join("");
      return `<row r="${row}">${parts}</row>`;
    })
    .join("");
  const worksheet = `${XML_HEAD}<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData>${rowXml}</sheetData></worksheet>`;
  const workbook = `${XML_HEAD}<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">` +
    `<sheets><sheet name="${escapeXml(sheetName)}" sheetId="1" r:id="rId1"/></sheets></workbook>`;
  const contentTypes = `${XML_HEAD}<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">` +
    '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>' +
    '<Default Extension="xml" ContentType="application/xml"/>' +
    '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>' +
    '<Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>' +
    "</Types>";
  const rootRels = `${XML_HEAD}<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">` +
    '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>' +
    "</Relationships>";
  const workbookRels = `${XML_HEAD}<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">` +
    '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/>' +
    "</Relationships>";
  return zipStored([
    { name: "[Content_Types].xml", data: bytesOf(contentTypes) },
    { name: "_rels/.rels", data: bytesOf(rootRels) },
    { name: "xl/workbook.xml", data: bytesOf(workbook) },
    { name: "xl/_rels/workbook.xml.rels", data: bytesOf(workbookRels) },
    { name: "xl/worksheets/sheet1.xml", data: bytesOf(worksheet) },
  ]);
}

export function importXlsx(bytes: Uint8Array): Spreadsheet {
  const entries = unzipStored(bytes);
  if (!entries.has("xl/workbook.xml")) throw new Error("not an XLSX package: xl/workbook.xml is missing");
  const sheetPart = entries.get("xl/worksheets/sheet1.xml");
  if (!sheetPart) throw new Error("the XLSX adapter reads the first worksheet only: xl/worksheets/sheet1.xml is missing");
  const xml = textOf(sheetPart);
  const sheet = new Spreadsheet();
  const cells = xml.match(/<c\s[^>]*>[\s\S]*?<\/c>/g) ?? [];
  for (const cellXml of cells) {
    const open = /^<c\s[^>]*>/.exec(cellXml)![0];
    const refMatch = /\br="([A-Z]+[1-9][0-9]*)"/.exec(open);
    if (!refMatch) continue;
    const ref = refMatch[1]!;
    const formula = /<f(?:\s[^>]*)?>([\s\S]*?)<\/f>/.exec(cellXml);
    if (formula) {
      sheet.set(ref, `=${unescapeXml(formula[1] ?? "")}`);
      continue;
    }
    const inline = /<is>[\s\S]*?<t(?:\s[^>]*)?>([\s\S]*?)<\/t>[\s\S]*?<\/is>/.exec(cellXml) ?? /<t(?:\s[^>]*)?>([\s\S]*?)<\/t>/.exec(cellXml);
    if (inline) {
      sheet.set(ref, unescapeXml(inline[1] ?? ""));
      continue;
    }
    const value = /<v>([\s\S]*?)<\/v>/.exec(cellXml);
    if (value) sheet.set(ref, unescapeXml(value[1] ?? ""));
  }
  return sheet;
}

// ---------------------------------------------------------------------------
// PPTX
// ---------------------------------------------------------------------------

const P_NS = 'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"';

function pptxText(text: string): string {
  const lines = text.split("\n");
  return lines
    .map((line) => `<a:p><a:r><a:rPr lang="en-US"/><a:t>${escapeXml(line)}</a:t></a:r></a:p>`)
    .join("");
}

function pptxShape(id: number, name: string, placeholder: string | null, x: number, y: number, width: number, height: number, body: string): string {
  const nvPr = placeholder ? `<p:nvPr><p:ph type="${placeholder}"/></p:nvPr>` : "<p:nvPr/>";
  return `<p:sp><p:nvSpPr><p:cNvPr id="${id}" name="${escapeXml(name)}"/><p:cNvSpPr/>${nvPr}</p:nvSpPr>` +
    `<p:spPr><a:xfrm><a:off x="${Math.round(x * EMU_PER_PX)}" y="${Math.round(y * EMU_PER_PX)}"/>` +
    `<a:ext cx="${Math.round(width * EMU_PER_PX)}" cy="${Math.round(height * EMU_PER_PX)}"/></a:xfrm></p:spPr>` +
    `<p:txBody><a:bodyPr/><a:lstStyle/>${pptxText(body)}</p:txBody></p:sp>`;
}

function pptxSlideTree(shapes: string[]): string {
  return '<p:cSld><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>' +
    '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>' +
    shapes.join("") +
    "</p:spTree></p:cSld>";
}

function elementText(element: SlideElement): string {
  return element.text;
}

export function exportPptx(deck: SlideDeck): Uint8Array {
  const slides = deck.slidesList();
  const entries: ZipEntry[] = [];

  const slideIds: string[] = [];
  const presRels: string[] = [];
  const overrides: string[] = [];

  slides.forEach((slide: Slide, index: number) => {
    const n = index + 1;
    slideIds.push(`<p:sldId id="${255 + n}" r:id="rId${n}"/>`);
    presRels.push(
      `<Relationship Id="rId${n}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide${n}.xml"/>`,
    );
    overrides.push(
      `<Override PartName="/ppt/slides/slide${n}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>`,
    );

    const shapes: string[] = [
      pptxShape(2, "Title", "title", 48, 24, 864, 96, slide.title),
    ];
    let shapeId = 3;
    for (const element of slide.elements) {
      const text = elementText(element);
      if (!text.trim()) continue;
      shapes.push(pptxShape(shapeId, `Element ${shapeId}`, null, element.x, element.y, element.width, element.height, text));
      shapeId += 1;
    }
    const slideXml = `${XML_HEAD}<p:sld ${P_NS}>${pptxSlideTree(shapes)}</p:sld>`;
    entries.push({ name: `ppt/slides/slide${n}.xml`, data: bytesOf(slideXml) });

    const notesXml = `${XML_HEAD}<p:notes ${P_NS}>${pptxSlideTree([
      pptxShape(2, "Notes", "body", 48, 48, 720, 480, slide.notes),
    ])}</p:notes>`;
    entries.push({ name: `ppt/notesSlides/notesSlide${n}.xml`, data: bytesOf(notesXml) });
    overrides.push(
      `<Override PartName="/ppt/notesSlides/notesSlide${n}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.notesSlide+xml"/>`,
    );

    const slideRels = `${XML_HEAD}<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">` +
      `<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/notesSlide" Target="../notesSlides/notesSlide${n}.xml"/>` +
      "</Relationships>";
    entries.push({ name: `ppt/slides/_rels/slide${n}.xml.rels`, data: bytesOf(slideRels) });
  });

  const contentTypes = `${XML_HEAD}<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">` +
    '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>' +
    '<Default Extension="xml" ContentType="application/xml"/>' +
    '<Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>' +
    overrides.join("") +
    "</Types>";
  const rootRels = `${XML_HEAD}<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">` +
    '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/>' +
    "</Relationships>";
  const presentation = `${XML_HEAD}<p:presentation ${P_NS}>` +
    `<p:sldIdLst>${slideIds.join("")}</p:sldIdLst>` +
    '<p:sldSz cx="9144000" cy="6858000"/><p:notesSz cx="6858000" cy="9144000"/></p:presentation>';
  const presentationRels = `${XML_HEAD}<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">${presRels.join("")}</Relationships>`;

  entries.push({ name: "[Content_Types].xml", data: bytesOf(contentTypes) });
  entries.push({ name: "_rels/.rels", data: bytesOf(rootRels) });
  entries.push({ name: "ppt/presentation.xml", data: bytesOf(presentation) });
  entries.push({ name: "ppt/_rels/presentation.xml.rels", data: bytesOf(presentationRels) });
  return zipStored(entries);
}

function pptxTextRuns(xml: string): string {
  let text = "";
  const tokens = /<a:t(?:\s[^>]*)?>([\s\S]*?)<\/a:t>/g;
  let match: RegExpExecArray | null;
  while ((match = tokens.exec(xml)) !== null) text += unescapeXml(match[1] ?? "");
  return text;
}

export function importPptx(bytes: Uint8Array): SlideDeck {
  const entries = unzipStored(bytes);
  const presentationPart = entries.get("ppt/presentation.xml");
  if (!presentationPart) throw new Error("not a PPTX package: ppt/presentation.xml is missing");
  const presentationXml = textOf(presentationPart);
  const relsXml = textOf(entries.get("ppt/_rels/presentation.xml.rels") ?? new Uint8Array());
  const targets = new Map<string, string>();
  const relationship = /<Relationship\b[^>]*>/g;
  let rel: RegExpExecArray | null;
  while ((rel = relationship.exec(relsXml)) !== null) {
    const id = /\bId="([^"]+)"/.exec(rel[0]);
    const target = /\bTarget="([^"]+)"/.exec(rel[0]);
    if (id && target) targets.set(id[1]!, target[1]!);
  }
  const deck = new SlideDeck();
  const slideRefs = presentationXml.match(/<p:sldId\b[^>]*\/>/g) ?? [];
  for (const ref of slideRefs) {
    const rid = /\br:id="([^"]+)"/.exec(ref);
    if (!rid) continue;
    const target = targets.get(rid[1]!);
    if (!target) continue;
    const path = target.startsWith("/") ? target.slice(1) : `ppt/${target}`;
    const part = entries.get(path);
    if (!part) continue;
    const slideXml = textOf(part);
    let title = "";
    const elements: { text: string; x: number; y: number; width: number; height: number }[] = [];
    const shapes = slideXml.match(/<p:sp>[\s\S]*?<\/p:sp>/g) ?? [];
    for (const shape of shapes) {
      const text = pptxTextRuns(shape);
      if (!text.trim()) continue;
      const isTitle = /<p:ph\b[^>]*\btype="(?:title|ctrTitle)"/.test(shape);
      if (isTitle) {
        title = text;
        continue;
      }
      const off = /<a:off\b[^>]*\bx="(-?\d+)"[^>]*\by="(-?\d+)"/.exec(shape);
      const ext = /<a:ext\b[^>]*\bcx="(\d+)"[^>]*\bcy="(\d+)"/.exec(shape);
      const x = off ? Math.round(Number(off[1]) / EMU_PER_PX) : 0;
      const y = off ? Math.round(Number(off[2]) / EMU_PER_PX) : 0;
      const width = ext ? Math.max(1, Math.round(Number(ext[1]) / EMU_PER_PX)) : 100;
      const height = ext ? Math.max(1, Math.round(Number(ext[2]) / EMU_PER_PX)) : 30;
      elements.push({ text, x, y, width, height });
    }
    const slide = deck.addSlide(title || `Slide ${deck.slidesList().length + 1}`);
    for (const element of elements) {
      deck.addElement(slide.id, { kind: "text", text: element.text, x: element.x, y: element.y, width: element.width, height: element.height });
    }
    const slideRelsPath = path.replace(/slides\/(slide\d+\.xml)$/, "slides/_rels/$1.rels");
    const slideRels = entries.get(slideRelsPath);
    if (slideRels) {
      const relsText = textOf(slideRels);
      const notesTarget = /<Relationship\b[^>]*Target="([^"]*notesSlide\d+\.xml)"/.exec(relsText);
      if (notesTarget) {
        const notesPath = notesTarget[1]!.startsWith("/")
          ? notesTarget[1]!.slice(1)
          : `ppt/${notesTarget[1]!.replace(/^\.\.\//, "")}`;
        const notesPart = entries.get(notesPath);
        if (notesPart) {
          const notesText = pptxTextRuns(textOf(notesPart));
          if (notesText.trim()) deck.setNotes(slide.id, notesText);
        }
      }
    }
  }
  return deck;
}
