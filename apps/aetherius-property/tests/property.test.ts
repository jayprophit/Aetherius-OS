import { test } from "node:test";
import assert from "node:assert/strict";
import { PropertyService } from "../src/index.ts";

test("landlord lists property, tenant applies and lease is approved", () => {
  const svc = new PropertyService();
  const landlord = { id: "l1", roles: ["landlord"] };
  const tenant = { id: "t1", roles: [] };
  const p = svc.addProperty(landlord, { title: "Flat 1", rent: 900, rooms: 2 });
  assert.equal(svc.search(1000, 2).length, 1);
  assert.equal(svc.search(800).length, 0);
  const app = svc.apply(tenant, p.id);
  assert.equal(svc.decide(landlord, app.id, true).status, "approved");
  assert.equal(p.available, false);
  assert.equal(p.tenantId, "t1");
  const m = svc.requestMaintenance(tenant, p.id, "Leak in kitchen");
  assert.equal(svc.resolveMaintenance(landlord, m.id).status, "done");
});

test("construction project tasks track costs and role checks", () => {
  const svc = new PropertyService();
  const builder = { id: "b1", roles: ["builder"] };
  const project = svc.createProject(builder, "Extension");
  svc.addTask(builder, project.id, "Foundations", 5000);
  const tasks = project.tasks;
  assert.equal(svc.completeTask(builder, project.id, tasks[0].id), 5000);
  assert.throws(() => svc.addProperty({ id: "x", roles: [] }, { title: "X", rent: 1, rooms: 1 }), /requires landlord/);
});
