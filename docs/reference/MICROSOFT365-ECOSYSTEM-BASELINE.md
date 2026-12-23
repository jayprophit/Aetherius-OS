# Microsoft 365 / Office ecosystem reference baseline — Aetherius OS crosswalk

**Status:** owner-supplied Microsoft 365 inventory mapped to Aetherius architecture. **No Microsoft parity, internal-service audit or implementation completion is claimed.**

Sections: 41 · Apps/services: 120 · Architectural layers: 8 · EXT proposals: 40 · Shared engines: 12 · Registry fields: 22

## Section crosswalk

| Ref ID | Microsoft 365 inventory section | Architecture layer | Namespace | Proposed owner | Status |
|---|---|---|---|---|---|
| M365-01 | Microsoft 365 architectural layers | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-02 | Master application inventory (120 applications/services) | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-03 | Cross-platform application availability | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-04 | Microsoft 365 Copilot unified workspace | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-05 | Microsoft Word document architecture | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-06 | Microsoft Excel spreadsheet/computational architecture | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-07 | Microsoft PowerPoint presentation architecture | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-08 | Microsoft OneNote knowledge management | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-09 | Microsoft Outlook and Exchange | `networking_and_distributed_computing` | `NET` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-10 | Microsoft Access database architecture | `data_and_storage` | `DATA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-11 | Microsoft Visio engineering/diagram architecture | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-12 | Publishing, graphic design and media | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-13 | Microsoft Teams communication architecture | `networking_and_distributed_computing` | `NET` | Agent-Bridge | PARTIAL_LOCAL_ANALOGUE |
| M365-14 | Microsoft OneDrive file system/cloud storage | `data_and_storage` | `DATA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-15 | Microsoft SharePoint enterprise information architecture | `data_and_storage` | `DATA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-16 | Microsoft Loop modular workspace architecture | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-17 | Microsoft Planner, Project and To Do | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-18 | Microsoft Forms, Lists, Bookings and Places | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-19 | Microsoft Copilot artificial intelligence architecture | `aetherius_one_ai_intelligence` | `AI` | Aetherius-One | PARTIAL_LOCAL_ANALOGUE |
| M365-20 | Power Platform development and automation | `development_environment` | `IDE` | IDE-Workspace | PARTIAL_LOCAL_ANALOGUE |
| M365-21 | Power BI and Microsoft Fabric | `data_and_storage` | `DATA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-22 | Microsoft Viva employee/organisational architecture | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-23 | Education and e-learning architecture | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-24 | Microsoft 365 settings and configuration architecture | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-25 | Microsoft 365 administrative control plane | `security_privacy_sovereignty` | `GOV` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-26 | Microsoft Entra identity architecture | `security_privacy_sovereignty` | `SEC` | Agent-Bridge | PARTIAL_LOCAL_ANALOGUE |
| M365-27 | Microsoft Defender security architecture | `security_privacy_sovereignty` | `SEC` | Agent-Bridge | PARTIAL_LOCAL_ANALOGUE |
| M365-28 | Microsoft Purview compliance/data governance | `security_privacy_sovereignty` | `GOV` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-29 | Microsoft Intune device management architecture | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-30 | Developer architecture, APIs and SDKs | `development_environment` | `IDE` | IDE-Workspace | PARTIAL_LOCAL_ANALOGUE |
| M365-31 | Cloud and distributed computing architecture | `networking_and_distributed_computing` | `DIST` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-32 | Real-time collaboration mechanisms | `networking_and_distributed_computing` | `DIST` | Aetherius-OS | PARTIAL_LOCAL_ANALOGUE |
| M365-33 | File interoperability and document standards | `data_and_storage` | `DATA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-34 | Adjacent Microsoft enterprise platforms | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-35 | Historical and discontinued technologies | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-36 | Capabilities Microsoft 365 does not comprehensively cover (EXT-001–040) | `system_services` | `INF` | Aetherius-OS | PROPOSED_EXTENSION |
| M365-37 | Recommended Aetherius OS integration architecture | `system_services` | `SYS` | Aetherius-OS | PROPOSED_EXTENSION |
| M365-38 | Suggested common technology stack | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| M365-39 | Engineering requirements registry | `system_services` | `SYS` | Aetherius-OS | PROPOSED_EXTENSION |
| M365-40 | Official Microsoft research references | `development_environment` | `QA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| M365-41 | Overall inventory summary | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |

