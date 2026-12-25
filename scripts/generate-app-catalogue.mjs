#!/usr/bin/env node
/**
 * Generate the application catalogue from the slices on disk.
 *
 * `apps/` holds 141 directories. The shell and Settings both need one
 * complete, honest list of what exists, what kind of thing it is, and what
 * state its own build manifest declares. This script reads every
 * apps/<dir>/package.json and build.yaml and emits src/apps/catalogue.ts.
 *
 * The output is derived, and a test (src/apps/catalogue.test.ts) fails when
 * the committed file differs from what this script produces — the same
 * pattern the build manifest registry uses. Regenerate with:
 *
 *   node scripts/generate-app-catalogue.mjs
 */

import { readdirSync, readFileSync, statSync, existsSync, writeFileSync } from "node:fs";
import { join, resolve, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { parse as parseYaml } from "yaml";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const APPS = join(root, "apps");
const OUTPUT = join(root, "src", "apps", "catalogue.ts");

const KIND_BY_DIRECTORY = new Map([
  ["LedgerLands", "product"],
  ["Poietek", "product"],
  ["football-card-game", "product"],
  ["aetherius-engineering-studio", "product"],
  ["IDE-Workspace", "product"],
  ["aetherion-engine", "engine"],
  ["genesis-layer", "engine"],
  ["Food Wiki App", "placeholder"],
]);

function readJson(path) {
  try {
    return JSON.parse(readFileSync(path, "utf8"));
  } catch {
    return null;
  }
}

function readYaml(path) {
  if (!existsSync(path)) return null;
  try {
    return parseYaml(readFileSync(path, "utf8"));
  } catch {
    return null;
  }
}

function number(env) {
  const value = Number(env);
  return Number.isFinite(value) ? value : 0;
}

// Directories below are gitignored nested repositories (not part of this repo's
// history); a fresh checkout has no apps/<dir> for them, but the catalogue must
// stay identical everywhere. Snapshot of their manifest-derived entries; values
// read from disk win whenever the directory is present.
const EXTERNAL_APP_SNAPSHOT = [
  {
    "directory": "cryptomonopoly",
    "packageName": null,
    "aetheriusSlice": false,
    "id": "cryptomonopoly",
    "name": "cryptomonopoly",
    "kind": "product",
    "description": null,
    "status": "UNSET",
    "lastVerified": null,
    "hasSource": false,
    "testFiles": 0,
    "testScript": null
  },
  {
    "directory": "Food Wiki App",
    "packageName": null,
    "aetheriusSlice": false,
    "id": "food-wiki-app",
    "name": "Food Wiki App",
    "kind": "placeholder",
    "description": "A project folder reserved for the Food Wiki / FaturaWiki application. It contains a single empty design directory and nothing else.",
    "status": "NOT_STARTED",
    "lastVerified": "2026-10-20",
    "hasSource": false,
    "testFiles": 0,
    "testScript": null
  },
  {
    "directory": "IDE-Workspace",
    "packageName": null,
    "aetheriusSlice": false,
    "id": "ide-workspace",
    "name": "IDE-Workspace",
    "kind": "product",
    "description": "The Aetherius IDE supervisor surface and its Python bridge host. A Vite front end under workspace/app, with a Python integration layer that exercises the bridge under workspace/integration.",
    "status": "VERIFIED",
    "lastVerified": "2026-10-20",
    "hasSource": false,
    "testFiles": 0,
    "testScript": null
  },
  {
    "directory": "LedgerLands",
    "packageName": "ledgerlands",
    "aetheriusSlice": false,
    "id": "ledgerlands",
    "name": "LedgerLands",
    "kind": "product",
    "description": "Aetherius OS property-trading strategy and GameFi application. An npm-workspaces monorepo with a Fastify server-authoritative API, a React/Vite gameplay UI, a deterministic game engine, a double-entry ledger and a Prisma/PostgreSQL persistence schema.",
    "status": "VERIFIED",
    "lastVerified": "2026-10-20",
    "hasSource": true,
    "testFiles": 0,
    "testScript": "npm run test --workspaces --if-present"
  },
  {
    "directory": "Multi-Cross-Platform-Trading-Bot",
    "packageName": "@aetherius/trading-bot",
    "aetheriusSlice": true,
    "id": "trading-bot",
    "name": "Multi-Cross-Platform Trading Bot",
    "kind": "application",
    "description": "A paper-only trading bot slice: an SMA crossover strategy, an integer-cent paper broker with commissions, idempotent client order ids, hard risk limits, a daily-loss kill switch, a deterministic backtest and an audit trail. No live exchange adapter is claimed.",
    "status": "PARTIAL",
    "lastVerified": "2026-11-02",
    "hasSource": true,
    "testFiles": 2,
    "testScript": "node --test \"tests/*.test.ts\""
  },
  {
    "directory": "Poietek",
    "packageName": "poietek-studio",
    "aetheriusSlice": false,
    "id": "poietek",
    "name": "Poietek",
    "kind": "product",
    "description": "Poietek Studio: a local-first cross-platform creative production system with a Tauri desktop shell, a web preview build, and a native audio core. Canonical creative surface of the Aetherius ecosystem.",
    "status": "VERIFIED",
    "lastVerified": "2026-10-20",
    "hasSource": true,
    "testFiles": 0,
    "testScript": "npm run typecheck:core && node ./scripts/prepare-core-tests.mjs && node --test tests/*.test.js"
  },
  {
    "directory": "aetherion-engine",
    "packageName": null,
    "aetheriusSlice": false,
    "id": "aetherion-engine",
    "name": "aetherion-engine",
    "kind": "engine",
    "description": "Design seed and corpus-derived requirements for the aetherion engine: video, graphics, audio and game engine in one runtime.",
    "status": "NOT_STARTED",
    "lastVerified": "2026-10-27",
    "hasSource": false,
    "testFiles": 0,
    "testScript": null
  },
  {
    "directory": "football-card-game",
    "packageName": "football-card-game",
    "aetheriusSlice": false,
    "id": "football-card-game",
    "name": "football-card-game",
    "kind": "product",
    "description": "Football card game in the style of chess, with an AI coaching dashboard and a database schema.",
    "status": "PARTIAL",
    "lastVerified": "2026-10-20",
    "hasSource": true,
    "testFiles": 0,
    "testScript": "react-scripts test"
  }
];

const entries = [];

for (const dirName of readdirSync(APPS).sort()) {
  const dir = join(APPS, dirName);
  if (!statSync(dir).isDirectory()) continue;
  if (dirName === "node_modules") continue;

  const pkg = readJson(join(dir, "package.json"));
  const manifest = readYaml(join(dir, "build.yaml"));
  const project = manifest?.project ?? {};
  const status = manifest?.status ?? {};

  const hasSrc = existsSync(join(dir, "src"));
  const testFiles = existsSync(join(dir, "tests"))
    ? readdirSync(join(dir, "tests")).filter((file) => file.endsWith(".test.ts")).length
    : 0;

  const name = pkg?.name ?? null;
  const isAetherius = typeof name === "string" && name.startsWith("@aetherius/");
  const kind =
    KIND_BY_DIRECTORY.get(dirName) ??
    (isAetherius ? (project.kind === "library" ? "library" : "application") : "product");

  entries.push({
    directory: dirName,
    packageName: name,
    aetheriusSlice: isAetherius,
    id: project.id ?? pkg?.name ?? dirName,
    name: project.name ?? pkg?.name ?? dirName,
    kind,
    description: project.description ?? pkg?.description ?? null,
    // "UNSET" when the directory has no build.yaml status. The catalogue
    // must never silently drop a directory just because it is unmanifested.
    status: status.state ?? "UNSET",
    lastVerified: status.last_verified ?? null,
    hasSource: hasSrc,
    testFiles,
    testScript: pkg?.scripts?.test ?? null,
  });
}

// Code-unit order, not locale order. `localeCompare` depends on the host's
// ICU data and locale, so the Windows and Linux outputs diverged and the
// byte-identical catalogue test failed only in CI. This comparator is
// stable on every host Node runs on.
const seenDirectories = new Set(entries.map((entry) => entry.directory));
for (const entry of EXTERNAL_APP_SNAPSHOT) {
  if (!seenDirectories.has(entry.directory)) entries.push(entry);
}

entries.sort((a, b) => (a.directory < b.directory ? -1 : a.directory > b.directory ? 1 : 0));

function js(value) {
  return JSON.stringify(value, null, 2);
}

const generated = `// GENERATED by scripts/generate-app-catalogue.mjs — do not hand-edit.
// Regenerate with: node scripts/generate-app-catalogue.mjs
//
// One entry per directory under apps/, including absorbed products
// (LedgerLands, Poietek, football-card-game) and engine stubs
// (aetherion-engine, genesis-layer), which are not @aetherius slices.
export interface CatalogueEntry {
  directory: string;
  packageName: string | null;
  aetheriusSlice: boolean;
  id: string;
  name: string;
  kind: "application" | "library" | "engine" | "product" | "placeholder";
  description: string | null;
  status: string | null;
  lastVerified: string | null;
  hasSource: boolean;
  testFiles: number;
  testScript: string | null;
}

export const APP_CATALOGUE: CatalogueEntry[] = ${js(entries)};

export function getCatalogueEntry(directory: string): CatalogueEntry | undefined {
  return APP_CATALOGUE.find((entry) => entry.directory === directory);
}

export function listAetheriusSlices(): CatalogueEntry[] {
  return APP_CATALOGUE.filter((entry) => entry.aetheriusSlice);
}
`;

if (process.argv.includes("--stdout")) {
  process.stdout.write(generated);
} else {
  writeFileSync(OUTPUT, generated, "utf8");
  console.log(`wrote ${OUTPUT.replace(root, ".")}`);
  console.log(`entries: ${entries.length}`);
  console.log(`  @aetherius slices: ${entries.filter((e) => e.aetheriusSlice).length}`);
  console.log(`  products: ${entries.filter((e) => e.kind === "product").length}`);
  console.log(`  engines: ${entries.filter((e) => e.kind === "engine").length}`);
  console.log(`  placeholders: ${entries.filter((e) => e.kind === "placeholder").length}`);
}
