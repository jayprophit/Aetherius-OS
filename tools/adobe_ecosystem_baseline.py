"""Adobe creative/document/enterprise ecosystem reference baseline.

Owner-supplied Adobe application, architecture, engine, settings, developer,
security, marketplace, research and historical inventory. Reference only;
no Adobe parity or implementation claim.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

from tools.architecture_registry import NAMESPACE_LAYERS, LAYERS

def _lines(text: str) -> list[str]:
    return [line.strip() for line in text.strip().splitlines() if line.strip()]

CREATIVE_CLOUD_APPS = _lines("""
Adobe Creative Cloud | D/T/M/W | Application and resource management
Adobe Photoshop | D/T/M/W | Raster graphics and image manipulation
Adobe Illustrator | D/T | Vector graphics and illustration
Adobe InDesign | D | Desktop publishing
Adobe Lightroom | D/T/M/W | Photography and image management
Adobe Lightroom Classic | D | Local photography management
Adobe Premiere | D/M | Professional video editing
Adobe After Effects | D | Visual effects and motion graphics
Adobe Audition | D | Audio production
Adobe Animate | D | Interactive animation
Adobe Character Animator | D | Real-time character animation
Adobe Media Encoder | D | Media conversion and encoding
Adobe InCopy | D | Editorial collaboration
Adobe Dreamweaver | D | Website development
Adobe Bridge | D | Digital asset management
Adobe Express | D/T/M/W | Accessible multimedia creation
Adobe Fresco | D/T/M | Digital drawing and painting
Adobe Capture | T/M | Physical-to-digital asset capture
Adobe Photoshop Express | T/M | Simplified image editing
Adobe Photoshop Elements | D | Consumer photography editing
Adobe Premiere Elements | D | Consumer video editing
Adobe Firefly | T/M/W/C | Generative AI creation
Adobe Frame.io | D/T/M/W/C | Media collaboration and review
Adobe Acrobat | D/T/M/W | Document processing
""")

RASTER_MECHANISMS = _lines("""
Pixel manipulation
Raster image composition
Non-destructive editing
Image layers and layer groups
Adjustment layers
Smart objects
Layer masks
Vector masks
Clipping masks
Blend modes
Transparency management
Alpha channels
RGB/CMYK/LAB/greyscale processing
HDR imaging
Colour correction
Histogram analysis
Curves and levels
Exposure adjustment
Image sharpening
Noise reduction
Image restoration
Perspective correction
Lens correction
Object selection
Background removal
Content-aware fill
Generative fill
Generative expansion
Object replacement
Image upscaling
Image resampling
Batch processing
Image stitching
Panorama creation
Focus stacking workflows
RAW image processing
Neural filters
Automated actions
Scripting
Image metadata management
""")
VECTOR_MECHANISMS = _lines("""
Bézier curves
Mathematical path rendering
Vector shapes
Pen tools
Anchor-point manipulation
Boolean geometry operations
Shape merging and subtraction
Stroke management
Gradient meshes
Pattern generation
Vector brushes
Image tracing
Raster-to-vector conversion
SVG creation
Scalable illustrations
Logo design
Icon design
Infographic design
Technical illustration
Artboard management
Typography
Variable fonts
Perspective grids
3D appearance effects
Generative vector graphics
Repeatable design patterns
Asset export
""")
PAINTING_MECHANISMS = _lines("""
Pressure-sensitive input
Stylus tilt detection
Palm rejection
Touch gestures
Brush stabilisation
Custom brush engines
Raster brushes
Vector brushes
Watercolour simulation
Oil paint simulation
Colour mixing
Smudge tools
Erasers
Drawing guides
Symmetry tools
Layered illustrations
Drawing timelapse recording
Brush libraries
Drawing templates
""")

PHOTOGRAPHY_APPS = _lines("""
Lightroom
Lightroom Classic
Adobe Camera Raw
Photoshop
Photoshop Express
Adobe Bridge
Adobe Capture
""")
PHOTOGRAPHY_MECHANISMS = _lines("""
Camera RAW decoding
Camera profiles
Lens profiles
Tethered photography
Photo importing
EXIF metadata
IPTC metadata
XMP metadata
GPS metadata
Facial recognition and people organisation
AI-assisted subject recognition
Photograph rating systems
Keywords and tags
Smart collections
Duplicate management workflows
Photo albums
Virtual copies
Non-destructive adjustment histories
Editing presets
Automatic masking
Depth estimation
Lens blur
AI denoising
HDR merging
Panorama merging
Colour grading
Print layouts
Web galleries
Cloud synchronisation
Local original-file management
Proxy and preview generation
""")

VIDEO_APPS = _lines("""
Premiere
Premiere Elements
Premiere Rush
After Effects
Media Encoder
Frame.io
Character Animator
Adobe Express
Firefly
""")
VIDEO_MECHANISMS = _lines("""
Non-linear video editing
Multitrack timelines
Frame-accurate editing
Multicamera editing
Video trimming
Clip nesting
Sequence management
Proxy editing
High-resolution video processing
HDR video
Colour-space management
LUT management
Colour grading
Video stabilisation
Motion tracking
Object tracking
Camera tracking
Chroma-key processing
Green-screen removal
Rotoscoping
Video masking
Time remapping
Slow motion
Optical flow
Frame interpolation
Video transitions
Keyframe animation
Automatic reframing
Scene detection
Speech-to-text
Subtitle generation
Caption editing
Text-based video editing
Video search
Audio synchronisation
Media relinking
Camera-to-cloud workflows
Background rendering
Batch exporting
Hardware-accelerated encoding
Video codec management
Social media output presets
Broadcast delivery workflows
""")

AUDIO_APPS = _lines("""
Audition
Adobe Podcast
Premiere audio tools
Firefly audio capabilities
""")
AUDIO_MECHANISMS = _lines("""
Multitrack audio editing
Waveform editing
Spectral frequency editing
Audio recording
Microphone input management
Audio restoration
Background noise removal
Hum removal
Click and pop removal
Speech enhancement
Equalisation
Compression
Limiting
Noise gates
Reverb
Delay
Pitch shifting
Time stretching
Audio normalisation
Loudness measurement
Audio ducking
Channel routing
Stereo processing
Multichannel audio
Sound-effect libraries
Podcast production
Transcription
Audio mixing
Audio mastering
VST plugin support
Audio hardware configuration
Sample-rate conversion
Audio codec conversion
Sound generation
Voice-over production
Automatic music-duration adjustment
""")

ANIMATION_MECHANISMS = _lines("""
2D animation
Frame-by-frame animation
Timeline animation
Motion tweening
Shape tweening
Skeletal animation
Character rigging
Facial tracking
Body tracking
Lip synchronisation
Webcam-based performance capture
Motion capture integration
Puppet deformation
Physics-style animation
Particle systems
Procedural effects
Camera movement
Virtual lighting
Motion graphics
Compositing
Expressions and mathematical animation
Animation presets
Motion graphics templates
Interactive animation
HTML5 animation
Game asset animation
Animated advertisements
Broadcast graphics
Cinematic effects
2.5D and 3D composition
""")

SUBSTANCE_APPS = _lines("""
Substance 3D Painter
Substance 3D Designer
Substance 3D Sampler
Substance 3D Stager
Substance 3D Modeler
Substance 3D Viewer
Substance 3D Assets
Substance 3D Community Assets
Substance 3D Automation Toolkit
Adobe Dimension
Adobe Mixamo
Adobe Aero
""")
SUBSTANCE_MECHANISMS = _lines("""
Digital sculpting
Volumetric modelling
Mesh processing
Polygon geometry
UV mapping
Texture baking
Physically based rendering (PBR)
Procedural texture generation
Node-based material editing
Normal maps
Roughness maps
Metallic maps
Displacement maps
Height maps
Ambient occlusion
Emissive materials
Transparency materials
Material layering
Smart materials
Environmental effects
Surface weathering
Rust and corrosion appearance
Photographic material reconstruction
Image-to-material conversion
HDRI lighting
Virtual cameras
Scene composition
Ray-traced rendering
Real-time previews
GPU rendering
Character auto-rigging
Skeletal animation
Virtual reality sculpting
Digital product visualisation
Digital twin visual assets
Game-engine interoperability
3D asset marketplaces
Automated material pipelines
""")

FIREFLY_CAPABILITIES = _lines("""
Text-to-image
Image-to-image
Text-to-video
Image-to-video
Text-to-vector
Generative design
Generative fill
Generative expansion
Generative recolouring
Generative object removal
Background generation
Image composition references
Style references
Prompt-based editing
Image variations
Generative sound effects
Speech enhancement
AI-assisted animation
AI-assisted image selection
Object recognition
Semantic segmentation
Facial detection
Depth estimation
Image classification
Semantic search
Automated content tagging
Automated design resizing
Template generation
Brand-specific generation
Custom enterprise models
Partner model integration
Batch generation
Generative credit management
Model selection
Content moderation
Commercial usage governance
Content Credentials
AI-generated content disclosure
Provenance tracking
API-based generation
Enterprise AI workflows
""")
AI_PLATFORMS = _lines("""
Adobe Firefly
Firefly Services
Firefly Custom Models
Firefly Boards
Adobe Sensei
Acrobat AI Assistant
Adobe Experience Platform AI Assistant
Adobe GenStudio
Adobe Brand Concierge
Adobe AI agent capabilities
""")

DOCUMENT_APPS = _lines("""
Adobe Acrobat Pro
Adobe Acrobat Standard
Adobe Acrobat Reader
Adobe Acrobat Studio
Adobe Acrobat AI Assistant
Adobe Acrobat Sign
Adobe Scan
Adobe Acrobat Export PDF
Adobe Acrobat PDF Pack
Adobe PDF Spaces
Adobe Document Services
Adobe PDF Print Engine
Adobe PDF Embed API
Adobe PDF Services API
Adobe PDF Extract API
Adobe Document Generation API
""")
DOCUMENT_MECHANISMS = _lines("""
PDF viewing
PDF creation
PDF editing
Document conversion
Word-to-PDF
Excel-to-PDF
PowerPoint-to-PDF
Image-to-PDF
PDF-to-Word
PDF-to-Excel
PDF-to-PowerPoint
PDF-to-image
PDF compression
Document merging
Document splitting
Page extraction
Page insertion
Page rotation
Page reordering
Page deletion
Optical character recognition
Document scanning
Handwritten and printed text capture workflows
Searchable document generation
Document comparison
Document repair workflows
PDF optimisation
Embedded multimedia
Embedded attachments
Interactive forms
Form validation
Form field calculations
Document templates
Headers and footers
Watermarks
Bates numbering
Bookmarks
Hyperlinks
Comments
Annotations
Highlighting
Drawing tools
Document redaction
Hidden information removal
Password protection
Certificate-based encryption
Digital signatures
Electronic signatures
Electronic seals
Signature verification
Signing audit trails
Document timestamping
Accessibility tagging
Screen-reader compatibility
Reading-order management
PDF/A archival compliance
PDF/X print compliance
PDF/UA accessibility workflows
AI document summarisation
Document question answering
Multi-document knowledge workspaces
Document content extraction
Automated document generation
""")

PUBLISHING_APPS = _lines("""
InDesign
InDesign Server
InCopy
Adobe Fonts
Adobe Portfolio
Adobe Digital Editions
Adobe FrameMaker
FrameMaker Publishing Server
Adobe RoboHelp
RoboHelp Server
Adobe Technical Communication Suite
Adobe PostScript
Adobe PDF Print Engine
Adobe Embedded Print Engine
""")
PUBLISHING_MECHANISMS = _lines("""
Desktop publishing
Book creation
Magazine publishing
Newspaper publishing
Brochure creation
Catalogue generation
Technical manuals
Instructional documentation
EPUB publishing
Fixed-layout e-books
Interactive documents
XML publishing
DITA structured documentation
Master and parent pages
Paragraph styles
Character styles
Table styles
Object styles
Typography engines
Font substitution
Font embedding
Variable typography
OpenType features
Multilingual typesetting
Right-to-left text
Kerning
Tracking
Leading
Hyphenation
Text justification
Text wrapping
Footnotes
Endnotes
Cross-references
Index generation
Table-of-contents generation
Data merging
Variable-data printing
Print preflight
Bleed and trim management
Colour separations
Spot colours
Overprint management
ICC colour profiles
Print proofing
Print production automation
""")

WEB_APPS = _lines("""
Dreamweaver
Adobe XD
Adobe Portfolio
Adobe Express web pages
Adobe ColdFusion Standard
Adobe ColdFusion Enterprise
Adobe ColdFusion Builder
Adobe Experience Manager Sites
Adobe Developer Console
Adobe App Builder
Adobe Spectrum
React Spectrum
Spectrum Web Components
""")
WEB_MECHANISMS = _lines("""
HTML editing
CSS editing
JavaScript development
Code completion
Syntax highlighting
Website preview
Responsive layouts
Device preview
FTP and SFTP publishing
Source control integration
UI wireframing
Interactive prototypes
Design systems
Reusable components
Design tokens
Component variants
Responsive components
Accessibility components
Developer handoff
REST APIs
Server-side processing
Database connectivity
Session management
Web services
Application extensions
Serverless functions
Event-driven integrations
Webhooks
Headless content delivery
Application authentication
API credential management
""")

EDUCATION_APPS = _lines("""
Adobe Captivate
Adobe Captivate Classic
Adobe Learning Manager
Adobe Connect
Adobe Education Exchange
Adobe Creative Cloud tutorials
Adobe Digital Learning Services
Adobe certification programmes
""")
EDUCATION_MECHANISMS = _lines("""
Learning management systems (LMS)
Learning experience management
Course creation
Interactive lessons
Software simulations
Screen recording
Demonstration videos
Virtual classrooms
Live teaching
Webinars
Breakout rooms
Quizzes
Assessments
Knowledge checks
Branching scenarios
Gamification
Learning paths
Course recommendations
Learning analytics
Progress tracking
Completion certificates
Learner profiles
Instructor dashboards
Training administration
Corporate compliance training
SCORM packages
xAPI integration
AICC compatibility in supported systems
Responsive learning content
Mobile learning
Accessible educational content
AI-assisted course production
""")

COMMUNITY_PLATFORMS = _lines("""
Adobe Behance
Adobe Portfolio
Adobe Stock
Adobe Fonts
Adobe Color
Adobe Live
Creative Cloud Libraries
Creative Cloud Marketplace
Adobe Exchange
Substance 3D Assets
Substance 3D Community Assets
Mixamo
""")
COMMUNITY_MECHANISMS = _lines("""
User profiles
Creative portfolios
Project publishing
Content discovery
Search and filtering
Following creators
Comments
Appreciations
Creative livestreams
Community challenges
Creative job discovery
Freelance discovery
Digital asset licensing
Contributor accounts
Contributor payments
Asset submissions
Content moderation
Copyright management
Intellectual property protection
Asset previews
Watermarked previews
Licence tracking
Digital download management
Subscription access
Premium content
Stock photography
Stock video
Stock audio
Vector libraries
Design templates
Font libraries
Motion graphics templates
3D model libraries
Material libraries
Brush libraries
Colour palette sharing
""")

EXPERIENCE_CLOUD = _lines("""
Adobe Experience Cloud
Adobe Experience Platform
Adobe Experience Manager
AEM Sites
AEM Assets
AEM Forms
AEM Guides
AEM Screens
AEM Edge Delivery Services
Adobe Analytics
Adobe Customer Journey Analytics
Adobe Product Analytics
Adobe Real-Time CDP
Adobe Audience Manager
Adobe Journey Optimizer
Adobe Journey Optimizer B2B Edition
Adobe Journey Orchestration
Adobe Campaign
Adobe Marketo Engage
Adobe Marketo Measure
Adobe Target
Adobe Commerce
Adobe Workfront
Adobe Workfront Fusion
Adobe Advertising
Adobe Mix Modeler
Adobe GenStudio
GenStudio for Performance Marketing
Adobe Content Analytics
Adobe Brand Concierge
Adobe Experience Platform AI Assistant
Semrush
""")

ECOMMERCE_MECHANISMS = _lines("""
Online storefronts
Product catalogues
Product categories
Product attributes
Product variants
Physical products
Digital products
Downloadable products
Bundled products
Configurable products
Customer accounts
Shopping carts
Checkout systems
Payment gateway integrations
Order processing
Inventory management
Multi-source inventory
Warehouse integration
Shipping calculations
Delivery tracking integrations
Tax calculations
Discounts
Promotional codes
Gift cards
Customer segmentation
Loyalty mechanisms
Wish lists
Product comparisons
Product recommendations
AI-assisted product discovery
Search optimisation
Live search
Personalised storefronts
Multi-language stores
Multi-currency stores
Multi-brand stores
B2B commerce
Company accounts
Wholesale catalogues
Negotiated quotations
Purchase approvals
Customer-specific pricing
Refunds
Returns
Sales reporting
Fraud prevention integrations
Headless commerce
GraphQL APIs
REST APIs
Commerce extensions
Third-party marketplace integrations
Payment security
PCI compliance support
""")

MARKETING_MECHANISMS = _lines("""
Email marketing
SMS campaign integrations
Push notifications
Cross-channel marketing
Campaign scheduling
Automated campaigns
Customer segmentation
Lead generation
Lead scoring
Lead nurturing
Customer acquisition
Customer retention
Marketing attribution
Customer lifecycle management
Behavioural targeting
Personalised content
Dynamic advertisements
Advertising creative generation
Advertising distribution
Media buying
Advertising budget management
Conversion optimisation
A/B testing
Multivariate testing
Marketing automation
Customer journey mapping
Real-time event triggers
Account-based marketing
Brand asset governance
""")
ANALYTICS_MECHANISMS = _lines("""
Website analytics
Mobile application analytics
Product analytics
Customer journey analytics
Event tracking
Clickstream analysis
Funnel analysis
Cohort analysis
Conversion tracking
Audience analysis
Revenue analysis
Attribution modelling
Marketing mix modelling
Predictive analytics
Anomaly detection
Customer lifetime value analysis
Content performance analysis
Dashboard creation
Custom reporting
Data visualisation
Data exports
Real-time analytics
AI-assisted data exploration
Forecasting
""")

WORKFRONT_MECHANISMS = _lines("""
Project workspaces
Project portfolios
Programme management
Task management
Subtasks
Task dependencies
Milestones
Gantt charts
Kanban boards
Resource planning
Workforce allocation
Capacity planning
Time tracking
Budget tracking
Work requests
Project templates
Custom forms
Approval workflows
Creative proofing
Document review
Team collaboration
Notifications
Reporting dashboards
Project risk tracking
Strategic planning
Automation rules
Workflow triggers
API integrations
Low-code workflow creation
Scheduled automation
Conditional processing
Event-based processing
Data transformation
Third-party application connections
Audit histories
""")

CLOUD_LAYERS = _lines("""
01 Presentation layer
02 Application layer
03 Shared services layer
04 Intelligence layer
05 Processing layer
06 Integration layer
07 Data layer
08 Infrastructure layer
09 Host platform layer
""")
CLOUD_MECHANISMS = _lines("""
Cloud document storage
Local document storage
Asset synchronisation
Cross-device document access
Version histories
File recovery
Conflict handling
Offline editing in supported applications
Shared libraries
Shared folders and workspaces
Asset permissions
Collaborative editing
Share-for-review workflows
Real-time comments
Review approvals
Timecoded video comments
Media uploads
Asset downloads
Background processing
Cloud rendering workflows
Media transcoding
Content delivery networks
Asset previews
Thumbnail generation
Metadata indexing
Search indexing
Content caching
Storage quotas
Resource usage monitoring
Notification delivery
Account synchronisation
""")

SETTINGS_CATEGORIES = _lines("""
General
Appearance
Workspace
Accessibility
Input
Shortcuts
Display
Graphics
Performance
Storage
Files
Saving
Import
Export
Colour
Typography
Audio
Video
3D
AI
Network
Cloud
Collaboration
Security
Privacy
Updates
Plugins
Notifications
Licensing
Recovery
""")

LIFECYCLE_MECHANISMS = _lines("""
Application catalogue
Application installation
Application uninstallation
Application updates
Automatic update configuration
Previous version installation where available
Application repair workflows
Installation location management
Dependency installation
Application activation
Device activation
Licence verification
Subscription entitlement management
Trial management
Offline licence validation within permitted periods
Application discovery
Plugin discovery
Plugin installation
Font activation
Resource downloads
Installation diagnostics
Update notifications
Enterprise software packaging
Managed deployment
Remote update management
Installation logs
Compatibility checking
Application version management
""")

BACKGROUND_SERVICES = _lines("""
Creative Cloud Desktop
Adobe Desktop Service
Adobe Content Synchronizer / CoreSync
Creative Cloud Libraries
Adobe Genuine Service
Adobe Licensing components
Adobe Identity Management System
Adobe Crash Reporter
Adobe IPC Broker
Adobe Notification components
Adobe CEF Helper
Adobe Acrobat Update Service
Adobe Camera Raw
Adobe Media Encoder
Adobe Dynamic Link
Adobe PDF Library
Adobe PDF Print Engine
Adobe Mercury Playback Engine
Adobe Font services
Adobe XMP Toolkit
Adobe UXP runtime
Adobe CEP runtime
Adobe ExtendScript engine
""")

DEV_PLATFORMS = _lines("""
Adobe Developer Console
Adobe Developer APIs
Adobe App Builder
Adobe I/O Events
Adobe I/O Runtime
Adobe I/O CLI
Adobe UXP
Adobe CEP
Adobe ExtendScript
Adobe Spectrum
Adobe XMP Toolkit SDK
Adobe PDF Library SDK
Adobe Experience Platform SDK
Adobe Commerce SDKs and APIs
Adobe Substance SDKs
""")
API_MECHANISMS = _lines("""
REST APIs
GraphQL APIs
OAuth authentication
Server-to-server authentication
API tokens
Scoped permissions
Developer projects
API credentials
Webhooks
Event subscriptions
Event queues
Serverless functions
Application plugins
Native extensions
JavaScript scripting
C++ SDK integration
Python-based automation through supported interfaces
Command-line tools
Batch processing
Automated asset generation
PDF automation
Document extraction
Electronic signature integration
AI generation APIs
Stock asset integration
Commerce integrations
Analytics integrations
Marketing integrations
Data ingestion
API rate limiting
API usage monitoring
Development sandboxes
Test environments
Integration deployment
Application logging
Error handling
""")

IDENTITY_MECHANISMS = _lines("""
Personal Adobe accounts
Business accounts
Enterprise accounts
Federated identities
Single sign-on
Multi-factor authentication
SAML integration
Directory synchronisation
User provisioning
User deprovisioning
Organisation profiles
User groups
Product profiles
Role-based access control
Administrative roles
Session management
Device activation management
Account recovery
""")
SECURITY_MECHANISMS = _lines("""
Encryption in transit
Encryption at rest
Digital certificates
Secure authentication
Document encryption
Protected PDF viewing
Application sandboxing where supported
Protected Mode
Trusted locations
JavaScript security controls
Plugin trust management
Signed software distribution
Vulnerability management
Security updates
Data retention policies
Data residency options
Privacy management
Consent management
Customer data governance
Data access controls
Audit logging
Content authenticity
Digital signature validation
Enterprise asset-sharing restrictions
Content moderation
Security incident response
""")
ENTERPRISE_ADMIN = _lines("""
Adobe Admin Console
User management
Group management
Organisation management
Product entitlement assignment
Licence allocation
Subscription management
Software deployment packages
Managed application updates
Enterprise storage management
Domain management
Identity federation
Support management
Administrative reporting
Asset reclamation workflows
Enterprise sharing policies
AI usage administration
Product access governance
""")

FILE_FORMATS = _lines("""
Raster images | PSD, PSB, JPEG, PNG, TIFF, GIF, BMP, WebP
Camera RAW | DNG, CR2, CR3, NEF, ARW and other camera formats
Vector graphics | AI, SVG, EPS
Publishing | INDD, IDML, ICML, EPUB
Documents | PDF, PDF/A, PDF/X, PDF/UA, FDF, XFDF
Video | MP4, MOV, MXF, AVI, MPEG and supported codecs
Audio | WAV, MP3, AAC, AIFF, FLAC
Animation | AEP, FLA, SWF (legacy), MOGRT
Video projects | PRPROJ
3D assets | OBJ, FBX, USD, USDZ, glTF, GLB
Substance materials | SBS, SBSAR, SPP
Metadata | XMP, EXIF, IPTC
Colour | ICC, ICM, LUT, ASE
Brushes | ABR
Typography | OTF, TTF and supported font formats
Structured content | XML, DITA, JSON, CSV
Web | HTML, CSS, JavaScript
Learning | SCORM, xAPI and supported LMS standards
""")

RESEARCH_TECH = _lines("""
Adobe Research
Computational photography
Computational imaging
Computer vision
Generative artificial intelligence
Multimodal AI
Neural rendering
Neural image processing
Neural video processing
Neural audio processing
Procedural graphics
Procedural material synthesis
Differentiable rendering research
3D reconstruction
Image-based modelling
Motion estimation
Human pose estimation
Facial animation
Speech processing
Natural language processing
Document intelligence
Semantic content understanding
Intelligent search
Human-computer interaction
Creative assistance
Accessibility research
Digital content authentication
Content Authenticity Initiative (CAI)
Coalition for Content Provenance and Authenticity (C2PA)
Content Credentials
Digital watermarking
Cryptographic provenance
Open-source graphics and metadata libraries
Automated creative production
AI-powered digital experience personalisation
""")

HISTORICAL_APPS = _lines("""
Adobe Flash Player
Adobe Flash Professional
Adobe Flash Builder
Adobe Flex
Adobe AIR
Adobe Shockwave
Adobe Director
Adobe Fireworks
Adobe FreeHand
Adobe PageMaker
Adobe GoLive
Adobe Muse
Adobe Encore
Adobe Prelude
Adobe SpeedGrade
Adobe Soundbooth
Adobe OnLocation
Adobe Ultra
Adobe Story
Adobe Photoshop Touch
Adobe Photoshop Mix
Adobe Photoshop Fix
Adobe Photoshop Camera
Adobe Illustrator Draw
Adobe Photoshop Sketch
Adobe Comp
Adobe Ideas
Adobe Spark
Adobe Fill & Sign
Adobe Send & Track
Adobe FormsCentral
Adobe LiveCycle
Adobe Digital Publishing Suite
Adobe PhoneGap
Adobe Brackets
Adobe Kuler
Adobe Typekit
Adobe Edge Animate
Adobe Edge Reflow
Adobe Edge Code
Adobe Edge Inspect
Adobe Edge Web Fonts
Adobe Font Folio
Adobe Aero
Adobe Premiere Rush
Adobe XD
""")
HISTORICAL_NOTE = "Historical inclusion does not imply an application remains downloadable, supported or commercially available."

CROSS_DEVICE = _lines("""
Professional raster editing | Full | Partial | Partial | Partial
Vector illustration | Full | Yes | Limited | Limited
Photography | Yes | Yes | Yes | Yes
Digital painting | Yes | Yes | Supported devices | Limited
Professional video editing | Full | Limited | Partial | Limited
Professional audio editing | Full | Limited | Limited | Partial
Motion graphics | Full | Limited | Limited | Limited
3D modelling | Full | Limited | Limited | Limited
PDF editing | Yes | Yes | Yes | Yes
Document scanning | Limited | Yes | Yes | Limited
Electronic signatures | Yes | Yes | Yes | Yes
Generative AI | Yes | Yes | Yes | Yes
Asset management | Yes | Yes | Yes | Yes
Social portfolios | Yes | Yes | Yes | Yes
Collaboration | Yes | Yes | Yes | Yes
Enterprise analytics | Yes | Browser | Browser | Yes
E-commerce administration | Yes | Browser | Browser | Yes
E-learning delivery | Yes | Yes | Yes | Yes
Professional course authoring | Yes | Limited | Limited | Limited
Enterprise administration | Yes | Browser | Browser | Yes
""")
CROSS_DEVICE_NOTE = "Functional coverage illustration, not identical native implementations."

OPEN_SOURCE = _lines("""
GIMP
Krita
Inkscape
Blender
Scribus
Darktable
RawTherapee
digiKam
OpenColorIO
Little CMS
OpenImageIO
ImageMagick
libvips
OpenCV
Skia
Cairo
FreeType
HarfBuzz
FontForge
FFmpeg
GStreamer
Kdenlive
Shotcut
OpenTimelineIO
Natron
OpenToonz
Synfig
Audacity
Ardour
PipeWire
JUCE
MaterialX
OpenUSD
OpenVDB
Godot
PDFium
Apache PDFBox
Tesseract
OCRmyPDF
LibreOffice
Pandoc
Moodle
H5P
BigBlueButton
Jitsi
Penpot
OpenMage
Medusa
Saleor
Matomo
Apache Superset
Mautic
OpenProject
Node-RED
ComfyUI
Hugging Face Diffusers
ONNX Runtime
C2PA SDK
""")
OPEN_SOURCE_NOTE = "Each technology requires licence compatibility, security, performance and cross-platform assessment before incorporation."

BEYOND_ADOBE = _lines("""
Native operating system
Universal device support
Universal IDE
Local-first AI
Autonomous AI agents
Multi-agent orchestration
Scientific computing
Engineering CAD
CAE
CAM
Electronics design
Robotics
Laboratory systems
Game development
Extended reality
Geospatial systems
Financial systems
Social networking
Employment systems
Personal education
Cybersecurity
Distributed computing
Blockchain
IoT
Accessibility
Sustainability
Quantum computing
Ternary computing
Digital preservation
""")

STUDIOS = _lines("""
Creative Studio
Photo Studio
Video Studio
Audio Studio
3D Studio
Animation Studio
Document Studio
Publishing Studio
Web Studio
Education Studio
Commerce Studio
Marketing Studio
Engineering Studio
Research Studio
Developer Studio
Business Studio
""")
SHARED_ENGINES = _lines("""
Graphics
Audio
Video
3D
Documents
Typography
Simulation
Search
""")

ADB_DOMAINS = _lines("""
ADB-001 Application management
ADB-002 Raster graphics
ADB-003 Vector graphics
ADB-004 Digital painting
ADB-005 Photography
ADB-006 Video production
ADB-007 Audio production
ADB-008 Animation
ADB-009 Visual effects
ADB-010 3D modelling
ADB-011 Material generation
ADB-012 Rendering
ADB-013 Augmented and virtual reality
ADB-014 Generative AI
ADB-015 Document processing
ADB-016 Electronic signatures
ADB-017 Publishing
ADB-018 Typography
ADB-019 Printing
ADB-020 Web development
ADB-021 UI/UX design
ADB-022 E-learning
ADB-023 Creative communities
ADB-024 Digital marketplaces
ADB-025 E-commerce
ADB-026 Content management
ADB-027 Digital asset management
ADB-028 Marketing automation
ADB-029 Advertising
ADB-030 Analytics
ADB-031 Customer data management
ADB-032 Project management
ADB-033 Workflow automation
ADB-034 Cloud infrastructure
ADB-035 Collaboration
ADB-036 Settings and configurations
ADB-037 Background services
ADB-038 APIs and SDKs
ADB-039 Plugins and extensions
ADB-040 Identity management
ADB-041 Security and privacy
ADB-042 Enterprise administration
ADB-043 File interoperability
ADB-044 Content authenticity
ADB-045 Research and emerging technology
ADB-046 Cross-device continuity
ADB-047 Licensing and entitlements
ADB-048 Accessibility
ADB-049 Historical technology preservation
ADB-050 Application lifecycle and recovery
""")
ADB_NOTE = "ADB-001–050 are proposed research/architecture domains, not replacements for canonical requirement IDs."

RESOURCES = _lines("""
Adobe complete product catalogue
Adobe Creative Cloud Help
Adobe Developer
Adobe Experience League
Adobe Research
Adobe Spectrum
Adobe Trust Center
""")

# (id, inventory section, architecture layer, namespace, proposed owner, status)
SECTIONS: list[tuple[str, str, str, str, str, str]] = [
    ("ADB-01", "Creative Cloud core application ecosystem", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADB-02", "Image editing and graphics architecture", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADB-03", "Photography architecture", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADB-04", "Video production architecture", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADB-05", "Audio and sound engineering", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADB-06", "Animation and visual effects", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADB-07", "Substance 3D ecosystem", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADB-08", "Firefly artificial intelligence architecture", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("ADB-09", "Document Cloud and Acrobat architecture", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADB-10", "Publishing, typography and printing", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADB-11", "Web development and UI/UX design", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("ADB-12", "E-learning and education architecture", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADB-13", "Creative communities, marketplaces and resource libraries", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADB-14", "Adobe Experience Cloud enterprise architecture", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADB-15", "E-commerce architecture", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADB-16", "Marketing, advertising and analytics", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADB-17", "Enterprise project management and automation", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADB-18", "Cloud infrastructure and collaboration", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADB-19", "Settings, configurations and preferences", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADB-20", "Application installation and lifecycle management", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADB-21", "Background services and supporting components", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADB-22", "Developer architecture, APIs and SDKs", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("ADB-23", "Security, identity and administration", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("ADB-24", "File formats and interoperability", "data_and_storage", "DATA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADB-25", "Adobe research, standards and emerging technologies", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADB-26", "Historical, discontinued and superseded applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADB-27", "Cross-device architecture", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADB-28", "Open-source technologies worth researching alongside Adobe", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("ADB-29", "Additional capabilities Adobe does not comprehensively cover", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ADB-30", "Proposed Aetherius OS creative ecosystem", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ADB-31", "Master architecture registry (ADB-001–050 domains)", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ADB-32", "Official research sources", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
]

VALID_STATUS = {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"}


def validate() -> dict[str, Any]:
    problems: list[str] = []
    layers = {lid for lid, _ in LAYERS}
    ids = [s[0] for s in SECTIONS]
    if len(SECTIONS) != 32 or len(set(ids)) != 32:
        problems.append("expected 32 unique Adobe sections")
    if len(STUDIOS) != 16:
        problems.append(f"expected 16 proposed studios, got {len(STUDIOS)}")
    if len(CLOUD_LAYERS) != 9:
        problems.append("expected 9 functional cloud layers")
    if len(ADB_DOMAINS) != 50:
        problems.append(f"expected 50 ADB domains, got {len(ADB_DOMAINS)}")
    if len(CROSS_DEVICE) != 20:
        problems.append(f"expected 20 cross-device rows, got {len(CROSS_DEVICE)}")
    if len(RESOURCES) != 7:
        problems.append(f"expected 7 resources, got {len(RESOURCES)}")
    for name, coll in [("Creative Cloud apps", CREATIVE_CLOUD_APPS), ("raster mechanisms", RASTER_MECHANISMS),
                       ("vector mechanisms", VECTOR_MECHANISMS), ("painting mechanisms", PAINTING_MECHANISMS),
                       ("photography apps", PHOTOGRAPHY_APPS), ("photography mechanisms", PHOTOGRAPHY_MECHANISMS),
                       ("video apps", VIDEO_APPS), ("video mechanisms", VIDEO_MECHANISMS), ("audio apps", AUDIO_APPS),
                       ("audio mechanisms", AUDIO_MECHANISMS), ("animation mechanisms", ANIMATION_MECHANISMS),
                       ("Substance apps", SUBSTANCE_APPS), ("Substance mechanisms", SUBSTANCE_MECHANISMS),
                       ("Firefly capabilities", FIREFLY_CAPABILITIES), ("AI platforms", AI_PLATFORMS),
                       ("document apps", DOCUMENT_APPS), ("document mechanisms", DOCUMENT_MECHANISMS),
                       ("publishing apps", PUBLISHING_APPS), ("publishing mechanisms", PUBLISHING_MECHANISMS),
                       ("web apps", WEB_APPS), ("web mechanisms", WEB_MECHANISMS), ("education apps", EDUCATION_APPS),
                       ("education mechanisms", EDUCATION_MECHANISMS), ("community platforms", COMMUNITY_PLATFORMS),
                       ("community mechanisms", COMMUNITY_MECHANISMS), ("Experience Cloud", EXPERIENCE_CLOUD),
                       ("e-commerce mechanisms", ECOMMERCE_MECHANISMS), ("marketing mechanisms", MARKETING_MECHANISMS),
                       ("analytics mechanisms", ANALYTICS_MECHANISMS), ("Workfront mechanisms", WORKFRONT_MECHANISMS),
                       ("cloud layers", CLOUD_LAYERS), ("cloud mechanisms", CLOUD_MECHANISMS),
                       ("settings categories", SETTINGS_CATEGORIES), ("lifecycle mechanisms", LIFECYCLE_MECHANISMS),
                       ("background services", BACKGROUND_SERVICES), ("developer platforms", DEV_PLATFORMS),
                       ("API mechanisms", API_MECHANISMS), ("identity mechanisms", IDENTITY_MECHANISMS),
                       ("security mechanisms", SECURITY_MECHANISMS), ("enterprise admin", ENTERPRISE_ADMIN),
                       ("file formats", FILE_FORMATS), ("research technologies", RESEARCH_TECH),
                       ("historical apps", HISTORICAL_APPS), ("cross-device rows", CROSS_DEVICE),
                       ("open-source technologies", OPEN_SOURCE), ("beyond Adobe", BEYOND_ADOBE),
                       ("studios", STUDIOS), ("shared engines", SHARED_ENGINES), ("ADB domains", ADB_DOMAINS),
                       ("resources", RESOURCES)]:
        if not coll:
            problems.append(f"empty {name}")
    for idx, line in enumerate(ADB_DOMAINS, 1):
        if not line.startswith(f"ADB-{idx:03d} "):
            problems.append(f"bad ADB ordering at {idx}")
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
    return {"sections": len(SECTIONS), "creative_cloud_apps": len(CREATIVE_CLOUD_APPS),
            "raster_mechanisms": len(RASTER_MECHANISMS), "vector_mechanisms": len(VECTOR_MECHANISMS),
            "painting_mechanisms": len(PAINTING_MECHANISMS), "photography_apps": len(PHOTOGRAPHY_APPS),
            "photography_mechanisms": len(PHOTOGRAPHY_MECHANISMS), "video_apps": len(VIDEO_APPS),
            "video_mechanisms": len(VIDEO_MECHANISMS), "audio_apps": len(AUDIO_APPS),
            "audio_mechanisms": len(AUDIO_MECHANISMS), "animation_mechanisms": len(ANIMATION_MECHANISMS),
            "substance_apps": len(SUBSTANCE_APPS), "substance_mechanisms": len(SUBSTANCE_MECHANISMS),
            "firefly_capabilities": len(FIREFLY_CAPABILITIES), "ai_platforms": len(AI_PLATFORMS),
            "document_apps": len(DOCUMENT_APPS), "document_mechanisms": len(DOCUMENT_MECHANISMS),
            "publishing_apps": len(PUBLISHING_APPS), "publishing_mechanisms": len(PUBLISHING_MECHANISMS),
            "web_apps": len(WEB_APPS), "web_mechanisms": len(WEB_MECHANISMS),
            "education_apps": len(EDUCATION_APPS), "education_mechanisms": len(EDUCATION_MECHANISMS),
            "community_platforms": len(COMMUNITY_PLATFORMS), "community_mechanisms": len(COMMUNITY_MECHANISMS),
            "experience_cloud": len(EXPERIENCE_CLOUD), "ecommerce_mechanisms": len(ECOMMERCE_MECHANISMS),
            "marketing_mechanisms": len(MARKETING_MECHANISMS), "analytics_mechanisms": len(ANALYTICS_MECHANISMS),
            "workfront_mechanisms": len(WORKFRONT_MECHANISMS), "cloud_layers": len(CLOUD_LAYERS),
            "cloud_mechanisms": len(CLOUD_MECHANISMS), "settings_categories": len(SETTINGS_CATEGORIES),
            "lifecycle_mechanisms": len(LIFECYCLE_MECHANISMS), "background_services": len(BACKGROUND_SERVICES),
            "dev_platforms": len(DEV_PLATFORMS), "api_mechanisms": len(API_MECHANISMS),
            "identity_mechanisms": len(IDENTITY_MECHANISMS), "security_mechanisms": len(SECURITY_MECHANISMS),
            "enterprise_admin": len(ENTERPRISE_ADMIN), "file_formats": len(FILE_FORMATS),
            "research_tech": len(RESEARCH_TECH), "historical_apps": len(HISTORICAL_APPS),
            "cross_device": len(CROSS_DEVICE), "open_source": len(OPEN_SOURCE), "beyond_adobe": len(BEYOND_ADOBE),
            "studios": len(STUDIOS), "shared_engines": len(SHARED_ENGINES), "adb_domains": len(ADB_DOMAINS),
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
        "note": "Reference inventory crosswalk only; not an Adobe parity or implementation claim.",
    }


def render_markdown() -> str:
    v = validate()
    md = ["# Adobe creative, document and enterprise ecosystem reference baseline — Aetherius OS crosswalk", "",
          "**Status:** owner-supplied Adobe inventory mapped to Aetherius architecture. **No Adobe parity, proprietary-source audit or implementation completion is claimed.**", "",
          f"Sections: {v['sections']} · Creative Cloud apps: {v['creative_cloud_apps']} · Firefly capabilities: {v['firefly_capabilities']} · Experience Cloud products: {v['experience_cloud']} · Background services: {v['background_services']} · Open-source foundations: {v['open_source']} · Proposed studios: {v['studios']} · ADB domains: {v['adb_domains']}", "",
          "## Section crosswalk", "", "| Ref ID | Adobe inventory section | Architecture layer | Namespace | Proposed owner | Status |", "|---|---|---|---|---|---|"]
    for row in catalog():
        md.append(f"| {row['id']} | {row['section']} | `{row['architecture_layer']}` | `{row['namespace']}` | {row['proposed_owner']} | {row['status']} |")
    md += ["", "## Reference inventory families", "",
           f"- Creative Cloud apps: {len(CREATIVE_CLOUD_APPS)}; raster: {len(RASTER_MECHANISMS)}; vector: {len(VECTOR_MECHANISMS)}; painting: {len(PAINTING_MECHANISMS)}",
           f"- Photography apps/mechanisms: {len(PHOTOGRAPHY_APPS)}/{len(PHOTOGRAPHY_MECHANISMS)}; video: {len(VIDEO_APPS)}/{len(VIDEO_MECHANISMS)}; audio: {len(AUDIO_APPS)}/{len(AUDIO_MECHANISMS)}; animation: {len(ANIMATION_MECHANISMS)}",
           f"- Substance apps/mechanisms: {len(SUBSTANCE_APPS)}/{len(SUBSTANCE_MECHANISMS)}; Firefly capabilities: {len(FIREFLY_CAPABILITIES)}; AI platforms: {len(AI_PLATFORMS)}",
           f"- Document apps/mechanisms: {len(DOCUMENT_APPS)}/{len(DOCUMENT_MECHANISMS)}; publishing apps/mechanisms: {len(PUBLISHING_APPS)}/{len(PUBLISHING_MECHANISMS)}; web apps/mechanisms: {len(WEB_APPS)}/{len(WEB_MECHANISMS)}",
           f"- Education apps/mechanisms: {len(EDUCATION_APPS)}/{len(EDUCATION_MECHANISMS)}; community platforms/mechanisms: {len(COMMUNITY_PLATFORMS)}/{len(COMMUNITY_MECHANISMS)}; Experience Cloud products: {len(EXPERIENCE_CLOUD)}",
           f"- E-commerce mechanisms: {len(ECOMMERCE_MECHANISMS)}; marketing mechanisms: {len(MARKETING_MECHANISMS)}; analytics mechanisms: {len(ANALYTICS_MECHANISMS)}; Workfront mechanisms: {len(WORKFRONT_MECHANISMS)}",
           f"- Cloud functional layers: {len(CLOUD_LAYERS)}; shared cloud mechanisms: {len(CLOUD_MECHANISMS)}; settings categories: {len(SETTINGS_CATEGORIES)}; lifecycle mechanisms: {len(LIFECYCLE_MECHANISMS)}; background services/components: {len(BACKGROUND_SERVICES)}",
           f"- Developer platforms: {len(DEV_PLATFORMS)}; API/integration mechanisms: {len(API_MECHANISMS)}; identity: {len(IDENTITY_MECHANISMS)}; security: {len(SECURITY_MECHANISMS)}; enterprise admin: {len(ENTERPRISE_ADMIN)}",
           f"- File format categories: {len(FILE_FORMATS)}; research/emerging: {len(RESEARCH_TECH)}; historical apps: {len(HISTORICAL_APPS)}; cross-device rows: {len(CROSS_DEVICE)}",
           f"- Open-source technologies: {len(OPEN_SOURCE)}; beyond-Adobe proposals: {len(BEYOND_ADOBE)}; proposed studios: {len(STUDIOS)}; shared engines: {len(SHARED_ENGINES)}; ADB domains: {len(ADB_DOMAINS)}; resources: {len(RESOURCES)}", "",
           "## Key limitation notes", "",
           f"- Historical: {HISTORICAL_NOTE}", f"- Cross-device: {CROSS_DEVICE_NOTE}",
           f"- Open-source: {OPEN_SOURCE_NOTE}", f"- ADB domains: {ADB_NOTE}", "",
           "## Proposed 16 specialist studios and shared engines", "", *[f"- {x}" for x in STUDIOS], "",
           "Shared engines: " + ", ".join(SHARED_ENGINES), "",
           "## Proposed Aetherius architecture integration", "",
           "Aetherius OS universal environment + studios + Aetherius ONE assistance/orchestration + Genesis intelligence/memory + Agent Bridge secure tools/APIs/plugins/devices + universal system services + kernel/platform abstraction. Proposed integration only.", "",
           "## Research, standards and emerging technologies", "", ", ".join(RESEARCH_TECH), "",
           "## Open-source technologies worth researching", "", ", ".join(OPEN_SOURCE), "",
           "## Additional capabilities beyond Adobe", "", ", ".join(BEYOND_ADOBE), "",
           "## Cross-device functional coverage", "", *[f"- {x}" for x in CROSS_DEVICE], "",
           "## Historical/discontinued applications", "", ", ".join(HISTORICAL_APPS), "",
           "## Proposed ADB-001–050 architecture domains", "", *[f"- {x}" for x in ADB_DOMAINS], "",
           "## Explicit limitations", "",
           "- Adobe is a cross-platform creative/document/enterprise software ecosystem, not a standalone general-purpose OS; no native OS or Adobe parity is claimed.",
           "- Inventory combines public documentation and functional engineering decomposition; proprietary source, internal service topology and per-version settings inventories are not publicly accessible.",
           "- Historical/superseded products are research references; availability/lifecycle require verification.",
           "- Open-source dependencies require individual licence compatibility, security, performance and cross-platform assessment before integration.",
           "- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (AI registry/protocols, governance/security tooling, IDE workspace) — not creative media/digital asset/enterprise capability.",
           "- Proposed studios, shared engines, ADB domains and beyond-Adobe capabilities are architectural suggestions, not implemented components.",
           "- Cross-device table illustrates functional coverage, not identical native implementations.",
           "- All 32 sections remain L0 reference items until implemented/tested/independently verified; L0 seeding blocks release; 620/620 canonical registry unchanged."]
    return "\n".join(md) + "\n"


__all__ = [name for name in globals() if name.isupper()] + ["validate", "catalog", "gap_summary", "render_markdown"]