## Reference inventory families

- Apps total: 120 (core 17, comm 21, AI 12, Power 14, employee/edu 18, security/admin 21, dev/support 17); availability rows: 29
- Copilot workspace launcher: 15; content management: 19
- Word creation/objects/research/review/intelligence/automation: 27/18/19/16/16/12
- Excel engine/functions/analysis/visuals/data/automation: 19/19/21/23/20/13
- PowerPoint creation/media/animation/delivery/AI: 16/16/11/15/9; OneNote features: 35
- Outlook email/calendar/contacts: 34/21/12; Exchange infra: 24; Access: 31; Visio: 32
- Publishing/media entries: 7; Teams messaging/voice-video/telephony/workspaces/events: 23/24/17/16/14
- OneDrive: 39; SharePoint intranet/docs/automation: 16/17/16; Loop: 25
- To Do/Planner: 13/25; Forms/Lists/Bookings/Places/Approvals/Shifts: 9/10/7/5/5/6
- Copilot interaction/app-AI/agent-dev/data-security: 17/12/23/17
- Power Apps/Automate/Pages/Dataverse: 21/27/18/21; Fabric components/mechanisms: 12/6; Viva modules: 8; education: 35
- Settings: account 21, appearance 21, language 17, document 22, accessibility 19, notifications 17, mobile 21
- Admin portals: 14; org management: 24; app deployment: 17; Entra: 40; Defender endpoint/email/ops: 15/13/15
- Purview: 29; Intune environments/mechanisms: 11/33; Graph APIs: 28; languages: 18; extensions: 21
- Cloud infra: 35; realtime collaboration: 26; file standards: 25; adjacent platforms: 21; historical: 30; EXT proposals: 40; shared engines: 12; tech stack candidates: 30; registry fields: 22; resources: 12

## Key limitation notes

- Apps IDs: MS365-001–120 are provisional inventory IDs, not official Microsoft identifiers.
- Availability: Platform-level guide, not verified feature parity for every device/OS/subscription.
- Excel Python: Python in Excel is managed/cloud-backed, not an unrestricted local Python environment.
- Publisher: Publisher included for historical architecture completeness, not recommended foundation.
- Loop: Shared content object can appear in multiple applications without each maintaining an independent copy.
- Mobile settings: Some settings are controlled by host OS rather than Microsoft 365 directly.
- Collaboration: For Aetherius OS evaluate operational transformation, CRDTs and event-sourced document models rather than assuming Microsoft internals.

## Master application inventory

