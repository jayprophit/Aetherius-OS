import { SlideDeck, Spreadsheet, WriterDocument } from "./office.ts";

export type OfficeTemplateKind = "writer" | "spreadsheet" | "slides";

/**
 * Original Aetherius template registry.
 *
 * Every template is authored here from the local structures (WriterDocument,
 * Spreadsheet, SlideDeck). No third-party or OpenAI/Codex template file is
 * read, copied, shipped or redistributed. A template id is stable; creating a
 * template returns a fresh, empty-history structure each time.
 */

export type OfficeStructure = WriterDocument | Spreadsheet | SlideDeck;

export interface OfficeTemplate {
  id: string;
  name: string;
  kind: OfficeTemplateKind;
  description: string;
  create(): OfficeStructure;
}

type BlockSpec = [kind: "heading" | "paragraph" | "bullet" | "code", text: string, level?: number];

function writer(blocks: BlockSpec[]): WriterDocument {
  const document = new WriterDocument();
  for (const [kind, text, level] of blocks) document.append(kind, text, level);
  return document;
}

function sheet(cells: [ref: string, raw: string | number][]): Spreadsheet {
  const spreadsheet = new Spreadsheet();
  for (const [ref, raw] of cells) spreadsheet.set(ref, raw);
  return spreadsheet;
}

function deck(slides: { title: string; bullets: string[]; notes?: string }[]): SlideDeck {
  const slidesDeck = new SlideDeck();
  for (const input of slides) {
    const slide = slidesDeck.addSlide(input.title);
    input.bullets.forEach((text, index) => {
      slidesDeck.addElement(slide.id, {
        kind: "text",
        text,
        x: 60,
        y: 140 + index * 48,
        width: 720,
        height: 40,
      });
    });
    if (input.notes) slidesDeck.setNotes(slide.id, input.notes);
  }
  return slidesDeck;
}

export const OFFICE_TEMPLATES: readonly OfficeTemplate[] = [
  {
    id: "writer-meeting-notes",
    name: "Meeting notes",
    kind: "writer",
    description: "A heading, an attendee line, the decisions and the actions taken.",
    create: () =>
      writer([
        ["heading", "Attendees", 2],
        ["paragraph", "Name each attendee and their role."],
        ["heading", "Decisions", 2],
        ["bullet", "Record every decision that was actually made."],
        ["heading", "Actions", 2],
        ["bullet", "Owner — action — due date."],
      ]),
  },
  {
    id: "writer-project-brief",
    name: "Project brief",
    kind: "writer",
    description: "Problem, proposal, scope boundaries and acceptance criteria.",
    create: () =>
      writer([
        ["heading", "Problem", 2],
        ["paragraph", "State the problem in one paragraph."],
        ["heading", "Proposal", 2],
        ["paragraph", "State what will be built and what will not."],
        ["heading", "Acceptance", 2],
        ["bullet", "A check that can fail."],
        ["bullet", "The command or test that runs it."],
      ]),
  },
  {
    id: "writer-release-notes",
    name: "Release notes",
    kind: "writer",
    description: "Added, changed, fixed and known issues for one release.",
    create: () =>
      writer([
        ["heading", "Added", 2],
        ["bullet", "New capability with the evidence that proves it."],
        ["heading", "Changed", 2],
        ["bullet", "Behaviour that changed for an existing user."],
        ["heading", "Fixed", 2],
        ["bullet", "The defect and the gate that now catches it."],
        ["heading", "Known issues", 2],
        ["bullet", "Anything still open, with its todo id."],
      ]),
  },
  {
    id: "spreadsheet-monthly-budget",
    name: "Monthly budget",
    kind: "spreadsheet",
    description: "Income, expense lines, totals and a remaining balance formula.",
    create: () =>
      sheet([
        ["A1", "Category"],
        ["B1", "Amount"],
        ["A2", "Income"],
        ["B2", 5000],
        ["A3", "Rent"],
        ["B3", 1500],
        ["A4", "Utilities"],
        ["B4", 250],
        ["A5", "Remaining"],
        ["B5", "=B2-B3-B4"],
      ]),
  },
  {
    id: "spreadsheet-project-plan",
    name: "Project plan",
    kind: "spreadsheet",
    description: "Task, owner, estimate and a total estimate formula.",
    create: () =>
      sheet([
        ["A1", "Task"],
        ["B1", "Owner"],
        ["C1", "Estimate"],
        ["A2", "Discover"],
        ["B2", "owner"],
        ["C2", 3],
        ["A3", "Build"],
        ["B3", "owner"],
        ["C3", 5],
        ["A4", "Verify"],
        ["B4", "owner"],
        ["C4", 2],
        ["A5", "Total"],
        ["C5", "=C2+C3+C4"],
      ]),
  },
  {
    id: "spreadsheet-pipeline-forecast",
    name: "Pipeline forecast",
    kind: "spreadsheet",
    description: "Weighted pipeline total from probability and amount columns.",
    create: () =>
      sheet([
        ["A1", "Opportunity"],
        ["B1", "Amount"],
        ["C1", "Probability"],
        ["D1", "Weighted"],
        ["A2", "Deal A"],
        ["B2", 10000],
        ["C2", 0.25],
        ["D2", "=B2*C2"],
        ["A3", "Deal B"],
        ["B3", 25000],
        ["C3", 0.5],
        ["D3", "=B3*C3"],
        ["A4", "Total"],
        ["D4", "=D2+D3"],
      ]),
  },
  {
    id: "slides-kickoff-deck",
    name: "Project kickoff deck",
    kind: "slides",
    description: "Title slide, goal, scope and next steps with speaker notes.",
    create: () =>
      deck([
        { title: "Kickoff", bullets: ["Project name", "Date", "Owner"] },
        { title: "Goal", bullets: ["What success looks like in one sentence."] },
        { title: "Scope", bullets: ["In scope", "Out of scope"] },
        { title: "Next steps", bullets: ["First decision", "First deliverable"], notes: "Agree owners before leaving the room." },
      ]),
  },
  {
    id: "slides-quarterly-review",
    name: "Quarterly review deck",
    kind: "slides",
    description: "Highlights, lowlights, metrics and next quarter.",
    create: () =>
      deck([
        { title: "Quarterly review", bullets: ["Quarter", "Presenter"] },
        { title: "Highlights", bullets: ["What went better than planned."] },
        { title: "Lowlights", bullets: ["What fell short, stated plainly."] },
        { title: "Metrics", bullets: ["Metric — value — target"] },
        { title: "Next quarter", bullets: ["The three outcomes that matter."], notes: "One owner per outcome." },
      ]),
  },
];

export function listOfficeTemplates(): OfficeTemplate[] {
  return [...OFFICE_TEMPLATES];
}

export function getOfficeTemplate(id: string): OfficeTemplate {
  const template = OFFICE_TEMPLATES.find((entry) => entry.id === id);
  if (!template) throw new Error(`unknown template id: ${id}`);
  return template;
}

export function createOfficeTemplate(id: string): OfficeStructure {
  return getOfficeTemplate(id).create();
}
