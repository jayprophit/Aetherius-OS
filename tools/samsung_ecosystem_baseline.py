"""Samsung ecosystem reference baseline mapped to Aetherius OS.

Owner-supplied Samsung/One UI/Galaxy/Knox/SmartThings/Tizen inventory.
Reference only; no Samsung parity, firmware or implementation claim.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

from tools.architecture_registry import NAMESPACE_LAYERS, LAYERS

def _lines(text: str) -> list[str]:
    return [line.strip() for line in text.strip().splitlines() if line.strip()]

PLATFORMS = _lines("""
One UI
Android
Android Open Source Project (AOSP)
One UI Watch
Wear OS
Tizen OS
Windows
Samsung DeX
Samsung Knox
SmartThings
Galaxy AI
Samsung Account
Samsung Cloud
Samsung Experience
TouchWiz
Bada OS
Samsung XR platform
Embedded firmware
""")

NATIVE_APPS = _lines("""
Samsung Phone
Samsung Contacts
Samsung Messages
Samsung Calendar
Samsung Clock
Samsung Calculator
Samsung Camera
Samsung Gallery
Samsung My Files
Samsung Notes
Samsung Reminder
Samsung Email
Samsung Voice Recorder
Samsung Music
Samsung Video Player
Samsung Browser / Internet
Samsung Keyboard
Samsung Dictionary
Samsung Weather
Samsung Members
Samsung Shop
Samsung News
Samsung Free
Samsung Global Goals
Samsung Kids
Samsung Health
Samsung Health Monitor
Samsung Wallet
Samsung Pass
Samsung Find
Samsung SmartThings
Samsung Smart Switch
Samsung Flow
Samsung DeX
Samsung Cloud
Samsung Quick Share
Samsung Galaxy Store
Samsung Galaxy Themes
Samsung Good Lock
Samsung Gaming Hub
Samsung Game Booster
Samsung TV Plus
Samsung PENUP
Samsung Expert RAW
Samsung Galaxy Enhance-X
Samsung Camera Assistant
Samsung Galaxy Wearable
Samsung Smart Call
Samsung Blockchain Wallet
Samsung Blockchain Keystore
Samsung Secure Folder
Samsung Device Care
Samsung Modes and Routines
Samsung Bixby
Samsung Visit In
Samsung Checkout
Samsung Push Service
Samsung Accessibility
Samsung Capture
Samsung AR Zone
Samsung AR Emoji
Samsung Smart View
Samsung Multi Control
Samsung Second Screen
""")

GALAXY_AI = _lines("""
Bixby
Google Gemini integration
Now Brief
Now Bar
Now Nudge
Personal Data Engine
AI Select
Circle to Search
Live Translate
Interpreter
Writing Assist
Chat Assist
Note Assist
Transcript Assist
Browsing Assist
Call transcription
Call summaries
Photo Assist
Generative Edit
Drawing Assist
Sketch to Image
Portrait Studio
Object Eraser
Audio Eraser
Instant Slow-mo
AI Zoom
AI Nightography
Intelligent camera recognition
AI wallpaper generation
AI health insights
Energy Score
AI search
AI autofill
AI keyboard suggestions
AI accessibility
AI battery management
AI device optimisation
On-device inference
Cloud inference
Hybrid inference
""")

COMMUNICATIONS = _lines("""
Phone
Contacts
Messaging
Video calling
Wi-Fi calling
VoLTE
VoNR
Call forwarding
Call waiting
Conference calling
Call screening
Smart Call
Call recording
Text Call
Live Translate
Visual voicemail
Dual SIM
eSIM
Call and text on other devices
Emergency calling
Satellite communication
Nearby device discovery
Contact sharing
Emergency SOS
Emergency contacts
""")

PRODUCTIVITY = _lines("""
Samsung Notes
Samsung Calendar
Samsung Reminder
Samsung Email
My Files
Samsung DeX
Samsung Flow
Microsoft Word
Microsoft Excel
Microsoft PowerPoint
Microsoft OneNote
Microsoft Outlook
Microsoft OneDrive
Microsoft 365
Google Docs
Google Sheets
Google Slides
Google Drive
Google Keep
PDF viewer
PDF annotation
Document scanner
Optical character recognition
Handwriting recognition
Clipboard manager
Shared clipboard
Drag and drop
Multi-window
App pairs
Pop-up view
Edge panels
Taskbar
Multiple workspaces
External display
""")

CAMERA_CREATIVE = _lines("""
Camera
Expert RAW
Camera Assistant
Gallery
Photo Editor
Video Editor
Galaxy Enhance-X
PENUP
AR Zone
AR Emoji / Galaxy Avatar
AR Doodle
Deco Pic
Portrait mode
Night mode
Pro mode
Pro Video
Panorama
Food mode
Macro photography
Astrophoto
Hyperlapse
Slow motion
Dual recording
Single Take
Motion Photo
HDR photography
HDR video
Video stabilisation
Optical stabilisation
Electronic stabilisation
Focus tracking
Camera filters
LUT support
Log video
RAW processing
Background removal
Object removal
Image remastering
Screen recording
Scrolling screenshot
Screenshot annotation
GIF creation
Video wallpapers
Photo albums
Face grouping
Visual search
Shared albums
""")

SPEN = _lines("""
Air Command
Air Actions
Air View
Screen Off Memo
Screen Write
Smart Select / AI Select
Translate
Magnify
Glance
Live Message
PENUP
Handwriting conversion
PDF annotation
Pressure sensitivity
Tilt recognition
Palm rejection
Stylus shortcuts
S Pen to text
Remote camera control
Stylus sound effects
Stylus pointer configuration
Stylus tracking
Pentastic
Multiple S Pen support
""")

ENTERTAINMENT = _lines("""
Samsung TV Plus
Samsung Music
Samsung Video Player
Gaming Hub
Game Booster
Game Plugins
Game Booster Plus
Perf Z
Game Clock
Game Launcher
Game Optimizing Service
Instant Plays
Cloud gaming
Controller support
Game recording
Gaming notifications
Gaming performance profiles
Frame-rate management
Touch-response optimisation
Thermal management
Gaming Hub for TV
Smart TV Game Bar
Motion enhancement
Variable refresh rate
Auto Low Latency Mode
HDR gaming
Dolby Atmos
Multi View
Ambient Mode
Art Mode
Samsung Art Store
""")

GOOGLE_APPS = _lines("""
Google Play Store
Google Play Services
Google Play Protect
Google Search
Google Chrome
Google Gemini
Google Assistant
Gmail
Google Maps
Google Earth
YouTube
YouTube Music
Google Photos
Google Drive
Google One
Google Calendar
Google Contacts
Google Messages
Google Meet
Google Wallet
Google Home
Google Lens
Google Translate
Google Keep
Google Tasks
Google Docs
Google Sheets
Google Slides
Google Play Books
Google Play Games
Google TV
Google News
Google Family Link
Google Find Hub
Google Authenticator
Google Password Manager
Android Auto
Android System WebView
Health Connect
Google Cast
Google Quick Share
Google Accessibility Suite
Google TalkBack
Google Voice Access
""")

SETTINGS_CATEGORIES = _lines("""
Samsung Account
Connections
Connected devices
Galaxy AI
Modes and Routines
Sounds and vibration
Notifications
Display
Battery
Wallpaper and style
Themes
Home screen
Lock screen and AOD
Security and privacy
Location
Safety and emergency
Accounts and backup
Google
Advanced features
Digital Wellbeing
Parental controls
Device Care
Apps
General management
Accessibility
Software update
About phone/tablet
Developer options
""")

CONNECTIONS = _lines("""
Wi-Fi
Intelligent Wi-Fi
Wi-Fi Direct
Wi-Fi hotspot
Bluetooth
Bluetooth tethering
USB tethering
Mobile networks
SIM manager
Access Point Names
NFC
Contactless payments
Ultra-wideband
Airplane mode
VPN
Private DNS
Data usage
Data Saver
Network diagnostics
Ethernet
Printing
Nearby device scanning
Mobile network switching
Wireless emergency alerts
MAC randomisation
Wi-Fi security
Secure Wi-Fi
Network reset
""")

DISPLAY = _lines("""
Brightness
Extra brightness
Extra dim
Adaptive brightness
Dark mode
Light mode
Eye Comfort Shield
Adaptive colour tone
Motion smoothness
Screen resolution
Screen mode
White balance
Font size
Font style
Screen zoom
Screen timeout
Navigation bar
Edge panels
Accidental touch protection
Touch sensitivity
Screen saver
Always On Display
Auto rotation
Full-screen applications
Camera cutout
Cover screen
Flex Mode
Taskbar
Multi-window
External display
Screen continuity
""")

AUDIO = _lines("""
Sound mode
Ringtone
Notification sound
System sounds
Media volume
Call volume
Alarm volume
Vibration intensity
Vibration patterns
Dolby Atmos
Equaliser
Adapt Sound
Separate App Sound
Dual Audio
Bluetooth audio codecs
Media output selector
Hearing enhancement
Sound Assistant
UHQ upscaler
360 Audio
Head tracking
Microphone modes
Audio sharing
Volume limits
Haptic feedback
""")

NOTIFICATIONS = _lines("""
Application notifications
Notification categories
Notification history
Notification badges
Lock-screen notifications
Notification privacy
Pop-up notifications
Edge lighting
Do Not Disturb
Priority notifications
Notification snoozing
Conversation notifications
Notification reminders
Notification grouping
Notification channels
Now Bar
Quick Settings
Flash notifications
NotiStar
Notification synchronisation
""")

BATTERY = _lines("""
Battery usage
Adaptive Battery
Power Saving
Background usage limits
Sleeping apps
Deep sleeping apps
Never sleeping apps
Battery protection
Adaptive charging
Fast charging
Wireless charging
Wireless PowerShare
Charging schedules
Battery health diagnostics
Performance profiles
Thermal throttling
CPU scheduling
GPU optimisation
Memory management
RAM Plus
Storage management
Automatic optimisation
Auto restart
Application crash monitoring
Malware scanning
Device diagnostics
Maintenance Mode
Storage cleanup
""")

SECURITY = _lines("""
Samsung Knox
Knox Vault
Secure Boot
Trusted Boot
Android Verified Boot
Hardware root of trust
Trusted Execution Environment
Hardware-backed Keystore
StrongBox
Secure Folder
File-based encryption
Metadata encryption
SELinux
Application sandboxing
Application signing
Runtime permissions
Permission Manager
Privacy Dashboard
Camera privacy indicator
Microphone privacy indicator
Camera access switch
Microphone access switch
Clipboard privacy
Fingerprint authentication
Facial recognition
PIN authentication
Password authentication
Pattern authentication
Passkeys
Samsung Pass
Auto Blocker
Maximum Restrictions
USB protection
Unknown app installation
Google Play Protect
Security updates
Remote locking
Remote wiping
Theft protection
Offline finding
Secure Wi-Fi
SIM lock
Device attestation
Knox Warranty Bit
Knox Matrix
Knox Enhanced Encrypted Data Protection
Maintenance Mode
Work profile
Certificate management
VPN management
Private sharing
Account recovery
Multifactor authentication
""")

ACCESSIBILITY = _lines("""
TalkBack
Voice Assistant
Voice Access
Assistant Menu
Universal Switch
Magnification
High-contrast fonts
High-contrast keyboard
Colour correction
Colour inversion
Reduce transparency
Reduce animations
Extra dim
Large text
Live Caption
Live Transcribe
Sound notifications
Hearing aid support
Mono audio
Left/right sound balance
Flash notifications
Interaction control
Touch and hold delay
Tap duration
Ignore repeated touches
Accessibility shortcuts
Answering and ending calls
Text-to-speech
Speech recognition
Keyboard accessibility
Relumino mode
Audio descriptions
""")

GENERAL_INPUT = _lines("""
System language
Application languages
Regional formats
Date and time
Samsung Keyboard
Physical keyboard
Mouse and trackpad
Predictive text
Autocorrection
Text shortcuts
Clipboard
Voice typing
Handwriting input
Multilingual typing
Keyboard toolbar
Emoji and stickers
Keyboard themes
Autofill service
Text-to-speech engine
Spell checker
Reset settings
Factory reset
""")

GOOD_LOCK = _lines("""
Good Lock
Home Up
LockStar
ClockFace
QuickStar
NavStar
Theme Park
Wonderland
Keys Cafe
Pentastic
MultiStar
NotiStar
Nice Catch
Nice Shot
One Hand Operation+
Routines+
RegiStar
Camera Assistant
Sound Assistant
Edge Touch
Edge Lighting+
Display Assistant
Game Plugins
Good Guardians
Galaxy App Booster
Battery Tracker
Battery Guardian
Thermal Guardian
Memory Guardian
Media File Guardian
""")

AUTOMATION = _lines("""
Modes
Sleep mode
Work mode
Driving mode
Exercise mode
Relax mode
Custom modes
Routines
Time triggers
Location triggers
Wi-Fi triggers
Bluetooth triggers
Battery triggers
Charging triggers
Application triggers
Device posture triggers
NFC triggers
Fingerprint triggers
S Pen triggers
Button triggers
Touch macros
SmartThings routines
Bixby commands
Routine sharing
Conditional logic
Multiple actions
Automation history
Context recognition
""")

WIDGETS = _lines("""
One UI Home
Application drawer
Home-screen widgets
Widget stacks
Lock-screen widgets
Always-on widgets
Weather widgets
Calendar widgets
Battery widgets
Health widgets
SmartThings widgets
Music widgets
Clock widgets
Notes widgets
Reminder widgets
Contact widgets
Application shortcuts
Edge panels
Quick panel
Finder
Recent applications
Floating windows
Split screen
Application folders
Dynamic wallpapers
Galaxy Themes
Icon packs
Gesture navigation
One-handed mode
Cover-screen launcher
Flex Mode panel
""")

DEX = _lines("""
Desktop shell
Desktop launcher
Taskbar
Window manager
Resizable windows
Window snapping
Full-screen applications
Multiple workspaces
External monitors
Wireless DeX
Wired DeX
Keyboard support
Mouse support
Trackpad support
Phone as touchpad
Desktop shortcuts
Context menus
Drag and drop
Desktop notifications
File manager
Application compatibility
Presentation mode
Display resolution settings
Independent screen usage
Multi-window multitasking
USB hub support
""")

CONTINUITY = _lines("""
Quick Share
Samsung Flow
Multi Control
Second Screen
Smart View
Link to Windows
Phone Link
Continue apps on other devices
Shared clipboard
Call and text on other devices
Samsung Notes Sync
Samsung Internet Sync
Auto Switch
Easy Pair
Auto Hotspot
Storage Share
Camera sharing
Samsung Find
SmartThings
Galaxy Buds connectivity
Galaxy Watch connectivity
Galaxy Ring connectivity
Samsung Account
Cloud synchronisation
Device registration
Cross-device authentication
Cross-device security
""")

GALAXY_BOOK = _lines("""
Samsung Settings
Samsung Update
Samsung Recovery
Samsung Device Care
Samsung Notes
Samsung Flow
Samsung Gallery
Samsung Account
Samsung Pass
Samsung Find
Samsung Studio
Samsung Screen Recorder
Samsung Quick Search
Samsung File Tracker
Samsung Multi Control
Samsung Second Screen
Samsung Quick Share
Samsung Smart Switch
SmartThings
Galaxy Book Experience
Samsung Device Security
Samsung Security
Samsung PC Cleaner
Samsung Battery Manager
Samsung Display Manager
Samsung Settings Services
Samsung Continuity Service
Microsoft Windows
Microsoft Copilot
Microsoft Phone Link
""")

WATCH = _lines("""
One UI Watch
Wear OS
Samsung Health
Samsung Health Monitor
Phone
Contacts
Messages
Calendar
Clock
Alarm
Timer
Stopwatch
Weather
Calculator
Voice Recorder
Samsung Wallet
Bixby
Gemini
Google Maps
Google Play Store
SmartThings
Camera Controller
Media Controller
Find My Phone
Samsung Find
Compass
GPS
Workout tracking
Sleep tracking
Emergency SOS
Fall detection
Watch faces
Complications
Tiles
Gesture controls
Water Lock
Theatre mode
Bedtime mode
Power saving
LTE connectivity
Bluetooth connectivity
Wi-Fi connectivity
Watch backup
Remote notifications
""")

HEALTH = _lines("""
Step counting
Heart rate
ECG
Blood oxygen
Blood pressure
Body composition
Skin temperature
Sleep duration
Sleep stages
Sleep coaching
Sleep apnoea screening
Stress monitoring
Energy Score
Activity goals
Exercise recognition
Running coaching
Cycling tracking
Swimming tracking
GPS route tracking
Heart-rate zones
VO2 max estimation
Nutrition tracking
Hydration tracking
Weight management
Medication tracking
Menstrual cycle tracking
Mindfulness
Breathing exercises
Health reports
Health-data synchronisation
Health Connect
Samsung Health Data SDK
Samsung Health Sensor SDK
PPG sensor
ECG sensor
BIA sensor
Accelerometer
Gyroscope
Barometer
Temperature sensor
""")

RING = _lines("""
Samsung Health integration
Sleep tracking
Heart-rate tracking
Skin temperature
Activity recognition
Energy Score
Gesture controls
Battery management
Charging case
Find My Ring
Sensor fusion
Bluetooth communication
Firmware updates
Wear detection
""")

BUDS = _lines("""
Galaxy Wearable
Active Noise Cancellation
Ambient Sound
Adaptive Noise Control
Voice Detect
360 Audio
Head tracking
Equaliser
Earbud fit test
Touch controls
Pinch controls
Voice commands
Auto Switch
Find My Earbuds
Microphone processing
Wind noise reduction
Bluetooth LE Audio
Auracast
Gaming mode
Hearing assistance
Firmware updates
Charging status
""")

SMARTTHINGS = _lines("""
SmartThings Home
SmartThings Hub
SmartThings Energy
SmartThings Find
SmartThings Home Monitor
SmartThings Pet Care
SmartThings Cooking / Food
SmartThings Clothing Care
SmartThings Air Care
SmartThings Home Care
SmartThings Map View
SmartThings Routines
SmartThings Scenes
SmartThings Family Care
SmartThings Station
SmartThings Edge
SmartThings API
SmartThings CLI
Device profiles
Device capabilities
Device discovery
Device provisioning
Geofencing
Presence detection
Device groups
Room management
Multiple locations
Shared home access
Device event subscriptions
Local execution
Cloud execution
Remote access
Energy dashboards
Automation scheduling
Sensor triggers
Notification alerts
""")

IOT_PROTOCOLS = _lines("""
Matter
Thread
Zigbee
Z-Wave
Bluetooth
Bluetooth Low Energy
Wi-Fi
Ethernet
NFC
UWB
MQTT
HTTPS
WebSockets
REST APIs
IPv6
mDNS
TLS
OAuth
Device certificates
Over-the-air updates
""")

APPLIANCES = _lines("""
Refrigerators
Family Hub refrigerators
Washing machines
Dryers
Washer-dryers
Dishwashers
Ovens
Microwaves
Induction hobs
Range hoods
Robot vacuum cleaners
Air conditioners
Heat pumps
Air purifiers
Smart thermostats
Smart lighting
Smart plugs
Smart switches
Door locks
Doorbells
Security cameras
Motion sensors
Contact sensors
Water leak sensors
Smoke detectors
Temperature sensors
Humidity sensors
Energy meters
Solar systems
Battery storage
EV chargers
Smart blinds
Irrigation systems
Pet feeders
SmartTags
""")

TV = _lines("""
Tizen OS
Smart Hub
Samsung TV Plus
Samsung Gaming Hub
Samsung Art Store
Samsung Internet
SmartThings
Bixby
Samsung Daily+
Samsung Health
Multi View
Ambient Mode
Art Mode
AirPlay
Smart View
Wireless DeX
Workspace
Remote PC
Universal Guide
Universal Remote
HDMI-CEC / Anynet+
HDMI eARC
Q-Symphony
Adaptive Sound
Object Tracking Sound
Game Bar
Filmmaker Mode
HDR10+
Adaptive Picture
Accessibility settings
Parental controls
Channel management
Electronic programme guide
Screen sharing
TV firmware updates
""")

AUTOMOTIVE = _lines("""
Android Auto
SmartThings vehicle integration
Digital Key
Samsung Wallet vehicle keys
UWB vehicle access
NFC vehicle keys
Bluetooth vehicle connection
Driving Mode
Navigation
Hands-free calling
Voice assistant
Media streaming
Vehicle location
EV charging integration
Home-to-car automation
Car-to-home automation
Samsung Exynos Auto
Samsung automotive memory
Harman Digital Cockpit
Harman connected-car systems
Automotive OTA systems
""")

XR = _lines("""
Android XR
Samsung Galaxy XR ecosystem
Spatial computing
Mixed reality
Virtual reality
Augmented reality
Hand tracking
Eye tracking
Head tracking
Spatial mapping
Passthrough
Spatial audio
Virtual displays
AI assistance
Controller input
Immersive applications
OpenXR
ARCore
Motion sensors
Spatial anchors
Guardian boundaries
""")

WALLET_IDENTITY = _lines("""
Samsung Wallet
Samsung Pay
Samsung Pass
Payment cards
Loyalty cards
Membership cards
Boarding passes
Event tickets
Digital keys
Digital identity
Transit cards
Coupons
Gift cards
Biometric authentication
Payment tokenisation
NFC payments
Secure element
Transaction history
Wallet backup
Blockchain Wallet
Blockchain Keystore
Wallet SDK
Wallet partner APIs
""")

MARKETPLACE = _lines("""
Galaxy Store
Galaxy Themes
Samsung Art Store
Galaxy Store Seller Portal
Samsung IAP SDK
Subscription management
Application licensing
Application updates
Application reviews
Application ratings
Application discovery
Application categories
Application localisation
Age ratings
Application moderation
Application signing
Developer verification
Payment processing
Promotional campaigns
Coupons
Digital receipts
Refund management
Revenue reporting
Samsung Shop
Samsung Rewards
Samsung Members
Samsung Care+
Samsung Checkout
""")

CLOUD = _lines("""
Samsung Account
Samsung Cloud
Device backup
Settings synchronisation
Contact synchronisation
Calendar synchronisation
Notes synchronisation
Reminder synchronisation
Browser synchronisation
Wi-Fi configuration backup
Application configuration backup
Call history backup
Message backup
Wearable backup
Temporary Cloud Backup
Device restoration
Smart Switch
Microsoft OneDrive integration
Enhanced data protection
Account recovery
Trusted device management
Session management
Cloud deletion
Remote device management
""")

KNOX_ENTERPRISE = _lines("""
Knox Platform for Enterprise
Knox Suite
Knox Manage
Knox Mobile Enrollment
Knox Configure
Knox E-FOTA
Knox Asset Intelligence
Knox Remote Support
Knox Capture
Knox Guard
Knox Service Plugin
Knox Matrix
Knox Vault
Android Enterprise
Work Profile
Fully managed devices
Dedicated devices
Application allowlisting
Application blocklisting
Managed configurations
Managed Google Play
Remote lock
Remote wipe
Certificate provisioning
VPN provisioning
Per-app VPN
Compliance monitoring
Device inventory
Security attestation
Firmware version control
Kiosk mode
Hardware key remapping
Zero-touch provisioning
Role-based access
Audit logging
Enterprise SSO
Data loss prevention
""")

DEV_TOOLS = _lines("""
Android SDK
Android NDK
Android Studio
Jetpack
Jetpack Compose
Samsung Mobile SDKs
Samsung Health Data SDK
Samsung Health Sensor SDK
Samsung Wallet SDK
Samsung IAP SDK
Samsung Knox SDK
Samsung Blockchain SDK
Samsung DeX developer guidance
Samsung Galaxy Themes tools
Galaxy GameDev
Galaxy Emulator Skin
Remote Test Lab
Watch Face Studio
Watch Face Format
Wear OS SDK
Tizen Studio
Tizen Web APIs
Tizen Native APIs
Tizen .NET
Smart TV SDK
Smart Signage SDK
Smart Hospitality Display tools
SmartThings SDKs
SmartThings API
SmartThings CLI
SmartThings Edge Drivers
Matter SDK
Samsung Browser developer tools
WebView
Progressive Web Apps
OpenXR
ARCore
Vulkan
OpenGL ES
Android NNAPI
TensorFlow Lite / LiteRT
Samsung Open Source Release Center
Samsung Developer Portal
""")

KERNEL_LOW_LEVEL = _lines("""
Kernel
Bootloader
Boot chain
CPU scheduler
Memory manager
Process manager
Thread manager
Interrupt manager
Device drivers
Hardware Abstraction Layer
Binder IPC
SELinux
Linux capabilities
Control groups
Seccomp
Namespaces
Virtual memory
zRAM
Low-memory killer daemon
Filesystems
Block storage
UFS controller
USB stack
Network stack
Bluetooth stack
Wi-Fi stack
Cellular modem
Radio Interface Layer
Power manager
Thermal framework
CPU frequency scaling
GPU frequency scaling
Suspend and resume
Watchdog
Kernel logging
Crash dumps
Cryptographic subsystem
Key management
Trusted execution
Secure storage
Firmware management
OTA updates
Recovery environment
Factory reset
A/B update mechanisms
Android Mainline
""")

ANDROID_SERVICES = _lines("""
Android Runtime (ART)
Zygote
System Server
Activity Manager
Window Manager
Package Manager
Permission Manager
Resource Manager
Notification Manager
Power Manager
Battery Manager
Display Manager
Input Manager
Audio Manager
Camera Service
Media Framework
Media Codec
SurfaceFlinger
Hardware Composer
Sensor Service
Location Manager
Connectivity Manager
Telephony Manager
Bluetooth Manager
Wi-Fi Manager
USB Manager
NFC Service
Storage Manager
Download Manager
Account Manager
Content Providers
Clipboard Service
Job Scheduler
Alarm Manager
Accessibility Manager
Autofill Manager
Credential Manager
Biometric Service
Device Policy Manager
Backup Manager
Print Framework
Wallpaper Manager
WebView
Text-to-Speech
Speech Recognition
VPN Service
Android Debug Bridge
Logcat
Perfetto
StatsD
Tombstones
Media DRM
Health Connect
""")

HARDWARE = _lines("""
CPU
GPU
NPU
DSP
ISP
Cellular modem
GNSS
Wi-Fi controller
Bluetooth controller
NFC controller
UWB controller
Accelerometer
Gyroscope
Magnetometer
Proximity sensor
Ambient light sensor
Barometer
Fingerprint sensor
Camera sensors
Depth sensing
Hall sensor
Hinge sensors
Touch digitiser
Stylus digitiser
Microphone array
Speaker system
Haptic actuator
Battery controller
Thermal sensors
Secure processor
Display controller
USB controller
Storage controller
Wireless charging controller
Optical health sensors
Bioelectrical sensors
""")

DEV_OPTIONS = _lines("""
Developer options
USB debugging
Wireless debugging
ADB
OEM unlocking
Bug reports
Running services
Memory statistics
GPU rendering profiling
Layout bounds
Pointer location
Show taps
Animation scales
Background process limits
Don't keep activities
Force RTL layout
Bluetooth codec settings
Bluetooth AVRCP configuration
Default USB configuration
Wi-Fi verbose logging
Mobile data always active
Mock location application
Strict mode
Force activities resizable
Freeform windows
Display cutout simulation
Minimum width
Refresh-rate display
GPU debugging
System tracing
DSU Loader
Log buffer configuration
Application compatibility changes
WebView implementation
Bluetooth HCI snoop log
Hardware diagnostics
Recovery mode
Download mode
""")

EDUCATION_FAMILY = _lines("""
Samsung Kids
Google Family Link
Screen-time limits
Application restrictions
Content restrictions
Child profiles
Parent authentication
Educational applications
Interactive displays
Samsung Classroom solutions
Samsung Solve for Tomorrow
Samsung Innovation Campus
Samsung Global Goals
PENUP
Digital handwriting
Shared family calendars
Family device finding
Family health features
""")

INDUSTRIAL = _lines("""
Samsung Smart Signage
Samsung VXT
Samsung MagicINFO
Samsung Hospitality
Samsung LYNK Cloud
Samsung Interactive Displays
Samsung Business TV
Samsung rugged mobile devices
Knox Capture
Knox enterprise management
Samsung HVAC controls
Samsung SmartThings Pro
Samsung b.IoT
Samsung semiconductor platforms
Exynos processors
Samsung Foundry
Samsung memory systems
Samsung automotive platforms
Samsung Networks
Private 5G infrastructure
Virtualised RAN
Open RAN
Samsung medical imaging ecosystem
Samsung Medison systems
Samsung SDS
Samsung SDS Brightics AI
Samsung SDS Brity
Samsung SDS FabriX
Samsung SDS Cello
Samsung SDS Nexledger
""")

LEGACY = _lines("""
Bada OS
TouchWiz
Samsung Experience
S Voice
S Health
Samsung Apps
Samsung Kies
SideSync
Samsung Link
AllShare
ChatON
Samsung Milk Music
Samsung Gear VR
Samsung Gear Manager
Samsung Gear ecosystem
Tizen mobile
Linux on DeX
Samsung Bixby Vision
Samsung Daily
Samsung Free
Samsung XR / VR video services
Samsung MirrorLink
Samsung Social Hub
Samsung Readers Hub
Samsung Video Hub
Samsung Music Hub
Samsung Game Hub
Samsung S Translator
Samsung S Note
Samsung S Beam
Samsung Smart Stay
Samsung Smart Scroll
Samsung Air Gesture
Samsung Smart Pause
Samsung WatchON
Samsung Group Play
""")

AETHERIUS_MAPPING = [
    ("Aetherius Shell", "One UI"), ("Aetherius Desktop", "Samsung DeX"), ("Aetherius ONE", "Galaxy AI and Bixby"),
    ("Genesis Intelligence", "Personalised intelligence and context processing"), ("Aetherius Guard", "Samsung Knox"),
    ("Aetherius Vault", "Knox Vault and Secure Folder"), ("Aetherius Connect", "Galaxy connected experience"),
    ("Aetherius Home", "SmartThings"), ("Aetherius Health", "Samsung Health"), ("Aetherius Wallet", "Samsung Wallet"),
    ("Aetherius Identity", "Samsung Account"), ("Aetherius Cloud", "Samsung Cloud"), ("Aetherius Store", "Galaxy Store"),
    ("Aetherius Studio", "Samsung creative applications"), ("Aetherius Notes", "Samsung Notes"),
    ("Aetherius Browser", "Samsung Browser"), ("Aetherius Gaming", "Gaming Hub"), ("Aetherius Automate", "Modes and Routines"),
    ("Aetherius Extensions", "Good Lock"), ("Aetherius Maintenance", "Device Care and Good Guardians"),
    ("Aetherius Enterprise", "Knox Suite"), ("Aetherius Kids", "Samsung Kids"), ("Aetherius Find", "Samsung Find"),
    ("Aetherius Transfer", "Smart Switch"), ("Aetherius Share", "Quick Share"), ("Aetherius XR", "Galaxy XR"),
    ("Aetherius Automotive", "Samsung automotive ecosystem"), ("Aetherius Industrial", "SmartThings Pro and industrial platforms"),
    ("Aetherius Energy", "SmartThings Energy"), ("Aetherius Developer", "Samsung SDK and developer ecosystem"),
    ("Agent Bridge", "Cross-device, hardware and service interoperability"),
]

SAM_EXT_PROPOSALS = _lines("""
SAM-EXT-001 Universal cross-platform operating environment
SAM-EXT-002 Native, virtual machine, container and browser execution
SAM-EXT-003 Unified operating experience across hardware manufacturers
SAM-EXT-004 Local-first autonomous AI agents
SAM-EXT-005 Multi-agent orchestration
SAM-EXT-006 User-controlled AI memory
SAM-EXT-007 Independent native AI model development
SAM-EXT-008 Local and cloud AI provider switching
SAM-EXT-009 AI resource and financial budget governance
SAM-EXT-010 Universal application compatibility layer
SAM-EXT-011 Unified plugin and extension architecture
SAM-EXT-012 Integrated full-stack IDE
SAM-EXT-013 Integrated engineering and scientific workspace
SAM-EXT-014 Integrated CAD and simulation
SAM-EXT-015 Robotics development and control
SAM-EXT-016 Integrated e-commerce platform
SAM-EXT-017 Integrated e-learning platform
SAM-EXT-018 Integrated social networking
SAM-EXT-019 Integrated employment marketplace
SAM-EXT-020 Integrated business-management platform
SAM-EXT-021 Integrated financial-management platform
SAM-EXT-022 Integrated research knowledge graph
SAM-EXT-023 Decentralised identity
SAM-EXT-024 Optional Nostr interoperability
SAM-EXT-025 Optional blockchain interoperability
SAM-EXT-026 User-owned data infrastructure
SAM-EXT-027 Self-hosted cloud infrastructure
SAM-EXT-028 Distributed storage
SAM-EXT-029 Peer-to-peer computing
SAM-EXT-030 Distributed computing across authorised devices
SAM-EXT-031 Unified device capability registry
SAM-EXT-032 Universal hardware abstraction
SAM-EXT-033 Binary computing support
SAM-EXT-034 Experimental ternary computing integration
SAM-EXT-035 Quantum computing interfaces
SAM-EXT-036 Neuromorphic computing interfaces
SAM-EXT-037 AI-assisted operating-system diagnostics
SAM-EXT-038 AI-assisted software development
SAM-EXT-039 Controlled self-improvement mechanisms
SAM-EXT-040 Independently verified software updates
SAM-EXT-041 Full system-state checkpointing
SAM-EXT-042 Granular system rollback
SAM-EXT-043 Reproducible software builds
SAM-EXT-044 Software bill of materials
SAM-EXT-045 Transparent security audit trails
SAM-EXT-046 Universal automation graph
SAM-EXT-047 Offline-first smart-home operation
SAM-EXT-048 Digital twin of connected environments
SAM-EXT-049 Sustainable resource scheduling
SAM-EXT-050 Energy-aware distributed computing
SAM-EXT-051 Carbon-aware workload management
SAM-EXT-052 Device repairability diagnostics
SAM-EXT-053 Hardware lifecycle management
SAM-EXT-054 Integrated manufacturing workflows
SAM-EXT-055 Integrated 3D printing
SAM-EXT-056 Integrated laboratory management
SAM-EXT-057 Scientific experiment provenance
SAM-EXT-058 AI-generated workflow proposals with approval controls
SAM-EXT-059 Universal human-machine interface
SAM-EXT-060 Unified digital and physical system orchestration
""")

RESOURCES = _lines("""
Samsung Apps
Connected Experience
Samsung Developer Portal
Samsung Open Source Release Center
Samsung Knox
SmartThings Developer
Samsung Health Developer
Galaxy Store
Seller Portal
Samsung Research
Samsung Semiconductor
Samsung SDS
Tizen Developer
Android Developers
AOSP
Matter / Connectivity Standards Alliance
Samsung DeX
""")

DOMAINS = _lines("""
OS Operating systems and kernel infrastructure
APPS Applications and productivity
AI Artificial intelligence and automation
SEC Security, privacy and enterprise
SYNC Cross-device computing
BIO Health, wearables and sensors
IOT Smart home, IoT and appliances
XR Entertainment, gaming and XR
FIN Finance, commerce and identity
DEV Cloud and developer infrastructure
IND Automotive and industrial systems
EDU Education, accessibility and family
""")

# (id, inventory section, architecture layer, namespace, proposed owner, status)
SECTIONS: list[tuple[str, str, str, str, str, str]] = [
    ("SAM-01", "Operating systems and foundational platforms", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-02", "Samsung native applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-03", "Artificial intelligence — Galaxy AI", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("SAM-04", "Communication applications and mechanisms", "networking_and_distributed_computing", "NET", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("SAM-05", "Productivity and office applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-06", "Photography, video and creative applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-07", "S Pen and digital stylus ecosystem", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-08", "Entertainment and gaming", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-09", "Google applications and Android ecosystem", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-10", "Complete One UI settings architecture", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-11", "Connections and networking settings", "networking_and_distributed_computing", "NET", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-12", "Display and graphical settings", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-13", "Audio, vibration and haptics", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-14", "Notification management", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-15", "Battery, power and device maintenance", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-16", "Security, privacy and authentication", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("SAM-17", "Accessibility", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-18", "General management and input", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-19", "Good Lock modular extension ecosystem", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-20", "Modes, Routines and automation", "system_services", "SYS", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("SAM-21", "Widgets and interface components", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-22", "Samsung DeX desktop environment", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-23", "Cross-device continuity", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("SAM-24", "Galaxy Book computer ecosystem", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-25", "Galaxy Watch applications and services", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-26", "Health, fitness and biometric mechanisms", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-27", "Galaxy Ring ecosystem", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-28", "Galaxy Buds and audio wearables", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-29", "SmartThings platform", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-30", "IoT communication protocols", "networking_and_distributed_computing", "NET", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("SAM-31", "Smart appliances and connected physical devices", "networking_and_distributed_computing", "NET", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("SAM-32", "Samsung Smart TV and Tizen ecosystem", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-33", "Automotive and vehicle integration", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-34", "Extended reality and immersive systems", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-35", "Samsung Wallet and digital identity", "security_privacy_sovereignty", "GOV", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("SAM-36", "Application marketplace and commercial infrastructure", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-37", "Samsung Cloud and synchronisation", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-38", "Samsung Knox enterprise ecosystem", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("SAM-39", "Developer tools, SDKs and APIs", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("SAM-40", "Kernel and low-level system mechanisms", "kernel", "KRN", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("SAM-41", "Android system framework and background services", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-42", "Hardware integration and sensor mechanisms", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("SAM-43", "Developer options and engineering configurations", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("SAM-44", "Education, children and family", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-45", "Industrial, commercial and professional systems", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-46", "Legacy and discontinued technologies worth researching", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-47", "Samsung capabilities mapped to Aetherius architecture", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("SAM-48", "Opportunities to go beyond Samsung (SAM-EXT-001–060)", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("SAM-49", "Official research and development resources", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("SAM-50", "Overall ecosystem coverage domains", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
]

VALID_STATUS = {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"}


def validate() -> dict[str, Any]:
    problems: list[str] = []
    layers = {lid for lid, _ in LAYERS}
    ids = [s[0] for s in SECTIONS]
    if len(SECTIONS) != 50 or len(set(ids)) != 50:
        problems.append("expected 50 unique Samsung sections")
    if len(SAM_EXT_PROPOSALS) != 60 or not SAM_EXT_PROPOSALS[0].startswith("SAM-EXT-001") or not SAM_EXT_PROPOSALS[-1].startswith("SAM-EXT-060"):
        problems.append("expected SAM-EXT-001–060 proposals")
    if len(PLATFORMS) != 18:
        problems.append(f"expected 18 platforms, got {len(PLATFORMS)}")
    for name, coll in [("platforms", PLATFORMS), ("native apps", NATIVE_APPS), ("Galaxy AI", GALAXY_AI),
                       ("communications", COMMUNICATIONS), ("productivity", PRODUCTIVITY), ("camera/creative", CAMERA_CREATIVE),
                       ("S Pen", SPEN), ("entertainment", ENTERTAINMENT), ("Google apps", GOOGLE_APPS),
                       ("settings categories", SETTINGS_CATEGORIES), ("connections", CONNECTIONS), ("display", DISPLAY),
                       ("audio", AUDIO), ("notifications", NOTIFICATIONS), ("battery", BATTERY), ("security", SECURITY),
                       ("accessibility", ACCESSIBILITY), ("general input", GENERAL_INPUT), ("Good Lock", GOOD_LOCK),
                       ("automation", AUTOMATION), ("widgets", WIDGETS), ("DeX", DEX), ("continuity", CONTINUITY),
                       ("Galaxy Book", GALAXY_BOOK), ("Watch", WATCH), ("Health", HEALTH), ("Ring", RING), ("Buds", BUDS),
                       ("SmartThings", SMARTTHINGS), ("IoT protocols", IOT_PROTOCOLS), ("appliances", APPLIANCES),
                       ("TV", TV), ("automotive", AUTOMOTIVE), ("XR", XR), ("wallet/identity", WALLET_IDENTITY),
                       ("marketplace", MARKETPLACE), ("cloud", CLOUD), ("Knox enterprise", KNOX_ENTERPRISE),
                       ("dev tools", DEV_TOOLS), ("kernel low-level", KERNEL_LOW_LEVEL),
                       ("Android services", ANDROID_SERVICES), ("hardware", HARDWARE),
                       ("dev options", DEV_OPTIONS), ("education/family", EDUCATION_FAMILY),
                       ("industrial", INDUSTRIAL), ("legacy", LEGACY), ("Aetherius mapping", AETHERIUS_MAPPING),
                       ("resources", RESOURCES), ("domains", DOMAINS)]:
        if not coll:
            problems.append(f"empty {name}")
    for idx, line in enumerate(SAM_EXT_PROPOSALS, 1):
        if not line.startswith(f"SAM-EXT-{idx:03d} "):
            problems.append(f"bad SAM-EXT ordering at {idx}")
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
    return {"sections": len(SECTIONS), "platforms": len(PLATFORMS), "native_apps": len(NATIVE_APPS),
            "galaxy_ai": len(GALAXY_AI), "communications": len(COMMUNICATIONS), "productivity": len(PRODUCTIVITY),
            "camera_creative": len(CAMERA_CREATIVE), "s_pen": len(SPEN), "entertainment": len(ENTERTAINMENT),
            "google_apps": len(GOOGLE_APPS), "settings_categories": len(SETTINGS_CATEGORIES),
            "connections": len(CONNECTIONS), "display": len(DISPLAY), "audio": len(AUDIO),
            "notifications": len(NOTIFICATIONS), "battery": len(BATTERY), "security": len(SECURITY),
            "accessibility": len(ACCESSIBILITY), "general_input": len(GENERAL_INPUT), "good_lock": len(GOOD_LOCK),
            "automation": len(AUTOMATION), "widgets": len(WIDGETS), "dex": len(DEX), "continuity": len(CONTINUITY),
            "galaxy_book": len(GALAXY_BOOK), "watch": len(WATCH), "health": len(HEALTH), "ring": len(RING),
            "buds": len(BUDS), "smartthings": len(SMARTTHINGS), "iot_protocols": len(IOT_PROTOCOLS),
            "appliances": len(APPLIANCES), "tv": len(TV), "automotive": len(AUTOMOTIVE), "xr": len(XR),
            "wallet_identity": len(WALLET_IDENTITY), "marketplace": len(MARKETPLACE), "cloud": len(CLOUD),
            "knox_enterprise": len(KNOX_ENTERPRISE), "dev_tools": len(DEV_TOOLS),
            "kernel_low_level": len(KERNEL_LOW_LEVEL), "android_services": len(ANDROID_SERVICES),
            "hardware": len(HARDWARE), "dev_options": len(DEV_OPTIONS), "education_family": len(EDUCATION_FAMILY),
            "industrial": len(INDUSTRIAL), "legacy": len(LEGACY), "aetherius_mapping": len(AETHERIUS_MAPPING),
            "sam_ext_proposals": len(SAM_EXT_PROPOSALS), "resources": len(RESOURCES), "domains": len(DOMAINS), "problems": []}


def catalog() -> list[dict[str, Any]]:
    return [{"id": sid, "section": title, "architecture_layer": layer, "namespace": ns, "proposed_owner": owner, "status": status, "implementation_claim": False}
            for sid, title, layer, ns, owner, status in SECTIONS]


def gap_summary() -> dict[str, Any]:
    return {
        "by_status": dict(sorted(Counter(s[5] for s in SECTIONS).items())),
        "reference_only": [s[0] for s in SECTIONS if s[5] == "REFERENCE_BASELINE_ONLY"],
        "partial_local_analogue": [s[0] for s in SECTIONS if s[5] == "PARTIAL_LOCAL_ANALOGUE"],
        "proposed_extension": [s[0] for s in SECTIONS if s[5] == "PROPOSED_EXTENSION"],
        "note": "Reference inventory crosswalk only; not a Samsung parity, firmware or implementation claim.",
    }


def render_markdown() -> str:
    v = validate()
    md = ["# Samsung ecosystem reference baseline — Aetherius OS crosswalk", "",
          "**Status:** owner-supplied Samsung/One UI/Galaxy/Knox/SmartThings/Tizen inventory mapped to Aetherius architecture. **No Samsung parity, firmware extraction or implementation completion is claimed.**", "",
          f"Sections: {v['sections']} · Platforms: {v['platforms']} · Native apps: {v['native_apps']} · Galaxy AI entries: {v['galaxy_ai']} · Settings categories: {v['settings_categories']} · Security entries: {v['security']} · SAM-EXT proposals: {v['sam_ext_proposals']}", "",
          "## Section crosswalk", "", "| Ref ID | Samsung inventory section | Architecture layer | Namespace | Proposed owner | Status |", "|---|---|---|---|---|---|"]
    for row in catalog():
        md.append(f"| {row['id']} | {row['section']} | `{row['architecture_layer']}` | `{row['namespace']}` | {row['proposed_owner']} | {row['status']} |")
    md += ["", "## Reference inventory families", "",
           f"- Platforms: {len(PLATFORMS)}; native apps: {len(NATIVE_APPS)}; Galaxy AI entries: {len(GALAXY_AI)}; communications: {len(COMMUNICATIONS)}",
           f"- Productivity/office: {len(PRODUCTIVITY)}; camera/creative: {len(CAMERA_CREATIVE)}; S Pen: {len(SPEN)}; entertainment/gaming: {len(ENTERTAINMENT)}; Google apps: {len(GOOGLE_APPS)}",
           f"- Settings categories: {len(SETTINGS_CATEGORIES)}; connections: {len(CONNECTIONS)}; display: {len(DISPLAY)}; audio: {len(AUDIO)}; notifications: {len(NOTIFICATIONS)}; battery/maintenance: {len(BATTERY)}",
           f"- Security/privacy: {len(SECURITY)}; accessibility: {len(ACCESSIBILITY)}; general/input: {len(GENERAL_INPUT)}; Good Lock modules: {len(GOOD_LOCK)}; automation: {len(AUTOMATION)}; widgets: {len(WIDGETS)}",
           f"- DeX: {len(DEX)}; continuity: {len(CONTINUITY)}; Galaxy Book: {len(GALAXY_BOOK)}; Watch: {len(WATCH)}; health/biometrics: {len(HEALTH)}; Ring: {len(RING)}; Buds: {len(BUDS)}",
           f"- SmartThings: {len(SMARTTHINGS)}; IoT protocols: {len(IOT_PROTOCOLS)}; appliances/devices: {len(APPLIANCES)}; TV/Tizen: {len(TV)}; automotive: {len(AUTOMOTIVE)}; XR: {len(XR)}",
           f"- Wallet/identity: {len(WALLET_IDENTITY)}; marketplace/commercial: {len(MARKETPLACE)}; cloud/sync: {len(CLOUD)}; Knox enterprise: {len(KNOX_ENTERPRISE)}; dev tools: {len(DEV_TOOLS)}",
           f"- Kernel/low-level: {len(KERNEL_LOW_LEVEL)}; Android services: {len(ANDROID_SERVICES)}; hardware/sensors: {len(HARDWARE)}; developer options: {len(DEV_OPTIONS)}",
           f"- Education/family: {len(EDUCATION_FAMILY)}; industrial/commercial: {len(INDUSTRIAL)}; legacy/discontinued: {len(LEGACY)}; Aetherius mappings: {len(AETHERIUS_MAPPING)}; SAM-EXT proposals: {len(SAM_EXT_PROPOSALS)}; resources: {len(RESOURCES)}; domains: {len(DOMAINS)}", "",
           "## Samsung-to-Aetherius comparative mapping (proposed names only)", "", "| Proposed Aetherius subsystem | Samsung reference |", "|---|---|"]
    for a, s in AETHERIUS_MAPPING:
        md.append(f"| {a} | {s} |")
    md += ["", "## Beyond-Samsung proposals (SAM-EXT-001–060)", "", "| Proposal |", "|---|"]
    for line in SAM_EXT_PROPOSALS:
        md.append(f"| {line} |")
    md += ["", "## Explicit limitations", "",
           "- Samsung uses multiple platforms (One UI/Android/Wear OS/Tizen/Windows/DeX etc.); not every feature exists on every device, country or One UI version.",
           "- Google/Microsoft applications are third-party integrations, not Samsung-owned; many appliances/sensors are third-party devices integrated via SmartThings.",
           "- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (AI registry/protocols, communication/mesh simulation, security/governance tooling, kernel/HAL simulation, agent approval/automation) — not parity.",
           "- Health/medical features are regulator-, region- and hardware-dependent; no medical capability or raw sensor access is claimed.",
           "- All sections remain L0 reference items until implemented/tested/independently verified; seeding as L0 blocks release.",
           "- Aetherius subsystem names and SAM-EXT-001–060 are proposed reference identifiers, not replacements for existing canonical IDs; 620/620 registry unchanged.",
           "- Legacy/discontinued technologies are historical research, not production dependencies; compact baseline captures listed families, not firmware/APK manifests."]
    return "\n".join(md) + "\n"


__all__ = [name for name in globals() if name.isupper()] + ["validate", "catalog", "gap_summary", "render_markdown"]