- MS365-001 Microsoft 365 Copilot app
- MS365-002 Word
- MS365-003 Excel
- MS365-004 PowerPoint
- MS365-005 OneNote
- MS365-006 Outlook
- MS365-007 Access
- MS365-008 Publisher
- MS365-009 Visio
- MS365-010 Sway
- MS365-011 Microsoft Editor
- MS365-012 Microsoft Forms
- MS365-013 Microsoft Lists
- MS365-014 Microsoft Loop
- MS365-015 Microsoft Whiteboard
- MS365-016 Microsoft Designer
- MS365-017 Clipchamp
- MS365-018 Microsoft Teams
- MS365-019 Exchange Online
- MS365-020 SharePoint Online
- MS365-021 OneDrive
- MS365-022 OneDrive for Business
- MS365-023 Microsoft Stream
- MS365-024 Microsoft 365 Groups
- MS365-025 Microsoft Bookings
- MS365-026 Microsoft Places
- MS365-027 Microsoft To Do
- MS365-028 Microsoft Planner
- MS365-029 Microsoft Project
- MS365-030 Microsoft Search
- MS365-031 Microsoft People
- MS365-032 Microsoft Calendar
- MS365-033 Microsoft Teams Phone
- MS365-034 Microsoft Teams Rooms
- MS365-035 Microsoft Teams Shifts
- MS365-036 Microsoft Teams Approvals
- MS365-037 Microsoft Teams Webinars
- MS365-038 Microsoft Teams Town Hall
- MS365-039 Microsoft 365 Copilot
- MS365-040 Copilot Chat
- MS365-041 Copilot Studio
- MS365-042 Copilot Pages
- MS365-043 Copilot Notebooks
- MS365-044 Copilot Agents
- MS365-045 Agent Builder
- MS365-046 Copilot Dashboard
- MS365-047 Security Copilot
- MS365-048 Researcher
- MS365-049 Analyst
- MS365-050 People Skills
- MS365-051 Power Apps
- MS365-052 Power Automate
- MS365-053 Power Automate Desktop
- MS365-054 Power BI
- MS365-055 Power BI Desktop
- MS365-056 Power Pages
- MS365-057 Microsoft Dataverse
- MS365-058 AI Builder
- MS365-059 Power Query
- MS365-060 Power Pivot
- MS365-061 Microsoft Fabric
- MS365-062 OneLake
- MS365-063 Dataflows
- MS365-064 On-premises Data Gateway
- MS365-065 Viva Connections
- MS365-066 Viva Engage
- MS365-067 Viva Insights
- MS365-068 Viva Learning
- MS365-069 Viva Amplify
- MS365-070 Viva Pulse
- MS365-071 Viva Glint
- MS365-072 OneNote Class Notebook
- MS365-073 OneNote Staff Notebook
- MS365-074 Teams for Education
- MS365-075 Microsoft Learning Accelerators
- MS365-076 Reading Progress
- MS365-077 Reading Coach
- MS365-078 Speaker Coach
- MS365-079 Search Coach
- MS365-080 School Data Sync
- MS365-081 Education Insights
- MS365-082 Microsoft Reflect
- MS365-083 Microsoft Entra ID
- MS365-084 Microsoft Entra ID Governance
- MS365-085 Microsoft Entra External ID
- MS365-086 Microsoft Authenticator
- MS365-087 Microsoft Defender
- MS365-088 Defender for Endpoint
- MS365-089 Defender for Office 365
- MS365-090 Defender for Identity
- MS365-091 Defender for Cloud Apps
- MS365-092 Defender XDR
- MS365-093 Microsoft Purview
- MS365-094 Microsoft Intune
- MS365-095 Intune Company Portal
- MS365-096 Intune Remote Help
- MS365-097 Microsoft 365 Backup
- MS365-098 Microsoft 365 Archive
- MS365-099 Microsoft 365 Admin Center
- MS365-100 Microsoft 365 Apps Admin Center
- MS365-101 Microsoft Priva
- MS365-102 Microsoft Secure Score
- MS365-103 Microsoft Sentinel
- MS365-104 Microsoft Graph
- MS365-105 Microsoft Graph Explorer
- MS365-106 Microsoft Graph PowerShell
- MS365-107 SharePoint Framework
- MS365-108 Office Add-ins
- MS365-109 Microsoft AppSource
- MS365-110 Office Scripts
- MS365-111 Visual Basic for Applications
- MS365-112 Office JavaScript API
- MS365-113 Microsoft 365 Agents SDK
- MS365-114 Microsoft 365 Agents Toolkit
- MS365-115 Microsoft FastTrack
- MS365-116 Windows 365
- MS365-117 Windows App
- MS365-118 Azure Virtual Desktop
- MS365-119 Universal Print
- MS365-120 Microsoft Family Safety

## Proposed integration architecture shared engines

Document engine, Calculation engine, Rendering engine, Database engine, Workflow engine, Search engine, Collaboration engine, Media engine, Permission engine, Synchronisation engine, Plugin runtime, Notification engine

## EXT-001–040 proposed capabilities beyond Microsoft 365

