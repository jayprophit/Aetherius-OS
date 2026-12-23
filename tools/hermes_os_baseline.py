"""Hermes OS / Nous Research Hermes reference baseline mapped to Aetherius.

Owner-supplied Hermes inventory. Hermes Agent is an AI agent framework, not a
complete mobile/general-purpose OS with its own kernel/drivers. This maps the
inventory as reference only; no Hermes parity or implementation claim.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

from tools.architecture_registry import NAMESPACE_LAYERS, LAYERS

MOBILE_IDS = [f"HM-{i:03d}" for i in range(1, 25)]
AI_IDS = [f"HM-{i:03d}" for i in range(25, 55)]
MEMORY_IDS = [f"HM-{i:03d}" for i in range(55, 75)]
ALL_HM_IDS = [f"HM-{i:03d}" for i in range(1, 75)]

TOOL_CATEGORIES = [
    "Internet research", "Browser automation", "Terminal", "Process management", "Files", "Programming", "Vision",
    "Image generation", "Speech", "Planning", "Delegation", "Memory", "Session search", "Scheduling", "Connections",
    "MCP", "Home automation", "Messaging", "Social search", "Debugging", "Skills", "Usage analytics", "Device integrations",
]

SETTINGS_CATEGORIES = [
    "General", "Account", "AI models", "Inference", "Personalisation", "Memory", "Skills", "Plugins", "Toolsets",
    "MCP servers", "Terminal", "Containers", "Remote execution", "Browser", "Web search", "Voice", "Media", "Gateway",
    "Notifications", "Scheduling", "Security", "Secrets", "Storage", "Logging", "Analytics", "Updates", "Developer",
    "Device access", "Appearance", "Cloud", "Self-hosting", "Billing",
]

MODEL_INFRA = [
    "Nous model infrastructure", "Hosted inference providers", "OpenAI-compatible endpoints", "Custom endpoints",
    "Local inference servers", "Provider authentication", "Model switching", "Context-window management",
    "Token accounting", "Reasoning configuration", "Multimodal models", "Auxiliary inference", "Fallback models",
    "Model routing",
]

EXECUTION_INFRA = [
    "Local execution", "Docker", "SSH", "Daytona", "Modal", "Vercel Sandbox", "Singularity plugin", "Linux",
    "macOS", "Windows", "WSL2", "Nix/NixOS", "Android Termux", "VPS", "GPU server", "Cloud infrastructure",
]

COMM_PLATFORMS = [
    "Telegram", "Discord", "Slack", "WhatsApp", "Signal", "Matrix", "Mattermost", "Email", "SMS", "Microsoft Teams",
    "Google Chat", "DingTalk", "Feishu", "WeCom", "Weixin", "QQ Bot", "Yuanbao", "BlueBubbles", "Home Assistant",
    "Command line", "Mobile client", "Web interface",
]

SKILL_PLUGIN_EXT = [
    "Skills Hub", "Skill registry", "Skill installation", "Skill discovery", "Skill invocation",
    "Autonomous skill creation", "Skill refinement", "Skill sharing", "Agent Skills standard", "Plugin catalogue",
    "Plugin installation", "MCP client", "MCP server discovery", "MCP authentication", "Tool filtering",
    "Tool registration", "Custom tools", "Memory plugins", "Execution plugins", "Integration plugins",
]

AUTOMATION = [
    "Cron scheduler", "Recurring jobs", "One-off scheduled jobs", "Job creation", "Job modification", "Job suspension",
    "Job resumption", "Manual execution", "Job deletion", "Scheduled notifications", "Remote background execution",
    "Parallel tasks", "Agent delegation", "Human approval", "Task monitoring", "Routine configuration",
]

SECURITY = [
    "API authentication", "OAuth", "Secret configuration", "Command approval", "Tool restrictions",
    "Direct-message pairing", "Container isolation", "Remote execution boundaries", "HTTPS connections",
    "Encrypted notification previews", "Device authentication", "Permission management",
    "MCP authorisation", "Human confirmation", "Session separation", "Diagnostic logging",
]

DEVICE_INTERFACES = [
    "Device discovery", "Request result retrieval", "Calendar reading", "Calendar creation", "Reminder reading",
    "Reminder creation", "Reminder completion", "Reminder updating", "Health summary", "Health logging",
    "Location", "Contacts search", "Alarm listing", "Alarm creation", "Timer creation", "Alarm cancellation",
]

DEV_RESEARCH = [
    "Command-line development", "Source-code editing", "File patching", "Shell execution", "Process management",
    "Environment variables", "Configuration files", "Project context files", "Custom tool development",
    "Plugin development", "MCP development", "Batch processing", "Trajectory export",
    "Reinforcement-learning integration", "Atropos integration", "Model evaluation", "Debugging tools",
    "Runtime diagnostics", "Usage monitoring", "Update management",
]

CLI_COMMANDS = [
    "hermes", "hermes setup", "hermes model", "hermes tools", "hermes config get", "hermes config set",
    "hermes gateway", "hermes gateway setup", "hermes gateway start", "hermes update", "hermes doctor",
    "hermes plugins install", "/new", "/reset", "/model", "/personality", "/retry", "/undo", "/compress",
    "/usage", "/insights", "/skills", "/stop", "/status",
]

MISSING_OS_INFRA = [
    "Kernel", "Bootloader", "Secure boot", "Hardware abstraction", "Driver framework", "Memory management",
    "Process management", "Filesystem", "Networking stack", "Graphics stack", "Audio stack", "Power management",
    "Sensor framework", "Radio management", "Virtualisation", "Application runtime", "Compatibility layers",
    "Recovery environment", "System updates",
]

STANDARD_OS_APPS = [
    "Communications", "Productivity", "Office", "Files", "Internet", "Multimedia", "Creative", "Engineering",
    "Navigation", "Health", "Finance", "Education", "Commerce", "Employment", "Social", "Entertainment", "News",
    "Business", "Science", "Development", "Security", "Accessibility", "Utilities", "Smart home", "Robotics",
    "Digital identity", "System administration", "App marketplace",
]

ADVANCED_AI_NATIVE = [
    "Universal AI operating layer", "Local-first intelligence", "Hybrid inference", "Intelligent model routing",
    "Native model training", "Multi-agent organisation", "Agent lifecycle manager", "Agent marketplace",
    "Universal tool registry", "Universal Agent Bridge", "Permission-aware AI", "AI resource governor",
    "Agent budget wallets", "Independent verification", "Evidence registry", "Knowledge provenance",
    "Autonomous engineering", "Continuous improvement", "Failure registry", "Digital twin", "World model",
    "Scientific reasoning engine", "Symbolic reasoning", "Knowledge graph", "Semantic filesystem", "Universal search",
    "Predictive maintenance", "Self-healing services", "Agent checkpointing", "Reversible execution",
    "Personal digital vault", "Distributed computing", "Edge intelligence", "Federated learning",
    "Decentralised communications", "Nostr interoperability", "Robotics intelligence", "Spatial computing",
    "Environmental awareness", "Adaptive interface", "Universal accessibility", "Quantum computing adapters",
    "Ternary computing abstraction", "Binary computing abstraction", "Digital asset infrastructure",
    "Child-safe intelligence", "Parental management", "Emergency stop", "AI audit centre", "Simulation environment",
    "Multi-device continuity", "Native and browser deployment",
]

PROJECT_MAPPING = [
    {"project": "Aetherius-OS", "responsibility": "kernel, hardware, applications, system services and user interfaces"},
    {"project": "Aetherius-ONE", "responsibility": "AI orchestration, specialist agents, skills, automation and scheduling"},
    {"project": "Genesis-Organism", "responsibility": "cognition, identity, memory, reasoning and continuous development"},
    {"project": "Genesis-Model", "responsibility": "independent native AI inference and training"},
    {"project": "Genesis-Human", "responsibility": "human interaction and personal intelligence interface"},
    {"project": "Agent-Bridge", "responsibility": "secure tools, APIs, MCP, workers, devices and permissions"},
    {"project": "IDE-Workspace", "responsibility": "development, research, engineering and operational management"},
    {"project": "Pi-Agent", "responsibility": "transitional engineering and agent infrastructure"},
]

RESEARCH_SOURCES = [
    "hermesagent.com", "Hermes documentation", "NousResearch/hermes-agent", "Hermes Mobile docs",
    "Apple App Store", "Google Play", "Nous Portal", "Ares on F-Droid", "Hermes Mobile on F-Droid",
]

# (id, inventory section, architecture layer, namespace, proposed owner, status)
SECTIONS: list[tuple[str, str, str, str, str, str]] = [
    ("HRM-01", "Hermes ecosystem applications and interfaces", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("HRM-02", "Mobile and tablet application capabilities HM-001–024", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("HRM-03", "Core artificial intelligence mechanisms HM-025–054", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("HRM-04", "Memory and knowledge systems HM-055–074", "genesis_persistent_intelligence", "GEN", "Genesis-Model", "PARTIAL_LOCAL_ANALOGUE"),
    ("HRM-05", "Tools and built-in functional systems", "aetherius_one_ai_intelligence", "AI", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("HRM-06", "Settings and configuration inventory", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("HRM-07", "Model and inference infrastructure", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "REFERENCE_BASELINE_ONLY"),
    ("HRM-08", "Execution infrastructure", "virtualisation_compatibility", "VIRT", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("HRM-09", "Communications and messaging integrations", "networking_and_distributed_computing", "NET", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("HRM-10", "Skills, plugins and extensions", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("HRM-11", "Automation and scheduling", "system_services", "SYS", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("HRM-12", "Security and privacy mechanisms", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("HRM-13", "Phone and tablet device integrations", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("HRM-14", "Developer and research mechanisms", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("HRM-15", "Hermes command-line management", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("HRM-16", "What Hermes is missing as a complete operating system", "kernel", "KRN", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("HRM-17", "Advanced AI-native features beyond Hermes", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PROPOSED_EXTENSION"),
    ("HRM-18", "Architectural comparison Hermes versus Aetherius", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("HRM-19", "Official Hermes resources", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("HRM-20", "Integration into Aetherius projects", "system_services", "INF", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
]

VALID_STATUS = {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"}


def validate() -> dict[str, Any]:
    problems: list[str] = []
    layers = {lid for lid, _ in LAYERS}
    ids = [s[0] for s in SECTIONS]
    if len(SECTIONS) != 20 or len(set(ids)) != 20:
        problems.append("expected 20 unique Hermes sections")
    if len(ALL_HM_IDS) != 74 or len(MOBILE_IDS) + len(AI_IDS) + len(MEMORY_IDS) != 74:
        problems.append("expected 74 HM reference IDs")
    for name, coll in [("tool categories", TOOL_CATEGORIES), ("settings categories", SETTINGS_CATEGORIES),
                       ("model infra", MODEL_INFRA), ("execution infra", EXECUTION_INFRA),
                       ("communications", COMM_PLATFORMS), ("skills/plugins", SKILL_PLUGIN_EXT),
                       ("automation", AUTOMATION), ("security", SECURITY), ("device interfaces", DEVICE_INTERFACES),
                       ("dev/research", DEV_RESEARCH), ("CLI commands", CLI_COMMANDS), ("missing OS infra", MISSING_OS_INFRA),
                       ("standard OS apps", STANDARD_OS_APPS), ("advanced AI native", ADVANCED_AI_NATIVE),
                       ("research sources", RESEARCH_SOURCES)]:
        if not coll:
            problems.append(f"empty {name}")
    if len(ADVANCED_AI_NATIVE) != 52:
        problems.append(f"expected 52 advanced AI-native capabilities, got {len(ADVANCED_AI_NATIVE)}")
    if len(PROJECT_MAPPING) != 8:
        problems.append("expected 8 project mappings")
    for sid, title, layer, ns, owner, status in SECTIONS:
        if layer not in layers:
            problems.append(f"{sid}: unknown layer {layer}")
        if ns not in NAMESPACE_LAYERS:
            problems.append(f"{sid}: unknown namespace {ns}")
        elif NAMESPACE_LAYERS[ns] != layer:
            problems.append(f"{sid}: namespace {ns} maps to {NAMESPACE_LAYERS[ns]}, not {layer}")
        if status not in VALID_STATUS:
            problems.append(f"{sid}: invalid status")
        if not title.strip() or not owner.strip():
            problems.append(f"{sid}: missing title/owner")
    if problems:
        raise ValueError("; ".join(problems))
    return {"sections": len(SECTIONS), "hm_reference_ids": len(ALL_HM_IDS), "tool_categories": len(TOOL_CATEGORIES),
            "settings_categories": len(SETTINGS_CATEGORIES), "model_infra": len(MODEL_INFRA),
            "execution_infra": len(EXECUTION_INFRA), "communications": len(COMM_PLATFORMS),
            "skills_plugins": len(SKILL_PLUGIN_EXT), "automation": len(AUTOMATION), "security": len(SECURITY),
            "device_interfaces": len(DEVICE_INTERFACES), "dev_research": len(DEV_RESEARCH), "cli_commands": len(CLI_COMMANDS),
            "missing_os_infra": len(MISSING_OS_INFRA), "standard_os_apps": len(STANDARD_OS_APPS),
            "advanced_ai_native": len(ADVANCED_AI_NATIVE), "project_mappings": len(PROJECT_MAPPING),
            "research_sources": len(RESEARCH_SOURCES), "problems": []}


def catalog() -> list[dict[str, Any]]:
    return [{"id": sid, "section": title, "architecture_layer": layer, "namespace": ns, "proposed_owner": owner, "status": status, "implementation_claim": False}
            for sid, title, layer, ns, owner, status in SECTIONS]


def gap_summary() -> dict[str, Any]:
    return {
        "by_status": dict(sorted(Counter(s[5] for s in SECTIONS).items())),
        "reference_only": [s[0] for s in SECTIONS if s[5] == "REFERENCE_BASELINE_ONLY"],
        "partial_local_analogue": [s[0] for s in SECTIONS if s[5] == "PARTIAL_LOCAL_ANALOGUE"],
        "proposed_extension": [s[0] for s in SECTIONS if s[5] == "PROPOSED_EXTENSION"],
        "note": "Reference inventory crosswalk only; not a Hermes parity or implementation claim.",
    }


def render_markdown() -> str:
    v = validate()
    md = ["# Hermes OS / Hermes Agent reference baseline — Aetherius OS crosswalk", "",
          "**Status:** owner-supplied reference inventory mapped to Aetherius architecture. **No Hermes parity or implementation completion is claimed.**", "",
          f"Sections: {v['sections']} · HM reference IDs: {v['hm_reference_ids']} · Tool categories: {v['tool_categories']} · Settings categories: {v['settings_categories']} · Advanced AI-native proposals: {v['advanced_ai_native']}", "",
          "Temporary inventory identifiers HM-001 through HM-074 (not canonical requirement IDs).", "",
          "## Section crosswalk", "", "| Ref ID | Hermes inventory section | Architecture layer | Namespace | Proposed owner | Status |", "|---|---|---|---|---|---|"]
    for row in catalog():
        md.append(f"| {row['id']} | {row['section']} | `{row['architecture_layer']}` | `{row['namespace']}` | {row['proposed_owner']} | {row['status']} |")
    md += ["", "## Reference inventory families", "",
           f"- Mobile/tablet HM-001–024: {len(MOBILE_IDS)} capabilities",
           f"- Core AI HM-025–054: {len(AI_IDS)} mechanisms",
           f"- Memory/knowledge HM-055–074: {len(MEMORY_IDS)} capabilities",
           f"- Tool categories: {len(TOOL_CATEGORIES)}; settings categories: {len(SETTINGS_CATEGORIES)}",
           f"- Model infrastructure: {len(MODEL_INFRA)}; execution infrastructure: {len(EXECUTION_INFRA)}",
           f"- Communications integrations: {len(COMM_PLATFORMS)}; skills/plugins: {len(SKILL_PLUGIN_EXT)}",
           f"- Automation: {len(AUTOMATION)}; security: {len(SECURITY)}; device interfaces: {len(DEVICE_INTERFACES)}",
           f"- Developer/research: {len(DEV_RESEARCH)}; CLI commands: {len(CLI_COMMANDS)}",
           f"- Missing OS infrastructure: {len(MISSING_OS_INFRA)}; standard OS app domains: {len(STANDARD_OS_APPS)}",
           f"- Advanced AI-native proposals: {len(ADVANCED_AI_NATIVE)}; project mappings: {len(PROJECT_MAPPING)}; sources: {len(RESEARCH_SOURCES)}", "",
           "## Advanced AI-native proposals beyond Hermes", "", ", ".join(ADVANCED_AI_NATIVE), "",
           "## Project allocation", "", "; ".join(f"{p['project']}: {p['responsibility']}" for p in PROJECT_MAPPING), "",
           "## Explicit limitations", "",
           "- Hermes Agent is an AI agent framework, not a complete general-purpose mobile OS with its own kernel and hardware drivers.",
           "- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (AI protocol registry, hybrid memory/knowledge graph, communication service, agent approval/automation simulation, security/governance tooling) — not parity.",
           "- Device-access tool interfaces are documented reference items with deployment availability requiring verification; not claimed operational here.",
           "- `PARTIAL_LOCAL_ANALOGUE` and all sections remain L0 reference items until implemented/tested/independently verified.",
           "- Advanced AI-native features and 620/620 programme reconciliation are proposals, not completed functionality."]
    return "\n".join(md) + "\n"


__all__ = ["MOBILE_IDS", "AI_IDS", "MEMORY_IDS", "ALL_HM_IDS", "TOOL_CATEGORIES", "SETTINGS_CATEGORIES", "MODEL_INFRA", "EXECUTION_INFRA", "COMM_PLATFORMS", "SKILL_PLUGIN_EXT", "AUTOMATION", "SECURITY", "DEVICE_INTERFACES", "DEV_RESEARCH", "CLI_COMMANDS", "MISSING_OS_INFRA", "STANDARD_OS_APPS", "ADVANCED_AI_NATIVE", "PROJECT_MAPPING", "RESEARCH_SOURCES", "SECTIONS", "VALID_STATUS", "validate", "catalog", "gap_summary", "render_markdown"]
