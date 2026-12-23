"""Manus AI ecosystem reference baseline mapped to Aetherius OS / ONE / Genesis.

Owner-supplied Manus application, autonomous agent, cloud/local execution,
connectors, settings, security, infrastructure and extension inventory.
Reference only; no Manus parity or implementation claim.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

from tools.architecture_registry import NAMESPACE_LAYERS, LAYERS

def _lines(text: str) -> list[str]:
    return [line.strip() for line in text.strip().splitlines() if line.strip()]

PRODUCT_ECOSYSTEM = _lines("""
Manus AI
Manus Web
Manus Desktop
Manus Mobile
Manus Studio
Manus Cue
Manus Cascade
Manus Cloud Computer
Manus My Computer
Manus My Browser
Manus Cloud Browser
Manus Wide Research
Manus Agent Skills
Manus Marketplace
Manus Projects
Manus Automations
Mail Manus
Manus API
Manus Connectors
Manus Team
Manus Chat
""")

PLATFORM_MATRIX = _lines("""
Cloud AI assistant | Yes | Yes | Yes
Autonomous agents | Yes | Yes | Yes
Web workspace | Yes | Yes | Yes
Native application | Windows/macOS | Browser or compatible app | iOS/Android
Cloud computer | Yes | Yes | Yes
Remote task management | Yes | Yes | Yes
Local CLI execution | Yes | Not confirmed | Not confirmed
Local browser operator | Yes | Not confirmed | Not confirmed
Research | Yes | Yes | Yes
Application development | Yes | Cloud-based | Cloud-based
Remote desktop commands | Yes | Interface dependent | Yes
Background cloud tasks | Yes | Yes | Yes
Notifications | Supported | Interface dependent | Yes
Project continuity | Yes | Yes | Yes
""")
PLATFORM_NOTE = "Desktop installations can act as local execution hosts; mobile devices primarily access intelligence and remote execution services."

ASSISTANT_APPS = _lines("""
AI Chat
Autonomous Agent
Personal Agent
Research Agent
Coding Agent
Design Agent
Business Agent
Data Agent
Automation Agent
Browser Agent
Computer Agent
Project Assistant
Task Assistant
Voice Command Interface
""")

WORKSPACE_FEATURES = _lines("""
Home dashboard
Conversation interface
Task creation
Task history
Active task monitoring
Concurrent task management
Project workspaces
Project instructions
File attachments
Generated file previews
Task progress indicators
Execution monitoring
Task interruption
Task cancellation
Additional instructions during execution
Output refinement
Results sharing
Downloadable deliverables
Cross-device continuity
Background processing
Completion notifications
Workspace collaboration
Account switching where supported
Studio editing environment
Personal agent interface
""")

RESEARCH_APPS = _lines("""
Deep research
Wide Research
Web research
Academic research
Scientific research
Market research
Competitor intelligence
Product research
Financial research
Legal research
Historical research
News research
Lead research
Travel research
Document research
Website extraction
Data comparison
Research reporting
Source attribution
Parallel task aggregation
""")

OFFICE_APPS = _lines("""
Document creator
Document editor
Spreadsheet assistant
Presentation builder
PDF assistant
Email assistant
Calendar assistant
Meeting assistant
Note-taking assistant
Task manager
Project manager
File organiser
Report generator
Dashboard builder
Knowledge-base builder
Form builder
Survey assistant
Translation assistant
Writing assistant
Business correspondence
""")

CREATIVE_APPS = _lines("""
Manus Studio
AI Design
AI Image Generator
AI Video Generator
Video Editor
AI Music Generator
AI Slides
Storyboard Creator
Script Writer
Voiceover Generator
Caption Generator
Sound Effects Generator
Advertisement Creator
Brand Design Assistant
Social Content Creator
Product Visualisation
Website Designer
Figma-to-Code
Game Asset Creator
""")

SOFTWARE_DEV = _lines("""
Web App Builder
Mobile App Builder
Desktop App Development
Game Development
Frontend Builder
Backend Builder
Database Builder
API Builder
Code Generator
Code Editor
Debugging Assistant
Testing Assistant
Terminal
Script Builder
Repository Integration
Deployment Assistant
Domain Management
Authentication Builder
Payment Integration
Application Preview
Mobile Test Builds
Application Publishing
Dependency Management
Environment Configuration
Documentation Generator
""")

GAME_DEV = _lines("""
Game generation
2D games
3D games
Platform games
Puzzle games
Racing games
Arcade games
Game rules
Level design
Character assets
Sound generation
Game testing
Difficulty adjustment
Multiplayer
Browser publishing
""")

BUSINESS_APPS = _lines("""
CRM
ERP
Sales management
Marketing management
Advertising analytics
Customer support
Human resources
Recruitment
Payroll integration
Accounting
Expense management
Invoice processing
Financial reporting
Inventory management
Procurement
E-commerce
Business intelligence
Customer service bots
Lead generation
Business planning
Competitive intelligence
Compliance assistance
Operations management
""")

EDUCATION_APPS = _lines("""
AI tutor
Course creator
Lesson planner
Presentation creator
Quiz generator
Research assistant
Study guide creator
Language assistant
Mathematics assistant
Scientific assistant
Coding tutor
Educational game builder
Learning platform builder
""")
EDUCATION_NOTE = "Manus can generate/support these applications; a complete first-party LMS is not established by reviewed documentation."

EXECUTION_ENVIRONMENTS = _lines("""
Temporary cloud sandbox | Isolated task environment for research, scripts, documents, data analysis and app development
Persistent Cloud Computer | Dedicated cloud environment for ongoing software, databases, bots and scheduled services
My Computer | Authorised access to local desktop files, CLI tools, applications and computing resources
""")
CLOUD_SANDBOX = _lines("""
Isolated execution environment
Remote computing
Virtual filesystem
Command-line interface
Network access
Browser runtime
Python execution
Script execution
Software package installation
Temporary file storage
Generated artefact storage
Task-specific environments
Application execution
Code compilation
Development tools
Resource allocation
Process execution
Execution monitoring
Environment lifecycle management
Environment cleanup
Output retrieval
User separation
Security boundaries
""")
SANDBOX_NOTE = "Exact container, hypervisor, kernel and isolation implementation is proprietary/unverified."

CLOUD_COMPUTER = _lines("""
Dedicated cloud instance
Persistent filesystem
Persistent software
Continuous uptime
Background services
Database hosting
Website hosting
API hosting
Software installation
Scheduled execution
CPU monitoring
Memory monitoring
Storage monitoring
Region selection
Storage configuration
Compute plans
Remote management
""")

LOCAL_COMPUTER = _lines("""
Local terminal
Local filesystem
Folder permissions
File reading
File writing
Batch renaming
Local applications
Python runtime
Node.js runtime
Swift toolchain
Xcode tools
AppleScript
Local GPU utilisation
Local model execution
Machine learning
Remote commands
Local development
Remote file retrieval
""")
LOCAL_COMPUTER_NOTE = "Desktop host must remain powered on with Manus desktop app running for remote local execution."

BROWSER_ARCH = _lines("""
Cloud Browser | Remote browsing environment; isolated sessions, cloud execution, session persistence, cross-device access, automated research, website interaction
My Browser | Local browser integration; browser extension, existing login sessions, explicit authorisation, live monitoring, manual intervention, immediate interruption
Page navigation
Content extraction
Form interaction
Authenticated website access
Session management
Task-specific browser tabs
Action logging
User takeover
""")
BROWSER_NOTE = "My Browser documented for Chrome and Edge; availability depends on subscription/rollout."

AGENT_ORCHESTRATION = _lines("""
Intent recognition
Context processing
Goal management
Task decomposition
Planning engine
Agent orchestration
Tool discovery
Tool selection
Tool execution
Environment selection
Parallel processing
Sequential processing
Dependency resolution
Observation
Feedback processing
Error detection
Recovery
Replanning
Human intervention
Context preservation
Output aggregation
Result generation
Task termination
""")
LIFECYCLE_NOTE = "Autonomous execution lifecycle is a conceptual loop, not a disclosed Manus source-code implementation."

WIDE_RESEARCH = _lines("""
Master research objective
Research decomposition
Worker assignment
Parallel agents
Independent contexts
Source collection
Data extraction
Comparison
Result aggregation
Research synthesis
Report generation
""")
WIDE_RESEARCH_EXTENSIONS = _lines("""
Independent verification
Contradiction detection
Evidence provenance
Duplicate-source detection
Reproducibility
""")

SKILLS_MARKETPLACE = _lines("""
Skill library
Custom skills
Community skills
Skill instructions
Skill execution
Skill discovery
Workflow reuse
Skill marketplace
Domain expertise
""")
SKILL_EXTENSIONS = _lines("""
Skill signing
Dependency manifests
Semantic versioning
Permission declarations
Compatibility testing
Vulnerability scanning
Provenance
Rollback
""")

AUTOMATION = _lines("""
Scheduled tasks
Recurring tasks
Event-driven workflows
Email triggers
Calendar triggers
Messaging triggers
Application triggers
Continuous monitoring
Automated reports
Background tasks
Completion notifications
Task modification
Task cancellation
Email-to-task
Bot hosting
""")

COMM_CONNECTORS = _lines("""
Gmail
Outlook
Slack
Telegram
LINE
Discord
WhatsApp
Mail Manus
""")
PRODUCTIVITY_CONNECTORS = _lines("""
Google Drive
Google Docs
Google Sheets
Google Slides
Google Calendar
Notion
Airtable
Canva
Figma
Asana
ClickUp
monday.com
Todoist
Atlassian Jira
Atlassian Confluence
""")
DEV_INFRA_CONNECTORS = _lines("""
GitHub
Supabase
Vercel
Sentry
PostHog
PagerDuty
Context7
Firecrawl
Databricks
Hugging Face
n8n
Zapier
Custom MCP servers
External APIs
""")
COMMERCIAL_CONNECTORS = _lines("""
Stripe
Shopify
HubSpot
Zoho
Clay
Gusto
Ashby
Ramp
Typeform
Braze
Meta Ads
CoinGecko
Wolfram
Google Maps
Instacart
""")

INTEGRATION_ARCH = _lines("""
Model Context Protocol (MCP)
MCP clients
Custom MCP servers
REST APIs
API keys
OAuth 2.0
Webhooks
Connector registry
Connector configuration
Permission management
Session management
Browser extensions
CLI integration
File exchange
External automation platforms
Connection revocation
""")

SETTINGS_MASTER = _lines("""
Account
Authentication
Subscription
Models
Personalisation
Projects
Agent Skills
Connectors
Integrations
My Browser
My Computer
Cloud Computer
Automations
Notifications
Privacy
Security
Team
API
Workspace
Data management
""")
SETTINGS_LOCAL_COMPUTER = _lines("""
My Computer enablement
Authorised folders
Local execution permissions
Connected computer
Remote access
Computer connection status
Folder authorisation
Access revocation
""")
SETTINGS_CLOUD_COMPUTER = _lines("""
Create Cloud Computer
Compute plan
Region
Storage
CPU utilisation
Memory utilisation
Storage utilisation
Installed software
Hosted workloads
""")
SETTINGS_BROWSER = _lines("""
My Browser toggle
Session authorisation
Browser extension
Cloud browser login
Session persistence
Browser task monitoring
Manual takeover
Session termination
Connector revocation
""")
SETTINGS_CONNECTOR_API = _lines("""
Connected applications
Connect application
Disconnect application
OAuth authorisation
Custom MCP configuration
API credentials
External service settings
Integration permissions
""")
SETTINGS_ENTERPRISE = _lines("""
Team owner
Administrator
Member
Member management
Credit allocation
Billing management
Single sign-on
Workspace administration
Task history access
Data export
Role-based access
""")

SECURITY_DOCUMENTED = _lines("""
Sandboxed cloud browser
Isolated user data
Encryption in transit
Encryption at rest
OAuth authorisation
Explicit browser approval
Folder-level authorisation
Browser action logging
Manual intervention
Session interruption
Connector revocation
Session retention policies
Role-based administration
Account deletion requests
Security compliance
""")
SECURITY_NOTE = "Vendor-documented claims in Manus Trust Center, not an independent security audit."

SECURITY_ADDITIONAL = _lines("""
Zero-trust architecture
Capability-based security
Least-privilege execution
Hardware-backed identity
Secure boot
TPM integration
Passkeys
Secrets vault
Temporary credentials
Network isolation
Filesystem isolation
Process isolation
Container isolation
MicroVM isolation
Tool signing
Skill signing
Signed updates
Prompt injection defence
Data-loss prevention
Human approval gates
Spending limits
Emergency stop
Immutable audit logs
Evidence manifests
Independent verification
Software bill of materials
Vulnerability scanning
Supply-chain protection
Disaster recovery
Backup encryption
Child safety controls
Tenant isolation
Data sovereignty
Offline security policies
""")

BACKEND_INFRA = _lines("""
Interface layer
API gateway
Identity service
Agent runtime
Model gateway
Planning service
Orchestration service
Job scheduler
Event bus
Message queue
Worker registry
Worker dispatcher
Resource scheduler
Sandbox manager
Cloud instance manager
Local device bridge
Browser manager
Tool registry
Skill registry
Connector gateway
File service
Object storage
Database service
Context service
Project service
Notification service
Billing service
Credit management
Observability
Policy engine
Secrets manager
Deployment service
Recovery service
Backup service
""")
INFRA_NOTE = "Backend requirements are typical for a Manus-class system; exact Manus implementation is not publicly confirmed."

MODEL_INFRA_CORE = _lines("""
Model selection
Model gateways
Inference services
Context management
Token accounting
Multimodal processing
Structured outputs
Tool calling
Reasoning
Model fallback
Resource monitoring
Evaluation
""")
MODEL_INFRA_ADDITIONAL = _lines("""
Local model provider
Cloud model provider
Hybrid model router
Multi-model orchestration
Model registry
Model benchmarking
Model fallback
Cost-aware routing
Privacy-aware routing
Capability-aware routing
Native model integration
Model provenance
Quantisation
Hardware acceleration
Distributed inference
Model evaluation
Training infrastructure
Dataset governance
Tokenizer management
""")

MEMORY_ARCH = _lines("""
Conversation context | Core agent capability
Project knowledge | Documented
Persistent cloud files | Documented
Persistent databases | Supported workload
Browser session persistence | Documented
Reusable skills | Documented
Long-term semantic memory | Internal implementation unverified
Vector databases | Internal implementation unverified
Knowledge graphs | Internal implementation unverified
Episodic memory | Proposed extension
Procedural memory | Proposed extension
Spatial memory | Proposed extension
Temporal memory | Proposed extension
Cross-project knowledge graph | Proposed extension
Personal knowledge vault | Proposed extension
Evidence-linked memory | Proposed extension
Contradiction detection | Proposed extension
Memory versioning | Proposed extension
Memory consolidation | Proposed extension
User-controlled forgetting | Proposed extension
Offline memory synchronisation | Proposed extension
Distributed knowledge replication | Proposed extension
""")

OS_GAPS = _lines("""
Native OS kernel
Bootloader
Bare-metal installation
Hardware driver framework
CPU scheduling kernel
Physical memory management
Native filesystem implementation
Native display server
Desktop window manager
Native package manager
Hardware abstraction layer
Native networking stack
Native audio subsystem
Power management
Firmware management
Native hypervisor
Device driver development ecosystem
Offline general-purpose OS
Native application binary compatibility
Native mobile operating system
Native tablet operating system
""")

ADDITIONAL_OS_APPS = _lines("""
Communication
Productivity
Internet
Social networking
E-commerce
E-learning
Employment
Finance
Trading
Multimedia
Engineering
Science
Manufacturing
Healthcare
Cybersecurity
Gaming
Robotics
Smart home
Transportation
Spatial computing
Accessibility
Blockchain
Decentralised communication (Nostr, federated and peer-to-peer services)
Quantum computing
Ternary computing
System utilities
Developer ecosystem
Application distribution
Digital identity
Knowledge management
""")

EXT_ADVANCED_AGENT = _lines("""
EXT-001 Autonomous engineering lifecycle
EXT-002 Recursive task decomposition
EXT-003 Hierarchical agent teams
EXT-004 Independent critic agents
EXT-005 Independent verification agents
EXT-006 Agent consensus mechanisms
EXT-007 Evidence-backed completion
EXT-008 Requirement traceability
EXT-009 Persistent project recovery
EXT-010 Autonomous debugging
EXT-011 Continuous improvement loops
EXT-012 Anti-stagnation mechanisms
EXT-013 Bounded retry policies
EXT-014 Risk-adaptive execution
EXT-015 Agent reputation systems
EXT-016 Agent capability qualification
EXT-017 Agent isolation verification
EXT-018 Distributed agent networks
EXT-019 Agent-to-agent communication
EXT-020 Local-first agent execution
EXT-021 Offline autonomous operation
EXT-022 Cross-device workload migration
EXT-023 Distributed computing
EXT-024 Peer-to-peer worker discovery
EXT-025 User-owned cloud infrastructure
EXT-026 Self-hosted deployment
EXT-027 Multi-provider intelligence
EXT-028 Native intelligence development
EXT-029 Model-independent tool execution
EXT-030 Hardware-aware scheduling
EXT-031 Energy-aware computing
EXT-032 Autonomous resource optimisation
EXT-033 Persistent digital identity
EXT-034 Personal knowledge ownership
EXT-035 Digital twin environments
EXT-036 Physical robotics integration
EXT-037 Sensor integration
EXT-038 Multimodal environmental awareness
EXT-039 Scientific hypothesis management
EXT-040 Experiment design and tracking
EXT-041 Automated reproducibility testing
EXT-042 Engineering simulation orchestration
EXT-043 Patent and invention management
EXT-044 Cross-disciplinary research agents
EXT-045 Autonomous software maintenance
EXT-046 Controlled self-improvement
EXT-047 Versioned intelligence capabilities
EXT-048 Decentralised application infrastructure
EXT-049 Owner-controlled governance
EXT-050 Cryptographically verifiable execution
""")

MAPPING = [
    ("General AI agent", "Aetherius ONE"), ("Agent orchestration", "Aetherius ONE"),
    ("Native intelligence", "Genesis"), ("Wide Research", "Aetherius ONE and Genesis"),
    ("Cascade-style project continuity", "Genesis and IDE"), ("Personal agents", "Genesis Human"),
    ("AI model infrastructure", "Genesis Model"), ("Cognition and planning", "Genesis Organism"),
    ("My Computer", "Agent Bridge"), ("My Browser", "Agent Bridge"), ("Cloud Browser", "Agent Bridge"),
    ("Temporary sandbox", "Agent Bridge worker infrastructure"), ("Cloud Computer", "Aetherius cloud infrastructure"),
    ("Studio", "IDE Workspace"), ("Web App Builder", "IDE Workspace"), ("Mobile App Builder", "IDE Workspace"),
    ("Desktop App Builder", "IDE Workspace"), ("Game development", "IDE Workspace"), ("Skills", "Aetherius ONE"),
    ("Skills marketplace", "Aetherius Store"), ("Application marketplace", "Aetherius Store"),
    ("MCP connectors", "Agent Bridge"), ("API integration", "Agent Bridge"), ("Automation", "Aetherius ONE"),
    ("Operating-system settings", "Aetherius OS"), ("Local and cloud execution", "Aetherius OS and Agent Bridge"),
    ("Security and permissions", "Aetherius OS and Agent Bridge"),
    ("Independent verification", "Aetherius ONE engineering harness"),
]

IMPLEMENTATION_PRIORITIES = _lines("""
01 Execution foundation: local workers, temporary sandboxes, persistent cloud computers, device bridges and secure execution
02 Intelligence foundation: agent orchestration, Genesis integration, model routing, planning, memory and recovery
03 Autonomous engineering: research, development, testing, independent verification and evidence-backed completion
04 Unified workspace: desktop, tablet, mobile, browser, IDE, Studio and project continuity
05 Application ecosystem: productivity, business, science, education, commerce, social, engineering and multimedia
06 Extensibility and distribution: skills, plugins, MCP, APIs, marketplace, SDKs and third-party development
07 Advanced operating system: native installation, kernel infrastructure, drivers, offline operation and cross-device compatibility
""")
PRIORITY_NOTE = "Proposed implementation sequencing, not an assessment of current repository completion status."

ARCHITECTURE_CHECKLIST = _lines("""
Unified AI workspace
Desktop, tablet and mobile clients
Autonomous agent runtime
Parallel research agents
Personal agents
Local computer integration
Local browser operator
Cloud browser
Temporary execution sandbox
Persistent cloud computer
Remote device management
Model orchestration
Project knowledge and continuity
Agent skills and marketplace
Scheduled and event-driven automation
MCP and API connectors
Office and productivity applications
Creative studio and multimedia
Full-stack software development
Mobile and desktop application development
Game development
Hosting and deployment
Business and enterprise applications
Security and permissions
Resource and budget management
Evidence and independent verification
Offline and local-first execution
Native operating-system infrastructure
""")
CHECKLIST_NOTE = "Coverage checklist is not a live repository audit or implementation-completion measurement."

RESOURCES = _lines("""
Manus official website
Complete feature catalogue
Documentation and assistance
Security and privacy / Trust Center
Desktop architecture / My Computer
Cloud infrastructure / Cloud Computer
Browser automation / Browser Operator
Android application / Google Play
Manus 2.0 announcement video
""")

# (id, inventory section, architecture layer, namespace, proposed owner, status)
SECTIONS: list[tuple[str, str, str, str, str, str]] = [
    ("MNS-01", "Manus AI product ecosystem", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MNS-02", "Desktop, tablet and mobile architecture", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MNS-03", "AI assistant applications", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("MNS-04", "Workspace and interface features", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MNS-05", "Research and intelligence applications", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "REFERENCE_BASELINE_ONLY"),
    ("MNS-06", "Office and productivity applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MNS-07", "Creative design and multimedia applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MNS-08", "Software development applications", "development_environment", "IDE", "IDE-Workspace", "PARTIAL_LOCAL_ANALOGUE"),
    ("MNS-09", "Game development", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("MNS-10", "Business and enterprise applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MNS-11", "Education and learning applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MNS-12", "Three primary execution environments", "virtualisation_compatibility", "VIRT", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MNS-13", "Cloud sandbox mechanisms", "virtualisation_compatibility", "VIRT", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("MNS-14", "Persistent Cloud Computer", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MNS-15", "Local computer integration", "physical_and_virtual_hardware", "HW", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("MNS-16", "Browser architecture (Cloud Browser / My Browser)", "networking_and_distributed_computing", "NET", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("MNS-17", "Agent orchestration mechanisms", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("MNS-18", "Autonomous execution lifecycle (conceptual)", "system_services", "SYS", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("MNS-19", "Wide Research architecture", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "REFERENCE_BASELINE_ONLY"),
    ("MNS-20", "Agent Skills and marketplace", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MNS-21", "Automation and background processing", "system_services", "SYS", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("MNS-22", "Communication and messaging integrations", "networking_and_distributed_computing", "NET", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("MNS-23", "Productivity and collaboration connectors", "networking_and_distributed_computing", "NET", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("MNS-24", "Development and infrastructure connectors", "networking_and_distributed_computing", "NET", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("MNS-25", "Commercial and specialist connectors", "networking_and_distributed_computing", "NET", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("MNS-26", "Integration architecture", "networking_and_distributed_computing", "NET", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("MNS-27", "Master settings inventory", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MNS-28", "Local computer settings", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MNS-29", "Cloud Computer settings", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MNS-30", "Browser settings", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MNS-31", "Connector and API settings", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MNS-32", "Enterprise and administrative settings", "security_privacy_sovereignty", "GOV", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MNS-33", "Documented security mechanisms", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("MNS-34", "Additional security mechanisms to include", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "PROPOSED_EXTENSION"),
    ("MNS-35", "Backend architectural requirements", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MNS-36", "AI model infrastructure", "aetherius_one_ai_intelligence", "AI", "Genesis-Model", "PARTIAL_LOCAL_ANALOGUE"),
    ("MNS-37", "Memory and knowledge architecture", "genesis_persistent_intelligence", "GEN", "Genesis-Model", "PARTIAL_LOCAL_ANALOGUE"),
    ("MNS-38", "Conventional operating-system capabilities not replaced", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("MNS-39", "Additional operating-system applications beyond Manus", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("MNS-40", "Advanced agent mechanisms beyond Manus (EXT-001–050)", "system_services", "INF", "Aetherius-One", "PROPOSED_EXTENSION"),
    ("MNS-41", "Integration into existing Aetherius projects", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("MNS-42", "Recommended implementation priorities", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("MNS-43", "Interactive architecture review checklist", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MNS-44", "Official reference resources", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
]

VALID_STATUS = {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"}


def validate() -> dict[str, Any]:
    problems: list[str] = []
    layers = {lid for lid, _ in LAYERS}
    ids = [s[0] for s in SECTIONS]
    if len(SECTIONS) != 44 or len(set(ids)) != 44:
        problems.append("expected 44 unique Manus sections")
    if len(EXT_ADVANCED_AGENT) != 50 or not EXT_ADVANCED_AGENT[0].startswith("EXT-001") or not EXT_ADVANCED_AGENT[-1].startswith("EXT-050"):
        problems.append("expected EXT-001–050")
    if len(ARCHITECTURE_CHECKLIST) != 28:
        problems.append(f"expected 28 checklist items, got {len(ARCHITECTURE_CHECKLIST)}")
    if len(IMPLEMENTATION_PRIORITIES) != 7:
        problems.append("expected 7 implementation priorities")
    if len(EXECUTION_ENVIRONMENTS) != 3:
        problems.append("expected 3 execution environments")
    if len(MAPPING) != 28:
        problems.append(f"expected 28 mappings, got {len(MAPPING)}")
    if len(RESOURCES) != 9:
        problems.append(f"expected 9 resources, got {len(RESOURCES)}")
    for name, coll in [("product ecosystem", PRODUCT_ECOSYSTEM), ("platform matrix", PLATFORM_MATRIX),
                       ("assistant apps", ASSISTANT_APPS), ("workspace features", WORKSPACE_FEATURES),
                       ("research apps", RESEARCH_APPS), ("office apps", OFFICE_APPS), ("creative apps", CREATIVE_APPS),
                       ("software dev", SOFTWARE_DEV), ("game dev", GAME_DEV), ("business apps", BUSINESS_APPS),
                       ("education apps", EDUCATION_APPS), ("execution environments", EXECUTION_ENVIRONMENTS),
                       ("cloud sandbox", CLOUD_SANDBOX), ("cloud computer", CLOUD_COMPUTER),
                       ("local computer", LOCAL_COMPUTER), ("browser arch", BROWSER_ARCH),
                       ("agent orchestration", AGENT_ORCHESTRATION), ("wide research", WIDE_RESEARCH),
                       ("skills marketplace", SKILLS_MARKETPLACE), ("automation", AUTOMATION),
                       ("communication connectors", COMM_CONNECTORS), ("productivity connectors", PRODUCTIVITY_CONNECTORS),
                       ("dev/infra connectors", DEV_INFRA_CONNECTORS), ("commercial connectors", COMMERCIAL_CONNECTORS),
                       ("integration architecture", INTEGRATION_ARCH), ("settings master", SETTINGS_MASTER),
                       ("settings local computer", SETTINGS_LOCAL_COMPUTER),
                       ("settings cloud computer", SETTINGS_CLOUD_COMPUTER), ("settings browser", SETTINGS_BROWSER),
                       ("settings connector/API", SETTINGS_CONNECTOR_API),
                       ("settings enterprise", SETTINGS_ENTERPRISE), ("documented security", SECURITY_DOCUMENTED),
                       ("additional security", SECURITY_ADDITIONAL), ("backend infra", BACKEND_INFRA),
                       ("model infra additional", MODEL_INFRA_ADDITIONAL), ("memory architecture", MEMORY_ARCH),
                       ("OS gaps", OS_GAPS), ("additional OS apps", ADDITIONAL_OS_APPS),
                       ("advanced agent mechanisms", EXT_ADVANCED_AGENT), ("mappings", MAPPING),
                       ("implementation priorities", IMPLEMENTATION_PRIORITIES),
                       ("architecture checklist", ARCHITECTURE_CHECKLIST), ("resources", RESOURCES)]:
        if not coll:
            problems.append(f"empty {name}")
    for idx, line in enumerate(EXT_ADVANCED_AGENT, 1):
        if not line.startswith(f"EXT-{idx:03d} "):
            problems.append(f"bad EXT ordering at {idx}")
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
    return {"sections": len(SECTIONS), "product_ecosystem": len(PRODUCT_ECOSYSTEM),
            "platform_matrix": len(PLATFORM_MATRIX), "assistant_apps": len(ASSISTANT_APPS),
            "workspace_features": len(WORKSPACE_FEATURES), "research_apps": len(RESEARCH_APPS),
            "office_apps": len(OFFICE_APPS), "creative_apps": len(CREATIVE_APPS), "software_dev": len(SOFTWARE_DEV),
            "game_dev": len(GAME_DEV), "business_apps": len(BUSINESS_APPS), "education_apps": len(EDUCATION_APPS),
            "execution_environments": len(EXECUTION_ENVIRONMENTS), "cloud_sandbox": len(CLOUD_SANDBOX),
            "cloud_computer": len(CLOUD_COMPUTER), "local_computer": len(LOCAL_COMPUTER), "browser_arch": len(BROWSER_ARCH),
            "agent_orchestration": len(AGENT_ORCHESTRATION), "wide_research": len(WIDE_RESEARCH),
            "skills_marketplace": len(SKILLS_MARKETPLACE), "automation": len(AUTOMATION),
            "communication_connectors": len(COMM_CONNECTORS), "productivity_connectors": len(PRODUCTIVITY_CONNECTORS),
            "dev_infra_connectors": len(DEV_INFRA_CONNECTORS), "commercial_connectors": len(COMMERCIAL_CONNECTORS),
            "integration_architecture": len(INTEGRATION_ARCH), "settings_master": len(SETTINGS_MASTER),
            "settings_local_computer": len(SETTINGS_LOCAL_COMPUTER), "settings_cloud_computer": len(SETTINGS_CLOUD_COMPUTER),
            "settings_browser": len(SETTINGS_BROWSER), "settings_connector_api": len(SETTINGS_CONNECTOR_API),
            "settings_enterprise": len(SETTINGS_ENTERPRISE), "security_documented": len(SECURITY_DOCUMENTED),
            "security_additional": len(SECURITY_ADDITIONAL), "backend_infra": len(BACKEND_INFRA),
            "model_infra_core": len(MODEL_INFRA_CORE), "model_infra_additional": len(MODEL_INFRA_ADDITIONAL),
            "memory_architecture": len(MEMORY_ARCH), "os_gaps": len(OS_GAPS),
            "additional_os_apps": len(ADDITIONAL_OS_APPS), "ext_advanced_agent": len(EXT_ADVANCED_AGENT),
            "mapping": len(MAPPING), "implementation_priorities": len(IMPLEMENTATION_PRIORITIES),
            "architecture_checklist": len(ARCHITECTURE_CHECKLIST), "resources": len(RESOURCES), "problems": []}


def catalog() -> list[dict[str, Any]]:
    return [{"id": sid, "section": title, "architecture_layer": layer, "namespace": ns, "proposed_owner": owner, "status": status, "implementation_claim": False}
            for sid, title, layer, ns, owner, status in SECTIONS]


def gap_summary() -> dict[str, Any]:
    return {
        "by_status": dict(sorted(Counter(s[5] for s in SECTIONS).items())),
        "reference_only": [s[0] for s in SECTIONS if s[5] == "REFERENCE_BASELINE_ONLY"],
        "partial_local_analogue": [s[0] for s in SECTIONS if s[5] == "PARTIAL_LOCAL_ANALOGUE"],
        "proposed_extension": [s[0] for s in SECTIONS if s[5] == "PROPOSED_EXTENSION"],
        "note": "Reference inventory crosswalk only; not a Manus parity or implementation claim.",
    }


def render_markdown() -> str:
    v = validate()
    md = ["# Manus AI reference baseline — Aetherius OS crosswalk", "",
          "**Status:** owner-supplied Manus functional inventory mapped to Aetherius architecture. **No Manus parity, internal-source audit or implementation completion is claimed.**", "",
          f"Sections: {v['sections']} · Products: {v['product_ecosystem']} · Assistant apps: {v['assistant_apps']} · Agent orchestration mechanisms: {v['agent_orchestration']} · EXT proposals: {v['ext_advanced_agent']} · Checklist items: {v['architecture_checklist']}", "",
          "## Section crosswalk", "", "| Ref ID | Manus inventory section | Architecture layer | Namespace | Proposed owner | Status |", "|---|---|---|---|---|---|"]
    for row in catalog():
        md.append(f"| {row['id']} | {row['section']} | `{row['architecture_layer']}` | `{row['namespace']}` | {row['proposed_owner']} | {row['status']} |")
    md += ["", "## Reference inventory families", "",
           f"- Products: {len(PRODUCT_ECOSYSTEM)}; platform matrix rows: {len(PLATFORM_MATRIX)}; assistant apps: {len(ASSISTANT_APPS)}; workspace features: {len(WORKSPACE_FEATURES)}",
           f"- Research: {len(RESEARCH_APPS)}; office: {len(OFFICE_APPS)}; creative/multimedia: {len(CREATIVE_APPS)}; software dev: {len(SOFTWARE_DEV)}; game dev: {len(GAME_DEV)}; business: {len(BUSINESS_APPS)}; education: {len(EDUCATION_APPS)}",
           f"- Execution environments: {len(EXECUTION_ENVIRONMENTS)}; cloud sandbox mechanisms: {len(CLOUD_SANDBOX)}; cloud computer: {len(CLOUD_COMPUTER)}; local computer: {len(LOCAL_COMPUTER)}; browser entries: {len(BROWSER_ARCH)}",
           f"- Agent orchestration: {len(AGENT_ORCHESTRATION)}; Wide Research: {len(WIDE_RESEARCH)}; skills marketplace: {len(SKILLS_MARKETPLACE)}; automation: {len(AUTOMATION)}",
           f"- Connectors: communication {len(COMM_CONNECTORS)}, productivity {len(PRODUCTIVITY_CONNECTORS)}, dev/infra {len(DEV_INFRA_CONNECTORS)}, commercial {len(COMMERCIAL_CONNECTORS)}; integration mechanisms: {len(INTEGRATION_ARCH)}",
           f"- Settings: master {len(SETTINGS_MASTER)}, local computer {len(SETTINGS_LOCAL_COMPUTER)}, cloud computer {len(SETTINGS_CLOUD_COMPUTER)}, browser {len(SETTINGS_BROWSER)}, connector/API {len(SETTINGS_CONNECTOR_API)}, enterprise {len(SETTINGS_ENTERPRISE)}",
           f"- Security documented: {len(SECURITY_DOCUMENTED)}; additional security proposals: {len(SECURITY_ADDITIONAL)}; backend infra: {len(BACKEND_INFRA)}; model infra core {len(MODEL_INFRA_CORE)} + additional {len(MODEL_INFRA_ADDITIONAL)}; memory architecture: {len(MEMORY_ARCH)}",
           f"- OS gaps: {len(OS_GAPS)}; additional OS applications: {len(ADDITIONAL_OS_APPS)}; EXT agent proposals: {len(EXT_ADVANCED_AGENT)}; mappings: {len(MAPPING)}; priorities: {len(IMPLEMENTATION_PRIORITIES)}; checklist: {len(ARCHITECTURE_CHECKLIST)}; resources: {len(RESOURCES)}", "",
           "## Key limitation notes", "",
           f"- Platform: {PLATFORM_NOTE}", f"- Sandbox: {SANDBOX_NOTE}", f"- Local computer: {LOCAL_COMPUTER_NOTE}",
           f"- Browser: {BROWSER_NOTE}", f"- Lifecycle: {LIFECYCLE_NOTE}", f"- Education: {EDUCATION_NOTE}",
           f"- Security: {SECURITY_NOTE}", f"- Backend: {INFRA_NOTE}", f"- Priorities: {PRIORITY_NOTE}", f"- Checklist: {CHECKLIST_NOTE}", "",
           "## Additional operating-system application families", "", ", ".join(ADDITIONAL_OS_APPS), "",
           "## EXT-001–050 proposed advanced agent mechanisms", "", "| Mechanism |", "|---|"] + [f"| {x} |" for x in EXT_ADVANCED_AGENT] + ["", "## Proposed project mapping", "", "| Manus capability | Aetherius project |", "|---|---|"] + [f"| {a} | {b} |" for a, b in MAPPING] + ["", "## Implementation priorities (proposed)", "", *[f"- {x}" for x in IMPLEMENTATION_PRIORITIES], "",
           "## Architecture review checklist", "", ", ".join(ARCHITECTURE_CHECKLIST), "",
           "## Explicit limitations", "",
           "- Manus is an AI-native autonomous-agent and virtual-computer platform, not a conventional bootable OS; host OS supplies kernel/drivers/hardware management.",
           "- Vendor documentation and Trust Center claims were not independently audited here; proprietary source, model architecture, configuration schemas and infrastructure topology were unavailable.",
           "- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (AI registry/protocols, agent approval/automation simulation, communication sim, hybrid memory, governance/security tooling, dev workspace) — not parity.",
           "- Cloud sandbox isolation implementation is unverified; local computer requires powered-on desktop with app running; browser/platform availability varies by plan/region.",
           "- Memory entries distinguish documented/core from unverified and proposed; EXT-001–050 are proposed extensions, not disclosed Manus features.",
           "- Checklist 0/28 is coverage-review metadata only, not implementation-completion measurement.",
           "- All sections remain L0 reference items until implemented/tested/independently verified; seeding as L0 blocks release.",
           "- Mappings/priorities/extensions are proposed references, not replacements for canonical IDs; 620/620 registry unchanged."]
    return "\n".join(md) + "\n"


__all__ = [name for name in globals() if name.isupper()] + ["validate", "catalog", "gap_summary", "render_markdown"]