- EXT-001 Universal document engine
- EXT-002 Local-first productivity
- EXT-003 Universal AI orchestration
- EXT-004 Personal knowledge graph
- EXT-005 Scientific computing
- EXT-006 CAD/CAM/CAE
- EXT-007 Electronic design
- EXT-008 Software development
- EXT-009 Mathematical workspace
- EXT-010 Advanced publishing
- EXT-011 Professional media production
- EXT-012 3D design
- EXT-013 Game development
- EXT-014 Robotics
- EXT-015 IoT management
- EXT-016 Digital twins
- EXT-017 Personal finance
- EXT-018 Financial markets
- EXT-019 E-commerce
- EXT-020 Digital marketplace
- EXT-021 Recruitment
- EXT-022 Social networking
- EXT-023 E-learning
- EXT-024 Research management
- EXT-025 Patent management
- EXT-026 Decentralised communications
- EXT-027 Blockchain infrastructure
- EXT-028 Spatial computing
- EXT-029 Digital identity
- EXT-030 Personal data sovereignty
- EXT-031 Cross-device computing
- EXT-032 Universal file conversion
- EXT-033 Agent marketplace
- EXT-034 Autonomous engineering
- EXT-035 Sustainability management
- EXT-036 Quantum computing interface
- EXT-037 Ternary computing research
- EXT-038 Universal workflow engine
- EXT-039 Personal digital assistant
- EXT-040 Independent verification

## Suggested common technology stack (candidates for evaluation)

- ProseMirror / Tiptap / Lexical
- LibreOffice / ONLYOFFICE
- HyperFormula / custom computational engine
- Yjs / Automerge
- NumPy / SciPy / SymPy
- DuckDB / Apache Arrow / Polars
- SQLite
- PostgreSQL
- S3-compatible storage
- OpenSearch / Tantivy / Meilisearch
- pgvector / Qdrant
- RDF / graph databases
- Pandoc / LibreOffice conversion services
- PDF.js / PDFium
- FFmpeg
- Skia / SVG
- WebGPU / Vulkan / Metal / Direct3D
- WebRTC / SIP / Matrix
- Nostr / ActivityPub
- OpenID Connect / OAuth 2.0 / WebAuthn
- Temporal / Node-RED / custom workflow engine
- REST / GraphQL / gRPC
- MCP / A2A / provider adapters
- llama.cpp / ONNX Runtime
- WebAssembly / WASI / OS-native isolation
- OpenTelemetry / Prometheus
- Rust / Qt / Flutter / Tauri / native interfaces
- TypeScript / React / PWA technologies
- KVM / QEMU / platform-native hypervisors
- WAI-ARIA / WCAG / native accessibility APIs

## Engineering requirements registry fields

Requirement ID, Parent ID, Application, Feature, Function, Mechanism, Configuration, Dependencies, Platform support, Offline support, Security requirements, Privacy requirements, Accessibility requirements, Interoperability, Implementation status, Test status, Evidence, Independent verification, Known limitations, Version, Provenance, Acceptance criteria

## Explicit limitations

- Microsoft 365 is an integrated productivity/enterprise cloud ecosystem, not an OS; no Microsoft parity or internal-service audit is claimed.
- Inventory includes adjacent products and historical technologies; individual lifecycle, licence and subscription availability require verification.
- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (AI registry/protocols, communication/mesh sim, agent approval/automation sim, governance/security tooling, resource fabric, IDE workspace) — not productivity suite parity.
- Tech stack candidates are evaluation options, not final architecture decisions or implemented components.
- EXT-001–040, MS365 IDs, shared engines and integration architecture are provisional/proposed references, not canonical IDs or existing features.
- Real-time collaboration implementation algorithms are not assumed; evaluate OT/CRDT/event sourcing independently.
- All 41 sections remain L0 reference items until implemented/tested/independently verified; L0 seeding blocks release; 620/620 registry unchanged.

## Official references

Microsoft 365 application catalogue, Microsoft 365 platform overview, Microsoft 365 service descriptions, Microsoft 365 suite features, Microsoft Graph developer documentation, Power Platform technical documentation, Microsoft Fabric analytics documentation, Microsoft Entra identity documentation, Microsoft Intune device management documentation, Microsoft Purview governance documentation, Office Add-ins extension development, Microsoft 365 administration portal
