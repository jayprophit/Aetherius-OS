import { test } from "node:test";
import assert from "node:assert/strict";
import { AthleticsCoach, ATHLETICS_DRILLS, ADDITIONAL_AUDIO } from "../src/index.ts";

test("library includes absorbed Batches 24 and 25 drills without inventing 244", () => {
  const c = new AthleticsCoach();
  assert.equal(c.library().length, 20);
  assert.equal(c.drill(234).title, "Shot Put Grip and Neck Placement");
  assert.equal(c.drill(254).title, "Steeplechase Water Jump and Safety");
  assert.equal(ATHLETICS_DRILLS.some((d) => d.id === 244), false);
  assert.equal(ADDITIONAL_AUDIO.length, 2);
  assert.equal(c.additionalAudio()[1].id, 255);
});

test("search and discipline filters", () => {
  const c = new AthleticsCoach();
  assert.ok(c.search("discus").length >= 2);
  assert.ok(c.search("trail").some((d) => d.id === 248));
  assert.equal(c.byDiscipline("throws").length, 10);
  assert.equal(c.byDiscipline("hurdles").length, 10);
  assert.throws(() => c.search(" "), /query/);
  assert.throws(() => c.byDiscipline("unknown" as "throws"), /discipline/);
});

test("session plans carry safety, tracking fields and honest empty plans", () => {
  const c = new AthleticsCoach();
  const plan = c.plan("sprint_hurdles", 3);
  assert.equal(plan.drills.length, 3);
  assert.equal(plan.drills[0].id, 245);
  assert.ok(plan.trackingFields.includes("hurdle_height"));
  assert.ok(plan.safety.some((s) => s.includes("supervision")));
  const empty = c.plan("unknown_event");
  assert.equal(empty.drills.length, 0);
  assert.ok(empty.safety.length > 0);
  assert.throws(() => c.plan("shot_put", 0), /invalid/);
});

test("practice logging flags pain and high RPE without diagnosis", () => {
  const c = new AthleticsCoach();
  const ok = c.logPractice({ drillId: 245, athleteId: "a1", rpe: 5, pain: 0, notes: "", completed: true });
  assert.equal(ok.stopRecommended, false);
  const flag = c.logPractice({ drillId: 254, athleteId: "a1", rpe: 9, pain: 4, notes: "water jump", completed: false });
  assert.equal(flag.stopRecommended, true);
  assert.equal(flag.reasons.length, 2);
  assert.equal(c.history("a1").length, 2);
  assert.throws(() => c.logPractice({ drillId: 244, athleteId: "a1", rpe: 5, pain: 0, notes: "", completed: true }), /not found/);
  assert.throws(() => c.logPractice({ drillId: 245, athleteId: "a1", rpe: 11, pain: 0, notes: "", completed: true }), /RPE/);
  assert.throws(() => c.logPractice({ drillId: 245, athleteId: "a1", rpe: 5, pain: -1, notes: "", completed: true }), /pain/);
});
