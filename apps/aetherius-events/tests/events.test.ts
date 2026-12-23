import { test } from "node:test";
import assert from "node:assert/strict";
import { EventService } from "../src/index.ts";

test("event tiers, capacity, idempotent purchase and check-in", () => {
  const svc = new EventService();
  const org = { id: "o1", roles: ["organizer"] };
  const ev = svc.createEvent(org, { title: "Aetherius Meetup", capacity: 3, start: 10, end: 20, virtual: true });
  svc.addTier(org, ev.id, "standard", 25, 3);
  svc.addTier(org, ev.id, "vip", 50, 1);
  assert.throws(() => svc.addTier(org, ev.id, "oversize", 10, 4), /capacity/);
  const buyer = { id: "b1", roles: [] };
  const a = svc.purchase(ev.id, buyer, "standard", 2, "k1");
  const b = svc.purchase(ev.id, buyer, "standard", 2, "k1");
  assert.equal(a.id, b.id);
  assert.equal(a.total, 50);
  assert.equal(a.tickets.length, 2);
  assert.equal(svc.revenue(ev.id), 50);
  assert.throws(() => svc.purchase(ev.id, buyer, "standard", 2, "k2"), /tier unavailable/);
  const t = svc.checkIn(a.tickets[0].code);
  assert.equal(t.checkedIn, true);
  assert.throws(() => svc.checkIn(t.code), /already/);
  assert.throws(() => svc.transfer(t.code, buyer, "b2"), /already used/);
});
