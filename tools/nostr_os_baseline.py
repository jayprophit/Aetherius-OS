"""Nostr OS / decentralised protocol ecosystem reference baseline.

Owner-supplied Nostr applications, NIPs, relay, identity, storage, settings,
AI/agent, developer, network, governance and integration inventory.
Reference only; no Nostr deployment, security certification or implementation
claim beyond existing local prototypes noted by status.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

from tools.architecture_registry import NAMESPACE_LAYERS, LAYERS

def _lines(text: str) -> list[str]:
    return [line.strip() for line in text.strip().splitlines() if line.strip()]

ECOSYSTEM_STATS = _lines("""
Indexed projects: approximately 930
Directory categories: 43
Application clients: 289
Tools and utilities: 184
Relays: 91
Server implementations: 85
Developer libraries: 79
Wallet Connect integrations: 27
Browser signing extensions: 24
Offline signers: 22
Data vending machines: 21
Identity services: 20
""")
ECOSYSTEM_NOTE = "Some projects appear in multiple categories; 930 indexed projects are not 930 independently verified OS requirements."

ARCH_LAYERS = _lines("""
L15 User applications
L14 Artificial intelligence
L13 Desktop and mobile environments
L12 Application ecosystem
L11 Economic infrastructure
L10 Decentralised services
L09 Identity and trust
L08 Nostr protocol engine
L07 Relay infrastructure
L06 Data and storage
L05 Networking
L04 Security and isolation
L03 System runtime
L02 Operating-system kernel
L01 Hardware and firmware
""")
ARCH_NOTE = "Nostr primarily supplies distributed protocol/service layers; kernel/drivers/process management/graphical environment come from a host OS or separate development."

ENVIRONMENTS = _lines("""
Desktop
Laptop
Tablet
Mobile
Web
Bare metal
Virtual machine
Containers
Servers
Smart TV
Smartwatch
Smart glasses
Automotive
IoT
Robotics
Edge computing
Quantum computing
Ternary computing
""")
ENVIRONMENT_NOTE = "Later environments are architectural integration targets, not evidence of mature native Nostr OS editions."

SOCIAL_CLIENTS = _lines("""
Primal
Damus
Amethyst
Nostur
Nostrmo
Nostria
Iris
Snort
Coracle
noStrudel
Jumble
Ditto
YakiHonne
Notedeck
Lume
Member
Vega
Avestruz
Agora
Phoenix
Olas
Memestr
AllSocial.me
""")
SOCIAL_NOTE = "Availability/features differ by version; clients documented in ecosystem directories."

MESSAGING_APPS = _lines("""
0xChat
Pika
Marmota
Vector
VaultChat
Alpha Messenger
Blowater
Flotilla
Nostros
NoSpeak
Chachi
Bitchat
Hivetalk
Corny Chat
Nostr Nests
""")
MESSAGING_REQUIREMENTS = _lines("""
Private and public messaging
End-to-end encrypted conversations
Group chats and channels
Voice messages and transcription
VoIP and video calling
Screen sharing and conferencing
File transfers and attachments
Contact synchronisation
Offline message queues
Bluetooth and local mesh communication
Scheduled and disappearing messages
Translation and accessibility
Message search/filtering/archiving
Spam prevention and abuse reporting
Optional email/SMS/Matrix/XMPP/SIP bridges
Emergency communication with network availability checks
""")

PUBLISHING_APPS = _lines("""
Habla
Blogstack
Blogo
YakiHonne
Pareto
Alexandria
Npub.pro
Highlighter
Listr
Lookmarks
Pinja
Docstr
Paz
Quotestr
""")
PUBLISHING_REQUIREMENTS = _lines("""
eBook creation
PDF management
Digital libraries
Encyclopaedias
Research notebooks
Citations
Academic publishing
Personal knowledge graphs
RSS aggregation
Version-controlled documentation
""")

MEDIA_APPS = _lines("""
Zap.stream
Divine
Flare
Unfiltered
Wavlake
Stemstr
Nostr Nests
Corny Chat
Hivetalk
Blobbbi / Blobbi
Nostr.build
""")
MEDIA_EXTENSIONS = _lines("""
Video editing
Audio recording
Music production
Digital asset management
Photography
Animation
Podcasting
Media casting
Subtitles
Streaming servers
Content licensing
Games and game streaming
VR
AR
""")

COMMERCE_APPS = _lines("""
Plebeian Market
Shopstr
Mostro
RoboSats
P2P.band
Zapstore
Alby
Minibits
Cashu
Fedimint
Primal Wallet
Zeus
Bold Bitcoin Wallet
""")
COMMERCE_REQUIREMENTS = _lines("""
Marketplace
Store builder
Shopping cart
Inventory manager
Payment centre
Escrow manager
Subscription manager
Auction platform
Digital goods store
Booking platform
Logistics manager
Accounting
Business dashboard
Freelance marketplace
Job search
Crowdfunding
Donations
Reputation manager
Consumer protection
""")
COMMERCE_NOTE = "Nostr can publish/exchange commercial information but does not independently guarantee settlement, escrow, consumer protection or legal compliance."

LIFESTYLE_APPS = _lines("""
Flockstr
Evento
Meetstr
Comingle
Marco
Mapstr
Earthly
Bikel
Zap.cooking
Votestr
Formstr
Badges Page
""")
LIFESTYLE_EXTENSIONS = _lines("""
Personal calendars
Task managers
Reminders
Fitness tracking
Navigation
Travel planning
Smart-home controls
Environmental monitoring
Healthcare records
Community services
""")
LIFESTYLE_PRIVACY_NOTE = "Sensitive information such as health records and precise location must not be published as ordinary public Nostr events."

DEV_APPS = _lines("""
Zapstore
Spring
NostrNet
njump
Nstart
Gittr
GitRepublic
ngit
Bugstr
Algia
TUIstr
Nostr Console
Nak
Nostr CLI
Nostr.watch
Relay.tools
Dtan
Verdana
""")
DEV_APPS_NOTE = "Foundations for decentralised development, but not a complete IDE/package manager/secure supply chain."

PROTOCOL_ENGINE = _lines("""
Event creation
Event hashing
Digital signatures
Signature verification
Public-key identity
Private-key signing
Event kinds
Event tags
Timestamps
Event validation
Subscriptions
Filters
Relay discovery
Relay authentication
Event broadcasting
Deduplication
Replaceable events
Addressable events
Ephemeral events
Deletion requests
Expiration
Reconnection
Retry queues
Rate limiting
Local caching
Synchronisation
Capability discovery
Event indexing
Schema validation
""")
EVENT_STRUCTURE_NOTE = "Illustrative event structure with id/pubkey/created_at/kind/tags/content/sig; not a valid signed event."

NIPS = _lines("""
NIP-01 Core protocol
NIP-02 Following accounts
NIP-05 DNS-associated identities
NIP-07 Browser signing interface
NIP-09 Deletion requests
NIP-10 Notes and conversation threads
NIP-11 Relay information
NIP-13 Proof of work
NIP-14 Message subjects
NIP-17 Private messaging
NIP-18 Reposting
NIP-19 Bech32 identifiers
NIP-21 Nostr URI handling
NIP-22 Comments
NIP-23 Long-form publishing
NIP-24 Extended metadata
NIP-25 Reactions
NIP-27 Content references
NIP-29 Relay-managed groups
NIP-30 Custom emojis
NIP-32 Labelling
NIP-34 Git collaboration
NIP-35 Torrent information
NIP-36 Sensitive-content identification
NIP-37 Draft management
NIP-38 User status
NIP-39 External account associations
NIP-40 Expiration
NIP-42 Relay authentication
NIP-43 Relay access requests
NIP-44 Payload encryption
NIP-45 Result counting
NIP-46 Remote signing
NIP-47 Wallet connectivity
NIP-48 Bridged content
NIP-49 Encrypted private keys
NIP-50 Search
NIP-51 Collections and lists
NIP-52 Calendar information
NIP-53 Live broadcasts and spaces
NIP-54 Wikis
NIP-55 Android signing
NIP-56 Reporting
NIP-57 Lightning tips
NIP-58 Badges
NIP-59 Gift-wrapped events
NIP-5A Static website publishing
NIP-60 Cashu wallet integration
NIP-61 Ecash tipping
NIP-62 Requests to vanish
NIP-64 Chess
NIP-65 Relay preferences
NIP-66 Relay availability monitoring
NIP-67 Subscription completeness hints
NIP-68 Image-oriented feeds
NIP-69 Peer-to-peer orders
NIP-70 Protected events
NIP-71 Video
NIP-73 External content identifiers
NIP-75 Funding goals
NIP-77 Efficient event reconciliation
NIP-78 Application-specific information
NIP-7D Forums
NIP-82 Software application information
NIP-84 Highlights
NIP-85 Trusted assertions
NIP-86 Relay administration
NIP-87 Ecash service discovery
NIP-88 Polling
NIP-89 Application discovery and handlers
NIP-92 Media metadata
NIP-94 File metadata
NIP-98 HTTP authentication
NIP-99 Classified advertisements
NIP-A0 Voice messages
NIP-A3 Payment destinations
NIP-A4 Public messages
NIP-B0 Bookmarks
NIP-B7 Blossom integration
NIP-C0 Code snippets
NIP-C7 Chats
NIP-CC Geocaching
NIP-CD Slash commands
NIP-F4 Podcasts
""")
LEGACY_NIPS = _lines("""
NIP-03 Timestamp attestations -> review security limitations
NIP-04 Encrypted messaging -> NIP-17
NIP-06 Mnemonic key derivation -> secure key management
NIP-08 Mentions -> NIP-27
NIP-15 Marketplaces -> NIP-99 and additional commerce standards
NIP-26 Delegated signing -> scoped signing services
NIP-28 Public chat -> NIP-29
NIP-31 Unknown event handling -> extensible event processing
NIP-72 Moderated communities -> NIP-29
NIP-90 Data vending machines -> use-case-specific standards
NIP-96 File storage -> Blossom
NIP-BE Bluetooth communication -> reviewed mesh implementations
NIP-EE MLS messaging -> Marmot protocol
""")
NIP_NOTE = "NIPs define optional interoperable features; some older specs are superseded. OS should support version negotiation and interoperability registry, not hardcode every NIP in kernel."

RELAY_TOOLS = _lines("""
strfry
nostr-rs-relay
nostream
Khatru
Pyramid
Haven
Citrine
Blastr
Nosflare
Nostr.watch
Relay.tools
Primal caching service
""")
RELAY_SERVICES = _lines("""
Local relay
Personal relay
Public relay
Private relay
Enterprise relay
Community relay
Paid relay
Temporary relay
Archive relay
Search relay
Media relay
AI relay
Edge relay
Relay clustering
Relay federation
Relay monitoring
Relay replication
Relay migration
Relay backup
Relay moderation
""")

SIGNING_TOOLS = _lines("""
Alby extension
nos2x
Flamingo
Amber
nsec.app
nsecBunker
Nstart
NIP-05 services
""")
IDENTITY_FUNCTIONS = _lines("""
Identity creation
Identity import
Multiple identities
Identity switching
Public identity
Private identity
Identity aliases
Identity verification
Hardware signing
Remote signing
Biometric authorisation
Key encryption
Key backup
Key recovery
Key rotation
Multi-device signing
Threshold signing
Permission scopes
Session management
Audit trails
Organisation identity
Child accounts
Agent identities
""")
IDENTITY_NOTE = "Nostr does not natively provide universal account recovery or seamless identity rotation; losing/exposing a private key can be serious and irreversible."

SECURITY_LAYERS = _lines("""
Cryptographic engine (SHA-256/secp256k1/Schnorr)
Encryption engine (NIP-44 and supported standards)
Group encryption (MLS/Marmot)
Secure vault
Hardware security (TPM/Secure Enclave/hardware tokens)
Secure boot
Application sandbox
Network firewall
Intrusion detection
Malware protection
Security monitoring
Certificate manager
VPN manager
Tor integration
Metadata protection
Anti-spam engine
Content safety
Supply-chain security
Vulnerability scanner
Secret scanner
Security updates
Incident response
Forensics
Zero-trust architecture
Post-quantum research
""")
SECURITY_NOTE = "Nostr secp256k1 identities are not quantum-resistant; post-quantum security requires additional protocol development."

STORAGE_TECH = _lines("""
Blossom
Nostr.build
Nostr event storage
SQLite
LMDB
PostgreSQL
RocksDB
IndexedDB
IPFS
BitTorrent
CRDTs
Vector databases
Graph databases
Object storage
Encrypted filesystem
""")
FILE_FUNCTIONS = _lines("""
File operations
Directory management
Metadata
File search
Version history
Sharing
Encryption
Deduplication
Synchronisation
Offline access
Backups
Recovery
Compression
Mounting
Media management
Permissions
Data portability
Retention
""")
STORAGE_NOTE = "Nostr events are not a substitute for conventional filesystems; large files normally stored externally with signed references and encryption."

SETTINGS_PANELS = _lines("""
General
Accounts
Appearance
Desktop
Display
Audio
Accessibility
Keyboard
Mouse and touchpad
Touchscreen
Stylus
Network
Bluetooth
VPN
Proxy
DNS
Privacy
Security
Notifications
Applications
Storage
Battery
Performance
Updates
Backup
Recovery
Developer
Devices
Printing
Location
Family
Enterprise
AI
Payments
Blockchain
Nostr
""")
NOSTR_SETTINGS = _lines("""
Identity
Signing
Relays
Relay routing
Relay selection
Relay trust
Relay authentication
Relay limits
Relay costs
Event handling
Event expiration
Event synchronisation
Offline mode
Storage
Encryption
Messaging
Groups
Feed management
Content moderation
Search
Media
Blossom
Wallet
Zaps
Application handlers
Protocol extensions
Bridges
AI agents
Reputation
Diagnostics
Export
Recovery
""")
CONFIG_EXAMPLE_NOTE = "YAML configuration example in source inventory is a proposed Aetherius-compatible format, not an official Nostr OS standard. It includes nostr, identity, relays, security, messaging, storage, payments, ai, privacy and synchronisation sections."

DESKTOP_UTILITIES = _lines("""
Desktop shell
Window management
System monitoring
File management
Administration
Terminal
Search
Notifications
Input
Capture
Maintenance
Recovery
Virtualisation
Remote access
Accessibility
Personal utilities
Device connectivity
""")
OFFICE_SUITE = _lines("""
Word processor
Spreadsheet
Presentation editor
Database manager
Notes
Whiteboard
Mind mapping
Project manager
Task manager
Calendar
Email client
PDF editor
Forms
Diagram editor
Document scanner
Digital signatures
Translation
Knowledge base
Collaboration
Automation
""")
ELEARNING_SUITE = _lines("""
Learning management system
Virtual classroom
AI tutor
Course marketplace
Digital library
Examination system
Flashcards
Language learning
Mathematics laboratory
Physics laboratory
Chemistry laboratory
Biology laboratory
Engineering laboratory
Coding academy
Research platform
Certification manager
Progress tracker
Student portfolio
Teacher dashboard
Parent dashboard
Accessibility tutor
""")
ENGINEERING_DOMAINS = _lines("""
Mechanical engineering
Civil engineering
Architecture
Electronics
Robotics
Manufacturing
Materials science
Physics
Chemistry
Biology
Astronomy
Geography
Mathematics
Quantum computing
Ternary computing
Energy
Environmental science
Graphic design
Photography
Video production
Animation
Music
Game development
AR/VR
Digital twins
Scientific publishing
""")

AI_SUITE = _lines("""
AI assistant
AI operating-system assistant
Agent manager
Multi-agent orchestrator
Model manager
Model marketplace
Distributed inference
Distributed training
AI research assistant
AI developer
AI scientist
AI engineer
AI designer
AI tutor
AI translator
AI accessibility assistant
AI business assistant
AI cybersecurity assistant
AI personal assistant
AI memory manager
AI knowledge graph
AI automation studio
AI evaluation laboratory
AI safety controller
AI resource manager
AI provenance manager
AI robotics controller
AI communications manager
""")
AI_PLATFORM_NOTE = "Official NIP repo now marks generic NIP-90 approach as unrecommended, favouring narrower per-use-case standards; new AI infrastructure should account for this."
AGENT_ARCH = _lines("""
Genesis (Identity/Cognition/Memory/Reasoning)
Aetherius ONE (Agent orchestration and intelligence services)
Agent Bridge (Permissions/Authorisation/Secure execution)
Nostr communication layer (Signed messages/Discovery/Encrypted requests and results)
Local AI agents
Remote AI workers
External services
""")
AGENT_REQUIREMENTS = _lines("""
Restricted identity per agent
Capability manifest
Signing permissions
Task identifiers
Resource budget
Execution boundaries
Audit history
Revocation mechanism
""")
AGENT_SIGNATURE_NOTE = "A valid Nostr signature proves a key signed an event; it does not prove AI statement truth or authorisation of a remote worker to execute a task."

LANGUAGES = _lines("""
Rust (rust-nostr/Nostr SDK)
JavaScript (nostr-tools)
TypeScript (NDK/Applesauce)
Go (go-nostr/Khatru)
Python (pynostr/nostr-sdk bindings)
Kotlin (Quartz/Android libraries)
Swift (Nostr-compatible Swift libraries)
Dart (Nostr Dart libraries)
C/C++
C#
WebAssembly
""")
DEV_TOOLKIT = _lines("""
IDE
Terminal
Compiler
Interpreter
Debugger
Version control
Package manager
Build system
CI/CD
API development
Protocol development
Event inspector
Event simulator
Relay simulator
Network analyser
Database explorer
SDK manager
Emulator
Test framework
Fuzz testing
Security testing
Performance profiler
Documentation
Extension development
App packaging
Software provenance
Licence manager
""")

NETWORK_TECH = _lines("""
TCP/IP
WebSocket
HTTP/HTTPS
TLS
WebRTC
QUIC
Bluetooth LE
Wi-Fi Direct
Mesh networking
Tor
I2P
VPN
libp2p
IPFS
ActivityPub
AT Protocol
Matrix
XMPP
SMTP/IMAP
SIP
MQTT
CoAP
Matter
Zigbee
Thread
LoRaWAN
MCP
A2A
Bitcoin
Lightning
Cashu
Fedimint
OpenID Connect
OAuth
WebAuthn
""")
NETWORK_NOTE = "External integrations use dedicated adapters; not all are native Nostr features."

EMERGING_FEATURES = _lines("""
Personal data sovereignty vault
Decentralised application runtime
Universal identity layer
Personal cloud
Decentralised desktop synchronisation
Portable application state
Distributed computing marketplace
Decentralised AI orchestration
Distributed scientific research
Research provenance ledger
Decentralised digital twins
Distributed simulation network
Smart-contract adapters
Verifiable credentials
Zero-knowledge identity
Privacy-preserving analytics
Federated learning
Secure multiparty computation
Homomorphic encryption
Post-quantum signatures
Self-healing relay infrastructure
Intelligent relay routing
Disaster-resilient communication
Satellite connectivity
Decentralised DNS adapters
Decentralised governance
Reputation portability
Digital inheritance
Personal digital twin
Autonomous organisations
Sustainable compute scheduler
Renewable energy coordination
Hardware resource marketplace
Decentralised gaming
Cross-platform virtual worlds
Quantum service marketplace
Ternary hardware adapters
Offline-first communities
User-controlled recommendation engines
Decentralised public services
""")
EMERGING_NOTE = "Range from integrable established technologies to experimental research proposals; track by maturity separately."

OVERLOOKED_MECHANISMS = _lines("""
Conflict resolution
Replay protection
Idempotency
Transaction coordination
Event ordering
Clock synchronisation
Schema evolution
Protocol negotiation
Data migration
Disaster recovery
Backup verification
Resource quotas
Bandwidth management
Energy management
Accessibility standards
Legal compliance
GDPR support
Child safety
Content reporting
Abuse prevention
Sybil resistance
Trust management
Fraud detection
Financial reconciliation
Permission revocation
Secure decommissioning
Observability
Independent verification
Service-level monitoring
Human oversight
""")
FUNDAMENTAL_LIMITATIONS = _lines("""
Published data may be copied indefinitely -> keep confidential data encrypted/private
Deletion cannot be guaranteed globally -> minimise publication and enforce controlled retention
Private-key compromise -> isolated signers and migration procedures
Relay availability varies -> redundant relays and offline operation
No universal global consensus -> use appropriate databases or consensus systems
No native smart-contract execution -> integrate separate execution environments
Metadata can reveal relationships -> privacy-aware messaging and routing
Inconsistent client support -> capability discovery and compatibility tests
No guaranteed event delivery -> acknowledgements, retries and reconciliation
Signed content may be false -> provenance and independent verification
Spam and malicious identities -> moderation, rate limits and trust policies
No native kernel -> separate operating-system foundation
""")

SUBSYSTEM_STRUCTURE = _lines("""
protocol
event-engine
event-registry
nip-registry
identity
signing
cryptography
permissions
relays
relay-discovery
relay-routing
local-relay
synchronisation
storage
blossom
databases
search
indexing
messaging
group-communication
voice
video
social
publishing
communities
marketplace
payments
wallets
education
collaboration
application-store
application-handlers
developer-tools
agent-communication
distributed-compute
genesis-adapter
aetherius-one-adapter
agent-bridge-adapter
blockchain-adapters
network-bridges
desktop
mobile
tablet
web
embedded
settings
configuration
governance
moderation
privacy
security
observability
diagnostics
backup
recovery
compatibility
tests
benchmarks
specifications
evidence
documentation
""")
SUBSYSTEM_NOTE = "Proposed logical structure, not inspection of current GitHub repo; reuse existing components rather than duplicate."

PHASES = _lines("""
Phase 01 Protocol specifications and requirement registry
Phase 02 Core event engine and validation
Phase 03 Identity, encryption and signing
Phase 04 Local and remote relay infrastructure
Phase 05 Storage, caching and offline operation
Phase 06 Desktop, tablet, mobile and web SDKs
Phase 07 Messaging and social networking
Phase 08 Publishing, media and communities
Phase 09 Payments and commerce
Phase 10 Application store and developer tools
Phase 11 Genesis and Aetherius ONE integration
Phase 12 Agent Bridge and distributed execution
Phase 13 Education and productivity applications
Phase 14 Blockchain and external protocol bridges
Phase 15 IoT, robotics and embedded systems
Phase 16 Advanced distributed computing
Phase 17 Security and independent verification
Phase 18 Cross-platform deployment
Phase 19 Performance optimisation
Phase 20 Continuous research and improvement
""")

COMPARISON = _lines("""
Native kernel | Yes | No | Yes
Hardware drivers | Yes | No | Yes
Desktop environment | Yes | No | Yes
Local applications | Yes | Via host OS | Yes
Decentralised identity | Varies | Yes | Yes
Distributed signed events | Varies | Yes | Yes
User-selected relays | Generally no | Yes | Yes
Portable social identity | Limited | Yes | Yes
Offline computing | Yes | Client-dependent | Yes
Decentralised messaging | Varies | Yes | Yes
Bitcoin payments | Optional | Via integrations | Yes
Blockchain execution | Optional | External | Via adapters
Distributed AI | Optional | Experimental | Yes, proposed
Native AI orchestration | Varies | No | Yes, proposed
Office applications | Yes | Limited | Yes, proposed
Engineering applications | Yes | Limited | Yes, proposed
E-learning | Yes | Limited | Yes, proposed
Quantum computing | External | External | Via adapters
Ternary computing | Limited | Architecture-neutral | Via adapters
Bootable installation | Yes | No | Yes, proposed
Browser access | Varies | Yes | Yes
Cross-device portability | Varies | Protocol-level | System-wide target
""")

RESOURCES = _lines("""
Official Nostr specifications / NIPs
Registry of kinds
Nostr.net ecosystem
Nostr Apps directory
Awesome Nostr
Rust Nostr
Nostr Tools
NDK
strfry
Blossom
Cashu
Fedimint
Zapstore
Lightning BOLTs
""")

FINAL_ARCHITECTURES = _lines("""
Binary computing
Ternary computing
Quantum computing
Blockchain
Nostr
Artificial intelligence
Cybersecurity
Agent Bridge
Genesis
Aetherius ONE
Aetherius OS
""")

# (id, inventory section, architecture layer, namespace, proposed owner, status)
SECTIONS: list[tuple[str, str, str, str, str, str]] = [
    ("NSTR-01", "Existing Nostr ecosystem summary", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("NSTR-02", "Nostr OS architecture from hardware to applications", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("NSTR-03", "Supported computing environments", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("NSTR-04", "Social networking and general-purpose clients", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("NSTR-05", "Messaging and communications", "networking_and_distributed_computing", "NET", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("NSTR-06", "Publishing, blogging and knowledge management", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("NSTR-07", "Video, audio and entertainment", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("NSTR-08", "Commerce, marketplaces and payments", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("NSTR-09", "Calendars, events and lifestyle applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("NSTR-10", "Application stores, browsers and developer applications", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("NSTR-11", "Nostr protocol engine", "networking_and_distributed_computing", "NET", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("NSTR-12", "Nostr Implementation Possibilities (NIPs)", "networking_and_distributed_computing", "NET", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("NSTR-13", "Relay management applications", "networking_and_distributed_computing", "NET", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("NSTR-14", "Identity, authentication and signing", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("NSTR-15", "Cryptography and cybersecurity", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("NSTR-16", "Storage, databases and filesystems", "data_and_storage", "DATA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("NSTR-17", "Main system settings application", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("NSTR-18", "Nostr-specific settings", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("NSTR-19", "Example configuration structure", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("NSTR-20", "Desktop environment and system utilities", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("NSTR-21", "Office and productivity suite", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("NSTR-22", "E-learning and education applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("NSTR-23", "Engineering, science and creative applications", "development_environment", "IDE", "IDE-Workspace", "PROPOSED_EXTENSION"),
    ("NSTR-24", "Nostr AI application ecosystem", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PROPOSED_EXTENSION"),
    ("NSTR-25", "Agent-to-agent communication architecture", "aetherius_one_ai_intelligence", "AI", "Agent-Bridge", "PROPOSED_EXTENSION"),
    ("NSTR-26", "Programming languages and development libraries", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("NSTR-27", "Complete developer toolkit", "development_environment", "IDE", "IDE-Workspace", "PROPOSED_EXTENSION"),
    ("NSTR-28", "Network technologies and external integrations", "networking_and_distributed_computing", "NET", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("NSTR-29", "Advanced and emerging capabilities", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("NSTR-30", "Governance, safety and reliability", "security_privacy_sovereignty", "SEC", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("NSTR-31", "Proposed Nostr subsystem structure", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("NSTR-32", "Recommended implementation phases", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("NSTR-33", "Comparison against conventional OS architectures", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("NSTR-34", "Primary research and development resources", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("NSTR-35", "Final architectural assessment", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
]

VALID_STATUS = {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"}


def validate() -> dict[str, Any]:
    problems: list[str] = []
    layers = {lid for lid, _ in LAYERS}
    ids = [s[0] for s in SECTIONS]
    if len(SECTIONS) != 35 or len(set(ids)) != 35:
        problems.append("expected 35 unique Nostr sections")
    if len(ARCH_LAYERS) != 15:
        problems.append(f"expected 15 architecture layers, got {len(ARCH_LAYERS)}")
    if len(PHASES) != 20:
        problems.append(f"expected 20 phases, got {len(PHASES)}")
    if len(LEGACY_NIPS) != 13:
        problems.append(f"expected 13 legacy/superseded NIPs, got {len(LEGACY_NIPS)}")
    if len(SUBSYSTEM_STRUCTURE) != 61:
        problems.append(f"expected 61 subsystem entries, got {len(SUBSYSTEM_STRUCTURE)}")
    if len(COMPARISON) != 22:
        problems.append(f"expected 22 comparison rows, got {len(COMPARISON)}")
    if len(RESOURCES) != 14:
        problems.append(f"expected 14 resources, got {len(RESOURCES)}")
    if len(FINAL_ARCHITECTURES) != 11:
        problems.append(f"expected 11 final architecture mappings, got {len(FINAL_ARCHITECTURES)}")
    for name, coll in [("ecosystem stats", ECOSYSTEM_STATS), ("architecture layers", ARCH_LAYERS),
                       ("environments", ENVIRONMENTS), ("social clients", SOCIAL_CLIENTS),
                       ("messaging apps", MESSAGING_APPS), ("messaging requirements", MESSAGING_REQUIREMENTS),
                       ("publishing apps", PUBLISHING_APPS), ("publishing requirements", PUBLISHING_REQUIREMENTS),
                       ("media apps", MEDIA_APPS), ("media extensions", MEDIA_EXTENSIONS),
                       ("commerce apps", COMMERCE_APPS), ("commerce requirements", COMMERCE_REQUIREMENTS),
                       ("lifestyle apps", LIFESTYLE_APPS), ("lifestyle extensions", LIFESTYLE_EXTENSIONS),
                       ("dev apps", DEV_APPS), ("protocol engine", PROTOCOL_ENGINE), ("NIPs", NIPS),
                       ("legacy NIPs", LEGACY_NIPS), ("relay tools", RELAY_TOOLS), ("relay services", RELAY_SERVICES),
                       ("signing tools", SIGNING_TOOLS), ("identity functions", IDENTITY_FUNCTIONS),
                       ("security layers", SECURITY_LAYERS), ("storage tech", STORAGE_TECH),
                       ("file functions", FILE_FUNCTIONS), ("settings panels", SETTINGS_PANELS),
                       ("Nostr settings", NOSTR_SETTINGS), ("desktop utilities", DESKTOP_UTILITIES),
                       ("office suite", OFFICE_SUITE), ("elearning suite", ELEARNING_SUITE),
                       ("engineering domains", ENGINEERING_DOMAINS), ("AI suite", AI_SUITE),
                       ("agent architecture", AGENT_ARCH), ("agent requirements", AGENT_REQUIREMENTS),
                       ("languages", LANGUAGES), ("dev toolkit", DEV_TOOLKIT), ("network tech", NETWORK_TECH),
                       ("emerging features", EMERGING_FEATURES), ("overlooked mechanisms", OVERLOOKED_MECHANISMS),
                       ("fundamental limitations", FUNDAMENTAL_LIMITATIONS), ("subsystem structure", SUBSYSTEM_STRUCTURE),
                       ("phases", PHASES), ("comparison", COMPARISON), ("resources", RESOURCES),
                       ("final architectures", FINAL_ARCHITECTURES)]:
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
    return {"sections": len(SECTIONS), "ecosystem_stats": len(ECOSYSTEM_STATS), "arch_layers": len(ARCH_LAYERS),
            "environments": len(ENVIRONMENTS), "social_clients": len(SOCIAL_CLIENTS),
            "messaging_apps": len(MESSAGING_APPS), "messaging_requirements": len(MESSAGING_REQUIREMENTS),
            "publishing_apps": len(PUBLISHING_APPS), "publishing_requirements": len(PUBLISHING_REQUIREMENTS),
            "media_apps": len(MEDIA_APPS), "media_extensions": len(MEDIA_EXTENSIONS),
            "commerce_apps": len(COMMERCE_APPS), "commerce_requirements": len(COMMERCE_REQUIREMENTS),
            "lifestyle_apps": len(LIFESTYLE_APPS), "lifestyle_extensions": len(LIFESTYLE_EXTENSIONS),
            "dev_apps": len(DEV_APPS), "protocol_engine": len(PROTOCOL_ENGINE), "nips": len(NIPS),
            "legacy_nips": len(LEGACY_NIPS), "relay_tools": len(RELAY_TOOLS), "relay_services": len(RELAY_SERVICES),
            "signing_tools": len(SIGNING_TOOLS), "identity_functions": len(IDENTITY_FUNCTIONS),
            "security_layers": len(SECURITY_LAYERS), "storage_tech": len(STORAGE_TECH),
            "file_functions": len(FILE_FUNCTIONS), "settings_panels": len(SETTINGS_PANELS),
            "nostr_settings": len(NOSTR_SETTINGS), "desktop_utilities": len(DESKTOP_UTILITIES),
            "office_suite": len(OFFICE_SUITE), "elearning_suite": len(ELEARNING_SUITE),
            "engineering_domains": len(ENGINEERING_DOMAINS), "ai_suite": len(AI_SUITE),
            "agent_architecture": len(AGENT_ARCH), "agent_requirements": len(AGENT_REQUIREMENTS),
            "languages": len(LANGUAGES), "dev_toolkit": len(DEV_TOOLKIT), "network_tech": len(NETWORK_TECH),
            "emerging_features": len(EMERGING_FEATURES), "overlooked_mechanisms": len(OVERLOOKED_MECHANISMS),
            "fundamental_limitations": len(FUNDAMENTAL_LIMITATIONS), "subsystem_structure": len(SUBSYSTEM_STRUCTURE),
            "phases": len(PHASES), "comparison": len(COMPARISON), "resources": len(RESOURCES),
            "final_architectures": len(FINAL_ARCHITECTURES), "problems": []}


def catalog() -> list[dict[str, Any]]:
    return [{"id": sid, "section": title, "architecture_layer": layer, "namespace": ns, "proposed_owner": owner, "status": status, "implementation_claim": False}
            for sid, title, layer, ns, owner, status in SECTIONS]


def gap_summary() -> dict[str, Any]:
    return {
        "by_status": dict(sorted(Counter(s[5] for s in SECTIONS).items())),
        "reference_only": [s[0] for s in SECTIONS if s[5] == "REFERENCE_BASELINE_ONLY"],
        "partial_local_analogue": [s[0] for s in SECTIONS if s[5] == "PARTIAL_LOCAL_ANALOGUE"],
        "proposed_extension": [s[0] for s in SECTIONS if s[5] == "PROPOSED_EXTENSION"],
        "note": "Reference inventory crosswalk only; not a Nostr deployment, security certification or OS implementation claim.",
    }


def render_markdown() -> str:
    v = validate()
    md = ["# Nostr OS reference baseline — Aetherius OS crosswalk", "",
          "**Status:** owner-supplied Nostr ecosystem and proposed OS architecture mapped to Aetherius. **No universal Nostr OS, relay deployment, security audit or implementation completion claim is made beyond flagged local prototypes.**", "",
          f"Sections: {v['sections']} · Architecture layers: {v['arch_layers']} · Environments: {v['environments']} · Social clients: {v['social_clients']} · NIPs: {v['nips']} · Protocol mechanisms: {v['protocol_engine']} · Settings panels: {v['settings_panels']} · Roadmap phases: {v['phases']}", "",
          "## Section crosswalk", "", "| Ref ID | Nostr inventory section | Architecture layer | Namespace | Proposed owner | Status |", "|---|---|---|---|---|---|"]
    for row in catalog():
        md.append(f"| {row['id']} | {row['section']} | `{row['architecture_layer']}` | `{row['namespace']}` | {row['proposed_owner']} | {row['status']} |")
    md += ["", "## Reference inventory families", "",
           f"- Ecosystem stats: {len(ECOSYSTEM_STATS)}; architecture layers: {len(ARCH_LAYERS)}; environments: {len(ENVIRONMENTS)}; social clients: {len(SOCIAL_CLIENTS)}; messaging apps: {len(MESSAGING_APPS)} + {len(MESSAGING_REQUIREMENTS)} requirements",
           f"- Publishing apps: {len(PUBLISHING_APPS)} + {len(PUBLISHING_REQUIREMENTS)} requirements; media apps: {len(MEDIA_APPS)} + {len(MEDIA_EXTENSIONS)} extensions; commerce apps: {len(COMMERCE_APPS)} + {len(COMMERCE_REQUIREMENTS)} requirements",
           f"- Lifestyle apps: {len(LIFESTYLE_APPS)} + {len(LIFESTYLE_EXTENSIONS)} extensions; dev apps: {len(DEV_APPS)}; protocol engine mechanisms: {len(PROTOCOL_ENGINE)}; current NIPs: {len(NIPS)}; legacy/superseded NIPs: {len(LEGACY_NIPS)}",
           f"- Relay tools: {len(RELAY_TOOLS)}; relay service types: {len(RELAY_SERVICES)}; signing tools: {len(SIGNING_TOOLS)}; identity functions: {len(IDENTITY_FUNCTIONS)}; security layers: {len(SECURITY_LAYERS)}",
           f"- Storage technologies: {len(STORAGE_TECH)}; file-manager functions: {len(FILE_FUNCTIONS)}; system settings panels: {len(SETTINGS_PANELS)}; Nostr-specific settings: {len(NOSTR_SETTINGS)}",
           f"- Desktop/system utility families: {len(DESKTOP_UTILITIES)}; office suite: {len(OFFICE_SUITE)}; e-learning suite: {len(ELEARNING_SUITE)}; engineering/science/creative domains: {len(ENGINEERING_DOMAINS)}",
           f"- AI suite: {len(AI_SUITE)}; agent architecture entries: {len(AGENT_ARCH)}; agent requirements: {len(AGENT_REQUIREMENTS)}; languages: {len(LANGUAGES)}; developer toolkit: {len(DEV_TOOLKIT)}; network technologies: {len(NETWORK_TECH)}",
           f"- Emerging features: {len(EMERGING_FEATURES)}; overlooked mechanisms: {len(OVERLOOKED_MECHANISMS)}; fundamental limitations: {len(FUNDAMENTAL_LIMITATIONS)}; subsystem entries: {len(SUBSYSTEM_STRUCTURE)}; phases: {len(PHASES)}; comparison rows: {len(COMPARISON)}; resources: {len(RESOURCES)}; final architecture mappings: {len(FINAL_ARCHITECTURES)}", "",
           "## Key limitation notes", "",
           f"- Ecosystem: {ECOSYSTEM_NOTE}", f"- Architecture: {ARCH_NOTE}", f"- Environments: {ENVIRONMENT_NOTE}",
           f"- Social: {SOCIAL_NOTE}", f"- Commerce: {COMMERCE_NOTE}", f"- Lifestyle privacy: {LIFESTYLE_PRIVACY_NOTE}",
           f"- Dev apps: {DEV_APPS_NOTE}", f"- Event structure: {EVENT_STRUCTURE_NOTE}", f"- NIPs: {NIP_NOTE}",
           f"- Identity: {IDENTITY_NOTE}", f"- Security: {SECURITY_NOTE}", f"- Storage: {STORAGE_NOTE}",
           f"- Config example: {CONFIG_EXAMPLE_NOTE}", f"- AI platform: {AI_PLATFORM_NOTE}",
           f"- Agent signature: {AGENT_SIGNATURE_NOTE}", f"- Network: {NETWORK_NOTE}",
           f"- Emerging: {EMERGING_NOTE}", f"- Subsystem: {SUBSYSTEM_NOTE}", "",
           "## Social networking clients", "", ", ".join(SOCIAL_CLIENTS), "",
           "## Commerce, marketplaces and payment applications", "", ", ".join(COMMERCE_APPS), "",
           "## NIP inventory", "", *[f"- {x}" for x in NIPS], "",
           "## Legacy and superseded NIPs", "", *[f"- {x}" for x in LEGACY_NIPS], "",
           "## Recommended implementation phases", "", *[f"- {x}" for x in PHASES], "",
           "## Proposed subsystem directories", "", ", ".join(SUBSYSTEM_STRUCTURE), "",
           "## Development toolkit", "", ", ".join(DEV_TOOLKIT), "",
           "## AI application suite", "", ", ".join(AI_SUITE), "",
           "## Agent-to-agent architecture", "", *[f"- {x}" for x in AGENT_ARCH], "",
           "## Fundamental limitations to address", "", *[f"- {x}" for x in FUNDAMENTAL_LIMITATIONS], "",
           "## Explicit limitations", "",
           "- Nostr is a decentralised communication protocol/ecosystem, not currently a complete general-purpose OS; kernel/drivers/process management/graphical environment require a host OS or separate development.",
           "- Approximately 930 indexed projects are not 930 verified OS requirements; availability, licences and security not independently audited here.",
           "- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (BIP340/NIP-01 event protocol, protocol simulation, encrypted envelope prototype, private messaging/communication sim) — not relay, identity or OS parity.",
           "- NIPs are optional; some are superseded. Post-quantum protection is not native; secp256k1 identities are not quantum-resistant.",
           "- Published events may be copied indefinitely; deletion/global consensus/smart-contract execution are not native. Private data must remain encrypted and private.",
           "- A valid signature does not establish truth or authorisation; independent verification, permissions and human oversight remain required.",
           "- Proposed subsystem structure, extended apps, settings, AI suite, emerging features and phases are architectural requirements, not current implementation.",
           "- All 35 sections remain L0 reference items until implemented/tested/independently verified; L0 seeding blocks release; 620/620 canonical registry unchanged."]
    return "\n".join(md) + "\n"


__all__ = [name for name in globals() if name.isupper()] + ["validate", "catalog", "gap_summary", "render_markdown"]
