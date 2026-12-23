import { test } from "node:test";
import assert from "node:assert/strict";
import { FootballCardGame } from "../src/index.ts";

test("initial hands, turns and deterministic restore", () => {
  const g = new FootballCardGame("home", "away", 1234, 4);
  assert.equal(g.turn, 0);
  assert.equal(g.players.get("home")!.hand.length, 5);
  assert.equal(g.players.get("home")!.energy, 1);
  assert.equal(g.winner(), null);
  const snap = g.snapshot();
  const a = g.playCard("home", 0);
  const restored = FootballCardGame.restore(snap);
  const b = restored.playCard("home", 0);
  assert.deepEqual(a, b);
  assert.deepEqual(g.scoreline(), restored.scoreline());
});

test("turn enforcement and energy reset", () => {
  const g = new FootballCardGame("h", "a", 9, 4);
  assert.throws(() => g.playCard("a", 0), /turn/);
  g.playCard("h", 0);
  assert.equal(g.turn, 1);
  assert.equal(g.players.get("a")!.energy, 1);
  assert.throws(() => g.playCard("h", 0), /turn/);
  g.playCard("a", 0);
  assert.equal(g.turn, 0);
});

test("invalid card index and completed match winner", () => {
  const g = new FootballCardGame("h", "a", 7, 4);
  assert.throws(() => g.playCard("h", 99), /invalid card/);
  assert.throws(() => g.playCard("h", 1.5), /invalid card/);
  g.playCard("h", 0); g.playCard("a", 0); g.playCard("h", 0); g.playCard("a", 0);
  assert.equal(g.plays, 4);
  assert.notEqual(g.winner(), null);
  assert.throws(() => g.playCard("h", 0), /finished/);
});

test("constructor validation and scoreline", () => {
  assert.throws(() => new FootballCardGame("x", "x"), /distinct/);
  assert.throws(() => new FootballCardGame("x", "y", 1, 3), /even/);
  const g = new FootballCardGame("x", "y", 1, 2);
  const line = g.scoreline();
  assert.equal(Object.keys(line).length, 2);
  assert.equal(line.x + line.y, 0);
});
