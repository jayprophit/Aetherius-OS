"""Grok / xAI ecosystem reference baseline mapped to Aetherius OS / ONE.

Owner-supplied Grok, Grok Bot, Grok Build and intelligence-ecosystem inventory.
Reference only; no xAI parity or implementation claim.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

from tools.architecture_registry import NAMESPACE_LAYERS, LAYERS

def _lines(text: str) -> list[str]:
    return [line.strip() for line in text.strip().splitlines() if line.strip()]

PLATFORM_SUPPORT = _lines("""
Windows desktop | x64 and ARM64
macOS desktop | Intel and Apple Silicon
Linux desktop | x64 and ARM64
Linux installation | DEB, RPM and AppImage
iPhone | iOS 18 or later
iPad | iPadOS 18 or later
Android mobile | Android 9 or later
Android tablets | Device compatibility dependent
Web browser | Selected web integrations
X social platform | Integrated messaging
Slack | Agent communication
Cloud computer | Persistent Linux environment
Local computer | Permission-controlled execution
Enterprise infrastructure | Managed deployment
Smartwatch | No dedicated client verified
Smart TV | No dedicated client verified
AR/VR headsets | No dedicated client verified
""")

ARCHITECTURE_NOTES = _lines("""
Conceptual architecture reconstructed from publicly documented capabilities, not proprietary internal source code.
Users' Bots share a persistent cloud computer rather than each necessarily receiving an independently isolated VM.
""")

ECOSYSTEM_COMPONENTS = _lines("""
Grok
Grok Bot
Grok Build
Grok Imagine
Grok Voice
Grok on X
Grok Bot Desktop
Grok Bot Mobile
Grok Bot Computer
Grok Bot Pages
Grok Bot Library
Grok Bot Skills
Grok Bot Routines
Grok Bot Groups
Grok Bot Connect Apps
Grok Bot Team Bots
Grok Build CLI
Grok API
Developer dashboard
Enterprise dashboard
Plugin ecosystem
""")

DESKTOP_MECHANISMS = _lines("""
Home
Sidebar
Bot directory
Bot creation
Bot profiles
Group chats
Conversation manager
Search
Global search
Pinned conversations
Hidden conversations
Notifications
Computer viewer
Remote control
Task demonstration
File preview
Pages viewer
Library
Routine manager
Skill manager
Approval centre
Account switcher
Device manager
Usage dashboard
Feedback
Changelog
Application updater
""")

MOBILE_MECHANISMS = _lines("""
AI messaging
Voice dictation
Voice conversation
Voice messages
Camera and attachments
Mobile notifications
Approval cards
Remote computer viewer
Remote takeover
Agent creation
Group creation
Routine management
Library access
Pages
Calendar integration
Contacts integration
Location integration
Clock integration
Reminders
Device permissions
Deep links
Account management
Haptic feedback
Language
Appearance
""")

AI_CAPABILITIES = _lines("""
Conversational AI
Reasoning
Mathematical intelligence
Scientific intelligence
Programming
Multimodal intelligence
Image understanding
Document intelligence
Research
Web intelligence
Social intelligence
Creative intelligence
Image generation
Video generation
Voice intelligence
Translation
Data analysis
Context management
Tool calling
Planning
Autonomous execution
Personalisation
Memory
Workflow learning
Collaborative intelligence
""")

AGENT_MECHANISMS = _lines("""
Agent identity
Agent profile
Agent instructions
Agent memory
Agent tools
Agent permissions
Agent conversations
Agent groups
Agent delegation
Agent coordination
Agent routines
Agent skills
Agent scheduling
Event triggers
Background processing
Persistent runtime
Human intervention
Approval requests
Progress reporting
Workflow demonstrations
Task resumption
Shared resources
Team agents
Agent deletion
""")

CLOUD_COMPUTER = _lines("""
Linux virtual computer
Persistent filesystem
Virtual desktop
Browser
Terminal
Application execution
Browser sessions
Browser automation
Computer-use intelligence
Screen streaming
Remote keyboard
Remote mouse
Human takeover
Authentication handover
Snapshot recovery
Disk management
Computer reset
Computer updates
Network access
Local execution bridge
Team setup scripts
Persistent background runtime
""")

SKILLS_AUTOMATION = _lines("""
Skills
Skill creation
Skill demonstration
Skill testing
Skill sharing
Routines
Routine scheduling
Event-driven routines
Routine history
Routine pause/resume
Routine editing
Routine deletion
Plugin installation
Plugin management
MCP servers
Custom MCP integrations
API integrations
Browser-based integrations
Application permissions
Execution approvals
Workflow orchestration
""")

GROK_BUILD = _lines("""
Coding agent
CLI
Code generation
Code editing
Code analysis
Plan mode
Plan viewer
Plan approval
Diff viewer
Repository instructions (AGENTS.md)
Skills
Skillify
Plugins
Hooks
MCP servers
Plugin marketplaces
Git-hosted plugins
Testing
Debugging
Refactoring
Terminal execution
Database integrations
Browser integrations
Issue tracker integrations
Monitoring integrations
""")

EXTERNAL_INTEGRATIONS = _lines("""
Email | Gmail, Outlook
Calendars | Google Calendar, Microsoft calendars, device calendars
Contacts | Mobile contact databases
Office productivity | Google Workspace, Microsoft 365
Communication | Slack, X Chat, WhatsApp Business
Knowledge management | Notion, Glean
Software development | GitHub
Issue tracking | Linear
Error monitoring | Sentry
Infrastructure monitoring | Datadog
Databases | PostgreSQL
Design | Figma, Canva
Accounting | Xero
CRM | Zoho CRM
Human resources | Workday
Password management | 1Password
Payments | Stripe
Shopping | Supported payment and checkout integrations
Web services | Browser-accessible applications
Custom infrastructure | MCP-compatible services
Local devices | Permission-controlled device applications
""")

SETTINGS_GENERAL = _lines("""
Appearance
System appearance
Language
Voice language
Haptics
Keyboard shortcuts
Account preferences
Time zone
Automatic time zone
Notifications
Feedback
""")
SETTINGS_ACCOUNT = _lines("""
Account information
Sign in
Sign out
Account switching
Add account
Remove account
Delete account
Subscription
Usage
Organisation membership
Enterprise identity
""")
SETTINGS_BOT = _lines("""
Bot name
Bot profile
Bot identity
Bot instructions
Bot memory
Memory import
Bot skills
Bot routines
Bot library
Bot sharing
Bot visibility
Bot deletion
Auto Review
Connected applications
""")
SETTINGS_COMPUTER = _lines("""
Computer status
Disk usage
Computer reset
Computer snapshots
Computer updates
Connected devices
Device name
Local execution
Ask every time
Always allow
Never allow
Remove computer
Trusted certificates
Network connectivity
""")
SETTINGS_PLUGIN_APPLICATION = _lines("""
Connect apps
Installed plugins
Application permissions
Authentication
MCP configuration
Plugin availability
Integration removal
Device-specific permissions
Location permissions
Calendar permissions
Contact permissions
Reminder permissions
""")

ENTERPRISE_ADMIN = _lines("""
Organisation dashboard
User management
Group management
Team Bots
Access policies
SSO
SCIM
Managed deployment
Device management
Versioned installers
Plugin restrictions
MCP restrictions
Local execution policies
Network policies
Team rules
Auto-review policies
Team setup scripts
Audit logs
Retention policies
Usage analytics
Spend management
User-level reporting
Group-level reporting
Administrative APIs
""")

SECURITY_PRIVACY = _lines("""
Authentication
Authorisation
Permission management
Human-in-the-loop
Action approvals
Local execution restrictions
Cloud execution boundary
Network restrictions
Plugin governance
MCP governance
Session management
Manual authentication
Audit logging
Data retention
Account deletion
Organisational policies
Sharing controls
Usage monitoring
Spend controls
Recovery mechanisms
""")
SECURITY_LIMIT_NOTE = "Complete internal security implementation, cryptographic architecture and agent-isolation guarantees are not publicly established in the reviewed documentation."

INFRA_LAYERS = _lines("""
Compute (GPU clusters/CPU/accelerators)
Model training (distributed)
Model inference
Model serving
Model optimisation
Context processing
Multimodal processing
Information retrieval
Tool orchestration
Agent runtime
Virtualisation
Storage
Networking
API gateway
Authentication services
Resource management
Billing infrastructure
Observability
Deployment infrastructure
Recovery infrastructure
""")

GB_EXT_NATIVE_OS = _lines("""
GB-EXT-001 Bootable operating system
GB-EXT-002 Native kernel architecture
GB-EXT-003 Hardware abstraction layer
GB-EXT-004 Device driver framework
GB-EXT-005 Process scheduler
GB-EXT-006 Virtual memory management
GB-EXT-007 Native filesystem
GB-EXT-008 Secure boot
GB-EXT-009 Native package manager
GB-EXT-010 Desktop compositor
GB-EXT-011 Window management
GB-EXT-016 Native recovery environment
GB-EXT-017 Operating system installer
GB-EXT-018 Virtual machine deployment
GB-EXT-019 Web/PWA deployment
GB-EXT-020 Cross-device operating environment
""")
# Insert remaining native-OS entries in numeric order to preserve GB-EXT-001..020.
GB_EXT_NATIVE_OS[11:11] = ["GB-EXT-012 Native application runtime", "GB-EXT-013 System service manager",
                            "GB-EXT-014 Power management", "GB-EXT-015 Hardware diagnostics"]
GB_EXT_ADVANCED_AI = _lines("""
GB-EXT-021 Local-first AI inference
GB-EXT-022 Fully offline intelligence
GB-EXT-023 Multi-provider model routing
GB-EXT-024 Native Genesis model integration
GB-EXT-025 Independent agent sandboxes
GB-EXT-026 Per-agent virtual computers
GB-EXT-027 Agent resource quotas
GB-EXT-028 Agent hierarchy
GB-EXT-029 Dynamic sub-agent creation
GB-EXT-030 Agent capability registry
GB-EXT-031 Independent verification agents
GB-EXT-032 Adversarial testing agents
GB-EXT-033 Continuous engineering agents
GB-EXT-034 Research agents
GB-EXT-035 Scientific simulation agents
GB-EXT-036 Personal knowledge graph
GB-EXT-037 User-controlled memory vault
GB-EXT-038 Memory provenance
GB-EXT-039 Memory versioning
GB-EXT-040 Agent checkpoint and recovery
GB-EXT-041 Distributed agent execution
GB-EXT-042 Peer-to-peer agent communication
GB-EXT-043 Model benchmarking
GB-EXT-044 Model evaluation framework
GB-EXT-045 Native model training
GB-EXT-046 Federated learning
GB-EXT-047 Agent lifecycle management
GB-EXT-048 Agent marketplace
GB-EXT-049 Agent simulation environment
GB-EXT-050 Agent emergency stop
""")
GB_EXT_DEVICE_INTEROP = _lines("""
GB-EXT-051 Desktop interoperability
GB-EXT-052 Tablet interoperability
GB-EXT-053 Smartphone interoperability
GB-EXT-054 Smartwatch interoperability
GB-EXT-055 Smart ring interoperability
GB-EXT-056 Smart glasses
GB-EXT-057 AR/VR environments
GB-EXT-058 Smart televisions
GB-EXT-059 Vehicle systems
GB-EXT-060 Robotics
GB-EXT-061 Drones
GB-EXT-062 Industrial automation
GB-EXT-063 IoT infrastructure
GB-EXT-064 Embedded systems
GB-EXT-065 Edge computing
GB-EXT-066 Home automation
GB-EXT-067 Satellite communication interfaces
GB-EXT-068 Universal device discovery
GB-EXT-069 Distributed computing
GB-EXT-070 Cross-device task handover
""")
GB_EXT_DIGITAL_APPS = _lines("""
GB-EXT-071 E-commerce platform
GB-EXT-072 E-learning platform
GB-EXT-073 Social networking
GB-EXT-074 Job search and recruitment
GB-EXT-075 Professional networking
GB-EXT-076 Digital marketplace
GB-EXT-077 Application store
GB-EXT-078 Agent store
GB-EXT-079 Model store
GB-EXT-080 Digital asset marketplace
GB-EXT-081 Banking interfaces
GB-EXT-082 Personal finance
GB-EXT-083 Business finance
GB-EXT-084 Accounting
GB-EXT-085 Trading infrastructure
GB-EXT-086 Cryptocurrency wallet
GB-EXT-087 Blockchain interoperability
GB-EXT-088 Decentralised identity
GB-EXT-089 Nostr interoperability
GB-EXT-090 Encrypted messaging
GB-EXT-091 VoIP
GB-EXT-092 Video conferencing
GB-EXT-093 Email client
GB-EXT-094 Native web browser
GB-EXT-095 Office suite
GB-EXT-096 Scientific research workspace
GB-EXT-097 Engineering simulation
GB-EXT-098 CAD/CAM/CAE
GB-EXT-099 Manufacturing management
GB-EXT-100 Integrated development environment
GB-EXT-101 Game development
GB-EXT-102 Gaming platform
GB-EXT-103 Media production
GB-EXT-104 Music production
GB-EXT-105 Healthcare interoperability
GB-EXT-106 Fitness and wellness
GB-EXT-107 Geographic information systems
GB-EXT-108 Navigation
GB-EXT-109 News and publishing
GB-EXT-110 Events management
GB-EXT-111 Enterprise resource planning
GB-EXT-112 Customer relationship management
GB-EXT-113 Project management
GB-EXT-114 Supply-chain management
GB-EXT-115 Sustainability monitoring
""")
GB_EXT_EMERGING = _lines("""
GB-EXT-116 Binary computing
GB-EXT-117 Ternary computing abstraction
GB-EXT-118 Quantum computing interoperability
GB-EXT-119 Hybrid classical-quantum execution
GB-EXT-120 Neuromorphic computing
GB-EXT-121 Photonic computing interfaces
GB-EXT-122 FPGA acceleration
GB-EXT-123 GPU acceleration
GB-EXT-124 NPU acceleration
GB-EXT-125 Heterogeneous compute scheduling
GB-EXT-126 Biological computing research interfaces
GB-EXT-127 Digital twins
GB-EXT-128 Advanced physical simulations
GB-EXT-129 Experimental computing sandbox
GB-EXT-130 Hardware-independent computational abstraction
""")
GB_EXT_ALL = GB_EXT_NATIVE_OS + GB_EXT_ADVANCED_AI + GB_EXT_DEVICE_INTEROP + GB_EXT_DIGITAL_APPS + GB_EXT_EMERGING

COMPARISON = _lines("""
AI conversational assistant | Available | Required
Autonomous agents | Available | Required
Persistent cloud computer | Available | Required
Local AI intelligence | Limited or unverified | Required
Fully offline AI | Not established | Required
Multi-agent collaboration | Available | Required
Independent agent isolation | Not established | Required
Skills and routines | Available | Required
Computer-use intelligence | Available | Required
Mobile device integration | Available | Required
Software development agents | Available | Required
Native model ownership | Provider-controlled | Genesis
Universal execution bridge | Partial equivalent | Agent Bridge
Native operating system | Not offered | Aetherius OS
Integrated development environment | Grok Build ecosystem | IDE Workspace
Cross-device intelligence | Supported clients | Universal target
E-commerce ecosystem | Selected integrations | Native platform
E-learning ecosystem | AI assistance | Native platform
Social networking | X integration | Native platform
Robotics integration | Not established | Planned
Quantum computing | Not established | Research target
Ternary computing | Not established | Research target
Decentralised infrastructure | Not established | Proposed
Continuous engineering protocol | Partial equivalent | Required
Independent completion verification | Not established | Required
""")

MECHANISMS_WORTH_ADOPTING = _lines("""
01 Persistent AI workers
02 Personal cloud computers
03 Skills and routines separation
04 Human takeover
05 Teach by demonstration
06 Multi-agent collaboration
07 Universal application connectivity
08 Cross-device continuity
09 Enterprise governance
10 Approval-gated autonomy
""")
MECHANISM_DETAILS = [
    "Persistent AI workers continue working independently of the user-facing client.",
    "Personal cloud computers provide persistent browser, filesystem, terminal and execution environments.",
    "Skills describe how work is performed; routines determine when and by which agent it runs.",
    "Human takeover lets users observe, interrupt, control and return execution.",
    "Teach-by-demonstration converts recorded workflows into reusable, testable skills.",
    "Multi-agent collaboration allows specialised agents to cooperate through shared workspaces.",
    "Universal application connectivity combines APIs, MCP, browser automation and device integrations.",
    "Cross-device continuity maintains identity, work state and communication across devices.",
    "Enterprise governance provides policies, permissions, auditing and resource controls.",
    "Approval-gated autonomy retains human control over consequential actions.",
]

RESOURCES = _lines("""
grok.com
x.ai
docs.grok.com
Grok Bot documentation
Grok Bot Mobile documentation
Deployment documentation
Grok Build
Grok Bot product announcement
X integration help
""")

INTEGRATION_NOTE = _lines("""
Proposed integration: Grok Bot as reference for Aetherius ONE and Agent Bridge; Grok Build for IDE Workspace; Grok intelligence ecosystem for Genesis.
Objective remains native intelligence, local execution, offline operation, independent verification, user sovereignty and full OS functionality.
""")

# (id, inventory section, architecture layer, namespace, proposed owner, status)
SECTIONS: list[tuple[str, str, str, str, str, str]] = [
    ("GRK-01", "Grok Bot ecosystem and platform support", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GRK-02", "Grok Bot system architecture (conceptual)", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GRK-03", "Main applications and ecosystem components", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GRK-04", "Desktop application and workspace mechanisms", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GRK-05", "Mobile and tablet application mechanisms", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GRK-06", "Artificial intelligence capabilities", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("GRK-07", "Autonomous agent architecture", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("GRK-08", "Cloud computer and virtual execution environment", "virtualisation_compatibility", "VIRT", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GRK-09", "Skills, plugins and automation", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GRK-10", "Grok Build software development ecosystem", "development_environment", "IDE", "IDE-Workspace", "PARTIAL_LOCAL_ANALOGUE"),
    ("GRK-11", "External application integrations", "networking_and_distributed_computing", "NET", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("GRK-12", "Settings and configuration inventory", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GRK-13", "Enterprise administration", "security_privacy_sovereignty", "GOV", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("GRK-14", "Security, privacy and governance mechanisms", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("GRK-15", "Wider Grok intelligence infrastructure", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GRK-16", "Missing or additional capabilities for Aetherius OS (GB-EXT-001–130)", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("GRK-17", "Comparison against the Aetherius ecosystem", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GRK-18", "Architectural mechanisms worth adopting", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("GRK-19", "Official research and documentation", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GRK-20", "Integration into project architecture", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
]

VALID_STATUS = {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"}


def validate() -> dict[str, Any]:
    problems: list[str] = []
    layers = {lid for lid, _ in LAYERS}
    ids = [s[0] for s in SECTIONS]
    if len(SECTIONS) != 20 or len(set(ids)) != 20:
        problems.append("expected 20 unique Grok sections")
    if len(GB_EXT_ALL) != 130:
        problems.append(f"expected 130 GB-EXT proposals, got {len(GB_EXT_ALL)}")
    elif [line.split()[0] for line in GB_EXT_ALL] != [f"GB-EXT-{i:03d}" for i in range(1, 131)]:
        problems.append("GB-EXT IDs out of order")
    for name, coll in [("platform support", PLATFORM_SUPPORT), ("ecosystem components", ECOSYSTEM_COMPONENTS),
                       ("desktop mechanisms", DESKTOP_MECHANISMS), ("mobile mechanisms", MOBILE_MECHANISMS),
                       ("AI capabilities", AI_CAPABILITIES), ("agent mechanisms", AGENT_MECHANISMS),
                       ("cloud computer", CLOUD_COMPUTER), ("skills automation", SKILLS_AUTOMATION),
                       ("Grok Build", GROK_BUILD), ("external integrations", EXTERNAL_INTEGRATIONS),
                       ("settings general", SETTINGS_GENERAL), ("settings account", SETTINGS_ACCOUNT),
                       ("settings bot", SETTINGS_BOT), ("settings computer", SETTINGS_COMPUTER),
                       ("settings plugin/application", SETTINGS_PLUGIN_APPLICATION),
                       ("enterprise admin", ENTERPRISE_ADMIN), ("security privacy", SECURITY_PRIVACY),
                       ("infra layers", INFRA_LAYERS), ("comparison", COMPARISON),
                       ("mechanisms worth adopting", MECHANISMS_WORTH_ADOPTING), ("resources", RESOURCES)]:
        if not coll:
            problems.append(f"empty {name}")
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
    return {"sections": len(SECTIONS), "platform_support": len(PLATFORM_SUPPORT),
            "ecosystem_components": len(ECOSYSTEM_COMPONENTS), "desktop_mechanisms": len(DESKTOP_MECHANISMS),
            "mobile_mechanisms": len(MOBILE_MECHANISMS), "ai_capabilities": len(AI_CAPABILITIES),
            "agent_mechanisms": len(AGENT_MECHANISMS), "cloud_computer": len(CLOUD_COMPUTER),
            "skills_automation": len(SKILLS_AUTOMATION), "grok_build": len(GROK_BUILD),
            "external_integrations": len(EXTERNAL_INTEGRATIONS), "settings_general": len(SETTINGS_GENERAL),
            "settings_account": len(SETTINGS_ACCOUNT), "settings_bot": len(SETTINGS_BOT),
            "settings_computer": len(SETTINGS_COMPUTER), "settings_plugin_application": len(SETTINGS_PLUGIN_APPLICATION),
            "enterprise_admin": len(ENTERPRISE_ADMIN), "security_privacy": len(SECURITY_PRIVACY),
            "infra_layers": len(INFRA_LAYERS), "gb_ext": len(GB_EXT_ALL), "gb_ext_native_os": len(GB_EXT_NATIVE_OS),
            "gb_ext_advanced_ai": len(GB_EXT_ADVANCED_AI), "gb_ext_device_interop": len(GB_EXT_DEVICE_INTEROP),
            "gb_ext_digital_apps": len(GB_EXT_DIGITAL_APPS), "gb_ext_emerging": len(GB_EXT_EMERGING),
            "comparison": len(COMPARISON), "mechanisms_worth_adopting": len(MECHANISMS_WORTH_ADOPTING),
            "resources": len(RESOURCES), "problems": []}


def catalog() -> list[dict[str, Any]]:
    return [{"id": sid, "section": title, "architecture_layer": layer, "namespace": ns, "proposed_owner": owner, "status": status, "implementation_claim": False}
            for sid, title, layer, ns, owner, status in SECTIONS]


def gap_summary() -> dict[str, Any]:
    return {
        "by_status": dict(sorted(Counter(s[5] for s in SECTIONS).items())),
        "reference_only": [s[0] for s in SECTIONS if s[5] == "REFERENCE_BASELINE_ONLY"],
        "partial_local_analogue": [s[0] for s in SECTIONS if s[5] == "PARTIAL_LOCAL_ANALOGUE"],
        "proposed_extension": [s[0] for s in SECTIONS if s[5] == "PROPOSED_EXTENSION"],
        "note": "Reference inventory crosswalk only; not a Grok/xAI parity or implementation claim.",
    }


def render_markdown() -> str:
    v = validate()
    md = ["# Grok / xAI ecosystem reference baseline — Aetherius OS crosswalk", "",
          "**Status:** owner-supplied Grok/Grok Bot/Grok Build inventory mapped to Aetherius architecture. **No xAI parity, proprietary-source audit or implementation completion is claimed.**", "",
          f"Sections: {v['sections']} · Platform rows: {v['platform_support']} · Ecosystem components: {v['ecosystem_components']} · Agent mechanisms: {v['agent_mechanisms']} · GB-EXT proposals: {v['gb_ext']} · Mechanisms worth adopting: {v['mechanisms_worth_adopting']}", "",
          "## Section crosswalk", "", "| Ref ID | Grok inventory section | Architecture layer | Namespace | Proposed owner | Status |", "|---|---|---|---|---|---|"]
    for row in catalog():
        md.append(f"| {row['id']} | {row['section']} | `{row['architecture_layer']}` | `{row['namespace']}` | {row['proposed_owner']} | {row['status']} |")
    md += ["", "## Reference inventory families", "",
           f"- Platform support rows: {len(PLATFORM_SUPPORT)}; ecosystem components: {len(ECOSYSTEM_COMPONENTS)}; desktop mechanisms: {len(DESKTOP_MECHANISMS)}; mobile mechanisms: {len(MOBILE_MECHANISMS)}",
           f"- AI capabilities: {len(AI_CAPABILITIES)}; agent mechanisms: {len(AGENT_MECHANISMS)}; cloud computer mechanisms: {len(CLOUD_COMPUTER)}; skills/automation: {len(SKILLS_AUTOMATION)}; Grok Build: {len(GROK_BUILD)}",
           f"- External integration categories: {len(EXTERNAL_INTEGRATIONS)}; settings groups: general {len(SETTINGS_GENERAL)}, account {len(SETTINGS_ACCOUNT)}, bot {len(SETTINGS_BOT)}, computer {len(SETTINGS_COMPUTER)}, plugins/apps {len(SETTINGS_PLUGIN_APPLICATION)}",
           f"- Enterprise admin: {len(ENTERPRISE_ADMIN)}; security/privacy: {len(SECURITY_PRIVACY)}; intelligence infrastructure layers: {len(INFRA_LAYERS)}",
           f"- GB-EXT-001–130 proposals: native OS {len(GB_EXT_NATIVE_OS)}, advanced AI {len(GB_EXT_ADVANCED_AI)}, device interoperability {len(GB_EXT_DEVICE_INTEROP)}, digital apps {len(GB_EXT_DIGITAL_APPS)}, emerging compute {len(GB_EXT_EMERGING)}",
           f"- Comparison dimensions: {len(COMPARISON)}; mechanisms worth adopting: {len(MECHANISMS_WORTH_ADOPTING)}; resources: {len(RESOURCES)}", "",
           "## Conceptual architecture notes", "", *[f"- {x}" for x in ARCHITECTURE_NOTES], "",
           "## Security limitation", "", SECURITY_LIMIT_NOTE, "",
           "## Mechanisms worth adopting", "", "| Mechanism |", "|---|"] + [f"| {x} |" for x in MECHANISMS_WORTH_ADOPTING] + ["", *[f"- {x}" for x in MECHANISM_DETAILS], "",
           "## GB-EXT-001–130 proposed capabilities", "", "| Proposal |", "|---|"] + [f"| {x} |" for x in GB_EXT_ALL] + ["", "## Official resources", "", ", ".join(RESOURCES), "",
           "## Explicit limitations", "",
           "- Grok is an AI application/service ecosystem, not a conventional bootable operating system; no kernel/driver parity is claimed.",
           "- Grok Bot's shared persistent cloud computer should not be assumed to provide strong independent isolation between every Bot.",
           "- Conceptual architecture is reconstructed from public documentation, not xAI proprietary source code; internal security/cryptography/isolation guarantees are not established.",
           "- Emerging compute items (ternary, quantum, neuromorphic, photonic, biological) require research/hardware validation and are not claimed implemented.",
           "- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (AI registry/protocols, agent approval/automation, communication sim, security/governance tooling, dev workspace) — not parity.",
           "- GB-EXT IDs are provisional and must be reconciled with existing canonical requirements; 620/620 registry unchanged.",
           "- All sections remain L0 reference items until implemented/tested/independently verified; seeding as L0 blocks release."]
    return "\n".join(md) + "\n"


__all__ = [name for name in globals() if name.isupper()] + ["validate", "catalog", "gap_summary", "render_markdown"]
