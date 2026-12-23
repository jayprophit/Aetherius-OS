import { test } from "node:test";
import assert from "node:assert/strict";
import { JobService } from "../src/index.ts";

test("employer posts job, candidate applies and gets skill match", () => {
  const svc = new JobService();
  const employer = { id: "e1", roles: ["employer"] };
  const candidate = { id: "c1", roles: ["candidate"] };
  const job = svc.createJob(employer, { title: "TypeScript Engineer", company: "Aetherius", skills: ["TypeScript", "SQL"], salaryMin: 50000, salaryMax: 80000, remote: true });
  const app = svc.apply(candidate, job.id, ["typescript", "sql", "sql"]);
  assert.equal(app.matchPercent, 100);
  assert.throws(() => svc.apply(candidate, job.id, ["typescript"]), /duplicate/);
  assert.equal(svc.search("typescript", { remote: true }).length, 1);
  assert.equal(svc.search("nurse").length, 0);
});

test("interview and role authorization", () => {
  const svc = new JobService();
  const employer = { id: "e1", roles: ["employer"] };
  const other = { id: "e2", roles: ["employer"] };
  const job = svc.createJob(employer, { title: "Analyst", company: "X", skills: ["sql"], salaryMin: 1, salaryMax: 2 });
  const app = svc.apply({ id: "c1", roles: [] }, job.id, ["sql"]);
  assert.throws(() => svc.updateStatus(other, app.id, "interview"), /not job owner/);
  const updated = svc.scheduleInterview(employer, app.id, "2026-12-24T10:00Z");
  assert.equal(updated.status, "interview");
  assert.equal(updated.interviewSlot, "2026-12-24T10:00Z");
  assert.throws(() => svc.createJob({ id: "x", roles: [] }, { title: "T", company: "C", skills: [], salaryMin: 0, salaryMax: 1 }), /requires role/);
});
