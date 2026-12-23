"""Amazon operating-system and technology ecosystem reference baseline.

Owner-supplied Amazon Fire OS/Vega/AWS/Alexa/commerce/robotics/satellite
inventory mapped as reference only. No Amazon parity or implementation claim.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

from tools.architecture_registry import NAMESPACE_LAYERS, LAYERS

def _lines(text: str) -> list[str]:
    return [line.strip() for line in text.strip().splitlines() if line.strip()]

OS_FAMILIES = _lines("""
Fire OS
Vega OS
Amazon Linux
Bottlerocket
FreeRTOS
Kindle system software
Fire TV platform
Echo device software
AWS Nitro System
AWS WorkSpaces
Amazon WorkSpaces Applications
Amazon IoT platforms
""")

FIRE_GENERATIONS = _lines("""
Fire OS 5 | Android 5.1
Fire OS 6 | Android 7.1
Fire OS 7 | Android 9
Fire OS 8 | Android 10–11
Fire OS 14 | Android 12–14
Fire OS 16 | Android 15–16
""")

FIRE_MECHANISMS = _lines("""
Linux kernel
Hardware abstraction layer (HAL)
Device drivers
Bootloader
Boot verification
Process management
Thread management
Memory management
Virtual memory
CPU scheduling
GPU acceleration
Android Runtime (ART)
Native C/C++ libraries
Java and Kotlin application frameworks
Binder inter-process communication
Application lifecycle management
Application sandboxing
Permission management
SELinux security enforcement
Package management
APK installation
Background services
Notification services
Power management
Battery optimisation
Storage management
Filesystem management
Networking stack
Multimedia framework
Camera framework
Audio framework
Display compositor
Input management
Touchscreen management
Sensor management
Accessibility framework
Location services
Cryptographic services
Over-the-air updates
Recovery environment
Amazon account integration
Amazon service APIs
Digital rights management
Application licensing
""")

VEGA_COMPONENTS = _lines("""
Linux foundation
React Native runtime
JavaScript runtime
TypeScript support
Native modules
Vega SDK
Vega Studio
Vega Virtual Device
WebView support
Packaging tools
Device debugging
Appstore integration
AI development tools
Shared runtime
Device-specific APIs
""")
VEGA_NOTE = "Vega OS uses React Native rather than Android ART; existing Android APKs cannot simply run natively on Vega OS."

AMAZON_LINUX_MECHANISMS = _lines("""
Linux kernel
Systemd service management
Command-line environment
Bash shell
SSH remote administration
RPM packages
DNF package management
System logging
Network configuration
User and group management
Filesystem permissions
Container execution
Virtual machine integration
Security updates
Cryptographic policies
SELinux
Cloud initialisation
Infrastructure automation
Cloud monitoring
Server hardening
AWS identity integration
Long-term maintenance
""")
BOTTLEROCKET_NOTE = "Container-optimised OS with minimal components, API-driven configuration, atomic updates, rollback, container isolation and Kubernetes integration."

FREERTOS_MECHANISMS = _lines("""
Real-time kernel
Task scheduler
Queues
Semaphores
Mutexes
Software timers
Memory allocation
Interrupt handling
Networking libraries
MQTT integration
TLS
Device shadow integration
OTA mechanisms
Low-power modes
""")

DEVICE_COVERAGE = _lines("""
Desktop computers | WorkSpaces, web applications, desktop clients
Laptop computers | WorkSpaces, AWS, desktop clients
Tablets | Fire tablets, Alexa tablets, Kids tablets
Android phones | Amazon mobile applications
Apple phones | Amazon iOS applications
Electronic readers | Kindle
Digital notebooks | Kindle Scribe
Televisions | Fire TV
Streaming devices | Fire TV sticks and cubes
Smart speakers | Echo
Smart displays | Echo Show
Home control panels | Echo Hub
Smart glasses | Echo Frames
Earbuds | Echo Buds
Automotive systems | Echo Auto, Alexa integrations
Gaming devices | Luna-compatible devices
Smart doorbells | Ring
Security cameras | Ring and Blink
Home networking | eero
Domestic robotics | Astro
Industrial robotics | Amazon Robotics
Embedded devices | FreeRTOS
Cloud servers | Amazon Linux
Containers | Bottlerocket
Edge computers | AWS edge infrastructure
Satellite connectivity | Amazon Leo
""")

CORE_APPS = _lines("""
Amazon Shopping
Amazon Appstore
Amazon Silk
Amazon Alexa
Amazon Kids
Amazon Kids+
Amazon Photos
Amazon Drive
Amazon Files / device file manager
Amazon Settings
Amazon Device Dashboard
Camera
Contacts
Calendar
Email
Calculator
Clock
Weather
Notifications
Downloads
Help and Support
Software Updates
Device Registration
""")

ENTERTAINMENT_APPS = _lines("""
Prime Video
Amazon MGM Studios
Amazon Music
Amazon Music Unlimited
Amazon Music for Artists
Audible
Kindle
Kindle Unlimited
Prime Reading
Amazon Luna
Amazon Games
Twitch
Twitch Studio
IMDb
IMDbPro
Fire TV
Prime Video Channels
Amazon Live
Amazon Photos
""")

ECOMMERCE_APPS = _lines("""
Amazon Marketplace
Amazon Shopping
Amazon Business
Amazon Seller
Seller Central
Vendor Central
Amazon Handmade
Amazon Custom
Amazon Renewed
Amazon Outlet
Amazon Resale
Amazon Fresh
Whole Foods Market
Amazon Pharmacy
Amazon Autos
Amazon Subscribe & Save
Amazon Registry
Amazon Lists
Amazon Gift Cards
Amazon Trade-In
Amazon Haul
Amazon Associates
Amazon Influencer Program
Amazon Merch on Demand
Amazon Ads
Amazon Attribution
Amazon Brand Registry
Amazon Transparency
Amazon Vine
Amazon Global
Buy with Prime
""")

PAYMENT_MECHANISMS = _lines("""
Amazon Pay
Amazon Wallet functions
Amazon Gift Card Balance
Amazon Currency Converter
Amazon Business invoicing
Amazon Lending
Co-branded credit cards
Instalment payments
Digital subscriptions
In-app purchasing
Seller settlements
Refund management
Tax calculation
Fraud detection
Promotional credits
Purchase authentication
Transaction history
Budget controls
""")
PAYMENT_NOTE = "Some financial services are provided by regulated third-party partners and are geographically restricted."

EDUCATION_SERVICES = _lines("""
Kindle
Kindle Scribe
Kindle Direct Publishing
Kindle Create
Kindle Previewer
Kindle Comic Creator
Goodreads
Audible
Amazon Kids+
AWS Skill Builder
AWS Educate
AWS Academy
AWS Training and Certification
AWS Workshops
AWS re/Start
Amazon Future Engineer
AWS Research Credits
AWS Open Data Registry
AWS Marketplace datasets
""")

EMPLOYMENT_SERVICES = _lines("""
Amazon Jobs
Amazon A to Z
Amazon Flex
Amazon Relay
Amazon Delivery Service Partner
Amazon Mechanical Turk
Amazon Seller
Amazon Business
Amazon WorkSpaces
Amazon WorkSpaces Applications
Amazon Connect
Amazon Q Business
AWS Marketplace
""")

ALEXA_MECHANISMS = _lines("""
Wake-word detection
Automatic speech recognition
Natural language understanding
Natural language generation
Text-to-speech
Generative AI
Context management
Voice profiles
Personalisation
Multimodal processing
Knowledge retrieval
Intent recognition
Skill routing
Tool execution
Device discovery
Smart-home control
Routine automation
Shopping assistance
Calendar integration
Reminders
Timers and alarms
Music selection
News briefings
Weather information
Intercom
Announcements
Drop In
Accessibility assistance
Parental controls
Privacy dashboard
Voice history
Microphone controls
Camera controls
Emergency assistance
""")

AI_PLATFORMS = _lines("""
Amazon Bedrock
Amazon Nova
Amazon SageMaker AI
Amazon SageMaker Unified Studio
Amazon Q Developer
Amazon Q Business
Kiro
Strands Agents SDK
Bedrock Agents
Bedrock AgentCore
Bedrock Knowledge Bases
Bedrock Guardrails
Bedrock Flows
Bedrock model evaluation
Amazon Lex
Amazon Polly
Amazon Transcribe
Amazon Translate
Amazon Comprehend
Amazon Rekognition
Amazon Textract
Amazon Kendra
Amazon Personalize
Amazon Augmented AI
AWS Trainium
AWS Inferentia
AWS Neuron
""")

AI_MECHANISMS = _lines("""
Local and cloud AI execution
Multiple model providers
Foundation model routing
AI model registry
Model lifecycle management
Model versioning
Fine-tuning
Model evaluation
Prompt management
Semantic search
Vector embeddings
Retrieval-augmented generation
Long-term memory
Short-term contextual memory
Knowledge graphs
Agent orchestration
Multi-agent coordination
Tool discovery
Tool permission management
Agent identity
Agent isolation
Agent observability
Workflow execution
Event-driven agents
Human approval gates
AI cost monitoring
Token accounting
AI safety policies
Automated testing
Model monitoring
Hardware-accelerated inference
Distributed training
Human-in-the-loop validation
Multimodal intelligence
""")

SETTINGS_UI = _lines("""
Home screen
Applications
Wallpaper
Display
Screen timeout
Screen rotation
Text
Colour
Night viewing
Lock screen
Navigation
Multitasking
Notifications
Quick settings
Profiles
Language
Keyboard
Recommendations
Advertising
""")
SETTINGS_NETWORK = _lines("""
Wi-Fi
Bluetooth
Airplane mode
Ethernet
VPN
Proxy
DNS
IP configuration
Hotspot
Data usage
Location
Casting
Screen mirroring
Device discovery
USB
Matter
Thread
Zigbee
Amazon Sidewalk
Cellular
""")
SETTINGS_SECURITY = _lines("""
Device lock
Biometrics
Account security
Multi-factor authentication
Passkeys
Application permissions
Camera permissions
Microphone permissions
Location permissions
Storage permissions
Contacts permissions
Encryption
Unknown applications
Developer access
Voice purchasing
Privacy dashboard
Voice recordings
Advertising preferences
Device deregistration
Remote management
Factory reset
Software updates
Parental controls
""")
SETTINGS_BATTERY = _lines("""
Battery level
Battery usage
Low-power mode
Background execution
Sleep
Charging
CPU management
GPU management
Thermal management
Storage
SD card
USB devices
Audio output
Volume
Camera
Sensors
External keyboard
Remote controls
Game controllers
""")
SETTINGS_ACCESSIBILITY = _lines("""
VoiceView
Screen magnifier
Font scaling
Colour inversion
Colour correction
Closed captions
Audio descriptions
Mono audio
Voice control
Hearing accessibility
Text-to-speech
Speech-to-text
Switch access
High-contrast interfaces
Reading adjustments
Reading assistance
""")
SETTINGS_FAMILY = _lines("""
Amazon Household / Family
Child profiles
Parent Dashboard
Age filters
Screen-time limits
Bedtime schedules
Educational goals
Website filtering
Application approval
Purchase restrictions
Content sharing
Activity reports
Communication controls
Child-safe assistant
Advertising restrictions
Profile switching
""")

APPSTORE_COMPONENTS = _lines("""
Application catalogue
Developer registration
Developer console
Application submission
Application review
Application signing
Package distribution
Application updates
Device compatibility
Digital rights management
Licensing
In-app purchases
Subscription management
Receipt verification
Refund management
Regional distribution
Age ratings
Application analytics
Crash reporting
Beta testing
Live App Testing
Login with Amazon
Simple Sign-in
Developer SDKs
Advertising SDKs
Customer reviews
Search and recommendations
Promotions
Developer payouts
Policy enforcement
""")

SMART_HOME_APPS = _lines("""
Alexa Smart Home
Ring
Blink
eero
Echo Hub
Amazon Sidewalk
Amazon Smart Plug
Amazon Smart Air Quality Monitor
Amazon Astro
AWS IoT Core
AWS IoT Greengrass
AWS IoT Device Management
AWS IoT Device Defender
AWS IoT SiteWise
AWS IoT TwinMaker
""")
SMART_HOME_MECHANISMS = _lines("""
Device pairing
Device provisioning
Device identity
Device authentication
Device discovery
Device groups
Room management
Household management
Device permissions
Device state synchronisation
Local device control
Remote device control
Sensor monitoring
Motion detection
Environmental monitoring
Camera feeds
Video doorbells
Two-way audio
Security alarms
Geofencing
Presence detection
Occupancy detection
Scheduled routines
Conditional automation
Event-triggered actions
Energy monitoring
Lighting control
Heating control
Appliance control
Firmware updates
Device health monitoring
Mesh networking
Protocol translation
MQTT messaging
Digital twins
Edge processing
Offline operation where supported
""")

AWS_COMPUTE = _lines("""
Amazon EC2
EC2 Auto Scaling
Amazon Lightsail
AWS Lambda
AWS Batch
AWS Fargate
Amazon ECS
Amazon EKS
Amazon ECR
EKS Anywhere
AWS Elastic Beanstalk
AWS Outposts
AWS Local Zones
AWS Wavelength
AWS ParallelCluster
AWS Parallel Computing Service
AWS Nitro
Nitro Enclaves
Firecracker
AWS Graviton
AWS Compute Optimizer
""")
AWS_STORAGE = _lines("""
Amazon S3
Amazon S3 Glacier
Amazon EBS
Amazon EFS
Amazon FSx
AWS Storage Gateway
AWS Backup
AWS DataSync
AWS Transfer Family
AWS Elastic Disaster Recovery
Amazon S3 Tables
Amazon S3 Vectors
""")
AWS_STORAGE_NOTE = "Supporting mechanisms include versioning, encryption, snapshots, replication, lifecycle policies, access control, deduplication where supported, retention, immutable storage and automated recovery."
AWS_DATABASES = _lines("""
Amazon RDS
Amazon Aurora
Amazon Aurora DSQL
Amazon DynamoDB
Amazon DocumentDB
Amazon Neptune
Amazon ElastiCache
Amazon MemoryDB
Amazon Keyspaces
Amazon Timestream
Amazon Redshift
Amazon OpenSearch Service
AWS Database Migration Service
""")
AWS_DB_MECHANISMS = _lines("""
ACID transactions
Indexing
Replication
Sharding
Partitioning
Caching
Query optimisation
Failover
Point-in-time recovery
Connection pooling
Distributed consistency
""")
AWS_NETWORKING = _lines("""
Amazon VPC
Amazon Route 53
Amazon CloudFront
AWS Global Accelerator
Elastic Load Balancing
AWS Direct Connect
AWS Transit Gateway
AWS PrivateLink
AWS Client VPN
AWS Site-to-Site VPN
AWS Cloud WAN
Amazon API Gateway
Amazon VPC Lattice
AWS Cloud Map
Amazon Location Service
""")
AWS_SECURITY = _lines("""
AWS IAM
IAM Identity Center
Amazon Cognito
AWS STS
AWS KMS
AWS CloudHSM
AWS Secrets Manager
AWS Certificate Manager
AWS WAF
AWS Shield
AWS Network Firewall
AWS Firewall Manager
Amazon GuardDuty
Amazon Inspector
Amazon Macie
Amazon Detective
AWS Security Hub
AWS Audit Manager
AWS Artifact
AWS Verified Permissions
Amazon Security Lake
AWS Private CA
AWS Signer
""")
AWS_DEVTOOLS = _lines("""
AWS Management Console
AWS CLI
AWS SDKs
AWS CloudShell
AWS CloudFormation
AWS CDK
AWS SAM
AWS CodeBuild
AWS CodeDeploy
AWS CodePipeline
AWS CodeArtifact
AWS CodeCommit
AWS Amplify
AWS AppSync
AWS Device Farm
AWS Fault Injection Service
AWS X-Ray
AWS CloudWatch
Amazon Q Developer
Kiro
AWS Transform
AWS App Studio
Finch
Smithy
Powertools for AWS
""")
AWS_APP_INTEGRATION = _lines("""
Amazon SQS
Amazon SNS
Amazon EventBridge
AWS Step Functions
Amazon MQ
Amazon MSK
AWS AppFlow
Amazon API Gateway
AWS AppSync
AWS Lambda
AWS Systems Manager Automation
""")
AWS_DATA_SCIENCE = _lines("""
Amazon Athena
Amazon EMR
AWS Glue
AWS Lake Formation
Amazon Kinesis
Amazon Data Firehose
Amazon Managed Service for Apache Flink
Amazon Redshift
Amazon QuickSight / Quick capabilities
Amazon OpenSearch
Amazon DataZone
AWS Clean Rooms
AWS Entity Resolution
AWS Data Exchange
AWS HealthLake
AWS HealthOmics
AWS HealthImaging
""")
AWS_GOVERNANCE = _lines("""
AWS Organizations
AWS Control Tower
AWS Config
AWS Systems Manager
AWS Service Catalog
AWS Trusted Advisor
AWS Well-Architected Tool
AWS Health Dashboard
AWS CloudTrail
AWS Budgets
AWS Cost Explorer
AWS Billing
AWS Pricing Calculator
AWS Cost and Usage Reports
AWS Compute Optimizer
AWS License Manager
AWS Resource Groups
AWS Service Quotas
AWS Resilience Hub
AWS User Notifications
""")
AWS_WORKSPACES = _lines("""
Amazon WorkSpaces Personal
Amazon WorkSpaces Pools
Amazon WorkSpaces Applications
Amazon WorkSpaces Secure Browser
Amazon DCV
AWS Directory Service
Amazon EC2 custom remote workstations
Browser-based clients
""")
AWS_WORKSPACE_NOTE = "Remote workspace mechanisms include session management, virtual displays, remote audio, keyboard/mouse forwarding, clipboard policies, file redirection, identity federation, session isolation and GPU-accelerated remote rendering."
AWS_MEDIA = _lines("""
Amazon Connect
Amazon SES
Amazon Chime SDK
AWS End User Messaging
Amazon Interactive Video Service
AWS Elemental MediaConvert
AWS Elemental MediaLive
AWS Elemental MediaPackage
AWS Elemental MediaConnect
Amazon Kinesis Video Streams
Amazon CloudFront
""")
AWS_QUANTUM_BLOCKCHAIN = _lines("""
Amazon Braket
Braket simulators
Braket Hybrid Jobs
Amazon Managed Blockchain
AWS Graviton
AWS Trainium
AWS Inferentia
AWS Nitro
AWS HPC infrastructure
AWS Ground Station
AWS Snow Family
AWS Outposts
AWS Neuron
""")

ROBOTICS_TECH = _lines("""
Amazon Robotics
Kiva-derived drive systems
Proteus
Sparrow
Robin
Cardinal
Sequoia
Vulcan
Amazon Scout
Amazon Prime Air
Amazon Astro
Zoox
AWS IoT TwinMaker
AWS IoT SiteWise
AWS IoT Greengrass
""")
ROBOTICS_MECHANISMS = _lines("""
Robot operating environments
Real-time control
Motor control
Actuator management
Sensor fusion
Computer vision
Object recognition
Object tracking
Spatial mapping
SLAM
Navigation
Path planning
Obstacle avoidance
Collision detection
Robotic manipulation
Tactile sensing
Fleet management
Task allocation
Multi-robot coordination
Predictive maintenance
Battery management
Autonomous charging
Digital twins
Simulation
Human-machine interfaces
Emergency stopping
Operational safety boundaries
Edge AI inference
Remote diagnostics
Firmware management
Telemetry
""")

LOGISTICS = _lines("""
Fulfilment by Amazon
Fulfilment by Merchant
Multi-Channel Fulfilment
Amazon Warehousing and Distribution
Amazon Global Logistics
Amazon Freight
Amazon Relay
Amazon Shipping
Amazon Flex
Amazon Hub
Amazon Locker
Amazon Supply Chain services
Amazon Prime Air
Delivery tracking
Inventory forecasting
Warehouse management
Order management
Route optimisation
Returns management
Barcode scanning
Computer vision
Delivery confirmation
Fraud prevention
""")

SATELLITE_MECHANISMS = _lines("""
Low Earth orbit satellite networks
Satellite broadband
Satellite communication terminals
Ground stations
Antenna systems
Radio-frequency communication
Beamforming
Network routing
Satellite tracking
Network handover
Remote connectivity
Edge computing
Cloud connectivity
Maritime connectivity
Aviation connectivity
Rural broadband
Emergency communications
IoT connectivity
Telecommunications infrastructure
Network resilience
Remote device administration
""")

COMMERCIAL_MECHANISMS = _lines("""
Unified account identity
Subscription ecosystem
Digital content licensing
Household sharing
Cross-device synchronisation
Recommendation engine
Search engine
Advertising network
Affiliate network
Seller marketplace
Developer marketplace
Digital publishing
Cloud marketplace
Data marketplace
Payment gateway
Customer reviews
Product ratings
Fraud detection
Identity verification
Brand protection
Product authentication
Customer support
Refund systems
Dispute management
Regional localisation
Tax administration
Digital entitlements
Analytics dashboards
Automated recommendations
""")

SOCIAL_PLATFORMS = _lines("""
Twitch
Goodreads
Amazon Live
Amazon Reviews
Amazon Influencer Program
IMDb
Amazon Gaming services
Alexa communications
Amazon Photos
Amazon Lists
AWS re:Post
AWS Community programmes
Amazon Seller Forums
""")

SUSTAINABILITY = _lines("""
Climate Pledge
Climate Pledge Friendly
Amazon Trade-In
Amazon Renewed
Amazon Resale
Customer Carbon Footprint Tool
Graviton processors
Serverless computing
Automatic scaling
Storage lifecycle policies
Data centre optimisation
Renewable energy procurement
Electric delivery vehicles
Packaging optimisation
Route optimisation
Predictive maintenance
Smart energy monitoring
Circular economy mechanisms
""")

HISTORICAL_TECH = _lines("""
Amazon Fire Phone
Fire Phone Dynamic Perspective
Firefly
Amazon Dash Button
Amazon Dash Wand
Amazon Drive
Amazon Cloud Player
Amazon Underground
Amazon GameCircle
Amazon GameOn
Amazon Lumberyard
Amazon Honeycode
Amazon WorkDocs
Amazon Chime
Amazon Halo
Amazon Glow
Amazon Scout
Amazon Care
Amazon Restaurants
Amazon Inspire
Freevee
Amazon Appstore for Windows
Amazon Appstore for general Android devices
""")

ARCHITECTURAL_MODEL = _lines("""
User-facing ecosystem (Desktop/Tablet/Mobile/TV/Wearables/Automotive/Robotics)
Applications and commercial services
AI and intelligent orchestration
Device platforms (Fire OS/Vega OS/Kindle/FreeRTOS)
Application frameworks (Android/React Native/Web/SDKs/APIs)
Shared platform services (Identity/Security/Payments/Storage/Messaging/Automation/Synchronisation)
Distributed cloud infrastructure (AWS/Databases/Containers/Virtualisation/Networking/Edge)
Operating system and execution foundations (Linux/Bottlerocket/Firecracker/Nitro/Real-time kernels)
Physical infrastructure (Processors/AI accelerators/Servers/Sensors/Robots/Satellites/Quantum backends)
""")
MODEL_NOTE = "Conceptual ecosystem architecture, not an official Amazon internal engineering diagram."

AMAZON_PROVIDES = _lines("""
Integrated retail marketplace
Industrial-scale cloud infrastructure
Unified digital subscriptions
Physical logistics integration
Cloud gaming
AI-powered smart homes
AI-assisted purchasing
Enterprise procurement
Embedded operating systems
Container-specific operating systems
MicroVM architecture
Satellite infrastructure
Industrial robotics
Quantum computing access
Digital publishing infrastructure
Cloud financial governance
Marketplace fraud prevention
Dedicated AI processors
Data marketplaces
Distributed contact centres
""")

MISSING_FOR_AETHERIUS = _lines("""
Universal native desktop OS
Universal mobile OS
Universal device compatibility layer
Unified desktop, tablet and mobile interface
Bootable native and browser-based OS
Offline-first operating environment
Unified local and cloud filesystem
User-owned AI intelligence
Multi-provider AI orchestration
Local autonomous AI agents
Universal agent interoperability
User-controlled long-term memory
Personal knowledge graph
Universal application runtime
Decentralised identity
Federated social networking
Unified employment marketplace
Integrated e-learning platform
Integrated engineering workspace
Scientific research environment
Personal financial operating environment
Unified business operating environment
Universal digital marketplace
Peer-to-peer communication
Unified robotics control
Universal IoT interoperability
Personal digital twin
Unified automation engine
Local model training
Binary and ternary computation abstraction
Hybrid quantum computing interface
Self-hosted cloud environment
Cross-device distributed computing
Personal data vault
Universal permission dashboard
AI action approval system
Independent verification framework
Autonomous engineering lifecycle
Unified sustainability dashboard
Portable application and data ownership
""")

PROJECT_MAPPING = [
    ("Aetherius OS", "Fire OS, Vega OS, Amazon Linux, FreeRTOS, Bottlerocket"),
    ("Aetherius ONE", "Alexa+, Bedrock Agents, Q, Strands Agents"),
    ("Genesis Organism", "Intelligent orchestration, memory, knowledge retrieval and personalisation"),
    ("Genesis Model", "Nova, SageMaker, Trainium, Inferentia"),
    ("Genesis Human", "Voice interaction, multimodal interfaces, robotics"),
    ("Genesis World", "Digital twins, simulation, spatial computing and IoT"),
    ("Agent Bridge", "API Gateway, IAM, EventBridge, IoT Core, secure tool execution"),
    ("IDE Workspace", "Kiro, Q Developer, CloudShell, developer tools"),
    ("Aetherius Store", "Amazon Appstore, Marketplace, AWS Marketplace"),
    ("Aetherius Cloud", "EC2, S3, Lambda, ECS, EKS, Nitro"),
    ("Aetherius Security", "IAM, KMS, GuardDuty, Inspector, Security Hub"),
    ("Aetherius Education", "Kindle, AWS Educate, Skill Builder, Kids+"),
    ("Aetherius Commerce", "Marketplace, Seller Central, Amazon Pay"),
    ("Aetherius Gaming", "Luna, Twitch, cloud rendering"),
    ("Aetherius Finance", "AWS Budgets, cost accounting, payment infrastructure"),
    ("Aetherius Smart Home", "Alexa, Ring, Blink, eero, Matter"),
    ("Aetherius Robotics", "Amazon Robotics, FreeRTOS, edge AI"),
    ("Aetherius Quantum", "Amazon Braket and hybrid computing"),
    ("Aetherius Communications", "Connect, messaging, satellite and multimedia infrastructure"),
]

RESOURCES = _lines("""
Amazon Developer Portal
Fire OS documentation
Amazon Appstore documentation
Amazon device SDKs
Amazon devices and services
AWS complete product catalogue
AWS architectural service categories
AWS documentation
AWS open-source projects
Amazon Linux
Bottlerocket
FreeRTOS
Firecracker
AWS Architecture Center
Amazon Bedrock
Amazon Braket
""")

NAMESPACES = _lines("""
AMZ-OS Operating systems
AMZ-KRN Kernel and hardware
AMZ-RT Application runtimes
AMZ-APP Consumer applications
AMZ-UI User interfaces
AMZ-CFG Settings and configuration
AMZ-AI Artificial intelligence
AMZ-AGT Intelligent agents
AMZ-DEV Developer infrastructure
AMZ-CLD Cloud infrastructure
AMZ-CMP Computing and virtualisation
AMZ-STO Storage
AMZ-DB Databases
AMZ-NET Networking
AMZ-SEC Security
AMZ-ID Identity
AMZ-PRV Privacy
AMZ-FAM Family and parental controls
AMZ-ACC Accessibility
AMZ-MKT Marketplaces
AMZ-COM E-commerce
AMZ-FIN Financial mechanisms
AMZ-EDU Education
AMZ-JOB Employment
AMZ-SOC Social platforms
AMZ-MED Multimedia
AMZ-GAM Gaming
AMZ-IOT Internet of Things
AMZ-ROB Robotics
AMZ-LOG Logistics
AMZ-SAT Satellite communications
AMZ-QNT Quantum computing
AMZ-BC Blockchain
AMZ-DAT Data and analytics
AMZ-AUT Automation
AMZ-GOV Governance
AMZ-SUS Sustainability
AMZ-HIS Historical technologies
AMZ-RND Research and development
""")
NAMESPACE_NOTE = "Proposed source-reference namespaces; must not replace existing canonical IDs including the 620 Aetherius ONE registry."

# (id, inventory section, architecture layer, namespace, proposed owner, status)
SECTIONS: list[tuple[str, str, str, str, str, str]] = [
    ("AMZ-01", "Amazon operating system families", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("AMZ-02", "Core operating system architecture (Fire OS/Vega/Linux/Bottlerocket/FreeRTOS)", "kernel", "KRN", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("AMZ-03", "Device and platform coverage", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("AMZ-04", "First-party applications and consumer services", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("AMZ-05", "Amazon AI and intelligent assistant architecture", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("AMZ-06", "System settings and configurations", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("AMZ-07", "Application store and developer marketplace", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("AMZ-08", "Smart-home and Internet of Things architecture", "networking_and_distributed_computing", "NET", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("AMZ-09", "Amazon Web Services infrastructure architecture", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("AMZ-10", "Amazon robotics and physical automation", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("AMZ-11", "Logistics and supply-chain architecture", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("AMZ-12", "Satellite and telecommunications architecture", "networking_and_distributed_computing", "NET", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("AMZ-13", "Amazon commercial ecosystem mechanisms", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("AMZ-14", "Social and community platforms", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("AMZ-15", "Sustainability and resource efficiency", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("AMZ-16", "Historical and discontinued Amazon technologies", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("AMZ-17", "Complete Amazon ecosystem architectural model", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("AMZ-18", "Capabilities Amazon provides that conventional OS often lack", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("AMZ-19", "What is missing from Amazon's unified ecosystem for Aetherius", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("AMZ-20", "Integration into existing Aetherius project architecture", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("AMZ-21", "Official research and development resources", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("AMZ-22", "Recommended master requirements classification namespaces", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
]

VALID_STATUS = {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"}


def validate() -> dict[str, Any]:
    problems: list[str] = []
    layers = {lid for lid, _ in LAYERS}
    ids = [s[0] for s in SECTIONS]
    if len(SECTIONS) != 22 or len(set(ids)) != 22:
        problems.append("expected 22 unique Amazon sections")
    if len(OS_FAMILIES) != 12:
        problems.append(f"expected 12 OS family entries, got {len(OS_FAMILIES)}")
    if len(FIRE_GENERATIONS) != 6:
        problems.append("expected 6 Fire OS generations")
    if len(MISSING_FOR_AETHERIUS) != 40:
        problems.append(f"expected 40 missing capabilities, got {len(MISSING_FOR_AETHERIUS)}")
    if len(NAMESPACES) != 39:
        problems.append(f"expected 39 namespaces, got {len(NAMESPACES)}")
    if len(PROJECT_MAPPING) != 19:
        problems.append(f"expected 19 project mappings, got {len(PROJECT_MAPPING)}")
    if len(RESOURCES) != 16:
        problems.append(f"expected 16 resources, got {len(RESOURCES)}")
    for name, coll in [("OS families", OS_FAMILIES), ("Fire generations", FIRE_GENERATIONS),
                       ("Fire mechanisms", FIRE_MECHANISMS), ("Vega components", VEGA_COMPONENTS),
                       ("Amazon Linux", AMAZON_LINUX_MECHANISMS), ("FreeRTOS", FREERTOS_MECHANISMS),
                       ("device coverage", DEVICE_COVERAGE), ("core apps", CORE_APPS), ("entertainment", ENTERTAINMENT_APPS),
                       ("ecommerce", ECOMMERCE_APPS), ("payments", PAYMENT_MECHANISMS), ("education", EDUCATION_SERVICES),
                       ("employment", EMPLOYMENT_SERVICES), ("Alexa", ALEXA_MECHANISMS), ("AI platforms", AI_PLATFORMS),
                       ("AI mechanisms", AI_MECHANISMS), ("settings UI", SETTINGS_UI), ("settings network", SETTINGS_NETWORK),
                       ("settings security", SETTINGS_SECURITY), ("settings battery", SETTINGS_BATTERY),
                       ("settings accessibility", SETTINGS_ACCESSIBILITY), ("settings family", SETTINGS_FAMILY),
                       ("appstore components", APPSTORE_COMPONENTS), ("smart home apps", SMART_HOME_APPS),
                       ("smart home mechanisms", SMART_HOME_MECHANISMS), ("AWS compute", AWS_COMPUTE),
                       ("AWS storage", AWS_STORAGE), ("AWS databases", AWS_DATABASES), ("AWS DB mechanisms", AWS_DB_MECHANISMS),
                       ("AWS networking", AWS_NETWORKING), ("AWS security", AWS_SECURITY), ("AWS devtools", AWS_DEVTOOLS),
                       ("AWS app integration", AWS_APP_INTEGRATION), ("AWS data science", AWS_DATA_SCIENCE),
                       ("AWS governance", AWS_GOVERNANCE), ("AWS workspaces", AWS_WORKSPACES), ("AWS media", AWS_MEDIA),
                       ("AWS quantum/blockchain", AWS_QUANTUM_BLOCKCHAIN), ("robotics tech", ROBOTICS_TECH),
                       ("robotics mechanisms", ROBOTICS_MECHANISMS), ("logistics", LOGISTICS), ("satellite", SATELLITE_MECHANISMS),
                       ("commercial mechanisms", COMMERCIAL_MECHANISMS), ("social platforms", SOCIAL_PLATFORMS),
                       ("sustainability", SUSTAINABILITY), ("historical tech", HISTORICAL_TECH),
                       ("architectural model", ARCHITECTURAL_MODEL), ("Amazon provides", AMAZON_PROVIDES),
                       ("missing for Aetherius", MISSING_FOR_AETHERIUS), ("project mapping", PROJECT_MAPPING),
                       ("resources", RESOURCES), ("namespaces", NAMESPACES)]:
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
    return {"sections": len(SECTIONS), "os_families": len(OS_FAMILIES), "fire_generations": len(FIRE_GENERATIONS),
            "fire_mechanisms": len(FIRE_MECHANISMS), "vega_components": len(VEGA_COMPONENTS),
            "amazon_linux_mechanisms": len(AMAZON_LINUX_MECHANISMS), "freertos_mechanisms": len(FREERTOS_MECHANISMS),
            "device_coverage": len(DEVICE_COVERAGE), "core_apps": len(CORE_APPS), "entertainment_apps": len(ENTERTAINMENT_APPS),
            "ecommerce_apps": len(ECOMMERCE_APPS), "payment_mechanisms": len(PAYMENT_MECHANISMS),
            "education_services": len(EDUCATION_SERVICES), "employment_services": len(EMPLOYMENT_SERVICES),
            "alexa_mechanisms": len(ALEXA_MECHANISMS), "ai_platforms": len(AI_PLATFORMS), "ai_mechanisms": len(AI_MECHANISMS),
            "settings_ui": len(SETTINGS_UI), "settings_network": len(SETTINGS_NETWORK), "settings_security": len(SETTINGS_SECURITY),
            "settings_battery": len(SETTINGS_BATTERY), "settings_accessibility": len(SETTINGS_ACCESSIBILITY),
            "settings_family": len(SETTINGS_FAMILY), "appstore_components": len(APPSTORE_COMPONENTS),
            "smart_home_apps": len(SMART_HOME_APPS), "smart_home_mechanisms": len(SMART_HOME_MECHANISMS),
            "aws_compute": len(AWS_COMPUTE), "aws_storage": len(AWS_STORAGE), "aws_databases": len(AWS_DATABASES),
            "aws_db_mechanisms": len(AWS_DB_MECHANISMS), "aws_networking": len(AWS_NETWORKING),
            "aws_security": len(AWS_SECURITY), "aws_devtools": len(AWS_DEVTOOLS),
            "aws_app_integration": len(AWS_APP_INTEGRATION), "aws_data_science": len(AWS_DATA_SCIENCE),
            "aws_governance": len(AWS_GOVERNANCE), "aws_workspaces": len(AWS_WORKSPACES), "aws_media": len(AWS_MEDIA),
            "aws_quantum_blockchain": len(AWS_QUANTUM_BLOCKCHAIN), "robotics_tech": len(ROBOTICS_TECH),
            "robotics_mechanisms": len(ROBOTICS_MECHANISMS), "logistics": len(LOGISTICS),
            "satellite_mechanisms": len(SATELLITE_MECHANISMS), "commercial_mechanisms": len(COMMERCIAL_MECHANISMS),
            "social_platforms": len(SOCIAL_PLATFORMS), "sustainability": len(SUSTAINABILITY),
            "historical_tech": len(HISTORICAL_TECH), "architectural_model": len(ARCHITECTURAL_MODEL),
            "amazon_provides": len(AMAZON_PROVIDES), "missing_for_aetherius": len(MISSING_FOR_AETHERIUS),
            "project_mapping": len(PROJECT_MAPPING), "resources": len(RESOURCES), "namespaces": len(NAMESPACES), "problems": []}


def catalog() -> list[dict[str, Any]]:
    return [{"id": sid, "section": title, "architecture_layer": layer, "namespace": ns, "proposed_owner": owner, "status": status, "implementation_claim": False}
            for sid, title, layer, ns, owner, status in SECTIONS]


def gap_summary() -> dict[str, Any]:
    return {
        "by_status": dict(sorted(Counter(s[5] for s in SECTIONS).items())),
        "reference_only": [s[0] for s in SECTIONS if s[5] == "REFERENCE_BASELINE_ONLY"],
        "partial_local_analogue": [s[0] for s in SECTIONS if s[5] == "PARTIAL_LOCAL_ANALOGUE"],
        "proposed_extension": [s[0] for s in SECTIONS if s[5] == "PROPOSED_EXTENSION"],
        "note": "Reference inventory crosswalk only; not an Amazon parity or implementation claim.",
    }


def render_markdown() -> str:
    v = validate()
    md = ["# Amazon operating-system and technology ecosystem reference baseline — Aetherius OS crosswalk", "",
          "**Status:** owner-supplied Amazon catalog mapped to Aetherius architecture. **No Amazon parity, internal-service audit or implementation completion is claimed.**", "",
          f"Sections: {v['sections']} · OS families: {v['os_families']} · Device categories: {v['device_coverage']} · Alexa mechanisms: {v['alexa_mechanisms']} · AI platforms: {v['ai_platforms']} · AWS compute services: {v['aws_compute']} · Missing-for-Aetherius proposals: {v['missing_for_aetherius']} · Namespaces: {v['namespaces']}", "",
          "## Section crosswalk", "", "| Ref ID | Amazon inventory section | Architecture layer | Namespace | Proposed owner | Status |", "|---|---|---|---|---|---|"]
    for row in catalog():
        md.append(f"| {row['id']} | {row['section']} | `{row['architecture_layer']}` | `{row['namespace']}` | {row['proposed_owner']} | {row['status']} |")
    md += ["", "## Reference inventory families", "",
           f"- OS families: {len(OS_FAMILIES)}; Fire OS generations: {len(FIRE_GENERATIONS)}; Fire mechanisms: {len(FIRE_MECHANISMS)}; Vega components: {len(VEGA_COMPONENTS)}; Amazon Linux mechanisms: {len(AMAZON_LINUX_MECHANISMS)}; FreeRTOS mechanisms: {len(FREERTOS_MECHANISMS)}",
           f"- Device/platform categories: {len(DEVICE_COVERAGE)}; core apps: {len(CORE_APPS)}; entertainment: {len(ENTERTAINMENT_APPS)}; e-commerce: {len(ECOMMERCE_APPS)}; payments: {len(PAYMENT_MECHANISMS)}; education: {len(EDUCATION_SERVICES)}; employment: {len(EMPLOYMENT_SERVICES)}",
           f"- Alexa mechanisms: {len(ALEXA_MECHANISMS)}; AI platforms: {len(AI_PLATFORMS)}; AI mechanisms: {len(AI_MECHANISMS)}",
           f"- Settings: UI {len(SETTINGS_UI)}, network {len(SETTINGS_NETWORK)}, security {len(SETTINGS_SECURITY)}, battery/hardware {len(SETTINGS_BATTERY)}, accessibility {len(SETTINGS_ACCESSIBILITY)}, family {len(SETTINGS_FAMILY)}",
           f"- Appstore components: {len(APPSTORE_COMPONENTS)}; Smart Home apps/platforms: {len(SMART_HOME_APPS)}; Smart Home mechanisms: {len(SMART_HOME_MECHANISMS)}",
           f"- AWS: compute {len(AWS_COMPUTE)}, storage {len(AWS_STORAGE)}, databases {len(AWS_DATABASES)}, DB mechanisms {len(AWS_DB_MECHANISMS)}, networking {len(AWS_NETWORKING)}, security {len(AWS_SECURITY)}, devtools {len(AWS_DEVTOOLS)}, app integration {len(AWS_APP_INTEGRATION)}, data science {len(AWS_DATA_SCIENCE)}, governance {len(AWS_GOVERNANCE)}, workspaces {len(AWS_WORKSPACES)}, media {len(AWS_MEDIA)}, quantum/blockchain {len(AWS_QUANTUM_BLOCKCHAIN)}",
           f"- Robotics tech: {len(ROBOTICS_TECH)}; robotics mechanisms: {len(ROBOTICS_MECHANISMS)}; logistics: {len(LOGISTICS)}; satellite mechanisms: {len(SATELLITE_MECHANISMS)}",
           f"- Commercial mechanisms: {len(COMMERCIAL_MECHANISMS)}; social platforms: {len(SOCIAL_PLATFORMS)}; sustainability: {len(SUSTAINABILITY)}; historical tech: {len(HISTORICAL_TECH)}",
           f"- Architectural model layers: {len(ARCHITECTURAL_MODEL)}; Amazon-provided differentiators: {len(AMAZON_PROVIDES)}; missing-for-Aetherius proposals: {len(MISSING_FOR_AETHERIUS)}; mappings: {len(PROJECT_MAPPING)}; resources: {len(RESOURCES)}; namespaces: {len(NAMESPACES)}", "",
           "## Operating-system families", "", ", ".join(OS_FAMILIES), "",
           "## Key limitation notes", "",
           f"- Vega: {VEGA_NOTE}", f"- Bottlerocket: {BOTTLEROCKET_NOTE}", f"- Payments: {PAYMENT_NOTE}",
           f"- AWS storage: {AWS_STORAGE_NOTE}", f"- AWS workspaces: {AWS_WORKSPACE_NOTE}", f"- Architecture model: {MODEL_NOTE}",
           f"- Namespaces: {NAMESPACE_NOTE}", "",
           "## Proposed missing capabilities for Aetherius", "", *[f"- {x}" for x in MISSING_FOR_AETHERIUS], "",
           "## Proposed project mapping", "", "| Aetherius project | Amazon references |", "|---|---|"] + [f"| {a} | {b} |" for a, b in PROJECT_MAPPING] + ["", "## Proposed master requirement namespaces", "", ", ".join(NAMESPACES), "",
           "## Explicit limitations", "",
           "- Amazon is a multi-platform technology and commercial ecosystem, not a single general-purpose consumer desktop OS.",
           "- Inventory is a consolidated public architecture reference, not exhaustive internal microservices, firmware, APIs or Appstore applications; lifecycle/availability require verification.",
           "- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (kernel/HAL sim, AI registry/protocols, agent approval/automation sim, communication/mesh simulation, security/governance tooling) — not parity.",
           "- Satellite, robotics, quantum and sustainability items are architecture/use-case categories, not claims of universal availability or implemented capability.",
           "- Proposed missing capabilities, project mappings and AMZ namespaces are provisional; they do not replace existing canonical IDs or the 620 Aetherius ONE registry.",
           "- All sections remain L0 reference items until implemented/tested/independently verified; seeding as L0 blocks release."]
    return "\n".join(md) + "\n"


__all__ = [name for name in globals() if name.isupper()] + ["validate", "catalog", "gap_summary", "render_markdown"]
