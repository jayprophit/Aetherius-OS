#!/usr/bin/env node
/**
 * Run the C kernel host test suite as part of the Aetherius-OS gate.
 *
 * TODO-KRN-006: the kernel's pure-logic host suite used to run only from
 * native/kernel/build.ps1 and the native-kernel-boot workflow, outside
 * `npm run verify`. This wrapper puts it inside the gate without making the
 * gate depend on one shell:
 *
 *   - POSIX:   `make -C native/kernel test` (GNU make plus a C compiler)
 *   - Windows: `native/kernel/build.ps1` via pwsh or Windows PowerShell,
 *              because the Makefile itself says GNU make does not spawn
 *              reliably under PowerShell on Windows.
 *
 * The suite's exit code is this script's exit code, so a kernel change that
 * breaks the host suite fails the build.
 */
import { spawnSync } from "node:child_process";
import { existsSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const repoRoot = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const kernelDir = join(repoRoot, "native", "kernel");

function run(command, args) {
  const result = spawnSync(command, args, {
    cwd: kernelDir,
    stdio: "inherit",
  });
  if (result.error?.code === "ENOENT") return null;
  if (result.error) {
    console.error(`failed to run ${command}: ${result.error.message}`);
    process.exit(1);
  }
  return result.status ?? 1;
}

if (!existsSync(kernelDir)) {
  console.error(`kernel source tree not found at ${kernelDir}`);
  process.exit(1);
}

let status = null;

if (process.platform === "win32") {
  for (const shell of ["pwsh", "powershell"]) {
    status = run(shell, [
      "-NoProfile",
      "-ExecutionPolicy",
      "Bypass",
      "-File",
      join(kernelDir, "build.ps1"),
    ]);
    if (status !== null) break;
  }
  if (status === null) {
    console.error("the kernel host suite needs pwsh or Windows PowerShell on Windows");
    process.exit(1);
  }
} else {
  status = run("make", ["-C", kernelDir, "test"]);
  if (status === null) {
    console.error("the kernel host suite needs GNU make and a C compiler (gcc or clang)");
    process.exit(1);
  }
}

if (status !== 0) {
  console.error(`kernel host suite failed with exit code ${status}`);
  process.exit(status);
}

console.log("kernel host suite passed");
