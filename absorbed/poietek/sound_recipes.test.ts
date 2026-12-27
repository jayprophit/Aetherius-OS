import test from "node:test";
import assert from "node:assert/strict";
import { ORIGINAL_SOUND_RECIPES, summarizeOriginalSoundRecipes } from "./sound_recipes.ts";

test("absorbed Poietek sound recipe catalogue preserves original provenance and honest availability", () => {
  const summary = summarizeOriginalSoundRecipes();
  assert.equal(summary.total, ORIGINAL_SOUND_RECIPES.length);
  assert.equal(summary.renderableNow, 4);
  assert.equal(summary.presetDesigns + summary.recordingsRequired + summary.renderableNow, summary.total);
  assert.ok(summary.families.includes("drums"));
  assert.ok(summary.families.includes("synth"));
  for (const r of ORIGINAL_SOUND_RECIPES) {
    assert.equal(r.provenance, "Poietek original recipe");
    assert.ok(r.id && r.name && r.family);
    assert.ok(["renderable-now", "preset-design", "recording-required"].includes(r.availability));
  }
  assert.equal(ORIGINAL_SOUND_RECIPES.filter(r => r.availability === "recording-required").length, 10);
  assert.ok(ORIGINAL_SOUND_RECIPES.some(r => r.limitation && r.limitation.includes("licensed")));
});
