import test from "node:test";
import assert from "node:assert/strict";
import {
  createInitialSharedState, createInitialChatLayout, createInitialWorkLayout,
  switchDepth, setTask, setPrincipal, openPanel, closePanel, serializeUiState,
  parseUiState, recoverUiState, isRightPanelId, resolvePreset,
} from "./workspace_state.ts";

test("migrated IDE workspace state preserves canonical identity across depths and layout serialization", () => {
  let s = createInitialSharedState("/workspace/demo", "Demo");
  assert.equal(s.project.root, "/workspace/demo");
  const task = { taskId: "TASK-1" };
  const principal = { kind: "worker", id: "worker-1" };
  s = setTask(s, task);
  s = setPrincipal(s, principal);
  const sw = switchDepth(s, "code");
  assert.equal(sw.depth, "code");
  assert.strictEqual(sw.shared, s);
  assert.deepEqual(sw.shared.task, task);
  assert.deepEqual(sw.shared.principal, principal);
  assert.strictEqual(switchDepth(s, "chat").shared.task.taskId, "TASK-1");
  let chat = createInitialChatLayout();
  let work = createInitialWorkLayout();
  assert.ok(work.rightPanels.length >= 1);
  const firstId = work.rightPanels[0].id;
  assert.ok(isRightPanelId(firstId));
  const opened = openPanel(work.rightPanels, "files");
  assert.ok(opened.some((p) => p.id === "files"));
  const closed = closePanel(opened, "files");
  assert.ok(!closed.some((p) => p.id === "files"));
  const raw = serializeUiState("code", chat, work);
  const parsed = parseUiState(raw);
  assert.equal(parsed.depth, "code");
  assert.equal(parsed.work.rightPanels[0].id, firstId);
  const recovered = recoverUiState("{not json");
  assert.equal(recovered.recovered, true);
  assert.ok(recovered.warnings.length >= 1);
  const preset = resolvePreset("default");
  assert.ok(preset && preset.preset_id === "default");
});
