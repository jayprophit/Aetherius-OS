import { test } from "node:test";
import assert from "node:assert/strict";
import { LegalService } from "../src/index.ts";

test("contract draft requires approved clauses and admin sign-off", () => {
  const svc = new LegalService();
  assert.equal(svc.outputIsLegalAdvice, false);
  const lawyer = { id: "l1", roles: ["lawyer"] };
  const admin = { id: "a1", roles: ["admin"] };
  const c = svc.createContract(lawyer, "Supply Agreement", ["Acme", "Buyer"]);
  svc.addClause(lawyer, c.id, "Payment", "Net 30 days");
  assert.throws(() => svc.sign(admin, c.id), /approved/);
  c.clauses[0].approved = true;
  assert.equal(svc.sign(admin, c.id).status, "signed");
  assert.throws(() => svc.addClause(lawyer, c.id, "Late", "x"), /locked/);
});

test("matter deadlines and compliance checklist", () => {
  const svc = new LegalService();
  const lawyer = { id: "l1", roles: ["lawyer"] };
  const m = svc.openMatter(lawyer, "Contract review");
  svc.addDeadline(lawyer, m.id, "File response", "2026-12-30");
  assert.equal(m.deadlines.length, 1);
  const chk = svc.addChecklist("GDPR", ["lawful basis", "privacy notice"]);
  assert.equal(svc.complianceComplete(chk.id), false);
  svc.completeChecklistItem(chk.id, 0);
  svc.completeChecklistItem(chk.id, 1);
  assert.equal(svc.complianceComplete(chk.id), true);
  assert.throws(() => svc.createContract({ id: "u", roles: [] }, "X", ["A", "B"]), /requires/);
});
