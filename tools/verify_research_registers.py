#!/usr/bin/env python3
"""Verify the research registers and fork absorption map in docs/.

Stdlib-only. Run: python3 tools/verify_research_registers.py
"""
from __future__ import annotations
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
REQUIRED_LAYERS = {
    "CONTAINERS", "DOCKER_CONTAINERS", "FRONTEND", "BACKEND", "FULLSTACK",
    "DATABASE", "NETWORK", "BLOCKCHAIN", "NOSTR_ONION_ROUTER",
}

def main() -> int:
    errors: list[str] = []
    jpath = DOCS / "FORK-ABSORPTION-MAP.json"
    if not jpath.exists():
        errors.append("missing FORK-ABSORPTION-MAP.json")
        rows = []
    else:
        data = json.loads(jpath.read_text())
        rows = data.get("forks", [])
        if data.get("count") != len(rows):
            errors.append(f"count mismatch: header {data.get('count')} rows {len(rows)}")
    if not rows:
        errors.append("no fork rows")
    seen = set()
    projects = set()
    layers = set()
    for i, r in enumerate(rows):
        name = r.get("name") or f"row-{i}"
        if name in seen:
            errors.append(f"duplicate fork: {name}")
        seen.add(name)
        if not r.get("project"):
            errors.append(f"{name}: missing project")
        if not r.get("layer"):
            errors.append(f"{name}: missing layer")
        if not r.get("licence"):
            errors.append(f"{name}: missing licence")
        projects.add(r.get("project"))
        layers.add(r.get("layer"))
    missing_layers = REQUIRED_LAYERS - layers
    if missing_layers:
        errors.append(f"requested layers with no forks: {sorted(missing_layers)}")
    if len(rows) < 300:
        errors.append(f"expected the full live fork inventory (>=300), got {len(rows)}")

    # YAML and Markdown must agree with JSON
    yaml_text = (DOCS / "FORK-ABSORPTION-MAP.yaml").read_text()
    names_yaml = re.findall(r"^  - name: (.+)$", yaml_text, re.M)
    if len(names_yaml) != len(rows):
        errors.append(f"YAML fork count {len(names_yaml)} != JSON {len(rows)}")
    md_text = (DOCS / "FORK-ABSORPTION-MAP.md").read_text()
    for required in ["Containers", "Docker containers", "Front end", "Back end", "Database", "Network", "Blockchain", "Nostr / onion router"]:
        if required not in md_text:
            errors.append(f"FORK-ABSORPTION-MAP.md missing section: {required}")
    layers_md = (DOCS / "PLATFORM-LAYERS.md").read_text()
    for key in REQUIRED_LAYERS:
        if f"`{key}`" not in layers_md:
            errors.append(f"PLATFORM-LAYERS.md missing layer key: {key}")
    insp = (DOCS / "INSPIRATION-REGISTER.md").read_text()
    for topic in ["science", "patents", "conspiracy", "anime", "audiobooks", "history", "art", "games", "films"]:
        if topic.lower() not in insp.lower():
            errors.append(f"INSPIRATION-REGISTER.md missing topic: {topic}")
    if "not facts" not in insp.lower() and "not evidence" not in insp.lower():
        errors.append("INSPIRATION-REGISTER.md missing speculative/fiction caution")
    live = (DOCS / "LIVE-RESEARCH-FEED-2026-12-22.md").read_text()
    for url in ["https://jayprophit.github.io/Aetherius-OS/", "https://jayprophit.github.io/IDE-Workspace/"]:
        if url not in live:
            errors.append(f"live feed missing URL: {url}")
    if "TikTok" not in live or "Instagram" not in live or "X" not in live:
        errors.append("live feed missing social-platform access notes")

    print(json.dumps({
        "forks": len(rows), "projects": len(projects), "layers": len(layers),
        "requested_layers_present": sorted(REQUIRED_LAYERS & layers),
        "errors": errors,
    }, indent=1))
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main())
