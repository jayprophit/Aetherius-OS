"""ChatGPT / OpenAI AI-native ecosystem reference baseline.

Owner-supplied OpenAI applications, platforms, agent, memory, Codex,
developer API, plugins, settings, enterprise, infrastructure, OS gaps and
proposed Aetherius apps inventory. Reference only; no OpenAI parity claim.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

from tools.architecture_registry import NAMESPACE_LAYERS, LAYERS

def _lines(text: str) -> list[str]:
    return [line.strip() for line in text.strip().splitlines() if line.strip()]

APPS = _lines("""
ChatGPT
ChatGPT Desktop
ChatGPT Mobile
ChatGPT Tablet
ChatGPT Web
ChatGPT Work
ChatGPT Space
ChatGPT Pages
ChatGPT Sheets
ChatGPT Slides
ChatGPT Sites
ChatGPT Dots
ChatGPT Health
ChatGPT Voice
ChatGPT Search
ChatGPT Deep Research
ChatGPT Image Generation
ChatGPT Study Mode
ChatGPT Tasks
ChatGPT Library
ChatGPT Projects
ChatGPT GPT Builder
GPT Store
Plugin Directory
OpenAI Codex
Codex CLI
Codex Cloud
Codex IDE Integration
OpenAI Sora
OpenAI Playground
OpenAI Developer Platform
OpenAI Academy
OpenAI Agents SDK
OpenAI Agents API
OpenAI ChatKit
OpenAI Atlas
ChatGPT Chrome Extension
""")

ARCH_NOTE = "Conceptual AI operating architecture derived from public capabilities, not OpenAI's proprietary internal system diagram."

PLATFORMS = _lines("""
Windows
macOS
Linux
iPhone
iPad
Android
Android tablets
ChromeOS
Web
Servers
Virtual machines
Embedded systems
Robotics
Smart devices
""")
PLATFORM_NOTE = "Embedded/robotics/smart-device support generally requires custom development, not a dedicated OpenAI OS."

DESKTOP_UI = _lines("""
Home screen
Sidebar
Conversation manager
Global search
Prompt composer
Model selector
Reasoning selector
Response renderer
Interactive UI engine
Attachment manager
Notification centre
Account switcher
Workspace switcher
Share manager
Writing blocks
Code blocks
Artifact previewer
Download manager
Built-in browser
Computer-use interface
Voice interface
Activity interface
""")

AI_ENGINE = _lines("""
Language models
Reasoning models
Multimodal models
Vision models
Audio models
Image models
Video models
Coding models
Embedding models
Moderation models
Model router
Tokenizer
Context manager
Instruction processor
Structured output engine
Function calling
Streaming engine
Inference engine
Reasoning controller
Prompt caching
Retrieval augmentation
Response synthesis
Citation system
Language detection
Translation engine
Safety processing
""")

MODEL_MANAGEMENT = _lines("""
General intelligence (GPT families)
Advanced reasoning (reasoning-oriented GPT/o-series)
Software engineering (Codex-oriented models)
Real-time intelligence (realtime models)
Speech recognition (Whisper/transcription)
Speech synthesis (TTS)
Image generation (GPT Image/historical DALL-E)
Video generation (Sora)
Semantic retrieval (embeddings)
Safety classification (moderation)
Open-weight intelligence (gpt-oss)
Model customisation (supported fine-tuning)
Model evaluation
Model versioning
Model deprecation
""")
MODEL_NOTE = "Model families/capabilities listed; not every historical model remains selectable."

AGENT_ARCH = _lines("""
Agent runtime
Agent identity
Goal management
Task decomposition
Planning engine
Agent loop
Tool registry
Tool selection
Agent handoffs
Specialist agents
Multi-agent workflows
Session management
State persistence
Long-running execution
Background processing
Human approval
Guardrails
Sandbox execution
Tracing
Error handling
Retry mechanisms
Workflow scheduling
Event monitoring
Result delivery
Agent evaluation
Agent templates
""")

DOTS_ARCH = _lines("""
Personal agent
Agent identity
Dedicated workspace
Cloud computer
Connected applications
Background research
Task continuation
Personal knowledge
Proactive assistance
Scheduled execution
Notifications
Collaborative work
User controls
""")

MEMORY_KNOWLEDGE = _lines("""
Conversation context
Persistent memory
Memory summary
Personal preferences
Project memory
Conversation history
Connected knowledge
File retrieval
Semantic search
Vector stores
Metadata filtering
Document indexing
Knowledge synthesis
Memory refinement
Context compression
Memory management
Temporary conversations
Data export
Source deletion
Workspace knowledge
""")

RESEARCH = _lines("""
Web search
Deep Research
Academic research
Document research
Comparative research
Source citations
PDF analysis
Image analysis
Table extraction
Data extraction
Statistical analysis
Mathematical reasoning
Hypothesis development
Experimental design
Scientific programming
Research reporting
Literature reviews
Research planning
Patent research assistance
Technical feasibility analysis
Market research
Source comparison
Knowledge-gap identification
""")

CODEX = _lines("""
Coding assistant
Repository manager
Multi-repository projects
Codebase analysis
Code search
Code editor
Terminal
Shell integration
Cloud development
Local development
Git integration
GitHub integration
Branch management
Diff viewer
Inline diff editing
Pull-request review
Code review
Debugger assistance
Refactoring
Unit testing
Integration testing
Regression testing
Build execution
Dependency management
Documentation generation
Security review
Environment configuration
Sandbox management
Network permissions
Secrets handling
Approval policies
Agent instructions
Skills
MCP integration
Background coding
Parallel development
CI assistance
Deployment assistance
""")

OFFICE = _lines("""
Pages
Sheets
Slides
Space
Writing blocks
PDF generator
Word document generator
Spreadsheet generator
Presentation generator
CSV processor
Data analysis
Chart generator
Report generator
Dashboard generator
Email assistant
Calendar assistant
Meeting assistant
Project assistant
Financial analysis assistant
Document comparison
Template system
File conversion
Collaborative editing
Sharing system
""")

CREATIVE = _lines("""
Text-to-image
Image-to-image
Image editing
Object replacement
Object removal
Background replacement
Style transformation
Image composition
Product visualisation
Concept art
Graphic design
Infographic generation
Diagram generation
Architectural visualisation
Image understanding
Optical character recognition
Screenshot analysis
Text-to-video
Image-to-video
Storyboard assistance
Animation generation
Video understanding
Media safety
Media provenance
""")

VOICE_AUDIO = _lines("""
Speech-to-text
Text-to-speech
Realtime voice
Voice activity detection
Interruption handling
Voice selection
Multilingual speech
Audio transcription
Audio translation
Live camera interaction
Screen sharing
Audio streaming
Conversational turn detection
Microphone permissions
Camera permissions
Audio device selection
Accessibility assistance
Meeting transcription
Voice API
""")

BROWSER = _lines("""
Integrated browser
Web search
Page retrieval
Browser context
Browser automation
Form interaction
Website navigation
Browser extension
Website summarisation
Shopping research
Travel research
Maps integration
Local business discovery
Booking assistance
Website generation
Web application generation
Browser sandbox
Prompt-injection protection
Action confirmation
""")

CONNECTOR_CATEGORIES = _lines("""
Cloud storage (Google Drive/OneDrive/Dropbox/Box)
Email (Gmail/Outlook)
Calendars (Google Calendar/Outlook Calendar)
Contacts (Google Contacts/organisational directories)
Office productivity (Google Docs/Sheets/Slides/Microsoft 365)
Software engineering (GitHub/GitLab/development platforms)
Project management (Linear/Jira/Asana/Trello)
Knowledge management (Notion/Confluence/GitBook)
Communication (Slack/Microsoft Teams)
Graphic design (Canva/Figma/Adobe integrations)
Marketing (campaign management/analytics)
CRM (Salesforce/HubSpot)
E-commerce (product catalogues/commerce)
Finance (financial data/analysis)
Investing (investment information/analysis)
Healthcare (supported personal health providers)
Travel (discovery/booking)
Hospitality (restaurant/accommodation)
Music (discovery/streaming)
Education (learning/tutoring)
Video creation (production/creator analytics)
Data analytics (BI/database)
Automation (workflow/external execution)
Enterprise systems (internal applications/knowledge)
Custom integrations (user-defined MCP servers/APIs)
""")
PLUGIN_INFRA = _lines("""
Plugin directory
Plugin installation
Plugin authentication
OAuth
API authentication
MCP client
MCP server
Tool discovery
Capability manifests
Schema validation
Read permissions
Write permissions
Action approvals
Account selection
Synchronisation
Plugin administration
Plugin removal
Interactive components
Skills registry
Workflow templates
""")

CUSTOM_GPT = _lines("""
GPT Builder
Assistant name
Assistant description
Custom instructions
Conversation starters
Knowledge uploads
Capability selection
Custom actions
Authentication configuration
OpenAPI schemas
Preview environment
Sharing configuration
GPT Store
Workspace distribution
Version management
Usage analytics
Policy validation
Skills
Workspace agents
""")

DEV_PLATFORM = _lines("""
Responses API
Agents API
Chat Completions API
Conversations API
Realtime API
Images API
Audio API
Embeddings API
Moderation API
Files API
Uploads API
Vector Stores API
Batch API
Fine-tuning API
Evaluations API
Models API
Usage API
Organisation administration
Project administration
API key management
Service accounts
Webhooks
Function calling
Structured outputs
Web search tool
File search tool
Computer use tool
Code interpreter
Remote MCP
Agents SDK
ChatKit
Apps SDK
Python SDK
JavaScript SDK
REST interfaces
API documentation
Developer Playground
""")

ML_INFRA = _lines("""
Dataset preparation
Data validation
Tokenisation
Pretraining
Post-training
Supervised fine-tuning
Preference optimisation
Reinforcement learning
Distillation
Model evaluation
Benchmarking
Safety evaluation
Red teaming
Adversarial testing
Model checkpoints
Model registries
Distributed training
GPU acceleration
Inference optimisation
Model serving
Quantisation
Open-weight deployment
Synthetic data workflows
Experiment tracking
Model monitoring
Drift detection
Model lifecycle management
""")

FILE_STORAGE = _lines("""
File Library
File uploads
File downloads
Document parsing
Image storage
Conversation storage
Project storage
Workspace storage
Vector storage
Temporary execution storage
File previews
File metadata
File search
File versioning
Cloud storage integration
Access permissions
Sharing controls
File deletion
Retention policies
Data export
""")

SECURITY = _lines("""
Identity management
Authentication
Multifactor authentication
Passkeys
Single sign-on
SCIM
Role-based access control
Workspace isolation
Project isolation
Encryption in transit
Encryption at rest
Credential management
Secrets management
Sandbox isolation
Network access control
Tool permissions
Human-in-the-loop approval
Content moderation
Prompt-injection defence
Data-loss prevention
Audit logging
Compliance controls
Data residency
Retention configuration
Training data controls
Incident response
Vulnerability management
Abuse detection
Rate limiting
Parental controls
Trusted contacts
Account recovery
Session management
""")

SETTINGS_GENERAL = _lines("""
Appearance
Accent colour
Language
Spoken language
Notifications
Model selection
Reasoning effort
Higher intelligence
Visual answers
Keyboard shortcuts
Desktop launch
Application updates
""")
SETTINGS_PERSONAL = _lines("""
Assistant personality
Tone
Custom instructions
User profile
Memory enablement
Memory summary
Memory management
Project instructions
Project memory
Response preferences
Voice selection
Accessibility
""")
SETTINGS_DATA_PRIVACY = _lines("""
Model improvement
Temporary Chat
Archived chats
Conversation deletion
Conversation history
Shared links
Data export
File management
Account deletion
Audio data controls
Video data controls
Connected data
Advertising preferences
""")
SETTINGS_PLUGINS = _lines("""
Installed plugins
Connected accounts
Application permissions
Action approval
Synchronisation
Custom MCP servers
Skills
Developer mode
Plugin disconnection
Workspace allowlists
""")
SETTINGS_ACCOUNT = _lines("""
Account information
Subscription
Billing
Usage
Credits
Invoices
Authentication
Multifactor authentication
Session controls
Workspace membership
Account recovery
""")
SETTINGS_PERMISSIONS = _lines("""
Microphone
Camera
Screen recording
Notifications
Files and folders
Photos
Location
Accessibility permissions
Network access
Local application access
""")
SETTINGS_GROUPS = _lines("""
General
Personalisation
Data and privacy
Plugin and application
Account and billing
Device permissions
""")

CODEX_CONFIG = _lines("""
Model
Reasoning effort
Sandbox mode
Approval policy
Working directory
Writable directories
Network access
Shell environment
Environment variables
Secrets
MCP servers
Agent instructions
Skills
Profiles
Tool permissions
Git configuration
Cloud environments
Setup scripts
Dependency caching
Execution logs
Session restoration
Organisation policies
""")

ENTERPRISE = _lines("""
Admin console
User management
Group management
Role management
Workspace settings
Model policies
Plugin policies
Agent policies
Usage analytics
Cost management
Billing administration
Security administration
Compliance management
Audit interfaces
Data retention
Identity federation
Domain verification
Workspace agents
Shared knowledge
Deployment management
""")

INFRA = _lines("""
Compute
Distributed computing
Containerisation
Virtualisation
Workload orchestration
API gateway
Load balancing
Inference clusters
Training clusters
Worker pools
Job queues
Event processing
Object storage
Database services
Vector databases
Cache infrastructure
Networking
Content delivery
Autoscaling
Fault tolerance
Disaster recovery
Backup systems
Observability
Telemetry
Logging
Metrics
Distributed tracing
Cost accounting
Energy management
Capacity planning
""")

LEGACY = _lines("""
ChatGPT Canvas
ChatGPT Classic
Original ChatGPT plugins
Assistants API
DALL-E
Original Codex models
GPT-3
GPT-3.5
GPT-4 family
o-series
Whisper
Operator
Atlas
Separate Chat and Work interfaces
""")
LEGACY_NOTE = "Historical/earlier mechanisms retained as research; not necessarily current products."

OS_GAPS = _lines("""
Bootable operating-system kernel
Bootloader
Hardware abstraction layer
Native device drivers
Native process scheduler
Physical memory management
Native filesystem
Desktop window compositor
Universal application runtime
Fully offline AI operating system
Universal local model manager
User-controlled native model training
Universal robotics controller
IoT operating environment
Real-time industrial control
Quantum computing OS
Ternary computing OS
Blockchain-native OS
Nostr-native OS
Complete game engine
Complete CAD/CAM/CAE suite
Complete digital audio workstation
Complete professional video editor
Universal device mesh
Native application marketplace
Full e-commerce platform
Full social media platform
Full learning management system
Full job marketplace
""")

RECOMMENDED_APPS = _lines("""
Aetherius AI Control Centre
Genesis Intelligence Centre
Aetherius Agent Manager
Aetherius Mission Control
Aetherius Model Manager
Aetherius Model Laboratory
Aetherius Dataset Studio
Aetherius Memory Explorer
Aetherius Knowledge Graph
Aetherius Research Laboratory
Aetherius IDE
Aetherius Agent Bridge
Aetherius Skills Studio
Aetherius Workflow Studio
Aetherius Browser
Aetherius Office
Aetherius Creative Studio
Aetherius Website Studio
Aetherius Cloud Manager
Aetherius Compute Manager
Aetherius Device Manager
Aetherius Robotics Studio
Aetherius IoT Centre
Aetherius Quantum Laboratory
Aetherius Ternary Laboratory
Aetherius Security Centre
Aetherius Privacy Centre
Aetherius Permission Centre
Aetherius Vault
Aetherius Resource Wallet
Aetherius Audit Centre
Aetherius Recovery Centre
Aetherius Simulation Centre
Aetherius Digital Twin
Aetherius Store
Aetherius Marketplace
Aetherius Learning
Aetherius Social
Aetherius Careers
Aetherius Finance
Aetherius Blockchain Centre
Aetherius Nostr Centre
Aetherius Sustainability Centre
""")
RECOMMENDED_NOTE = "Proposed first-party app concepts, not existing OpenAI products."

MODES = _lines("""
Free / Local: offline models, local execution, private storage, open-source tools
Paid / Cloud: authorised commercial models, cloud compute, specialist services
Hybrid: local-first intelligence with controlled cloud augmentation
""")
INTEGRATION_NOTE = "OpenAI should be one optional intelligence provider within Aetherius ONE, not a permanent dependency of the OS or native Genesis intelligence."

RESOURCES = _lines("""
OpenAI website
ChatGPT
OpenAI Help Centre
Developer documentation
API platform
OpenAI GitHub
OpenAI Academy
System status
ChatGPT release notes
OpenAI Agents documentation
ChatGPT apps and connectors help
""")

SUMMARY_DOMAINS = _lines("""
AI intelligence and reasoning: Core capability
Autonomous agents: Core capability
Software engineering: Core capability
Research and knowledge: Core capability
Application interoperability: Core capability
Office and productivity: Extensive
Graphics and multimedia: Extensive
Enterprise governance: Extensive
Local and offline computing: Partial
Hardware and device control: Limited
Native operating-system architecture: Not provided
Quantum and ternary computing: Not provided
""")
SUMMARY_NOTE = "Qualitative architectural assessment, not measured performance benchmarks."

# (id, inventory section, architecture layer, namespace, proposed owner, status)
SECTIONS: list[tuple[str, str, str, str, str, str]] = [
    ("OAI-01", "Core OpenAI applications and platforms", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OAI-02", "Overall AI operating architecture (conceptual)", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OAI-03", "Cross-platform device architecture", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OAI-04", "Main interface and desktop environment", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OAI-05", "Core AI intelligence engine", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("OAI-06", "AI model management", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("OAI-07", "AI agent architecture", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("OAI-08", "Persistent personal AI — Dots architecture", "genesis_persistent_intelligence", "GEN", "Genesis-Model", "PROPOSED_EXTENSION"),
    ("OAI-09", "Memory and knowledge architecture", "genesis_persistent_intelligence", "GEN", "Genesis-Model", "PARTIAL_LOCAL_ANALOGUE"),
    ("OAI-10", "Research and scientific intelligence", "development_environment", "QA", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("OAI-11", "Codex software engineering architecture", "development_environment", "IDE", "IDE-Workspace", "PARTIAL_LOCAL_ANALOGUE"),
    ("OAI-12", "Office and productivity architecture", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("OAI-13", "Graphics, image and video architecture", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("OAI-14", "Voice, audio and communication architecture", "networking_and_distributed_computing", "NET", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("OAI-15", "Browser and internet architecture", "networking_and_distributed_computing", "NET", "Agent-Bridge", "PROPOSED_EXTENSION"),
    ("OAI-16", "Plugin, connector and application ecosystem", "networking_and_distributed_computing", "NET", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("OAI-17", "Custom GPT and AI application development", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("OAI-18", "OpenAI developer platform and API architecture", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("OAI-19", "Machine learning and model-development architecture", "aetherius_one_ai_intelligence", "AI", "Genesis-Model", "REFERENCE_BASELINE_ONLY"),
    ("OAI-20", "File system and storage architecture", "data_and_storage", "DATA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OAI-21", "Security, privacy and governance architecture", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("OAI-22", "Complete settings and configuration inventory", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OAI-23", "Codex development configuration", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("OAI-24", "Enterprise and organisational administration", "security_privacy_sovereignty", "GOV", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("OAI-25", "Infrastructure and cloud architecture (logical requirements)", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OAI-26", "Legacy and transitioning technologies", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OAI-27", "What OpenAI does not provide as a complete OS", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("OAI-28", "Additional applications recommended for Aetherius OS", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("OAI-29", "Recommended integration architecture for projects", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("OAI-30", "Official research and development references", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OAI-31", "Inventory summary", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
]

VALID_STATUS = {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"}


def validate() -> dict[str, Any]:
    problems: list[str] = []
    layers = {lid for lid, _ in LAYERS}
    ids = [s[0] for s in SECTIONS]
    if len(SECTIONS) != 31 or len(set(ids)) != 31:
        problems.append("expected 31 unique OpenAI sections")
    if len(APPS) != 37:
        problems.append(f"expected 37 apps/platforms, got {len(APPS)}")
    if len(RECOMMENDED_APPS) != 43:
        problems.append(f"expected 43 recommended apps, got {len(RECOMMENDED_APPS)}")
    if len(SETTINGS_GROUPS) != 6:
        problems.append("expected 6 settings groups")
    if len(MODES) != 3:
        problems.append("expected 3 operating modes")
    if len(RESOURCES) != 11:
        problems.append(f"expected 11 resources, got {len(RESOURCES)}")
    if len(OS_GAPS) != 29:
        problems.append(f"expected 29 OS gaps, got {len(OS_GAPS)}")
    for name, coll in [("apps", APPS), ("platforms", PLATFORMS), ("desktop UI", DESKTOP_UI),
                       ("AI engine", AI_ENGINE), ("model management", MODEL_MANAGEMENT),
                       ("agent arch", AGENT_ARCH), ("Dots arch", DOTS_ARCH), ("memory", MEMORY_KNOWLEDGE),
                       ("research", RESEARCH), ("Codex", CODEX), ("office", OFFICE), ("creative", CREATIVE),
                       ("voice/audio", VOICE_AUDIO), ("browser", BROWSER),
                       ("connector categories", CONNECTOR_CATEGORIES), ("plugin infra", PLUGIN_INFRA),
                       ("custom GPT", CUSTOM_GPT), ("dev platform", DEV_PLATFORM), ("ML infra", ML_INFRA),
                       ("file storage", FILE_STORAGE), ("security", SECURITY),
                       ("settings general", SETTINGS_GENERAL), ("settings personal", SETTINGS_PERSONAL),
                       ("settings data privacy", SETTINGS_DATA_PRIVACY), ("settings plugins", SETTINGS_PLUGINS),
                       ("settings account", SETTINGS_ACCOUNT), ("settings permissions", SETTINGS_PERMISSIONS),
                       ("settings groups", SETTINGS_GROUPS), ("Codex config", CODEX_CONFIG),
                       ("enterprise", ENTERPRISE), ("infra", INFRA), ("legacy", LEGACY),
                       ("OS gaps", OS_GAPS), ("recommended apps", RECOMMENDED_APPS), ("modes", MODES),
                       ("resources", RESOURCES), ("summary domains", SUMMARY_DOMAINS)]:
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
            "desktop_ui": len(DESKTOP_UI), "ai_engine": len(AI_ENGINE),
            "model_management": len(MODEL_MANAGEMENT), "agent_arch": len(AGENT_ARCH),
            "dots_arch": len(DOTS_ARCH), "memory_knowledge": len(MEMORY_KNOWLEDGE),
            "research": len(RESEARCH), "codex": len(CODEX), "office": len(OFFICE),
            "creative": len(CREATIVE), "voice_audio": len(VOICE_AUDIO), "browser": len(BROWSER),
            "connector_categories": len(CONNECTOR_CATEGORIES), "plugin_infra": len(PLUGIN_INFRA),
            "custom_gpt": len(CUSTOM_GPT), "dev_platform": len(DEV_PLATFORM), "ml_infra": len(ML_INFRA),
            "file_storage": len(FILE_STORAGE), "security": len(SECURITY),
            "settings_general": len(SETTINGS_GENERAL), "settings_personal": len(SETTINGS_PERSONAL),
            "settings_data_privacy": len(SETTINGS_DATA_PRIVACY), "settings_plugins": len(SETTINGS_PLUGINS),
            "settings_account": len(SETTINGS_ACCOUNT), "settings_permissions": len(SETTINGS_PERMISSIONS),
            "settings_groups": len(SETTINGS_GROUPS), "codex_config": len(CODEX_CONFIG),
            "enterprise": len(ENTERPRISE), "infra": len(INFRA), "legacy": len(LEGACY),
            "os_gaps": len(OS_GAPS), "recommended_apps": len(RECOMMENDED_APPS),
            "modes": len(MODES), "resources": len(RESOURCES), "summary_domains": len(SUMMARY_DOMAINS), "problems": []}


def catalog() -> list[dict[str, Any]]:
    return [{"id": sid, "section": title, "architecture_layer": layer, "namespace": ns, "proposed_owner": owner, "status": status, "implementation_claim": False}
            for sid, title, layer, ns, owner, status in SECTIONS]


def gap_summary() -> dict[str, Any]:
    return {
        "by_status": dict(sorted(Counter(s[5] for s in SECTIONS).items())),
        "reference_only": [s[0] for s in SECTIONS if s[5] == "REFERENCE_BASELINE_ONLY"],
        "partial_local_analogue": [s[0] for s in SECTIONS if s[5] == "PARTIAL_LOCAL_ANALOGUE"],
        "proposed_extension": [s[0] for s in SECTIONS if s[5] == "PROPOSED_EXTENSION"],
        "note": "Reference inventory crosswalk only; not an OpenAI parity, internal-audit or implementation claim.",
    }


def render_markdown() -> str:
    v = validate()
    md = ["# ChatGPT / OpenAI ecosystem reference baseline — Aetherius OS crosswalk", "",
          "**Status:** owner-supplied OpenAI/ChatGPT functional inventory mapped to Aetherius architecture. **No OpenAI parity, proprietary-source audit or implementation completion claim is made.**", "",
          f"Sections: {v['sections']} · Apps/platforms: {v['apps']} · Platforms: {v['platforms']} · AI engine mechanisms: {v['ai_engine']} · Agent mechanisms: {v['agent_arch']} · OS gaps: {v['os_gaps']} · Recommended apps: {v['recommended_apps']}", "",
          "## Section crosswalk", "", "| Ref ID | OpenAI inventory section | Architecture layer | Namespace | Proposed owner | Status |", "|---|---|---|---|---|---|"]
    for row in catalog():
        md.append(f"| {row['id']} | {row['section']} | `{row['architecture_layer']}` | `{row['namespace']}` | {row['proposed_owner']} | {row['status']} |")
    md += ["", "## Reference inventory families", "",
           f"- Apps/platforms: {len(APPS)}; platforms: {len(PLATFORMS)}; desktop UI components: {len(DESKTOP_UI)}; AI engine mechanisms: {len(AI_ENGINE)}; model-management entries: {len(MODEL_MANAGEMENT)}",
           f"- Agent mechanisms: {len(AGENT_ARCH)}; Dots persistent-agent components: {len(DOTS_ARCH)}; memory/knowledge: {len(MEMORY_KNOWLEDGE)}; research functions: {len(RESEARCH)}; Codex features: {len(CODEX)}",
           f"- Office/productivity: {len(OFFICE)}; graphics/image/video: {len(CREATIVE)}; voice/audio/comms: {len(VOICE_AUDIO)}; browser/internet: {len(BROWSER)}",
           f"- Connector categories: {len(CONNECTOR_CATEGORIES)}; plugin infrastructure: {len(PLUGIN_INFRA)}; custom GPT dev: {len(CUSTOM_GPT)}; API platform entries: {len(DEV_PLATFORM)}; ML infra: {len(ML_INFRA)}",
           f"- File/storage: {len(FILE_STORAGE)}; security/privacy/governance: {len(SECURITY)}",
           f"- Settings groups: {len(SETTINGS_GROUPS)}; options: general {len(SETTINGS_GENERAL)}, personalisation {len(SETTINGS_PERSONAL)}, data/privacy {len(SETTINGS_DATA_PRIVACY)}, plugins/apps {len(SETTINGS_PLUGINS)}, account/billing {len(SETTINGS_ACCOUNT)}, device permissions {len(SETTINGS_PERMISSIONS)}",
           f"- Codex config: {len(CODEX_CONFIG)}; enterprise admin: {len(ENTERPRISE)}; infrastructure layers: {len(INFRA)}; legacy/transitioning: {len(LEGACY)}; OS gaps: {len(OS_GAPS)}; recommended apps: {len(RECOMMENDED_APPS)}; modes: {len(MODES)}; resources: {len(RESOURCES)}; summary domains: {len(SUMMARY_DOMAINS)}", "",
           "## Key limitation notes", "",
           f"- Architecture: {ARCH_NOTE}", f"- Platforms: {PLATFORM_NOTE}", f"- Models: {MODEL_NOTE}",
           f"- Legacy: {LEGACY_NOTE}", f"- Recommended apps: {RECOMMENDED_NOTE}",
           f"- Integration: {INTEGRATION_NOTE}", f"- Summary: {SUMMARY_NOTE}", "",
           "## OpenAI applications/platforms", "", ", ".join(APPS), "",
           "## Plugin and connector infrastructure", "", ", ".join(PLUGIN_INFRA), "",
           "## Operating modes for Aetherius integration", "", *[f"- {x}" for x in MODES], "",
           "## What OpenAI does not provide as a complete OS", "", ", ".join(OS_GAPS), "",
           "## Expanded recommended Aetherius applications", "", *[f"- {x}" for x in RECOMMENDED_APPS], "",
           "## Settings groups", "", ", ".join(SETTINGS_GROUPS), "",
           "## Explicit limitations", "",
           "- ChatGPT/OpenAI is an AI application/platform ecosystem, not a conventional bootable OS; no kernel/driver parity is claimed.",
           "- Inventory combines public documentation, logical infrastructure requirements, historical and proposed extensions; proprietary source/training/internal infrastructure were not inspected.",
           "- Plugin directory/connector availability changes continuously; examples are not an exhaustive permanent catalogue.",
           "- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (AI registry/protocols, agent approval/automation simulation, hybrid memory/knowledge, communication sim, governance/security tooling, IDE workspace) — not OpenAI parity.",
           "- Embedded/robotics/smart-device support requires custom development; OpenAI is not a complete local/offline OS or local model manager.",
           "- Recommended Aetherius apps, modes and integration model are proposed architecture, not existing OpenAI products or implemented repository capability.",
           "- All 31 sections remain L0 reference items until implemented/tested/independently verified; L0 seeding blocks release; 620/620 registry unchanged."]
    return "\n".join(md) + "\n"


__all__ = [name for name in globals() if name.isupper()] + ["validate", "catalog", "gap_summary", "render_markdown"]
