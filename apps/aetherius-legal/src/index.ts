export interface Actor { id: string; roles: string[]; }
export interface Clause { id: string; title: string; text: string; approved: boolean; }
export interface Contract { id: string; title: string; ownerId: string; parties: string[]; clauses: Clause[]; status: "draft" | "review" | "signed"; }
export interface Matter { id: string; title: string; ownerId: string; deadlines: { id: string; label: string; due: string; done: boolean }[]; status: "open" | "closed"; }
export interface Checklist { id: string; name: string; items: { label: string; done: boolean }[]; }

export class LegalService {
  readonly outputIsLegalAdvice = false;
  private seq = 0;
  contracts = new Map<string, Contract>();
  matters = new Map<string, Matter>();
  checklists = new Map<string, Checklist>();
  createContract(actor: Actor, title: string, parties: string[]): Contract {
    if (!actor.roles.includes("lawyer") && !actor.roles.includes("admin")) throw new Error("requires lawyer/admin role");
    if (!title || parties.length < 2) throw new Error("contract needs title and two parties");
    const c: Contract = { id: `ct-${++this.seq}`, title, ownerId: actor.id, parties: [...parties], clauses: [], status: "draft" };
    this.contracts.set(c.id, c); return c;
  }
  addClause(actor: Actor, contractId: string, title: string, text: string): Contract {
    const c = this.contracts.get(contractId); if (!c || c.ownerId !== actor.id) throw new Error("not contract owner");
    if (c.status === "signed") throw new Error("contract locked");
    if (!title.trim() || !text.trim()) throw new Error("clause requires title and text");
    c.clauses.push({ id: `cl-${++this.seq}`, title, text, approved: false }); return c;
  }
  sign(actor: Actor, contractId: string): Contract {
    const c = this.contracts.get(contractId); if (!c) throw new Error("contract not found");
    if (c.clauses.length === 0 || c.clauses.some((x) => !x.approved)) throw new Error("all clauses must be approved");
    if (!actor.roles.includes("admin")) throw new Error("requires admin sign-off");
    c.status = "signed"; return c;
  }
  openMatter(actor: Actor, title: string): Matter {
    if (!actor.roles.includes("lawyer") && !actor.roles.includes("admin")) throw new Error("requires lawyer/admin role");
    const m: Matter = { id: `mat-${++this.seq}`, title, ownerId: actor.id, deadlines: [], status: "open" };
    this.matters.set(m.id, m); return m;
  }
  addDeadline(actor: Actor, matterId: string, label: string, due: string): Matter {
    const m = this.matters.get(matterId); if (!m || m.ownerId !== actor.id) throw new Error("matter not owned");
    if (!label || Number.isNaN(Date.parse(due))) throw new Error("invalid deadline");
    m.deadlines.push({ id: `dl-${++this.seq}`, label, due, done: false }); return m;
  }
  addChecklist(name: string, items: string[]): Checklist {
    if (!name || items.length === 0) throw new Error("invalid checklist");
    const c: Checklist = { id: `chk-${++this.seq}`, name, items: items.map((label) => ({ label, done: false })) };
    this.checklists.set(c.id, c); return c;
  }
  completeChecklistItem(checklistId: string, index: number): Checklist {
    const c = this.checklists.get(checklistId); if (!c || index < 0 || index >= c.items.length) throw new Error("invalid checklist item");
    c.items[index].done = true; return c;
  }
  complianceComplete(checklistId: string): boolean {
    const c = this.checklists.get(checklistId); if (!c) throw new Error("checklist not found");
    return c.items.every((x) => x.done);
  }
}
