"""OpenCode AI development environment reference baseline for Aetherius OS.

Owner-supplied OpenCode application, agent, model, tool, MCP, plugin, skills,
configuration, security and integration inventory. Reference only; no OpenCode
parity or implementation claim.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

from tools.architecture_registry import NAMESPACE_LAYERS, LAYERS

def _lines(text: str) -> list[str]:
    return [line.strip() for line in text.strip().splitlines() if line.strip()]

APPS = _lines("""
OpenCode Desktop | Graphical AI development environment | Native
OpenCode Terminal | Terminal user interface (TUI) | Native
OpenCode CLI | Command-line automation | Native
OpenCode Mobile | Mobile AI development access | Native
OpenCode Web | Browser-based development interface | Native
OpenCode Server | Remote agent and session services | Native
OpenCode SDK | Programmatic application integration | Native
OpenCode Go | Subscription-based model access | Native service
OpenCode Zen | Curated AI model gateway | Native service
OpenCode GitHub | Repository automation | Integration
OpenCode IDE integration | Editor-based AI development | Integration
OpenCode Plugin System | Third-party extensions | Native
OpenCode MCP System | External tools and services | Native
OpenCode Agent System | Specialised AI agents | Native
OpenCode Skills System | Reusable agent knowledge and workflows | Native
""")

PLATFORMS = _lines("""
macOS Intel | Desktop / terminal
macOS Apple Silicon | Desktop / terminal
Windows x64 | Desktop / terminal
Windows ARM64 | Desktop
Linux x64 | Desktop / terminal
Linux ARM64 | Desktop / terminal
iPhone | Mobile / browser / remote access
iPad | Browser / remote access; native compatibility to verify
Android phones | Mobile / browser / remote access
Android tablets | Browser / remote access; native compatibility to verify
Chromebook | Browser / compatible Linux environment
Raspberry Pi | Compatible ARM Linux environment
Virtual machines | Host installation
Cloud servers | Headless server / terminal
Containers | Containerised host deployment
Other operating systems | Browser or API access where compatible
""")

ARCHITECTURE_NOTE = "OpenCode relies on the host OS for hardware access, process management, memory allocation, networking and device drivers; conceptual decomposition is not an official source-code diagram."

WORKSPACE_MECHANISMS = _lines("""
Main dashboard
AI conversation interface
Project manager
Workspace manager
Session manager
Session history
Session sharing
Multi-session manager
Agent selector
Model selector
File explorer
File reader
File editor
File creator
Diff viewer
Change manager
Undo manager
Redo manager
Terminal interface
Command palette
Search interface
Attachment manager
Worktree manager
Browser integration
Permission interface
Settings manager
Connection manager
""")

OFFICIAL_AGENTS = _lines("""
Build | Implements software and performs development work
Plan | Investigates requirements and prepares implementation plans
General | Delegated research and complex tasks
Explore | Searches and investigates code and information
Compaction | Manages conversation context
Title | Generates session titles
Summary | Produces session summaries
""")

SPECIALIST_AGENTS = _lines("""
Orchestrator
Supervisor
Researcher
Systems architect
Software engineer
Frontend developer
Backend developer
Full-stack developer
Database engineer
DevOps engineer
Cloud engineer
Security engineer
QA engineer
Testing agent
Debugging agent
Performance engineer
Documentation agent
Code reviewer
Compliance agent
Accessibility agent
Release manager
Recovery agent
Dependency manager
Cost-management agent
Data scientist
Machine-learning engineer
Scientific research agent
Hardware engineering agent
Robotics agent
""")

MODEL_MECHANISMS = _lines("""
Provider registry
Model registry
Model selector
Default model
Small model configuration
Agent-specific model
Command-specific model
Model variants
Local inference
Remote inference
API authentication
Subscription authentication
Custom endpoints
Context-window management
Token accounting
Streaming
Tool calling
Multimodal input
Model parameters
Context compaction
""")

PROVIDER_CATEGORIES = _lines("""
Commercial AI | OpenAI, Anthropic, Google, xAI
Open-weight AI | DeepSeek, Qwen, Meta Llama, Mistral
Additional model developers | MiniMax, Moonshot AI, Zhipu AI, NVIDIA
Aggregators | OpenRouter, OpenCode Zen
Subscription access | OpenCode Go
Enterprise cloud | AWS Bedrock, Azure, Google Vertex AI
Local inference | Ollama, LM Studio
Self-hosted inference | vLLM, llama.cpp, compatible servers
Custom providers | OpenAI-compatible endpoints
""")
MODEL_EXTENSIONS = _lines("""
Automatic model routing
Fallback chains
Model ensembles
Consensus reasoning
Independent verification
Dynamic cost optimisation
Offline-first selection
Distributed inference
Model benchmarking
Workload-specific model allocation
""")
MODEL_EXTENSION_NOTE = "These are proposed engineering extensions, not assumed OpenCode capabilities."

TOOLS = _lines("""
Read
Write
Edit
Patch
Glob
Grep
Shell
Subagent
Web search
Web fetch
Question
Skill
Code Mode
Image generation
Session rename
Session move
Worktree creation
Worktree listing
Worktree removal
MCP resource discovery
MCP resource reading
Custom tools
Browser tools
""")

DEV_OPERATIONS = _lines("""
Programming
Compilation
Testing
Debugging
Package management
Git
Databases
APIs
Deployment
Containers
Virtualisation
Infrastructure
Documentation
Data processing
""")

BROWSER_MECHANISMS = _lines("""
Browser tab management
Navigation
Page inspection
Page snapshots
Element interaction
Form interaction
Screenshots
File transfers
Console inspection
Network inspection
Performance tracing
Heap inspection
Lighthouse auditing
Web search
Web fetching
""")

LANGUAGE_FIELDS = _lines("""
Web development | HTML, CSS, JavaScript, TypeScript
Systems development | C, C++, Rust, Zig, Assembly
Application development | Python, Java, C#, Go
Apple development | Swift, Objective-C
Android development | Kotlin, Java
Cross-platform development | Dart, Flutter, React Native
Functional programming | Haskell, Elixir, Erlang, F#, OCaml
Scientific computing | Julia, R, Python, MATLAB
Database development | SQL, PL/SQL
Scripting | Bash, PowerShell, Lua, Ruby, Perl
Blockchain | Solidity, Move, Rust
Hardware design | Verilog, SystemVerilog, VHDL
GPU computing | CUDA, OpenCL, WGSL
Quantum computing | Q#, Qiskit, Cirq
Configuration | JSON, JSONC, YAML, TOML, XML
Documentation | Markdown, LaTeX, AsciiDoc
""")

LANGUAGE_INTELLIGENCE = _lines("""
Language Server Protocol (LSP)
Diagnostics
Syntax analysis
Symbol discovery
Code formatting
Static analysis
Linting
Type checking
Dependency analysis
Build-system integration
Compiler integration
Debugger integration
""")

MCP_MECHANISMS = _lines("""
MCP client
Local MCP server
Remote MCP server
Tool discovery
Resource discovery
Resource retrieval
Prompt discovery
OAuth
Connection configuration
Server instructions
Tool permissions
Code Mode integration
""")

MCP_CATEGORIES = _lines("""
Source control | GitHub, GitLab, Bitbucket
Documentation | GitBook, Notion, Confluence
Cloud storage | Google Drive, OneDrive, Dropbox
Email | Gmail, Outlook
Calendar | Google Calendar, Microsoft Calendar
Communication | Slack, Discord, Teams, Telegram
Project management | Jira, Linear, Trello, Asana
Design | Figma, Canva
Databases | PostgreSQL, MySQL, SQLite, MongoDB
Vector databases | Qdrant, Weaviate, Pinecone
Cloud infrastructure | AWS, Azure, Google Cloud
Deployment | Vercel, Netlify, Kubernetes
Browser automation | Playwright, Puppeteer
Monitoring | Sentry, Grafana, Datadog
Payments | Stripe, PayPal
E-commerce | Shopify, WooCommerce
Scientific research | arXiv, PubMed, research repositories
AI research | Hugging Face, Kaggle
Robotics | ROS-compatible services
Smart home | Home Assistant
Manufacturing | CAD/CAM and manufacturing APIs
Finance | Authorised market-data and accounting APIs
Mapping | Geographic information systems
Blockchain | Compatible blockchain and wallet services
""")

PLUGIN_MECHANISMS = _lines("""
Plugin loader
Local plugins
Project plugins
Global plugins
Package-based plugins
Event hooks
Session hooks
Tool hooks
Authentication hooks
Custom tool registration
Notification extensions
Workflow extensions
Provider extensions
Configuration extensions
Integration extensions
""")
EXTENSION_REQUIREMENTS = _lines("""
Extension marketplace
Signed plugin packages
Plugin publisher verification
Permission manifests
Dependency resolution
Version compatibility management
Sandboxed plugin execution
Extension resource quotas
Automatic security scanning
Extension revocation
Installation rollback
Enterprise extension policies
Plugin development SDK
Extension testing environments
Extension licensing and monetisation
""")

SKILL_MECHANISMS = _lines("""
SKILL.md | Reusable specialist instructions
AGENTS.md | Project-level agent guidance
Custom agents | Persistent specialist definitions
Custom commands | Repeatable workflows
Slash commands | Interactive command invocation
Global instructions | User-wide behaviour
Project instructions | Repository-specific behaviour
Agent prompts | Specialist behaviour
Command templates | Parameterised operations
Skill discovery | Find relevant instructions
Skill permissions | Control skill access
File references | Provide additional context
""")
SKILL_LIBRARIES = _lines("""
Software engineering
Cybersecurity
Scientific research
Mathematics
Electronics
Mechanical engineering
Business
Finance
Education
Creative design
Legal
Data science
Robotics
Sustainability
Autonomous development
""")

SESSION_MEMORY = _lines("""
Conversation history | Native
Session persistence | Native
Session identifiers | Native
Session continuation | Native
Session summaries | Native
Context compaction | Native
Parallel sessions | Native
Project context | Native
Instruction persistence | Native
File references | Native
Reusable skills | Native
External knowledge retrieval | Integration
Vector databases | Integration
Semantic search across knowledge bases | Integration
Persistent knowledge graph | Proposed
Cross-project organisational memory | Proposed
Long-term episodic memory | Proposed
Procedural learning memory | Proposed
Memory provenance tracking | Proposed
Contradiction detection | Proposed
Automatic knowledge consolidation | Proposed
User-controlled memory retention | Proposed
Distributed memory synchronisation | Proposed
Continual model learning | Proposed
""")
MEMORY_NOTE = "Conversation persistence is not autonomous learning or modification of a model's neural weights."

SETTINGS_GENERAL = _lines("""
Application
Updates
User identity
Default agent
Default model
Shell
Sharing
Project
Server
Instructions
Experimental
""")
SETTINGS_APPEARANCE = _lines("""
Theme
Colour scheme
Typography
Terminal appearance
Keyboard shortcuts
Layout
Sidebar
Notifications
Accessibility
Language
Display
Touch
""")
SETTINGS_AI = _lines("""
Provider
Model
Small model
Model variant
Agent model
Temperature
Sampling
Reasoning effort
Context management
Compaction
Provider options
API endpoint
Authentication
Provider enablement
Provider disablement
""")
SETTINGS_AGENT = _lines("""
Agent identifier
Description
Mode
System instructions
Model
Model variant
Permissions
Delegation
Skills
Tool access
Execution limits
Visibility
Enablement
""")
PERMISSIONS = _lines("""
Read
Edit
Shell
Glob
Grep
External directory
Subagent
Skill
Web search
Web fetch
Browser
Image generation
MCP tools
MCP resources
Code execution
Questions
""")
PERMISSION_MODES = ["allow", "ask", "deny"]
PERMISSION_NOTE = "OpenCode V2 uses ordered permission rules; older V1 examples use different field/action names. Tested against installed version required."
SETTINGS_NETWORK = _lines("""
Server hostname
Server port
Authentication
CORS
Remote endpoints
MCP URLs
Provider URLs
Environment variables
Proxy configuration
TLS
""")
ENTERPRISE_ADMIN = _lines("""
System-wide configuration
Managed preferences (macOS)
Windows registry policies
Group Policy
Intune integration
MDM configuration
Provider restrictions
Agent restrictions
MCP restrictions
Plugin restrictions
Sharing policies
Configuration precedence
""")

CONFIG_LOCATIONS = _lines("""
~/.config/opencode/
project/opencode.json or opencode.jsonc
project/.opencode/
/etc/opencode/ (Linux managed)
/Library/Application Support/opencode/ (macOS managed)
%ProgramData%\\opencode (Windows managed)
HKLM\\SOFTWARE\\Policies\\opencode (Windows policy)
https://opencode.ai/config.json (schema)
""")
PROJECT_STRUCTURE = _lines("""
project/AGENTS.md
project/opencode.jsonc
project/.opencode/agents/
project/.opencode/commands/
project/.opencode/skills/
project/.opencode/plugins/
project/.opencode/tools/
project/.github/workflows/
project/src/
project/tests/
project/docs/
project/README.md
""")
CONFIG_EXAMPLE_NOTE = "Illustrative V2 JSON permission example in the source inventory is not an independently tested production security policy."

SECURITY_MECHANISMS = _lines("""
Tool permissions | Native
User approval requests | Native
Agent-specific permissions | Native
Directory access restrictions | Native
Shell command restrictions | Native
Provider authentication | Native
MCP authentication | Native
Managed enterprise policies | Native
Environment-file restrictions | Native
Git change inspection | Native/integration
Process isolation | Host-dependent
Container isolation | Integration
Virtual-machine isolation | Integration
Hardware-backed key storage | Host-dependent
Encrypted credential vault | Additional integration
Zero-trust execution | Additional engineering
Signed execution authorisations | Proposed
Cryptographic evidence manifests | Proposed
Tamper-evident audit trails | Proposed
Remote worker attestation | Proposed
Per-agent resource quotas | Proposed
Independent execution verification | Proposed
Data-loss prevention | Proposed
Network egress policies | Additional infrastructure
Emergency stop | Additional engineering
Secret rotation | Additional infrastructure
Supply-chain verification | Additional engineering
""")
SECURITY_DISTINCTION = "OpenCode permission system is not equivalent to kernel-enforced process isolation; default policies can permit broad access including outside the project directory. Secure autonomous execution needs explicit restrictions and independent execution boundaries."

GIT_DEVELOPMENT = _lines("""
Repository inspection
Git status
Git diff
Branch management
Git worktrees
Commit creation
Remote operations
Pull requests
Issue management
CI/CD integration
Test execution
Code review
Documentation generation
Release preparation
Rollback
""")
AUTONOMOUS_LOOP_NOTE = "Proposed extension to Autonomous Engineering and Continuous Improvement Protocol v2.0: durable checkpoints, bounded retries, independent verification, resource governance, recovery, and separate implementation/publication/deployment approvals."

OS_GAPS = _lines("""
Kernel
Boot system
Hardware abstraction
Device drivers
Process scheduler
Memory management
Filesystem
Networking
Graphics
Audio
Video
Power management
Device management
Virtualisation
Application runtime
Application store
Package management
User management
Identity
Accessibility
Recovery
Backup
Updates
Device synchronisation
Parental controls
Enterprise management
Desktop shell
Mobile shell
Tablet shell
""")

APP_FAMILIES = _lines("""
Personal productivity
Office
Communications
Social media
E-commerce
E-learning
Employment
Finance
Business
Internet
Media
Photography
Creative production
Gaming
Engineering
Manufacturing
Scientific research
Mathematics
Health
Navigation
Smart home
Robotics
Cybersecurity
Blockchain
Extended reality
Accessibility
Digital publishing
Sustainability
Quantum computing
Education administration
File management
System utilities
""")

ADVANCED_MECHANISMS = _lines("""
Agent-to-Agent protocols
Distributed agent networks
Local-first AI
Federated learning
Knowledge graphs
Graph RAG
Hybrid RAG
Neuro-symbolic AI
Formal verification
World models
Digital twins
Event-driven architecture
Event sourcing
CRDTs
WebAssembly
Capability-based security
Confidential computing
Trusted execution environments
Post-quantum cryptography
Decentralised identity
Nostr integration
Peer-to-peer networking
Edge computing
Distributed GPU computing
Neuromorphic computing
Ternary computing
Quantum-classical integration
Spatial computing
Voice intelligence
Computer vision
Robotic interfaces
Digital organism architecture
Continuous benchmarking
Self-diagnostics
Governed self-repair
Governed self-improvement
""")

INTEGRATION_MAPPING = [
    ("Aetherius-OS", "System interfaces, applications, native runtime and device integration"),
    ("Aetherius-ONE", "Agent orchestration, model management, skills and autonomous workflows"),
    ("Genesis-Organism", "Identity, cognition, reasoning, memory and planning"),
    ("Genesis-Model", "First-party model and inference capabilities"),
    ("Genesis-Human", "Human-facing interaction and embodiment interfaces"),
    ("Agent-Bridge", "Secure tool execution, MCP, APIs, workers and interoperability"),
    ("IDE-Workspace", "Code editing, terminal, browser, projects and development interfaces"),
    ("Pi-Agent", "Transitional agent execution and engineering foundation"),
    ("Hive Mind / REA", "Coordinated multi-agent workflows and knowledge sharing"),
    ("Aetherius-Store", "Applications, plugins, skills, agents and model distribution"),
]

RESOURCES = _lines("""
OpenCode official website
GitHub source repository
Documentation
Configuration reference
JSON schema
Agent documentation
Model documentation
Provider documentation
Tool documentation
Plugin documentation
Skills documentation
Command documentation
Permission documentation
MCP documentation
SDK documentation
Server documentation
Models.dev model registry
OpenCode Go
""")

ASSESSMENT_PRIORITIES = _lines("""
Provider-independent AI intelligence
Local, cloud and hybrid inference
Parallel agent execution
Custom specialist agents
Programmable tool orchestration
MCP interoperability
Reusable skills and commands
Persistent development sessions
Git worktree-based development
Configurable permission policies
Headless server architecture
Cross-device interfaces
Extensible plugins and SDKs
Autonomous development workflows
Managed enterprise configuration
""")

# (id, inventory section, architecture layer, namespace, proposed owner, status)
SECTIONS: list[tuple[str, str, str, str, str, str]] = [
    ("OPC-01", "Cross-platform application ecosystem", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OPC-02", "OpenCode architectural layers (conceptual)", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OPC-03", "Application and workspace mechanisms", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("OPC-04", "AI agent architecture", "development_environment", "IDE", "IDE-Workspace", "PARTIAL_LOCAL_ANALOGUE"),
    ("OPC-05", "AI model and provider architecture", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("OPC-06", "Tool and execution mechanisms", "system_services", "SYS", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("OPC-07", "Browser and web-development architecture", "ui_ux", "UI", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("OPC-08", "Programming language and development ecosystem", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("OPC-09", "Model Context Protocol (MCP) architecture", "networking_and_distributed_computing", "NET", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("OPC-10", "Plugin and extension architecture", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OPC-11", "Skills, instructions and command systems", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("OPC-12", "Session, memory and knowledge architecture", "genesis_persistent_intelligence", "GEN", "Genesis-Model", "PARTIAL_LOCAL_ANALOGUE"),
    ("OPC-13", "Settings and configuration inventory", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OPC-14", "Configuration files and directory architecture", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OPC-15", "Security and governance architecture", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("OPC-16", "Git and autonomous development architecture", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("OPC-17", "What OpenCode lacks compared with a complete OS", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("OPC-18", "General-purpose applications missing from OpenCode", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("OPC-19", "Advanced mechanisms worth incorporating beyond OpenCode", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("OPC-20", "Integration into Aetherius ecosystem", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("OPC-21", "Official resources for engineering research", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OPC-22", "Overall assessment and valuable concepts", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
]

VALID_STATUS = {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"}


def validate() -> dict[str, Any]:
    problems: list[str] = []
    layers = {lid for lid, _ in LAYERS}
    ids = [s[0] for s in SECTIONS]
    if len(SECTIONS) != 22 or len(set(ids)) != 22:
        problems.append("expected 22 unique OpenCode sections")
    if len(OFFICIAL_AGENTS) != 7:
        problems.append(f"expected 7 official agents, got {len(OFFICIAL_AGENTS)}")
    if len(INTEGRATION_MAPPING) != 10:
        problems.append("expected 10 project mappings")
    if len(RESOURCES) != 18:
        problems.append(f"expected 18 resources, got {len(RESOURCES)}")
    for name, coll in [("apps", APPS), ("platforms", PLATFORMS), ("workspace mechanisms", WORKSPACE_MECHANISMS),
                       ("official agents", OFFICIAL_AGENTS), ("specialist agents", SPECIALIST_AGENTS),
                       ("model mechanisms", MODEL_MECHANISMS), ("provider categories", PROVIDER_CATEGORIES),
                       ("model extensions", MODEL_EXTENSIONS), ("tools", TOOLS), ("dev operations", DEV_OPERATIONS),
                       ("browser mechanisms", BROWSER_MECHANISMS), ("language fields", LANGUAGE_FIELDS),
                       ("language intelligence", LANGUAGE_INTELLIGENCE), ("MCP mechanisms", MCP_MECHANISMS),
                       ("MCP categories", MCP_CATEGORIES), ("plugin mechanisms", PLUGIN_MECHANISMS),
                       ("extension requirements", EXTENSION_REQUIREMENTS), ("skill mechanisms", SKILL_MECHANISMS),
                       ("skill libraries", SKILL_LIBRARIES), ("session memory", SESSION_MEMORY),
                       ("settings general", SETTINGS_GENERAL), ("settings appearance", SETTINGS_APPEARANCE),
                       ("settings AI", SETTINGS_AI), ("settings agent", SETTINGS_AGENT),
                       ("permissions", PERMISSIONS), ("settings network", SETTINGS_NETWORK),
                       ("enterprise admin", ENTERPRISE_ADMIN), ("config locations", CONFIG_LOCATIONS),
                       ("project structure", PROJECT_STRUCTURE), ("security mechanisms", SECURITY_MECHANISMS),
                       ("git development", GIT_DEVELOPMENT), ("OS gaps", OS_GAPS), ("app families", APP_FAMILIES),
                       ("advanced mechanisms", ADVANCED_MECHANISMS), ("integration mapping", INTEGRATION_MAPPING),
                       ("resources", RESOURCES), ("assessment priorities", ASSESSMENT_PRIORITIES)]:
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
    return {"sections": len(SECTIONS), "apps": len(APPS), "platforms": len(PLATFORMS),
            "workspace_mechanisms": len(WORKSPACE_MECHANISMS), "official_agents": len(OFFICIAL_AGENTS),
            "specialist_agents": len(SPECIALIST_AGENTS), "model_mechanisms": len(MODEL_MECHANISMS),
            "provider_categories": len(PROVIDER_CATEGORIES), "model_extensions": len(MODEL_EXTENSIONS),
            "tools": len(TOOLS), "dev_operations": len(DEV_OPERATIONS), "browser_mechanisms": len(BROWSER_MECHANISMS),
            "language_fields": len(LANGUAGE_FIELDS), "language_intelligence": len(LANGUAGE_INTELLIGENCE),
            "mcp_mechanisms": len(MCP_MECHANISMS), "mcp_categories": len(MCP_CATEGORIES),
            "plugin_mechanisms": len(PLUGIN_MECHANISMS), "extension_requirements": len(EXTENSION_REQUIREMENTS),
            "skill_mechanisms": len(SKILL_MECHANISMS), "skill_libraries": len(SKILL_LIBRARIES),
            "session_memory": len(SESSION_MEMORY), "settings_general": len(SETTINGS_GENERAL),
            "settings_appearance": len(SETTINGS_APPEARANCE), "settings_ai": len(SETTINGS_AI),
            "settings_agent": len(SETTINGS_AGENT), "permissions": len(PERMISSIONS),
            "permission_modes": len(PERMISSION_MODES), "settings_network": len(SETTINGS_NETWORK),
            "enterprise_admin": len(ENTERPRISE_ADMIN), "config_locations": len(CONFIG_LOCATIONS),
            "project_structure": len(PROJECT_STRUCTURE), "security_mechanisms": len(SECURITY_MECHANISMS),
            "git_development": len(GIT_DEVELOPMENT), "os_gaps": len(OS_GAPS), "app_families": len(APP_FAMILIES),
            "advanced_mechanisms": len(ADVANCED_MECHANISMS), "integration_mapping": len(INTEGRATION_MAPPING),
            "resources": len(RESOURCES), "assessment_priorities": len(ASSESSMENT_PRIORITIES), "problems": []}


def catalog() -> list[dict[str, Any]]:
    return [{"id": sid, "section": title, "architecture_layer": layer, "namespace": ns, "proposed_owner": owner, "status": status, "implementation_claim": False}
            for sid, title, layer, ns, owner, status in SECTIONS]


def gap_summary() -> dict[str, Any]:
    return {
        "by_status": dict(sorted(Counter(s[5] for s in SECTIONS).items())),
        "reference_only": [s[0] for s in SECTIONS if s[5] == "REFERENCE_BASELINE_ONLY"],
        "partial_local_analogue": [s[0] for s in SECTIONS if s[5] == "PARTIAL_LOCAL_ANALOGUE"],
        "proposed_extension": [s[0] for s in SECTIONS if s[5] == "PROPOSED_EXTENSION"],
        "note": "Reference inventory crosswalk only; not an OpenCode parity or implementation claim.",
    }


def render_markdown() -> str:
    v = validate()
    md = ["# OpenCode AI development environment reference baseline — Aetherius OS crosswalk", "",
          "**Status:** owner-supplied OpenCode functional inventory mapped to Aetherius architecture. **No OpenCode parity, source-code audit or implementation completion is claimed.**", "",
          f"Sections: {v['sections']} · Apps: {v['apps']} · Platforms: {v['platforms']} · Official agents: {v['official_agents']} · Specialist agents: {v['specialist_agents']} · Model mechanisms: {v['model_mechanisms']} · Tools: {v['tools']} · MCP categories: {v['mcp_categories']} · Integration mappings: {v['integration_mapping']}", "",
          "## Section crosswalk", "", "| Ref ID | OpenCode inventory section | Architecture layer | Namespace | Proposed owner | Status |", "|---|---|---|---|---|---|"]
    for row in catalog():
        md.append(f"| {row['id']} | {row['section']} | `{row['architecture_layer']}` | `{row['namespace']}` | {row['proposed_owner']} | {row['status']} |")
    md += ["", "## Reference inventory families", "",
           f"- Apps: {len(APPS)}; platforms: {len(PLATFORMS)}; workspace mechanisms: {len(WORKSPACE_MECHANISMS)}",
           f"- Official agents: {len(OFFICIAL_AGENTS)}; configurable specialist agents: {len(SPECIALIST_AGENTS)}",
           f"- Model/provider mechanisms: {len(MODEL_MECHANISMS)}; provider categories: {len(PROVIDER_CATEGORIES)}; extension proposals: {len(MODEL_EXTENSIONS)}",
           f"- Tools: {len(TOOLS)}; development operations: {len(DEV_OPERATIONS)}; browser mechanisms: {len(BROWSER_MECHANISMS)}",
           f"- Language fields: {len(LANGUAGE_FIELDS)}; language intelligence mechanisms: {len(LANGUAGE_INTELLIGENCE)}",
           f"- MCP mechanisms: {len(MCP_MECHANISMS)}; MCP application categories: {len(MCP_CATEGORIES)}",
           f"- Plugin mechanisms: {len(PLUGIN_MECHANISMS)}; proposed extension requirements: {len(EXTENSION_REQUIREMENTS)}",
           f"- Skill/instruction mechanisms: {len(SKILL_MECHANISMS)}; skill libraries: {len(SKILL_LIBRARIES)}",
           f"- Session/memory entries: {len(SESSION_MEMORY)}; settings: general {len(SETTINGS_GENERAL)}, appearance {len(SETTINGS_APPEARANCE)}, AI {len(SETTINGS_AI)}, agent {len(SETTINGS_AGENT)}, tools/permissions {len(PERMISSIONS)}, network {len(SETTINGS_NETWORK)}, enterprise {len(ENTERPRISE_ADMIN)}",
           f"- Permission decisions: {', '.join(PERMISSION_MODES)}; config locations: {len(CONFIG_LOCATIONS)}; project layout entries: {len(PROJECT_STRUCTURE)}",
           f"- Security/governance mechanisms: {len(SECURITY_MECHANISMS)}; Git/development entries: {len(GIT_DEVELOPMENT)}",
           f"- OS gaps: {len(OS_GAPS)}; missing application families: {len(APP_FAMILIES)}; advanced mechanisms: {len(ADVANCED_MECHANISMS)}",
           f"- Aetherius integration mappings: {len(INTEGRATION_MAPPING)}; resources: {len(RESOURCES)}; assessment priorities: {len(ASSESSMENT_PRIORITIES)}", "",
           "## Official built-in agents", "", *[f"- {x}" for x in OFFICIAL_AGENTS], "",
           "## Configurable specialist agents", "", ", ".join(SPECIALIST_AGENTS), "",
           "## Execution tools", "", ", ".join(TOOLS), "",
           "## Architecture note", "", ARCHITECTURE_NOTE, "",
           "## Model-management extensions (proposed)", "", MODEL_EXTENSION_NOTE, "", ", ".join(MODEL_EXTENSIONS), "",
           "## Session and memory distinction", "", MEMORY_NOTE, "",
           "## Permission and security distinction", "", SECURITY_DISTINCTION, "",
           "## Autonomous engineering loop note", "", AUTONOMOUS_LOOP_NOTE, "",
           "## Configuration example note", "", CONFIG_EXAMPLE_NOTE, "",
           "## Integration into Aetherius ecosystem (proposed)", "", "| Project | Responsibilities |", "|---|---|"] + [f"| {a} | {b} |" for a, b in INTEGRATION_MAPPING] + ["", "## Proposed advanced mechanisms", "", ", ".join(ADVANCED_MECHANISMS), "",
           "## Explicit limitations", "",
           "- OpenCode is an AI development environment/coding agent, not a conventional operating system with kernel, drivers or general-purpose OS ecosystem.",
           "- Native, host-dependent integration and proposed capabilities are distinguished; availability varies by version, host tools and permissions.",
           "- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (AI registry/protocols, agent approval/tooling, MCP/communication sim, hybrid memory, governance/security tooling, IDE workspace) — not parity.",
           "- Permission rules are not kernel-enforced isolation; default policies may be broad. Example JSON is illustrative, not a tested production policy.",
           "- Session persistence is not model retraining/learning; proposed memory and advanced mechanisms are not implemented capabilities.",
           "- All sections remain L0 reference items until implemented/tested/independently verified; seeding as L0 blocks release.",
           "- Aetherius mappings and extensions are proposed references, not replacements for existing canonical IDs; 620/620 registry unchanged."]
    return "\n".join(md) + "\n"


__all__ = [name for name in globals() if name.isupper()] + ["validate", "catalog", "gap_summary", "render_markdown"]
