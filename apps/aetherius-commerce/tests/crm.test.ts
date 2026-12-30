import { test } from "node:test";
import assert from "node:assert/strict";

import { parseMoney } from "../../app-kit/src/index.ts";
import { CrmService } from "../src/crm.ts";

function setup() {
  const crm = new CrmService();
  const qualified = crm.addStage("Qualified", 0.25);
  const proposal = crm.addStage("Proposal", 0.5);
  const won = crm.addStage("Won", 1);
  return { crm, qualified, proposal, won };
}

test("stages validate their probability and reject duplicates", () => {
  const { crm } = setup();
  assert.equal(crm.listStages().length, 3);
  assert.throws(() => crm.addStage("Qualified", 0.4), /stage already exists/);
  assert.throws(() => crm.addStage("Too high", 1.2), /between 0 and 1/);
  assert.throws(() => crm.addStage("Negative", -0.1), /between 0 and 1/);
});

test("a lead is qualified, converted to an account and cannot be re-qualified", () => {
  const { crm } = setup();
  const lead = crm.createLead({ name: "Ada Lovelace", email: "Ada@Example.com", source: "referral" });
  assert.equal(lead.status, "new");
  assert.equal(lead.email, "ada@example.com");
  assert.throws(() => crm.convertLead(lead.id), /only a qualified lead/);
  crm.qualifyLead(lead.id);
  const account = crm.convertLead(lead.id);
  assert.equal(account.name, "Ada Lovelace");
  assert.equal(account.leadId, lead.id);
  assert.throws(() => crm.qualifyLead(lead.id), /only a new lead/);
  assert.throws(() => crm.disqualifyLead(lead.id), /converted lead/);
});

test("invalid lead input is refused", () => {
  const { crm } = setup();
  assert.throws(() => crm.createLead({ name: "  " }), /lead name is required/);
  assert.throws(() => crm.createLead({ name: "X", email: "not-an-email" }), /invalid email/);
});

test("opportunities need an account and a stage, and share one currency", () => {
  const { crm, qualified } = setup();
  const account = crm.createAccount("Acme", "manufacturing");
  assert.throws(
    () => crm.createOpportunity("acct_missing", "No account", parseMoney("100.00")),
    /account not found/,
  );
  const first = crm.createOpportunity(account.id, "Rollout", parseMoney("1000.00"));
  assert.equal(first.stageId, qualified.id);
  assert.throws(
    () => crm.createOpportunity(account.id, "Euro deal", parseMoney("500.00", "EUR")),
    /currency mismatch/,
  );
  assert.throws(
    () => crm.createOpportunity(account.id, "Negative", parseMoney("-1.00")),
    /cannot be negative/,
  );
});

test("the weighted pipeline weights each stage by its probability", () => {
  const { crm, qualified, proposal } = setup();
  const account = crm.createAccount("Acme");
  const small = crm.createOpportunity(account.id, "Starter", parseMoney("1000.00"), qualified.id);
  const large = crm.createOpportunity(account.id, "Enterprise", parseMoney("2500.00"), proposal.id);

  let forecast = crm.pipelineForecast();
  assert.equal(forecast.currency, "USD");
  assert.equal(forecast.openCount, 2);
  assert.equal(forecast.total.amount, 350000);
  // 1000.00 * 0.25 = 250.00 ; 2500.00 * 0.5 = 1250.00
  assert.equal(forecast.weighted.amount, 150000);
  const qualifiedRow = forecast.byStage.find((row) => row.stageId === qualified.id);
  assert.equal(qualifiedRow?.count, 1);
  assert.equal(qualifiedRow?.total.amount, 100000);
  assert.equal(qualifiedRow?.weighted.amount, 25000);

  const moved = crm.moveOpportunity(small.id, proposal.id);
  assert.equal(moved.stageId, proposal.id);
  forecast = crm.pipelineForecast();
  // both at 0.5: (1000.00 + 2500.00) * 0.5 = 1750.00
  assert.equal(forecast.weighted.amount, 175000);
  assert.throws(() => crm.moveOpportunity(large.id, "stage_missing"), /stage not found/);
});

test("an empty pipeline forecasts zero, not null", () => {
  const { crm } = setup();
  const forecast = crm.pipelineForecast();
  assert.equal(forecast.openCount, 0);
  assert.equal(forecast.total.amount, 0);
  assert.equal(forecast.weighted.amount, 0);
  assert.equal(forecast.currency, "USD");
});
