import { test } from "node:test";
import assert from "node:assert/strict";
import { PropertyLedger } from "../src/index.ts";

const owner = { id: "owner", roles: ["owner"] };

test("practice funding is double-entry and balanced", () => {
  const l = new PropertyLedger();
  l.fund(owner, "alice", 1000);
  assert.equal(l.balance("cash:alice"), 1000);
  assert.equal(l.balance("mint"), -1000);
  assert.deepEqual(l.trialBalance(), { debits: 1000, credits: 1000, balanced: true });
  assert.throws(() => l.fund({ id: "bob", roles: [] }, "bob", 10), /role/);
});

test("property purchase transfers ownership and skips overdraft", () => {
  const l = new PropertyLedger();
  l.fund(owner, "alice", 1000); l.fund(owner, "bob", 500);
  l.grantProperty(owner, "bob", "tile-7");
  const entries = l.buy({ id: "alice", roles: [] }, "tile-7", "bob", 300);
  assert.equal(entries.length, 2);
  assert.equal(l.ownerOf("tile-7"), "alice");
  assert.equal(l.balance("cash:alice"), 700);
  assert.equal(l.balance("cash:bob"), 800);
  assert.equal(l.trialBalance().balanced, true);
  assert.throws(() => l.buy({ id: "bob", roles: [] }, "tile-7", "alice", 900), /insufficient/);
});

test("ownership and amount validation", () => {
  const l = new PropertyLedger();
  l.fund(owner, "alice", 100); l.fund(owner, "bob", 100);
  l.grantProperty(owner, "bob", "tile-1");
  assert.throws(() => l.buy({ id: "alice", roles: [] }, "tile-1", "alice", 10), /seller/);
  assert.throws(() => l.buy({ id: "alice", roles: [] }, "missing", "bob", 10), /not owned/);
  assert.throws(() => l.grantProperty(owner, "bob", "tile-1"), /already/);
  assert.throws(() => l.fund(owner, "alice", 0), /positive/);
  assert.throws(() => l.fund(owner, "alice", 1.5), /integer/);
});
