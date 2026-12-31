#!/usr/bin/env node
/**
 * Cross-platform delivery preflight.
 *
 * Reports what this host can actually build. It never installs anything and
 * never treats a missing toolchain as a passing result.
 *
 *   node scripts/platform-preflight.mjs
 *   node scripts/platform-preflight.mjs --strict
 *   node scripts/platform-preflight.mjs --json
 */

import { execFileSync } from "node:child_process";
import { statSync } from "node:fs";
import { classifyPlatformReadiness } from "./platform-readiness.mjs";
import { join, resolve } from "node:path";

const ROOT = resolve(import.meta.dirname, "..");
const strict = process.argv.includes("--strict");
// Output is always structured JSON; --json remains a compatible no-op.

function probe(command, args = []) {
  try {
    const output = execFileSync(command, args, {
      encoding: "utf8",
      stdio: ["ignore", "pipe", "pipe"],
      timeout: 15000,
    }).trim().split(/\r?\n/)[0];
    return { status: "AVAILABLE", detail: output };
  } catch (error) {
    return {
      status: "MISSING",
      detail: error?.code === "ENOENT" ? "not on PATH" : String(error?.message ?? error).split(/\r?\n/)[0],
    };
  }
}

function env(name) {
  const value = process.env[name];
  try {
    if (value && statSync(value).isDirectory()) {
      return { status: "SET", detail: `${name} points to an existing directory` };
    }
  } catch { /* missing or inaccessible directory */ }
  return { status: "MISSING", detail: `${name} must point to an existing directory` };
}

function file(relative, type = "file") {
  const path = join(ROOT, relative);
  try {
    const info = statSync(path);
    if (type === "dir" ? info.isDirectory() : info.isFile()) {
      return { status: "PRESENT", detail: relative };
    }
  } catch { /* missing or inaccessible path */ }
  return { status: "MISSING", detail: `${relative} is not an accessible ${type}` };
}

const checks = {
  host: {
    platform: process.platform,
    arch: process.arch,
    node: process.version,
  },
  desktop: {
    node: { status: Number(process.versions.node.split(".")[0]) >= 22 ? "AVAILABLE" : "MISSING", detail: process.version },
    cargo: probe("cargo", ["--version"]),
    rustc: probe("rustc", ["--version"]),
    tauriConfig: file("src-tauri/tauri.conf.json"),
    cargoManifest: file("src-tauri/Cargo.toml"),
  },
  android: {
    javaHome: env("JAVA_HOME"),
    androidHome: env("ANDROID_HOME"),
    androidSdkRoot: env("ANDROID_SDK_ROOT"),
    ndkHome: env("NDK_HOME"),
    androidNdkHome: env("ANDROID_NDK_HOME"),
    adb: probe("adb", ["version"]),
    generatedProject: file("src-tauri/gen/android", "dir"),
  },
  ios: {
    availableOnThisHost: process.platform === "darwin",
    xcodebuild:
      process.platform === "darwin"
        ? probe("xcodebuild", ["-version"])
        : { status: "NOT_APPLICABLE", detail: "iOS builds require macOS and Xcode" },
    generatedProject: file("src-tauri/gen/apple", "dir"),
  },
  vm: {
    docker: probe("docker", ["--version"]),
    compose: probe("docker", ["compose", "version"]),
    dockerfile: file("packaging/vm/Dockerfile"),
    composeFile: file("packaging/vm/docker-compose.yml"),
  },
  web: {
    dist: file("dist/index.html"),
    pwaManifest: file("public/manifest.webmanifest"),
    serviceWorkerSource: file("public/sw.js"),
  },
};

const readiness = classifyPlatformReadiness(checks);
const report = {
  schemaVersion: 1,
  generatedAt: new Date().toISOString(),
  strict,
  qualification: "PRECHECK_ONLY",
  // BUILDABLE is retained for compatibility and means prerequisites are
  // present, not that a package was built, signed, installed or tested.
  ...readiness,
  host: checks.host,
};

console.log(JSON.stringify(report, null, 2));

// --strict retains the established desktop-only failure contract.
if (strict && readiness.desktop.blockedBy.length > 0) {
  console.error(`Desktop toolchain incomplete: ${readiness.desktop.blockedBy.join(", ")}`);
  process.exitCode = 1;
}
