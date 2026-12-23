"""Claude AI ecosystem reference baseline mapped to Aetherius OS / ONE / Genesis.

Owner-supplied Claude applications, intelligence, agents, MCP, memory, security
and developer-platform inventory. Reference only; no Anthropic parity or
implementation claim.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

from tools.architecture_registry import NAMESPACE_LAYERS, LAYERS

def _lines(text: str) -> list[str]:
    return [line.strip() for line in text.strip().splitlines() if line.strip()]

APPLICATIONS = _lines("""
Claude Chat
Claude Web
Claude Desktop
Claude Mobile
Claude Tablet
Claude Code
Claude Code Web
Claude Code CLI
Claude Cowork
Claude in Chrome
Claude Artifacts
Claude Projects
Claude Research
Claude Voice
Claude for Excel
Claude for Microsoft 365
Claude for Slack
Claude Console
Claude API
Claude Agent SDK
Claude Managed Agents
Claude Agent Builder
Claude Connectors
Claude Skills
Claude Plugins
Claude Enterprise
Claude for Education
Claude for Small Business
""")

AVAILABILITY = _lines("""
Windows
macOS
Linux
iPhone
iPad
Android phones
Android tablets
ChromeOS
Virtual machines
Cloud servers
Containers
Headless servers
Remote workstations
Embedded devices
Smart televisions
Smartwatches
AR/VR devices
Robotics
""")

LOGICAL_LAYERS = _lines("""
01 User interface layer (Desktop/Mobile/Tablet/Web/Voice/IDE)
02 Application layer (Chat/Cowork/Code/Projects/Artifacts)
03 Intelligence layer (Models/Reasoning/Planning/Multimodal)
04 Agent orchestration layer (Agents/Subagents/Workflows/Scheduling)
05 Knowledge and memory layer (Context/Files/Memory stores/Retrieval)
06 Extension and interoperability layer (MCP/Skills/Plugins/APIs/Connectors)
07 Execution layer (Shell/Browser/Computer use/Cloud sandboxes)
08 Security and governance layer (Identity/Permissions/Policies/Isolation)
09 Infrastructure layer (Compute/Storage/Networking/Cloud services)
10 Host operating system (Windows/macOS/Linux/iOS/Android)
""")

MODEL_FAMILIES = _lines("""
Claude Opus | Complex reasoning and demanding tasks
Claude Sonnet | Balanced intelligence, speed and cost
Claude Haiku | Efficient, lightweight and responsive tasks
""")

INTELLIGENCE_FUNCTIONS = _lines("""
Natural language understanding
Natural language generation
Multilingual communication
Translation
Mathematical reasoning
Logical reasoning
Scientific reasoning
Extended thinking
Adaptive reasoning
Contextual understanding
Problem decomposition
Task prioritisation
Strategic planning
Instruction following
Semantic analysis
Pattern recognition
Classification
Information extraction
Summarisation
Comparative analysis
Code comprehension
Code generation
Image interpretation
Document interpretation
Visual reasoning
Chart interpretation
Tool selection
Function calling
Structured data generation
Error identification
Self-correction
Response refinement
Safety-aware decision-making
Model-assisted evaluation
""")

CHAT_FEATURES = _lines("""
AI chat interface
Conversation creation
Conversation history
Conversation search
Conversation renaming
Conversation deletion
Conversation sharing
Follow-up questions
Response regeneration
Message editing
Response copying
Response feedback
Conversation continuation
File attachments
Image attachments
Voice input
Spoken responses
Multilingual conversations
Personalised instructions
Custom response styles
Context-aware assistance
Cross-device conversation access
""")

WRITING_FEATURES = _lines("""
General document writer
Email writer
Letter writer
Report generator
Technical documentation writer
Research paper assistant
Proposal generator
Business plan generator
Contract drafting assistant
Policy drafting assistant
Creative writing assistant
Book and e-book drafting
Blog writing
Social media content creation
Proofreading
Grammar correction
Text restructuring
Text humanisation and style adaptation
Text simplification
Translation
Document summarisation
Document comparison
PDF creation and analysis
Word document creation
Spreadsheet creation
Presentation creation
""")

ARTIFACT_TYPES = _lines("""
HTML applications
CSS interfaces
JavaScript applications
React components
Interactive dashboards
Data visualisations
Charts
SVG graphics
Flowcharts
Mermaid diagrams
Architecture diagrams
Interactive calculators
Financial calculators
Educational tools
Quizzes
Flashcards
Games
Simulations
Forms
Planning tools
Task management interfaces
Interactive reports
Website prototypes
User interface prototypes
Software demonstrations
AI-powered applications
""")

ARTIFACT_MECHANISMS = _lines("""
Live preview
Source-code inspection
Iterative editing
Version management
Interactive execution
Content sharing
Publishing where supported
Application state
Input validation
Event handling
Component rendering
Isolated execution
Generated file export
Reusable application templates
""")

CODE_DEV = _lines("""
Repository inspection
Codebase indexing and exploration
Code search
File discovery
Directory traversal
Source-code reading
Source-code writing
File creation
File editing
Code generation
Code refactoring
Code migration
Dependency analysis
Dependency installation
Dependency upgrades
Architecture analysis
Software design
Bug investigation
Debugging
Error correction
Test generation
Unit testing
Integration testing
Regression testing
Build execution
Linting
Formatting
Type checking
Security analysis
Performance analysis
Documentation generation
API development
Database development
Front-end development
Back-end development
Full-stack development
Infrastructure development
CI/CD integration
Deployment assistance
""")

GIT_MECHANISMS = _lines("""
Git status inspection
Branch creation
Branch switching
Git diff analysis
Commit creation
Commit message generation
Repository cloning
Pull request creation
Pull request review
Merge conflict resolution
Issue investigation
Issue creation through integrations
Change history analysis
Git worktree isolation
Remote repository integration
GitHub Actions integration
CI failure investigation
Repository-specific instructions
""")

CODE_INTERFACES = _lines("""
Terminal
VS Code
JetBrains IDEs
Desktop
Browser
Mobile
GitHub
Slack
Remote Control
Channels
""")

COWORK_FILE = _lines("""
File discovery
Folder inspection
Document organisation
File classification
File renaming
File movement
File creation
Document conversion
Duplicate identification
Content extraction
Batch document processing
Spreadsheet consolidation
File comparison
Information categorisation
Report generation
""")

COWORK_BUSINESS = _lines("""
Administrative assistance
Business research
Customer research
Market research
Competitor analysis
Financial analysis
Invoice processing
Expense categorisation
Sales analysis
Customer relationship management
Meeting preparation
Meeting summarisation
Contract analysis
Procurement analysis
Business reporting
Project coordination
Presentation preparation
Data reconciliation
Workflow automation
Recurring task execution
""")

WORKFORCE_ROLES = _lines("""
Engineering | Developer, architect, tester, reviewer
Research | Researcher, analyst, investigator
Finance | Financial analyst, bookkeeping assistant
Marketing | Content creator, campaign analyst
Sales | Lead researcher, sales assistant
Administration | Personal assistant, document manager
Education | Tutor, curriculum assistant
Legal | Document analysis and drafting assistant
Operations | Workflow coordinator, process analyst
Cybersecurity | Defensive security analyst
Human resources | Recruitment and policy assistant
Design | Interface designer, design researcher
""")

AGENT_MECHANISMS = _lines("""
Primary agents
Specialist subagents
Multi-agent orchestration
Agent delegation
Parallel execution
Sequential execution
Background execution
Asynchronous tools
Agent-to-agent communication
Agent configuration
Agent versioning
Agent sessions
Session threads
Session streaming
Session interruption
Session archiving
Session continuation
Agent-specific tools
Agent-specific instructions
Agent-specific skills
Agent-specific permissions
Agent-specific memory
Isolated execution environments
Dynamic workflow generation
Advisor models
Outcome-based execution
Independent grader mechanisms
Scheduled agent deployment
Cron-based execution
Live execution events
Human approval gates
Agent lifecycle management
""")

MEMORY_FUNCTIONS = _lines("""
Conversation context
Cross-session memory
Project memory
Agent memory
User preferences
Persistent instructions
Knowledge documents
File-based memory
Repository memory
Automatic memory
Memory retrieval
Memory updates
Memory organisation
Context summarisation
Context compaction
Context-window management
Relevant information selection
Conversation continuation
Memory stores
Memory consolidation through Dreams
Historical session analysis
""")

PROJECT_KNOWLEDGE = _lines("""
Project creation
Project-specific instructions
Project documents
Project conversations
Shared project knowledge
Document retrieval
Knowledge reuse
Research organisation
Project collaboration
Repository conventions
Project-level configuration
Domain-specific reference material
""")

DREAMS_NOTE = "Documented Managed Agents Dreams feature processes stored memories and prior sessions into a reorganised memory store; this is memory consolidation without claiming base-model retraining."

MCP_COMPONENTS = _lines("""
MCP hosts
MCP clients
MCP servers
Tool discovery
Tool registration
Tool invocation
Resource discovery
Resource retrieval
Resource templates
Prompt discovery
Reusable prompts
Capability negotiation
Session management
JSON-RPC messaging
Standard input/output transport
Streamable HTTP transport
Authentication
OAuth authorisation
Structured responses
Error handling
Progress notifications
Logging
Sampling
Elicitation
Filesystem roots
Local server integration
Remote server integration
External API integration
""")

MCP_CATEGORIES = _lines("""
Filesystems
Databases
Development
Communication
Finance
Research
Cloud infrastructure
Design
Productivity
Business
Automation
Hardware
""")

CONNECTORS = _lines("""
Google Drive
Gmail
Google Calendar
GitHub
Slack
Microsoft Excel
Microsoft 365
Box
Asana
Notion
Linear
Jira
Confluence
Figma
Canva
HubSpot
Salesforce
Stripe
PayPal
QuickBooks
Docusign
Zapier
""")

SKILL_MECHANISMS = _lines("""
Skill discovery
Skill registration
Skill activation
Automatic skill selection
Manual skill invocation
Skill instructions
Skill metadata
Skill descriptions
Skill scripts
Skill templates
Skill reference documents
Skill-specific tools
Skill-specific hooks
Skill configuration
Skill version management
On-demand skill loading
Progressive context loading
Skill distribution
Skill overrides
""")

SKILL_CATEGORIES = _lines("""
Document creation
PDF processing
Spreadsheet processing
Presentation creation
Software development
Scientific research
Data analysis
Financial modelling
Business planning
Legal document analysis
Cybersecurity
Database management
Website development
Interface design
Marketing
Education
Technical documentation
Automation
Cloud administration
Engineering workflows
""")
SKILL_STRUCTURE = ["SKILL.md", "scripts/", "references/", "templates/", "assets/"]

PLUGIN_MECHANISMS = _lines("""
Plugin installation
Plugin removal
Plugin activation
Plugin deactivation
Plugin discovery
Plugin marketplaces
Plugin repositories
Plugin manifests
Plugin configuration
Plugin namespaces
Plugin dependencies
Plugin updates
Plugin skills
Plugin commands
Plugin agents
Plugin hooks
Plugin MCP servers
Language server integrations
Organisation-approved plugins
Managed plugin policies
Plugin permission controls
Plugin source restrictions
Plugin conflict resolution
""")

COMPUTER_USE = _lines("""
Screen capture
Screenshot interpretation
Visual interface recognition
Mouse movement
Mouse clicking
Keyboard input
Text entry
Scrolling
Dragging
Application navigation
Menu interaction
Form completion
Visual task verification
Desktop automation
""")

BROWSER_USE = _lines("""
Website navigation
Page inspection
Web search
Web content extraction
Link navigation
Form interaction
Browser-based application interaction
Online research
Multi-step website workflows
Browser automation
Visual browser inspection
""")

PROGRAMMATIC_TOOLS = _lines("""
Bash shell
Persistent shell sessions
Text editor
File reader
File writer
File editor
Glob file matching
Grep content search
Web fetch
Web search
Code execution
Custom function calling
External tool execution
Structured tool input and output
""")

EVENTS = _lines("""
Session start
Session end
User prompt submission
Before tool execution
After tool execution
Tool execution failure
Permission request
Agent start
Agent stop
Subagent start
Subagent stop
Configuration change
Working-directory change
File change
Directory registration
Instruction loading
Context compaction
Execution interruption
Error events
Skill invocation events
External input requests
""")

AUTOMATION_HANDLERS = _lines("""
Shell commands
PowerShell commands
HTTP requests
MCP tool calls
AI prompt evaluation
Agent-based evaluation
Security validation
Automated linting
Automated testing
Automated formatting
Logging
Notification delivery
Workflow continuation
Conditional execution
Execution blocking
""")

SETTINGS_ACCOUNT = _lines("""
Account identity
Profile name
Email address
Authentication
Password management where applicable
Subscription management
Billing information
Usage monitoring
Organisation membership
Account deletion
Session management
Sign-out
""")
SETTINGS_APPEARANCE = _lines("""
Light theme
Dark theme
System appearance
Interface preferences
Language preferences
Response styles
Code display
Terminal appearance
Status-line configuration
Output formatting
Accessibility through supported host environments
""")
SETTINGS_INTELLIGENCE = _lines("""
Model selection
Thinking configuration
Reasoning effort
Personal instructions
Project instructions
Response style
System prompts through developer interfaces
Agent instructions
Model-specific parameters
Output limits
Context limits
Tool selection
Tool availability
Memory configuration
""")
SETTINGS_PRIVACY = _lines("""
Conversation data controls
Model improvement preferences
Conversation deletion
Data export
Memory management
Connected application access
Connector authorisation
Connector revocation
Organisation data policies
Data retention policies
Enterprise privacy controls
""")
SETTINGS_NOTIFICATIONS = _lines("""
Application notifications
Task notifications
Remote execution updates
Approval requests
Background task updates
Mobile notifications where supported
""")
SETTINGS_DEVELOPER = _lines("""
Default model
Environment variables
API credentials
Authentication provider
Custom API endpoints
Cloud provider configuration
Tool permissions
Allowed commands
Denied commands
Approval rules
Default permission mode
Additional working directories
Sandbox configuration
Network restrictions
Filesystem restrictions
Hooks
Plugins
Plugin marketplaces
Skills
Subagents
MCP servers
Output styles
Status lines
File suggestions
Language servers
Session preferences
Context management
Managed organisation policies
""")

CONFIG_FILES = _lines("""
~/.claude/settings.json
~/.claude/CLAUDE.md
~/.claude/agents/
~/.claude/skills/
~/.claude/commands/
~/.claude/plugins/
~/.claude/projects/
project/CLAUDE.md
project/.mcp.json
project/.claude/settings.json
project/.claude/settings.local.json
project/.claude/CLAUDE.md
project/.claude/agents/
project/.claude/skills/
project/.claude/commands/
project/.claude/rules/
""")
CONFIG_SCOPES = _lines("""
Managed organisation policy
Command-line configuration
Local project settings
Shared project settings
User settings
""")

PERMISSION_MODES = _lines("""
Manual/default | Requests approval for relevant operations
Accept edits | Permits specified file operations
Plan | Investigates and plans before execution
Auto | Uses automated risk evaluation where supported
Bypass permissions | Removes normal approval prompts in explicitly configured environments
""")

SECURITY_MECHANISMS = _lines("""
Tool allowlists
Tool denylists
Approval requirements
Command restrictions
Filesystem restrictions
Network restrictions
Execution sandboxing
Container isolation
Agent isolation
Context isolation
Credential protection
API key authentication
OAuth authentication
Enterprise identity management
Organisation policies
Managed settings
Plugin restrictions
MCP server restrictions
Human-in-the-loop approvals
Automated risk evaluation
Prompt-injection mitigation
Restricted content handling
File-change checkpoints
Change restoration
Audit and usage visibility
""")

API_MECHANISMS = _lines("""
Messages API
Models API
Token counting
Streaming responses
Batch processing
File handling
Tool calling
Structured outputs
JSON Schema validation
System instructions
Extended thinking
Adaptive thinking
Image inputs
PDF inputs
Document processing
Citations
Prompt caching
Context management
Context compaction
Memory tools
Web search tools
Web fetch tools
Computer-use tools
Browser-use tools
Code execution
MCP connectivity
Skills integration
Managed agent APIs
Session APIs
Event streaming
Agent configuration APIs
""")

SDKS = _lines("""
Python SDK
TypeScript SDK
Java SDK
Go SDK
C#/.NET SDK
Ruby SDK
PHP SDK
REST API access
Claude Agent SDK
OpenAI SDK compatibility layer
Custom application integration
Server-side tool execution
Client-side tool execution
""")

CLOUD_PROVIDERS = _lines("""
Anthropic Platform
Amazon Bedrock
Google Cloud Vertex AI
Microsoft Foundry
Custom cloud applications
Self-hosted applications
""")

PLATFORM_CAPABILITIES = _lines("""
Cloud execution
Linux execution containers
Managed sandboxes
Remote execution
Local execution through host tools
Session persistence
Agent deployment
Scheduled execution
Parallel agent execution
Asynchronous execution
Live event delivery
Tool execution management
API usage accounting
Token accounting
Rate limiting
Model access control
Workspace management
GitHub repository mounting
Persistent memory storage
""")

INFRA_REQUIREMENTS = _lines("""
Distributed compute clusters
GPU and accelerator management
Model-serving infrastructure
Inference scheduling
Load balancing
Request routing
Distributed storage
Database services
Object storage
Message queues
Event buses
Service discovery
Container orchestration
Network security
Secrets management
Resource quotas
Failover
Backup and recovery
Disaster recovery
Health monitoring
Metrics collection
Distributed tracing
Logging
Billing infrastructure
Regional deployment
Capacity planning
""")

RESEARCH_DOMAINS = _lines("""
Scientific research
Mathematics
Physics
Chemistry
Biology
Engineering
Computer science
Medicine
History
Archaeology
Economics
Education
Languages
Data science
Environmental science
Business
""")

ENTERPRISE_ADMIN = _lines("""
Organisation management
User management
Team management
Role management
Workspace management
Single sign-on
Identity provisioning
Role-based access
Organisation-level permissions
Centralised policy management
Managed agent configurations
Approved connector management
Approved plugin management
Usage monitoring
Subscription management
Billing administration
Security policies
Data retention controls
Compliance support
Enterprise knowledge access
Shared projects
Collaborative workflows
Centralised developer configuration
Managed deployment
Audit capabilities
""")

ALIGNMENT_GOVERNANCE = _lines("""
Constitutional AI
Behavioural principles
Instruction hierarchy
Safety policies
Ethical reasoning
Harm prevention
Uncertainty communication
Human oversight
Authorisation boundaries
Privacy protection
Sensitive data handling
Tool-use restrictions
Risk-sensitive execution
Human approval
Automated evaluation
Outcome grading
Behavioural testing
Adversarial testing
Model evaluation
Red-team evaluation
Reliability testing
""")

LACKS_VS_OS = _lines("""
Bootable OS kernel
Bootloader
Hardware drivers
Process scheduling
Virtual memory
Filesystem
Desktop shell
Window manager
Device management
Network stack
Offline intelligence
Local model training
Multi-provider intelligence
Application store
Native e-commerce
Native social network
Native e-learning platform
Native job marketplace
Robotics runtime
IoT operating environment
Blockchain infrastructure
Gaming operating environment
Quantum computing runtime
Ternary computing runtime
Hardware sensor management
Universal device synchronisation
Parental controls
Native virtualisation
""")

EXT_ADVANCED_INTELLIGENCE = _lines("""
Model-independent AI kernel
Local and cloud model routing
Automatic model selection
Multi-model consensus
Specialist model collaboration
Personal AI identity
Persistent digital intelligence
Hierarchical agent organisations
Autonomous engineering teams
Independent verification agents
Knowledge provenance
Confidence tracking
Contradiction detection
Continuous knowledge consolidation
Controlled self-improvement
Native model training
Model version rollback
Personal knowledge graphs
Multimodal world models
""")
EXT_ADVANCED_EXECUTION = _lines("""
Universal execution broker
Distributed worker registry
Device capability discovery
Hardware capability discovery
Cross-device workload migration
CPU/GPU/NPU-aware scheduling
Local-first execution
Offline task queues
Automatic failure recovery
Durable task checkpoints
Execution replay
Transactional external actions
Compensating rollback operations
Cryptographically signed execution evidence
Independent worker qualification
Energy-aware workload scheduling
Budget-aware execution
Emergency execution shutdown
""")
EXT_INTEROPERABILITY = _lines("""
MCP support
Agent-to-Agent protocol support
OpenAPI integration
REST APIs
GraphQL APIs
gRPC
WebSockets
Webhooks
MQTT
Nostr
ActivityPub
Matrix
Bluetooth
Matter
Thread
USB
Serial communication
Robotics middleware
Industrial automation protocols
Blockchain interfaces
Legacy application adapters
""")
EXT_UNIFIED_PERSONAL = _lines("""
Universal AI assistant
Cross-device personal identity
Unified notifications
Unified search
Universal clipboard
Universal file access
Personal encrypted vault
Digital twin
Personal knowledge graph
Personal finance management
Personal education management
Personal health information management
Smart home control
Robotics control
Vehicle integration
Wearable integration
AR/VR integration
Local and remote application execution
""")

MAPPING = [
    ("Claude Chat", "Aetherius ONE"), ("Claude Code", "IDE Workspace and Aetherius ONE"),
    ("Claude Cowork", "Aetherius ONE digital workforce"), ("Claude Artifacts", "IDE Workspace application runtime"),
    ("Claude Projects", "Aetherius project workspaces"), ("Claude Agent SDK", "Aetherius ONE agent framework"),
    ("Managed Agents", "Aetherius ONE orchestration"), ("Claude model families", "Genesis Model"),
    ("Memory stores", "Genesis Organism"), ("Dreams", "Genesis memory consolidation"),
    ("Claude's behavioural governance", "Genesis governance framework"), ("MCP", "Agent Bridge"),
    ("Connectors", "Agent Bridge"), ("Computer use", "Agent Bridge execution adapters"),
    ("Skills", "Aetherius capability registry"), ("Plugins", "Aetherius extension ecosystem"),
    ("Hooks", "Aetherius event-driven automation"), ("Cloud sandboxes", "Distributed worker infrastructure"),
    ("Outcome grading", "Independent verification framework"), ("Claude Console", "Aetherius developer administration"),
    ("Desktop and mobile interfaces", "Aetherius OS device interfaces"), ("Claude Web", "Aetherius browser-based workspace"),
]

RESOURCES = _lines("""
Claude applications
Anthropic official website
Claude Code development documentation
Claude Platform features
Claude Code settings
Hooks reference
Claude Code extension architecture
Agent Skills documentation
Tool architecture documentation
Model Context Protocol
Claude Constitution
Claude Console
Anthropic GitHub
""")

ASSESSMENT_PRIORITIES = _lines("""
Multi-agent orchestration
Persistent and consolidated memory
Dynamic autonomous workflows
Skills and plugin ecosystems
MCP interoperability
Computer and browser interaction
Event-driven hooks
Hierarchical configuration
Outcome-based execution and independent grading
Isolated local and remote workers
Permission-controlled execution
Cross-device session continuity
AI-assisted software engineering
Interactive application generation
Enterprise governance
""")

# (id, inventory section, architecture layer, namespace, proposed owner, status)
SECTIONS: list[tuple[str, str, str, str, str, str]] = [
    ("CLD-01", "Claude applications and operating environments", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "REFERENCE_BASELINE_ONLY"),
    ("CLD-02", "Claude logical system architecture", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("CLD-03", "Artificial intelligence and cognitive mechanisms", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("CLD-04", "General AI assistant applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("CLD-05", "Claude Artifacts and interactive applications", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("CLD-06", "Claude Code software engineering environment", "development_environment", "IDE", "IDE-Workspace", "PARTIAL_LOCAL_ANALOGUE"),
    ("CLD-07", "Claude Cowork digital workforce environment", "store_and_application_ecosystem", "APP", "Aetherius-One", "REFERENCE_BASELINE_ONLY"),
    ("CLD-08", "Autonomous agent architecture", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("CLD-09", "Memory and knowledge architecture", "genesis_persistent_intelligence", "GEN", "Genesis-Model", "PARTIAL_LOCAL_ANALOGUE"),
    ("CLD-10", "Model Context Protocol — MCP", "networking_and_distributed_computing", "NET", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("CLD-11", "Connectors and external applications", "networking_and_distributed_computing", "NET", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("CLD-12", "Skills and specialist extensions", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("CLD-13", "Plugins and extension management", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("CLD-14", "Computer-use and browser-use mechanisms", "ui_ux", "UI", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("CLD-15", "Automation and event-driven architecture", "system_services", "SYS", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("CLD-16", "Settings and configuration inventory", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("CLD-17", "Claude Code configuration filesystem", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("CLD-18", "Security and permission architecture", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("CLD-19", "Developer platform and API architecture", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("CLD-20", "Infrastructure and execution management", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("CLD-21", "Research, education and scientific applications", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("CLD-22", "Enterprise and organisational administration", "security_privacy_sovereignty", "GOV", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("CLD-23", "AI alignment and behavioural governance", "security_privacy_sovereignty", "GOV", "Genesis-Model", "PARTIAL_LOCAL_ANALOGUE"),
    ("CLD-24", "What Claude lacks compared with a complete operating system", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("CLD-25", "Additional mechanisms worth incorporating into Aetherius", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("CLD-26", "Mapping Claude capabilities to Aetherius projects", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("CLD-27", "Official technical references", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("CLD-28", "Overall assessment and priority mechanisms", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
]

VALID_STATUS = {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"}


def validate() -> dict[str, Any]:
    problems: list[str] = []
    layers = {lid for lid, _ in LAYERS}
    ids = [s[0] for s in SECTIONS]
    if len(SECTIONS) != 28 or len(set(ids)) != 28:
        problems.append("expected 28 unique Claude sections")
    if len(LOGICAL_LAYERS) != 10:
        problems.append(f"expected 10 logical layers, got {len(LOGICAL_LAYERS)}")
    if len(MODEL_FAMILIES) != 3:
        problems.append("expected 3 model families")
    if len(PERMISSION_MODES) != 5:
        problems.append("expected 5 permission modes")
    if len(CONFIG_SCOPES) != 5:
        problems.append("expected 5 configuration scopes")
    if len(WORKFORCE_ROLES) != 12:
        problems.append("expected 12 workforce role departments")
    if len(RESEARCH_DOMAINS) != 16:
        problems.append("expected 16 research domains")
    for name, coll in [("applications", APPLICATIONS), ("availability", AVAILABILITY),
                       ("logical layers", LOGICAL_LAYERS), ("model families", MODEL_FAMILIES),
                       ("intelligence functions", INTELLIGENCE_FUNCTIONS), ("chat features", CHAT_FEATURES),
                       ("writing features", WRITING_FEATURES), ("artifact types", ARTIFACT_TYPES),
                       ("artifact mechanisms", ARTIFACT_MECHANISMS), ("code dev", CODE_DEV),
                       ("git mechanisms", GIT_MECHANISMS), ("code interfaces", CODE_INTERFACES),
                       ("cowork file", COWORK_FILE), ("cowork business", COWORK_BUSINESS),
                       ("workforce roles", WORKFORCE_ROLES), ("agent mechanisms", AGENT_MECHANISMS),
                       ("memory functions", MEMORY_FUNCTIONS), ("project knowledge", PROJECT_KNOWLEDGE),
                       ("MCP components", MCP_COMPONENTS), ("MCP categories", MCP_CATEGORIES),
                       ("connectors", CONNECTORS), ("skill mechanisms", SKILL_MECHANISMS),
                       ("skill categories", SKILL_CATEGORIES), ("plugin mechanisms", PLUGIN_MECHANISMS),
                       ("computer use", COMPUTER_USE), ("browser use", BROWSER_USE),
                       ("programmatic tools", PROGRAMMATIC_TOOLS), ("events", EVENTS),
                       ("automation handlers", AUTOMATION_HANDLERS), ("settings account", SETTINGS_ACCOUNT),
                       ("settings appearance", SETTINGS_APPEARANCE), ("settings intelligence", SETTINGS_INTELLIGENCE),
                       ("settings privacy", SETTINGS_PRIVACY), ("settings notifications", SETTINGS_NOTIFICATIONS),
                       ("settings developer", SETTINGS_DEVELOPER), ("config files", CONFIG_FILES),
                       ("config scopes", CONFIG_SCOPES), ("permission modes", PERMISSION_MODES),
                       ("security mechanisms", SECURITY_MECHANISMS), ("API mechanisms", API_MECHANISMS),
                       ("SDKs", SDKS), ("cloud providers", CLOUD_PROVIDERS),
                       ("platform capabilities", PLATFORM_CAPABILITIES), ("infra requirements", INFRA_REQUIREMENTS),
                       ("research domains", RESEARCH_DOMAINS), ("enterprise admin", ENTERPRISE_ADMIN),
                       ("alignment governance", ALIGNMENT_GOVERNANCE), ("lacks vs OS", LACKS_VS_OS),
                       ("advanced intelligence extensions", EXT_ADVANCED_INTELLIGENCE),
                       ("advanced execution extensions", EXT_ADVANCED_EXECUTION),
                       ("interoperability extensions", EXT_INTEROPERABILITY),
                       ("unified personal extensions", EXT_UNIFIED_PERSONAL), ("mapping", MAPPING),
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
    return {"sections": len(SECTIONS), "applications": len(APPLICATIONS), "availability": len(AVAILABILITY),
            "logical_layers": len(LOGICAL_LAYERS), "model_families": len(MODEL_FAMILIES),
            "intelligence_functions": len(INTELLIGENCE_FUNCTIONS), "chat_features": len(CHAT_FEATURES),
            "writing_features": len(WRITING_FEATURES), "artifact_types": len(ARTIFACT_TYPES),
            "artifact_mechanisms": len(ARTIFACT_MECHANISMS), "code_dev": len(CODE_DEV),
            "git_mechanisms": len(GIT_MECHANISMS), "code_interfaces": len(CODE_INTERFACES),
            "cowork_file": len(COWORK_FILE), "cowork_business": len(COWORK_BUSINESS),
            "workforce_roles": len(WORKFORCE_ROLES), "agent_mechanisms": len(AGENT_MECHANISMS),
            "memory_functions": len(MEMORY_FUNCTIONS), "project_knowledge": len(PROJECT_KNOWLEDGE),
            "mcp_components": len(MCP_COMPONENTS), "mcp_categories": len(MCP_CATEGORIES),
            "connectors": len(CONNECTORS), "skill_mechanisms": len(SKILL_MECHANISMS),
            "skill_categories": len(SKILL_CATEGORIES), "plugin_mechanisms": len(PLUGIN_MECHANISMS),
            "computer_use": len(COMPUTER_USE), "browser_use": len(BROWSER_USE),
            "programmatic_tools": len(PROGRAMMATIC_TOOLS), "events": len(EVENTS),
            "automation_handlers": len(AUTOMATION_HANDLERS), "settings_account": len(SETTINGS_ACCOUNT),
            "settings_appearance": len(SETTINGS_APPEARANCE), "settings_intelligence": len(SETTINGS_INTELLIGENCE),
            "settings_privacy": len(SETTINGS_PRIVACY), "settings_notifications": len(SETTINGS_NOTIFICATIONS),
            "settings_developer": len(SETTINGS_DEVELOPER), "config_files": len(CONFIG_FILES),
            "config_scopes": len(CONFIG_SCOPES), "permission_modes": len(PERMISSION_MODES),
            "security_mechanisms": len(SECURITY_MECHANISMS), "api_mechanisms": len(API_MECHANISMS),
            "sdks": len(SDKS), "cloud_providers": len(CLOUD_PROVIDERS),
            "platform_capabilities": len(PLATFORM_CAPABILITIES), "infra_requirements": len(INFRA_REQUIREMENTS),
            "research_domains": len(RESEARCH_DOMAINS), "enterprise_admin": len(ENTERPRISE_ADMIN),
            "alignment_governance": len(ALIGNMENT_GOVERNANCE), "lacks_vs_os": len(LACKS_VS_OS),
            "ext_advanced_intelligence": len(EXT_ADVANCED_INTELLIGENCE),
            "ext_advanced_execution": len(EXT_ADVANCED_EXECUTION),
            "ext_interoperability": len(EXT_INTEROPERABILITY), "ext_unified_personal": len(EXT_UNIFIED_PERSONAL),
            "mapping": len(MAPPING), "resources": len(RESOURCES), "assessment_priorities": len(ASSESSMENT_PRIORITIES),
            "problems": []}


def catalog() -> list[dict[str, Any]]:
    return [{"id": sid, "section": title, "architecture_layer": layer, "namespace": ns, "proposed_owner": owner, "status": status, "implementation_claim": False}
            for sid, title, layer, ns, owner, status in SECTIONS]


def gap_summary() -> dict[str, Any]:
    return {
        "by_status": dict(sorted(Counter(s[5] for s in SECTIONS).items())),
        "reference_only": [s[0] for s in SECTIONS if s[5] == "REFERENCE_BASELINE_ONLY"],
        "partial_local_analogue": [s[0] for s in SECTIONS if s[5] == "PARTIAL_LOCAL_ANALOGUE"],
        "proposed_extension": [s[0] for s in SECTIONS if s[5] == "PROPOSED_EXTENSION"],
        "note": "Reference inventory crosswalk only; not a Claude/Anthropic parity or implementation claim.",
    }


def render_markdown() -> str:
    v = validate()
    md = ["# Claude AI ecosystem reference baseline — Aetherius OS crosswalk", "",
          "**Status:** owner-supplied Claude/Anthropic functional inventory mapped to Aetherius architecture. **No Anthropic parity, proprietary-source audit or implementation completion is claimed.**", "",
          f"Sections: {v['sections']} · Applications: {v['applications']} · Logical layers: {v['logical_layers']} · Model families: {v['model_families']} · Intelligence functions: {v['intelligence_functions']} · Agent mechanisms: {v['agent_mechanisms']} · MCP components: {v['mcp_components']} · Settings developer: {v['settings_developer']}", "",
          "## Section crosswalk", "", "| Ref ID | Claude inventory section | Architecture layer | Namespace | Proposed owner | Status |", "|---|---|---|---|---|---|"]
    for row in catalog():
        md.append(f"| {row['id']} | {row['section']} | `{row['architecture_layer']}` | `{row['namespace']}` | {row['proposed_owner']} | {row['status']} |")
    md += ["", "## Reference inventory families", "",
           f"- Applications: {len(APPLICATIONS)}; availability environments: {len(AVAILABILITY)}; logical architecture layers: {len(LOGICAL_LAYERS)}; model families: {len(MODEL_FAMILIES)}",
           f"- Intelligence functions: {len(INTELLIGENCE_FUNCTIONS)}; chat features: {len(CHAT_FEATURES)}; writing/document features: {len(WRITING_FEATURES)}",
           f"- Artifact types: {len(ARTIFACT_TYPES)}; artifact mechanisms: {len(ARTIFACT_MECHANISMS)}",
           f"- Claude Code development functions: {len(CODE_DEV)}; Git/repository mechanisms: {len(GIT_MECHANISMS)}; interfaces: {len(CODE_INTERFACES)}",
           f"- Cowork file operations: {len(COWORK_FILE)}; business operations: {len(COWORK_BUSINESS)}; specialist department roles: {len(WORKFORCE_ROLES)}",
           f"- Agent mechanisms: {len(AGENT_MECHANISMS)}; memory functions: {len(MEMORY_FUNCTIONS)}; project knowledge: {len(PROJECT_KNOWLEDGE)}",
           f"- MCP components: {len(MCP_COMPONENTS)}; MCP categories: {len(MCP_CATEGORIES)}; connectors: {len(CONNECTORS)}",
           f"- Skill mechanisms: {len(SKILL_MECHANISMS)}; skill categories: {len(SKILL_CATEGORIES)}; plugin mechanisms: {len(PLUGIN_MECHANISMS)}",
           f"- Computer use: {len(COMPUTER_USE)}; browser use: {len(BROWSER_USE)}; programmatic tools: {len(PROGRAMMATIC_TOOLS)}",
           f"- Event hooks: {len(EVENTS)}; automation handlers: {len(AUTOMATION_HANDLERS)}",
           f"- Settings: account {len(SETTINGS_ACCOUNT)}, appearance {len(SETTINGS_APPEARANCE)}, intelligence {len(SETTINGS_INTELLIGENCE)}, privacy {len(SETTINGS_PRIVACY)}, notifications {len(SETTINGS_NOTIFICATIONS)}, developer {len(SETTINGS_DEVELOPER)}",
           f"- Config files/paths: {len(CONFIG_FILES)}; scopes: {len(CONFIG_SCOPES)}; permission modes: {len(PERMISSION_MODES)}; security mechanisms: {len(SECURITY_MECHANISMS)}",
           f"- API mechanisms: {len(API_MECHANISMS)}; SDKs: {len(SDKS)}; cloud providers: {len(CLOUD_PROVIDERS)}",
           f"- Platform capabilities: {len(PLATFORM_CAPABILITIES)}; infrastructure requirements: {len(INFRA_REQUIREMENTS)}; research domains: {len(RESEARCH_DOMAINS)}",
           f"- Enterprise administration: {len(ENTERPRISE_ADMIN)}; alignment/governance: {len(ALIGNMENT_GOVERNANCE)}; OS gaps: {len(LACKS_VS_OS)}",
           f"- Proposed extensions: intelligence {len(EXT_ADVANCED_INTELLIGENCE)}, execution {len(EXT_ADVANCED_EXECUTION)}, interoperability {len(EXT_INTEROPERABILITY)}, unified personal {len(EXT_UNIFIED_PERSONAL)}; mappings: {len(MAPPING)}; resources: {len(RESOURCES)}; priorities: {len(ASSESSMENT_PRIORITIES)}", "",
           "## Model families", "", ", ".join(MODEL_FAMILIES), "",
           "## Permission modes", "", ", ".join(PERMISSION_MODES), "",
           "## Configuration scopes", "", ", ".join(CONFIG_SCOPES), "",
           "## Dreams and memory consolidation", "", DREAMS_NOTE, "",
           "## Proposed advanced intelligence extensions", "", ", ".join(EXT_ADVANCED_INTELLIGENCE), "",
           "## Proposed advanced execution extensions", "", ", ".join(EXT_ADVANCED_EXECUTION), "",
           "## Proposed interoperability extensions", "", ", ".join(EXT_INTEROPERABILITY), "",
           "## Proposed unified personal computing extensions", "", ", ".join(EXT_UNIFIED_PERSONAL), "",
           "## Official technical references", "", ", ".join(RESOURCES), "",
           "## Mapping Claude capabilities to Aetherius projects (proposed)", "", "| Claude reference | Aetherius project |", "|---|---|"]
    for a, b in MAPPING:
        md.append(f"| {a} | {b} |")
    md += ["", "## Explicit limitations", "",
           "- Claude is an AI-native application/agent ecosystem, not a bootable OS with its own kernel, drivers or hardware management.",
           "- Logical architecture, underlying infrastructure requirements and Aetherius extensions are reference/proposed models, not Anthropic internal blueprints or confirmed implementations.",
           "- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (AI registry/protocols, communication/mesh sim, hybrid memory/knowledge, governance and security tooling, dev workspace) — not Claude parity.",
           "- Last four platform categories are integration possibilities, not dedicated Claude editions; Claude does not provide local general model training as an OS function.",
           "- File checkpoints are not universal rollback; external consequences require separate transactional/approval controls.",
           "- All sections remain L0 reference items until implemented/tested/independently verified; seeding as L0 blocks release.",
           "- Mappings, extensions and REF IDs are proposed references, not replacements for existing canonical IDs; 620/620 registry unchanged."]
    return "\n".join(md) + "\n"


__all__ = [name for name in globals() if name.isupper()] + ["validate", "catalog", "gap_summary", "render_markdown"]
