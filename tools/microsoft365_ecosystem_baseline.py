"""Microsoft 365 / Office ecosystem reference baseline for Aetherius OS.

Owner-supplied Microsoft 365 application, architecture, feature, setting,
security, developer and extension inventory. Reference only; no Microsoft
parity or implementation claim.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

from tools.architecture_registry import NAMESPACE_LAYERS, LAYERS

def _lines(text: str) -> list[str]:
    return [line.strip() for line in text.strip().splitlines() if line.strip()]

ARCH_LAYERS = _lines("""
User interaction layer
Application and productivity layer
AI and intelligence layer
Collaboration and automation layer
Developer and interoperability layer
Data and storage layer
Security and governance layer
Infrastructure and administration layer
""")

CORE_APPS = _lines("""
MS365-001 Microsoft 365 Copilot app
MS365-002 Word
MS365-003 Excel
MS365-004 PowerPoint
MS365-005 OneNote
MS365-006 Outlook
MS365-007 Access
MS365-008 Publisher
MS365-009 Visio
MS365-010 Sway
MS365-011 Microsoft Editor
MS365-012 Microsoft Forms
MS365-013 Microsoft Lists
MS365-014 Microsoft Loop
MS365-015 Microsoft Whiteboard
MS365-016 Microsoft Designer
MS365-017 Clipchamp
""")
COMM_APPS = _lines("""
MS365-018 Microsoft Teams
MS365-019 Exchange Online
MS365-020 SharePoint Online
MS365-021 OneDrive
MS365-022 OneDrive for Business
MS365-023 Microsoft Stream
MS365-024 Microsoft 365 Groups
MS365-025 Microsoft Bookings
MS365-026 Microsoft Places
MS365-027 Microsoft To Do
MS365-028 Microsoft Planner
MS365-029 Microsoft Project
MS365-030 Microsoft Search
MS365-031 Microsoft People
MS365-032 Microsoft Calendar
MS365-033 Microsoft Teams Phone
MS365-034 Microsoft Teams Rooms
MS365-035 Microsoft Teams Shifts
MS365-036 Microsoft Teams Approvals
MS365-037 Microsoft Teams Webinars
MS365-038 Microsoft Teams Town Hall
""")
AI_APPS = _lines("""
MS365-039 Microsoft 365 Copilot
MS365-040 Copilot Chat
MS365-041 Copilot Studio
MS365-042 Copilot Pages
MS365-043 Copilot Notebooks
MS365-044 Copilot Agents
MS365-045 Agent Builder
MS365-046 Copilot Dashboard
MS365-047 Security Copilot
MS365-048 Researcher
MS365-049 Analyst
MS365-050 People Skills
""")
POWER_APPS = _lines("""
MS365-051 Power Apps
MS365-052 Power Automate
MS365-053 Power Automate Desktop
MS365-054 Power BI
MS365-055 Power BI Desktop
MS365-056 Power Pages
MS365-057 Microsoft Dataverse
MS365-058 AI Builder
MS365-059 Power Query
MS365-060 Power Pivot
MS365-061 Microsoft Fabric
MS365-062 OneLake
MS365-063 Dataflows
MS365-064 On-premises Data Gateway
""")
EMPLOYEE_APPS = _lines("""
MS365-065 Viva Connections
MS365-066 Viva Engage
MS365-067 Viva Insights
MS365-068 Viva Learning
MS365-069 Viva Amplify
MS365-070 Viva Pulse
MS365-071 Viva Glint
MS365-072 OneNote Class Notebook
MS365-073 OneNote Staff Notebook
MS365-074 Teams for Education
MS365-075 Microsoft Learning Accelerators
MS365-076 Reading Progress
MS365-077 Reading Coach
MS365-078 Speaker Coach
MS365-079 Search Coach
MS365-080 School Data Sync
MS365-081 Education Insights
MS365-082 Microsoft Reflect
""")
SECURITY_APPS = _lines("""
MS365-083 Microsoft Entra ID
MS365-084 Microsoft Entra ID Governance
MS365-085 Microsoft Entra External ID
MS365-086 Microsoft Authenticator
MS365-087 Microsoft Defender
MS365-088 Defender for Endpoint
MS365-089 Defender for Office 365
MS365-090 Defender for Identity
MS365-091 Defender for Cloud Apps
MS365-092 Defender XDR
MS365-093 Microsoft Purview
MS365-094 Microsoft Intune
MS365-095 Intune Company Portal
MS365-096 Intune Remote Help
MS365-097 Microsoft 365 Backup
MS365-098 Microsoft 365 Archive
MS365-099 Microsoft 365 Admin Center
MS365-100 Microsoft 365 Apps Admin Center
MS365-101 Microsoft Priva
MS365-102 Microsoft Secure Score
MS365-103 Microsoft Sentinel
""")
DEV_APPS = _lines("""
MS365-104 Microsoft Graph
MS365-105 Microsoft Graph Explorer
MS365-106 Microsoft Graph PowerShell
MS365-107 SharePoint Framework
MS365-108 Office Add-ins
MS365-109 Microsoft AppSource
MS365-110 Office Scripts
MS365-111 Visual Basic for Applications
MS365-112 Office JavaScript API
MS365-113 Microsoft 365 Agents SDK
MS365-114 Microsoft 365 Agents Toolkit
MS365-115 Microsoft FastTrack
MS365-116 Windows 365
MS365-117 Windows App
MS365-118 Azure Virtual Desktop
MS365-119 Universal Print
MS365-120 Microsoft Family Safety
""")
ALL_APPS = CORE_APPS + COMM_APPS + AI_APPS + POWER_APPS + EMPLOYEE_APPS + SECURITY_APPS + DEV_APPS
APPS_NOTE = "MS365-001–120 are provisional inventory IDs, not official Microsoft identifiers."

AVAILABILITY_MATRIX = _lines("""
Microsoft 365 Copilot | N | W | N | N | W
Word | N | N | N | N | W
Excel | N | N | N | N | W
PowerPoint | N | N | N | N | W
OneNote | N | N | N | N | W
Outlook | N | N | N | N | W
Access | N | - | - | - | -
Publisher (legacy) | N | - | - | - | -
Visio | N | W | W/L | L | W
Teams | N | N | N | N | W
OneDrive | N | N | N | N | W
SharePoint | W | W | W/L | W/L | W
Loop | W | W | N/W | N/W | W
Whiteboard | N | W | N/W | N/W | W
Forms | W | W | W | W | W
Lists | W | W | W | W | W
Planner | W | W | N/W | N/W | W
To Do | N | N | N | N | W
Bookings | W | W | W | W | W
Sway | W | W | W | W | W
Designer | W | W | N/W | N/W | W
Clipchamp | N | W | L | L | W
Power BI | N | W | N | N | W
Power Apps | W | W | N | N | W
Power Automate | N/W | W | N/W | N/W | W
Power Pages | W | W | W | W | W
Copilot Studio | W | W | W | W | W
Admin Center | W | W | N/W | N/W | W
Company Portal | N | N | N | N | L
""")
AVAILABILITY_NOTE = "Platform-level guide, not verified feature parity for every device/OS/subscription."

COPILOT_WORKSPACE_LAUNCHER = _lines("""
Unified application dashboard
Application search
Recent applications
Pinned applications
Favourite applications
Recommended applications
Application categories
Organisation-specific applications
Custom application shortcuts
Account switching
Subscription management
Application installation
Browser-based application launching
Integrated marketplace
Cross-application navigation
""")
COPILOT_WORKSPACE_CONTENT = _lines("""
Recent documents
Favourite documents
Shared documents
Recommended content
Personal files
Organisation files
Document previews
File creation
File uploads
File downloads
Document scanning
PDF management
Template libraries
Search filters
File ownership
File activity history
Cross-device synchronisation
Collaborative editing
AI-assisted content creation
""")

WORD_CREATION = _lines("""
Rich-text editor
Plain-text editor
Page-layout engine
Document rendering engine
Paragraph management
Font management
Typography
Text alignment
Line spacing
Indentation
Bullets and numbering
Multilevel lists
Heading hierarchies
Document styles
Themes
Templates
Page margins
Page orientation
Page sizes
Columns
Page breaks
Section breaks
Headers and footers
Page numbering
Watermarks
Page backgrounds
Borders
""")
WORD_OBJECTS = _lines("""
Tables
Images
Shapes
Icons
Charts
SmartArt
Mathematical equations
Symbols
Text boxes
Hyperlinks
Bookmarks
Cross-references
Embedded documents
Embedded spreadsheets
Embedded media
Content controls
Fillable fields
Object linking and embedding
""")
WORD_RESEARCH = _lines("""
Citations
Bibliographies
Reference management
Footnotes
Endnotes
Table of contents
Index generation
Figure captions
Table captions
Research assistance
Document outlines
Navigation pane
Word counting
Character counting
Readability statistics
Translation
Dictionaries
Thesaurus
Mathematical notation
""")
WORD_REVIEW = _lines("""
Comments
Threaded discussions
Mentions
Track changes
Accept and reject revisions
Document comparison
Document merging
Reviewer identification
Editing restrictions
Read-only mode
Real-time co-authoring
Version history
Document recovery
Shared editing permissions
Digital signatures
Approval integration
""")
WORD_INTELLIGENCE = _lines("""
Spelling correction
Grammar correction
Punctuation analysis
Clarity recommendations
Conciseness recommendations
Formality analysis
Inclusive language recommendations
Predictive text
Dictation
Text-to-speech
AI document generation
AI rewriting
AI summarisation
Tone adjustment
Content expansion
Document-based question answering
""")
WORD_AUTOMATION = _lines("""
Mail merge
Labels
Envelopes
Bulk document generation
Dynamic fields
Form templates
Macros
VBA scripting
Office Add-ins
XML-based document structures
External data integration
Automated document workflows
""")
WORD_FORMATS = ["DOCX", "DOC", "DOCM", "DOTX", "DOTM", "RTF", "TXT", "ODT", "PDF", "HTML", "XML"]

EXCEL_ENGINE = _lines("""
Workbooks
Worksheets
Cells
Rows and columns
Cell references
Relative references
Absolute references
Named ranges
Structured references
Dynamic arrays
Calculation dependency graphs
Automatic recalculation
Manual recalculation
Circular reference detection
Iterative calculations
Error handling
Formula auditing
Multi-sheet calculations
External workbook references
""")
EXCEL_FUNCTIONS = _lines("""
Arithmetic
Algebra
Trigonometry
Logarithms
Exponentials
Matrix calculations
Statistical analysis
Probability distributions
Financial mathematics
Engineering calculations
Logical functions
Lookup functions
Date and time calculations
Text manipulation
Database functions
Array functions
Custom functions
Lambda functions
Numerical optimisation
""")
EXCEL_ANALYSIS = _lines("""
Sorting
Filtering
Advanced filtering
Pivot tables
Pivot charts
Conditional formatting
Data validation
Duplicate detection
Data consolidation
Subtotals
Data grouping
Scenario analysis
Goal Seek
Solver
Forecasting
Regression analysis
Histograms
Correlation analysis
Sensitivity analysis
What-if analysis
Data profiling
""")
EXCEL_VISUALS = _lines("""
Bar charts
Column charts
Line charts
Pie charts
Scatter plots
Bubble charts
Area charts
Radar charts
Waterfall charts
Funnel charts
Stock charts
Histograms
Box plots
Treemaps
Sunburst charts
Geographic maps
Sparklines
Combination charts
Interactive dashboards
Slicers
Timelines
Trend lines
Error bars
""")
EXCEL_DATA = _lines("""
Power Query
Power Pivot
ETL workflows
Data cleansing
Data transformation
Data merging
Data appending
Database connectivity
CSV import
JSON import
XML import
Web data extraction
SQL connectivity
ODBC connectivity
OData connectivity
Cloud data connections
Data model relationships
DAX calculations
M query language
Scheduled data refresh
""")
EXCEL_AUTOMATION = _lines("""
VBA
Office Scripts
TypeScript-based automation
Python in Excel
JavaScript add-ins
Custom formulas
Macro recording
Event-driven macros
User-defined functions
Automated reporting
Power Automate integration
AI formula generation
AI-assisted data interpretation
""")
EXCEL_FORMATS = ["XLSX", "XLS", "XLSM", "XLSB", "XLTX", "XLTM", "CSV", "TSV", "ODS", "XML", "PDF", "TXT"]
EXCEL_PYTHON_NOTE = "Python in Excel is managed/cloud-backed, not an unrestricted local Python environment."

PPT_CREATION = _lines("""
Slide editor
Slide layouts
Slide masters
Theme management
Template management
Slide sections
Presentation outlines
Speaker notes
Handouts
Custom slide sizes
Portrait and landscape layouts
Background management
Typography
Alignment and distribution
Object grouping
Layers and stacking order
""")
PPT_MEDIA = _lines("""
Images
Vector graphics
Icons
Shapes
SmartArt
Charts
Tables
Audio
Video
Screen recordings
Narration
3D models
Embedded documents
Hyperlinks
Interactive buttons
Equations
""")
PPT_ANIMATION = _lines("""
Entrance animations
Exit animations
Emphasis animations
Motion paths
Animation timing
Animation sequencing
Trigger-based animations
Slide transitions
Morph transitions
Zoom navigation
Interactive presentation navigation
""")
PPT_DELIVERY = _lines("""
Presenter View
Slide show mode
Presentation recording
Laser pointer
Digital ink
Live captions
Subtitles
Translation
Remote presenting
Teams integration
PowerPoint Live
Speaker coaching
Rehearsal timing
Audience navigation
Accessibility checking
""")
PPT_AI = _lines("""
Presentation generation
Slide generation
Layout recommendations
Design suggestions
Image generation
Content summarisation
Speaker note generation
Presentation restructuring
Document-to-presentation conversion
""")
PPT_FORMATS = ["PPTX", "PPT", "PPTM", "POTX", "PPSX", "ODP", "PDF", "MP4", "GIF", "PNG", "JPEG", "SVG"]

ONENOTE_FEATURES = _lines("""
Notebook hierarchy
Section groups
Sections
Pages
Subpages
Infinite-style canvas
Rich-text notes
Handwritten notes
Digital ink
Stylus pressure support
Drawing tools
Mathematical handwriting recognition
Handwriting-to-text conversion
Optical character recognition
Image annotation
Audio notes
Embedded files
Document printouts
Web clipping
Tags
Task lists
Internal hyperlinks
Page templates
Full-text search
Handwriting search
Password-protected sections
Shared notebooks
Collaborative notes
Offline editing
Cloud synchronisation
Page history
Deleted-note recovery
AI summarisation
Educational notebooks
Teacher and student workspaces
""")

OUTLOOK_EMAIL = _lines("""
Inbox
Outbox
Drafts
Sent items
Deleted items
Junk mail
Archive
Shared mailboxes
Multiple email accounts
Email aliases
Folder management
Categories
Flags
Priority management
Focused Inbox
Conversation threading
Email search
Email signatures
Automatic replies
Scheduled sending
Message recall where supported
Undo send
Email templates
Distribution lists
Mailing groups
Attachments
Cloud file attachments
Email encryption
Digital signatures
Spam filtering
Phishing detection
Email rules
Automated forwarding
Retention policies
""")
OUTLOOK_CALENDAR = _lines("""
Personal calendars
Shared calendars
Group calendars
Resource calendars
Meeting rooms
Appointment scheduling
Recurring events
Meeting invitations
Availability checking
Scheduling assistant
Time zone management
Multiple calendar overlays
Calendar sharing
Reminders
Working hours
Working locations
Meeting polls
Online meeting creation
Calendar delegation
Calendar import and export
Holiday calendars
""")
OUTLOOK_CONTACTS = _lines("""
Personal address books
Global address lists
Contact groups
Organisation directories
Contact photographs
Contact import and export
Contact synchronisation
Contact merging
Contact search
Organisational hierarchy
Delegated contacts
People profiles
""")
EXCHANGE_INFRA = _lines("""
SMTP transport
IMAP support
POP support
Exchange Web Services — legacy integration
Exchange ActiveSync
MAPI over HTTP
Microsoft Graph mail APIs
Mail routing
Mail queues
Transport rules
Mailbox quotas
Online archiving
Message tracing
Domain management
Mail connectors
SPF
DKIM
DMARC
Anti-spam policies
Anti-malware policies
Mailbox auditing
Journaling
Litigation holds
Hybrid Exchange environments
""")

ACCESS_FEATURES = _lines("""
Relational database engine
Tables
Records
Fields
Primary keys
Foreign keys
Relationships
Referential integrity
SQL queries
Query designer
Forms
Subforms
Reports
Report designer
Macros
VBA modules
Data validation
Database indexing
Calculated fields
Lookup fields
Data import
Data export
ODBC connections
SQL Server connectivity
Linked tables
Database templates
Multi-user database access
Database splitting
Compact and repair
Database encryption
Application runtime deployment
""")
ACCESS_FORMATS = ["ACCDB", "ACCDE", "ACCDT", "MDB", "MDE"]

VISIO_FEATURES = _lines("""
Flowcharts
Process diagrams
Network diagrams
Electrical diagrams
Engineering schematics
UML diagrams
BPMN diagrams
Database diagrams
Entity relationship diagrams
Organisation charts
Floor plans
Building layouts
Rack diagrams
Cloud infrastructure diagrams
Software architecture diagrams
System architecture diagrams
Mind maps
Timelines
Gantt diagrams
Shape libraries
Custom stencils
Connection points
Dynamic connectors
Layers
Snap and grid systems
Measurement tools
Scaling
Data-linked diagrams
Automatic layout
Diagram validation
Collaborative editing
SVG and PDF export
""")

PUBLISHING_MEDIA = _lines("""
Publisher — legacy | Brochures, business cards, newsletters, posters, catalogues, typography, print layouts, master pages
Designer | AI images, graphic design, social media content, background removal, image editing, templates, brand assets
Clipchamp | Video timelines, trimming, splitting, transitions, filters, audio mixing, captions, text-to-speech, screen recording, webcam recording, video export
Sway | Responsive storytelling, interactive reports, multimedia publications, web presentations, automatic layout
Stream | Enterprise video hosting, transcripts, captions, video search, sharing, permissions, playback
Whiteboard | Infinite canvas, sticky notes, freehand drawing, shapes, brainstorming, collaborative planning, templates
Editor | Grammar, spelling, vocabulary, style analysis, writing refinement
""")
PUBLISHER_NOTE = "Publisher included for historical architecture completeness, not recommended foundation."

TEAMS_MESSAGING = _lines("""
Direct messages
Group messaging
Team channels
Private channels
Shared channels
Message threads
Message reactions
Mentions
Message editing
Message deletion
Message forwarding
Message search
Pinned messages
Scheduled messages
File attachments
Rich-text messages
Code snippets
Polls
Loop components
External messaging
Guest access
Presence indicators
Availability status
""")
TEAMS_VOICE_VIDEO = _lines("""
Voice calls
Video calls
Group conferencing
Screen sharing
Application sharing
Remote control where permitted
Meeting recordings
Meeting transcripts
Live captions
Noise suppression
Background blur
Virtual backgrounds
Camera controls
Microphone controls
Speaker controls
Device selection
Meeting chat
Breakout rooms
Meeting reactions
Hand raising
Attendance reports
Meeting lobbies
Meeting moderation
Live translation where licensed
""")
TEAMS_TELEPHONY = _lines("""
VoIP
PSTN connectivity
Telephone numbers
Call routing
Call queues
Auto attendants
Call transfers
Call forwarding
Voicemail
Emergency calling
Shared calling
Operator Connect
Direct Routing
Calling plans
Call analytics
Call quality monitoring
Session border controller integration
""")
TEAMS_WORKSPACES = _lines("""
Teams
Channels
Shared files
Shared calendars
Shared notebooks
Application tabs
Integrated tasks
Collaborative documents
Workflow approvals
Custom applications
Bots
Webhooks and workflow integrations
External integrations
Team templates
Guest collaboration
Organisation-wide teams
""")
TEAMS_EVENTS = _lines("""
Webinars
Town halls
Event registration
Attendee management
Event moderation
Presenter management
Broadcast delivery
Event analytics
Shift schedules
Time clocks
Shift exchanges
Time-off requests
Workforce announcements
Frontline employee management
""")

ONEDRIVE_FEATURES = _lines("""
Personal storage
Business storage
File synchronisation
Folder synchronisation
Selective synchronisation
Files On-Demand
Offline files
Automatic uploads
Camera uploads
Desktop folder backup
Document folder backup
Picture folder backup
File sharing
Folder sharing
Public and restricted links
Password-protected links where supported
Expiring links
File ownership
File permissions
Version history
File restoration
Recycle bin
Ransomware recovery
Personal Vault
File previews
Document indexing
Full-text search
File thumbnails
File activity tracking
Shared libraries
Storage quotas
Conflict detection
Synchronisation status
Bandwidth management
Network-aware synchronisation
Encryption at rest
Encryption in transit
Cross-device access
File requests
""")

SHAREPOINT_INTRANET = _lines("""
Team sites
Communication sites
Hub sites
Intranet portals
Departmental portals
Employee portals
Page builder
Web parts
Navigation menus
News feeds
Announcements
Organisation branding
Audience targeting
Multilingual sites
Site templates
Custom themes
""")
SHAREPOINT_DOCS = _lines("""
Document libraries
Folder hierarchies
Document sets
Metadata
Content types
Managed taxonomy
Document classification
Version control
Check-in and check-out
Content approval
Document retention
Records management
Document permissions
Document indexing
Content search
Document lifecycle management
Archive management
""")
SHAREPOINT_AUTOMATION = _lines("""
Custom lists
Calculated fields
Lookup relationships
Forms
Approval workflows
Document processing
Content extraction
OCR
Automated classification
Metadata extraction
Electronic signature integration
SharePoint Premium capabilities
Power Automate integration
Custom applications
REST APIs
SharePoint Framework extensions
""")

LOOP_FEATURES = _lines("""
Workspaces
Pages
Subpages
Portable components
Collaborative tables
Task lists
Checklists
Voting tables
Progress trackers
Meeting notes
Project plans
Brainstorming spaces
Real-time synchronisation
Cross-application content embedding
Shared content objects
Collaborative editing
Mentions
Comments
Notifications
Templates
AI-assisted workspace creation
Content summarisation
Project status generation
Workspace permissions
Component lifecycle management
""")
LOOP_NOTE = "Shared content object can appear in multiple applications without each maintaining an independent copy."

TODO_FEATURES = _lines("""
Personal task lists
Daily planning
My Day
Reminders
Recurring tasks
Due dates
Priorities
Subtasks
Notes
Attachments
Shared lists
Flagged email integration
Task synchronisation
""")
PLANNER_FEATURES = _lines("""
Projects
Plans
Milestones
Deliverables
Task assignments
Task dependencies
Kanban boards
Backlogs
Sprint planning
Gantt timelines
Critical path analysis
Resource allocation
Workload management
Scheduling constraints
Baselines
Progress tracking
Project dashboards
Custom fields
Project portfolios
Risk tracking
Issue tracking
Cost tracking
Project templates
Notifications
Project reporting
""")

FORMS_FUNCTIONS = _lines("""
Surveys
Quizzes
Questionnaires
Branching logic
Scoring
Anonymous responses
Response analytics
File uploads
Validation
""")
LISTS_FUNCTIONS = _lines("""
Structured records
Columns
Metadata
Custom views
Filters
Sorting
Conditional formatting
Rules
Attachments
Item permissions
""")
BOOKINGS_FUNCTIONS = _lines("""
Appointment calendars
Service catalogues
Customer scheduling
Staff availability
Booking pages
Confirmations
Reminders
""")
PLACES_FUNCTIONS = _lines("""
Workplace planning
Office attendance
Desk and room discovery
Location coordination
Workplace analytics
""")
APPROVALS_FUNCTIONS = _lines("""
Approval requests
Sequential approvals
Approval history
Notifications
Decision records
""")
SHIFTS_FUNCTIONS = _lines("""
Staff rotas
Availability
Shift allocation
Time tracking
Shift swaps
Workforce management
""")

COPILOT_INTERACTION = _lines("""
Natural-language chat
Conversational context
Prompt suggestions
Multimodal inputs
Document attachments
Image analysis
Voice interaction
Web-grounded answers
Enterprise-data-grounded answers
Contextual application assistance
Content generation
Content transformation
Summarisation
Translation
Question answering
Information retrieval
Citation generation
""")
COPILOT_APP_AI = _lines("""
Word | Drafting, rewriting, summarisation, document analysis
Excel | Formula assistance, data analysis, visualisation
PowerPoint | Presentation generation, slide design, summarisation
Outlook | Email drafting, conversation summarisation, inbox assistance
Teams | Meeting summaries, action items, meeting questions
OneNote | Note summarisation, organisation, task extraction
Loop | Workspace generation, collaborative content creation
SharePoint | Organisational knowledge retrieval, site-based agents
Power Apps | Natural-language application creation
Power Automate | Workflow generation
Power BI | Report generation, analytical questions
Security Copilot | Threat investigation and security analysis
""")
COPILOT_AGENT_DEV = _lines("""
Custom agents
Agent instructions
Agent identities
Agent knowledge sources
Tool definitions
Action connectors
API integrations
Trigger-based execution
Event-driven execution
Scheduled execution
Autonomous workflows
Human approval steps
Agent orchestration
Agent-to-agent coordination where supported
Conversation management
Agent testing
Agent evaluation
Agent publishing
Agent distribution
Agent access control
Agent monitoring
Agent analytics
Agent lifecycle management
""")
COPILOT_DATA_SECURITY = _lines("""
Retrieval-augmented generation
Semantic search
Enterprise knowledge grounding
Permission-aware retrieval
Microsoft Graph integration
Document indexing
Context selection
Content filtering
Sensitive-data protection
AI usage policies
Agent permissions
Prompt-injection mitigations
AI audit logs
Data residency controls
AI consumption monitoring
AI governance
Human oversight
""")

POWER_APPS_FEATURES = _lines("""
Visual application designer
Canvas applications
Model-driven applications
Drag-and-drop interface builder
Responsive layouts
Forms
Galleries
Tables
Navigation
Application variables
Application state
Power Fx formula language
Custom components
Database integration
API connectors
Offline capabilities
Mobile application access
Application permissions
Application publishing
Application versioning
Environment management
""")
POWER_AUTOMATE_FEATURES = _lines("""
Automated workflows
Scheduled workflows
Instant workflows
Event triggers
Conditional branching
Loops
Variables
Expressions
Parallel branches
Approval processes
Email automation
File automation
Database automation
HTTP requests
Webhooks
API integrations
Error handling
Retry policies
Execution history
Workflow monitoring
Process mining
Task mining
Robotic process automation
Desktop automation
Attended automation
Unattended automation
User interface automation
""")
POWER_PAGES_FEATURES = _lines("""
Website builder
Customer portals
Employee portals
Authentication
Web forms
Database-connected pages
Content management
Custom domains
Responsive layouts
Website templates
HTML
CSS
JavaScript
Liquid templates
Web roles
Table permissions
Website analytics
Deployment environments
""")
DATAVERSE_FEATURES = _lines("""
Relational tables
Data schemas
Data types
Business rules
Relationships
Calculated columns
Rollup columns
Record ownership
Row-level permissions
Field-level security
Auditing
Data validation
Data import and export
API access
Event processing
Plugins
Environment isolation
Solution packaging
Managed solutions
Unmanaged solutions
Application lifecycle management
""")

FABRIC_COMPONENTS = _lines("""
Data ingestion
Data transformation
Data storage
Data modelling
Data science
Data engineering
Real-time intelligence
Business intelligence
Governance
Security
Deployment
Monitoring
""")
FABRIC_MECHANISMS = _lines("""
Paginated reports
Embedded analytics
Forecasting
Geographic visualisations
Custom visual components
Automated report distribution
""")

VIVA_MODULES = _lines("""
Viva Connections | Employee dashboard, company news, resources
Viva Engage | Communities, discussions, social networking, leadership communications
Viva Insights | Productivity analytics, focus time, meeting analysis
Viva Learning | Courses, learning recommendations, training resources
Viva Amplify | Communication campaigns, content distribution, campaign analytics
Viva Pulse | Short surveys, team feedback
Viva Glint | Engagement surveys, organisational analysis
People Skills | Skills profiles, skills discovery, workforce capability intelligence
""")

EDUCATION_FEATURES = _lines("""
Virtual classrooms
Student accounts
Teacher accounts
Class groups
Class notebooks
Course resources
Assignment creation
Assignment submission
Assignment grading
Assessment rubrics
Quizzes
Automated scoring
Student feedback
Learning analytics
Reading assessment
Reading practice
Mathematical assistance
Presentation coaching
Search literacy
Information verification
Student wellbeing
Accessibility tools
Immersive Reader
Text-to-speech
Translation
Speech recognition
Learning progress tracking
Educational application integration
Student information system integration
School directory synchronisation
Educational data protection
Classroom communication
Digital whiteboards
Recorded lessons
Shared learning materials
""")

SETTINGS_ACCOUNT = _lines("""
Personal information
Profile photograph
Display name
Contact information
Account aliases
Password management
Passwordless authentication
Multifactor authentication
Security keys
Passkeys
Recovery information
Trusted devices
Active sessions
Connected applications
Application consent
Account switching
Subscription management
Licence information
Organisation membership
Sign-in history
Privacy preferences
""")
SETTINGS_APPEARANCE = _lines("""
Light mode
Dark mode
System theme
Application colour themes
Ribbon customisation
Toolbar customisation
Quick Access Toolbar
Navigation pane
Reading pane
Interface density
Font scaling
Zoom
Full-screen mode
Touch mode
Mouse and keyboard mode
Layout preferences
Default application views
Keyboard shortcuts
Pinned commands
Recently used items
Startup behaviour
""")
SETTINGS_LANGUAGE = _lines("""
Display language
Editing language
Proofreading language
Translation preferences
Keyboard layouts
Regional formats
Date formats
Time formats
Time zones
Currency formats
Number formats
Decimal separators
Measurement units
Working week
First day of week
Localisation
Right-to-left language support
""")
SETTINGS_DOCUMENT = _lines("""
Default save location
Default file format
AutoSave
AutoRecover
Recovery intervals
Default fonts
Default styles
Default templates
Default page size
Default margins
Image compression
Editing restrictions
Compatibility mode
Protected View
External content permissions
Linked data permissions
Document inspection
Metadata removal
Macro permissions
Trusted documents
Trusted locations
Add-in permissions
""")
SETTINGS_ACCESSIBILITY = _lines("""
Screen reader compatibility
Keyboard navigation
High contrast
Colour contrast checking
Alternative text
Automatic image descriptions
Text-to-speech
Speech-to-text
Live captions
Subtitles
Immersive Reader
Reading focus
Text spacing
Font adjustments
Reduced motion
Accessibility checker
Accessible templates
Accessible document export
Braille support through host assistive technology
""")
SETTINGS_NOTIFICATIONS = _lines("""
Desktop notifications
Mobile push notifications
Email notifications
Meeting reminders
Task reminders
Mentions
Comment notifications
Shared-file notifications
Approval notifications
Security alerts
Priority notifications
Quiet hours
Do Not Disturb
Notification sounds
Notification previews
Notification frequency
Notification filtering
""")
SETTINGS_MOBILE = _lines("""
Touch gestures
Stylus input
Digital handwriting
External keyboard support
Mouse and trackpad support
Split-screen multitasking
Screen orientation
Camera permissions
Microphone permissions
Photo library permissions
Contact permissions
Location permissions
Biometric authentication
Offline storage
Background synchronisation
Cellular data preferences
Wi-Fi-only uploads
Battery-aware operation
Mobile application protection
Managed application storage
Work and personal account separation
""")
MOBILE_SETTINGS_NOTE = "Some settings are controlled by host OS rather than Microsoft 365 directly."

ADMIN_PORTALS = _lines("""
Microsoft 365 Admin Center
Exchange Admin Center
Teams Admin Center
SharePoint Admin Center
Entra Admin Center
Intune Admin Center
Defender Portal
Purview Portal
Power Platform Admin Center
Fabric Admin Portal
Microsoft 365 Apps Admin Center
Viva Administration
Copilot Administration
Windows 365 Administration
""")
ORG_MANAGEMENT = _lines("""
Tenant creation
Tenant identification
Organisation profiles
Custom domains
Domain verification
DNS configuration
Organisation branding
User provisioning
Bulk user provisioning
User deactivation
Account deletion
Group management
Role assignment
Administrative delegation
External user management
Guest user management
Licence assignment
Licence reclamation
Subscription billing
Usage reporting
Service health monitoring
Message centre
Support requests
Incident notifications
""")
APP_DEPLOYMENT = _lines("""
Centralised installation
Application inventory
Deployment packages
Application update channels
Update schedules
Staged deployments
Configuration profiles
Application policies
Application version management
Compatibility assessment
Update rollback where supported
Application removal
Deployment reporting
Software usage analytics
Cloud policy management
Office Deployment Tool
Click-to-Run installation
""")

ENTRA_MECHANISMS = _lines("""
Identity directory
User accounts
Service accounts
Application identities
Service principals
Managed identities for supported Azure workloads
Security groups
Dynamic groups
Administrative roles
Role-based access control
Attribute-based controls
Single sign-on
OAuth 2.0
OpenID Connect
SAML
SCIM provisioning
Multifactor authentication
FIDO2
Passkeys
Passwordless authentication
Conditional access
Risk-based authentication
Device-based access
Location-based access
Session controls
Token management
Application registrations
API permissions
Delegated permissions
Application permissions
Privileged Identity Management
Just-in-time privileged access
Access reviews
Identity lifecycle management
Entitlement management
External identities
Guest collaboration
Directory synchronisation
Sign-in auditing
Identity threat detection
""")

DEFENDER_ENDPOINT = _lines("""
Antivirus
Anti-malware
Behaviour monitoring
Endpoint detection and response
Vulnerability management
Attack surface reduction
Exploit protection
Network protection
Web protection
Application control integration
Device isolation
Automated investigation
Automated remediation
Security recommendations
Endpoint telemetry
""")
DEFENDER_EMAIL = _lines("""
Spam detection
Phishing detection
Impersonation detection
Spoofing protection
Malicious attachment detection
Safe Attachments
Safe Links
URL reputation analysis
Malware quarantine
Threat intelligence
Email investigation
Message remediation
Security awareness simulations
""")
DEFENDER_OPS = _lines("""
Security dashboards
Incident correlation
Alert management
Threat hunting
Advanced hunting queries
Security analytics
Attack investigation
Threat intelligence
Automated response
Incident response workflows
Security posture scoring
Exposure management
Security recommendations
Security audit logs
AI-assisted investigation
""")

PURVIEW_FEATURES = _lines("""
Data discovery
Data classification
Sensitivity labels
Automatic labelling
Information protection
Document encryption
Data loss prevention
Endpoint data loss prevention
Data retention
Retention labels
Records management
Legal holds
Electronic discovery
Content search
Case management
Audit logging
Communication compliance
Insider risk management
Information barriers
Data lifecycle management
Data lineage
Compliance assessments
Regulatory templates
Data residency management
Data sovereignty controls
AI data governance
Data access auditing
Data disposal
Privacy risk management through related services
""")

INTUNE_ENVIRONMENTS = _lines("""
Windows
macOS
iOS
iPadOS
Android
Selected Linux distributions
Corporate-owned devices
Personally owned devices
Shared devices
Kiosk devices
Frontline devices
""")
INTUNE_MECHANISMS = _lines("""
Mobile device management
Mobile application management
Device enrolment
Automated enrolment
Device inventory
Hardware inventory
Software inventory
Device compliance
Configuration profiles
Security baselines
Certificate deployment
Wi-Fi configuration
VPN configuration
Email configuration
Password policies
Encryption enforcement
Application deployment
Application protection
Managed application permissions
Work profiles
Corporate data separation
Remote lock
Remote wipe
Selective corporate data wipe
Device retirement
Device synchronisation
Update management
Patch management
Remote assistance
Endpoint analytics
Windows Autopilot integration
Apple device management integration
Android Enterprise integration
""")

GRAPH_APIS = _lines("""
User APIs
Group APIs
Identity APIs
Mail APIs
Calendar APIs
Contact APIs
File APIs
OneDrive APIs
SharePoint APIs
Teams APIs
Planner APIs
To Do APIs
Excel workbook APIs
Search APIs
Security APIs
Device management APIs
Reports APIs
Subscription APIs
Change notifications
Webhooks
Delta queries
Batch requests
Pagination
Resource filtering
Authentication
Authorisation
API throttling
API versioning
""")
DEV_LANGUAGES = _lines("""
JavaScript
TypeScript
VBA
PowerShell
Python
C#/.NET
HTML
CSS
Power Fx
DAX
M
SQL
KQL
JSON
XML
Liquid
REST
OAuth
""")
EXTENSION_MECHANISMS = _lines("""
Office Add-ins
Task pane extensions
Custom ribbon commands
Custom Excel functions
Outlook add-ins
Teams applications
Teams bots
Message extensions
Adaptive Cards
SharePoint web parts
SharePoint extensions
Dataverse plugins
Custom Power Platform connectors
Custom Power BI visuals
Copilot agents
Copilot connectors
API-based integrations
Marketplace distribution
Centralised extension deployment
Extension permission management
Extension lifecycle management
""")

CLOUD_INFRA = _lines("""
Multi-tenant architecture
Tenant isolation
Distributed services
Service discovery
API gateways
Load balancing
Content delivery networks
Geographic redundancy
Regional data centres
Distributed storage
Distributed databases
Object storage
Metadata storage
Search indexes
Caching
Message queues
Event processing
Background workers
Service replication
Automatic scaling
Capacity management
High availability
Fault tolerance
Disaster recovery
Backup and restoration
Network routing
TLS encryption
Certificate management
Secrets management
Key management
Service telemetry
Performance monitoring
Incident management
Rolling deployments
Service version management
""")

REALTIME_COLLAB = _lines("""
Shared document state
Multi-user editing
Concurrent editing
User presence
Cursor synchronisation
Selection synchronisation
Change propagation
Conflict detection
Conflict resolution
Document locking
Granular content updates
Incremental synchronisation
Optimistic updates
Offline edit queues
Reconnection handling
Version history
Change attribution
Collaborative comments
User mentions
Shared permissions
Session management
Notification delivery
Event subscriptions
Cross-application components
Document recovery
Collaborative undo and redo where supported
""")
COLLAB_NOTE = "For Aetherius OS evaluate operational transformation, CRDTs and event-sourced document models rather than assuming Microsoft internals."

FILE_STANDARDS = _lines("""
OOXML
OpenDocument
PDF
PDF/A
RTF
CSV
TSV
JSON
XML
HTML
SVG
PNG/JPEG
MP4
MP3/WAV
ICS
VCF
EML
MSG
PST
OST
VSDX
ACCDB
PBIX
PBIT
OLE
""")

ADJACENT_PLATFORMS = _lines("""
Dynamics 365 Sales
Dynamics 365 Customer Service
Dynamics 365 Field Service
Dynamics 365 Finance
Dynamics 365 Supply Chain Management
Dynamics 365 Commerce
Dynamics 365 Business Central
Dynamics 365 Human Resources
Dynamics 365 Project Operations
Dynamics 365 Customer Insights
Azure
Azure DevOps
GitHub
Visual Studio
Visual Studio Code
Microsoft Learn
Microsoft Advertising
LinkedIn
Microsoft Edge
Microsoft Store
Microsoft Foundry
""")

HISTORICAL = _lines("""
Office 365
Office Hub
Microsoft FrontPage
Microsoft Expression Web
Microsoft InfoPath
Microsoft SharePoint Designer
Microsoft Office Groove
SharePoint Workspace
Microsoft Lync
Skype for Business Online
Microsoft Kaizala
Microsoft Yammer
Microsoft Delve
Microsoft Office Lens
Microsoft Office Mix
Microsoft PhotoDraw
Microsoft Picture Manager
Microsoft Office Binder
Microsoft Office Assistant
Microsoft Office Accounting
Microsoft Stream Classic
Microsoft Project for the web
Viva Topics
Viva Goals
Viva Sales
Power Virtual Agents
Microsoft Flow
Azure Active Directory
Microsoft Endpoint Manager
Microsoft Publisher
""")

EXT_PROPOSALS = _lines("""
EXT-001 Universal document engine
EXT-002 Local-first productivity
EXT-003 Universal AI orchestration
EXT-004 Personal knowledge graph
EXT-005 Scientific computing
EXT-006 CAD/CAM/CAE
EXT-007 Electronic design
EXT-008 Software development
EXT-009 Mathematical workspace
EXT-010 Advanced publishing
EXT-011 Professional media production
EXT-012 3D design
EXT-013 Game development
EXT-014 Robotics
EXT-015 IoT management
EXT-016 Digital twins
EXT-017 Personal finance
EXT-018 Financial markets
EXT-019 E-commerce
EXT-020 Digital marketplace
EXT-021 Recruitment
EXT-022 Social networking
EXT-023 E-learning
EXT-024 Research management
EXT-025 Patent management
EXT-026 Decentralised communications
EXT-027 Blockchain infrastructure
EXT-028 Spatial computing
EXT-029 Digital identity
EXT-030 Personal data sovereignty
EXT-031 Cross-device computing
EXT-032 Universal file conversion
EXT-033 Agent marketplace
EXT-034 Autonomous engineering
EXT-035 Sustainability management
EXT-036 Quantum computing interface
EXT-037 Ternary computing research
EXT-038 Universal workflow engine
EXT-039 Personal digital assistant
EXT-040 Independent verification
""")

SHARED_ENGINES = _lines("""
Document engine
Calculation engine
Rendering engine
Database engine
Workflow engine
Search engine
Collaboration engine
Media engine
Permission engine
Synchronisation engine
Plugin runtime
Notification engine
""")

TECH_STACK = _lines("""
ProseMirror / Tiptap / Lexical
LibreOffice / ONLYOFFICE
HyperFormula / custom computational engine
Yjs / Automerge
NumPy / SciPy / SymPy
DuckDB / Apache Arrow / Polars
SQLite
PostgreSQL
S3-compatible storage
OpenSearch / Tantivy / Meilisearch
pgvector / Qdrant
RDF / graph databases
Pandoc / LibreOffice conversion services
PDF.js / PDFium
FFmpeg
Skia / SVG
WebGPU / Vulkan / Metal / Direct3D
WebRTC / SIP / Matrix
Nostr / ActivityPub
OpenID Connect / OAuth 2.0 / WebAuthn
Temporal / Node-RED / custom workflow engine
REST / GraphQL / gRPC
MCP / A2A / provider adapters
llama.cpp / ONNX Runtime
WebAssembly / WASI / OS-native isolation
OpenTelemetry / Prometheus
Rust / Qt / Flutter / Tauri / native interfaces
TypeScript / React / PWA technologies
KVM / QEMU / platform-native hypervisors
WAI-ARIA / WCAG / native accessibility APIs
""")

REGISTRY_FIELDS = _lines("""
Requirement ID
Parent ID
Application
Feature
Function
Mechanism
Configuration
Dependencies
Platform support
Offline support
Security requirements
Privacy requirements
Accessibility requirements
Interoperability
Implementation status
Test status
Evidence
Independent verification
Known limitations
Version
Provenance
Acceptance criteria
""")

RESOURCES = _lines("""
Microsoft 365 application catalogue
Microsoft 365 platform overview
Microsoft 365 service descriptions
Microsoft 365 suite features
Microsoft Graph developer documentation
Power Platform technical documentation
Microsoft Fabric analytics documentation
Microsoft Entra identity documentation
Microsoft Intune device management documentation
Microsoft Purview governance documentation
Office Add-ins extension development
Microsoft 365 administration portal
""")

# (id, inventory section, architecture layer, namespace, proposed owner, status)
SECTIONS: list[tuple[str, str, str, str, str, str]] = [
    ("M365-01", "Microsoft 365 architectural layers", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-02", "Master application inventory (120 applications/services)", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-03", "Cross-platform application availability", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-04", "Microsoft 365 Copilot unified workspace", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-05", "Microsoft Word document architecture", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-06", "Microsoft Excel spreadsheet/computational architecture", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-07", "Microsoft PowerPoint presentation architecture", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-08", "Microsoft OneNote knowledge management", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-09", "Microsoft Outlook and Exchange", "networking_and_distributed_computing", "NET", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-10", "Microsoft Access database architecture", "data_and_storage", "DATA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-11", "Microsoft Visio engineering/diagram architecture", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-12", "Publishing, graphic design and media", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-13", "Microsoft Teams communication architecture", "networking_and_distributed_computing", "NET", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("M365-14", "Microsoft OneDrive file system/cloud storage", "data_and_storage", "DATA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-15", "Microsoft SharePoint enterprise information architecture", "data_and_storage", "DATA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-16", "Microsoft Loop modular workspace architecture", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-17", "Microsoft Planner, Project and To Do", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-18", "Microsoft Forms, Lists, Bookings and Places", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-19", "Microsoft Copilot artificial intelligence architecture", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("M365-20", "Power Platform development and automation", "development_environment", "IDE", "IDE-Workspace", "PARTIAL_LOCAL_ANALOGUE"),
    ("M365-21", "Power BI and Microsoft Fabric", "data_and_storage", "DATA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-22", "Microsoft Viva employee/organisational architecture", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-23", "Education and e-learning architecture", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-24", "Microsoft 365 settings and configuration architecture", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-25", "Microsoft 365 administrative control plane", "security_privacy_sovereignty", "GOV", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-26", "Microsoft Entra identity architecture", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("M365-27", "Microsoft Defender security architecture", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("M365-28", "Microsoft Purview compliance/data governance", "security_privacy_sovereignty", "GOV", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-29", "Microsoft Intune device management architecture", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-30", "Developer architecture, APIs and SDKs", "development_environment", "IDE", "IDE-Workspace", "PARTIAL_LOCAL_ANALOGUE"),
    ("M365-31", "Cloud and distributed computing architecture", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-32", "Real-time collaboration mechanisms", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("M365-33", "File interoperability and document standards", "data_and_storage", "DATA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-34", "Adjacent Microsoft enterprise platforms", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-35", "Historical and discontinued technologies", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-36", "Capabilities Microsoft 365 does not comprehensively cover (EXT-001–040)", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("M365-37", "Recommended Aetherius OS integration architecture", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("M365-38", "Suggested common technology stack", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("M365-39", "Engineering requirements registry", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("M365-40", "Official Microsoft research references", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("M365-41", "Overall inventory summary", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
]

VALID_STATUS = {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"}


def validate() -> dict[str, Any]:
    problems: list[str] = []
    layers = {lid for lid, _ in LAYERS}
    ids = [s[0] for s in SECTIONS]
    if len(SECTIONS) != 41 or len(set(ids)) != 41:
        problems.append("expected 41 unique Microsoft 365 sections")
    if len(ALL_APPS) != 120:
        problems.append(f"expected 120 apps/services, got {len(ALL_APPS)}")
    if len(ARCH_LAYERS) != 8:
        problems.append("expected 8 architectural layers")
    if len(EXT_PROPOSALS) != 40:
        problems.append("expected 40 EXT proposals")
    if len(REGISTRY_FIELDS) != 22:
        problems.append(f"expected 22 registry fields, got {len(REGISTRY_FIELDS)}")
    if len(RESOURCES) != 12:
        problems.append(f"expected 12 resources, got {len(RESOURCES)}")
    if len(SHARED_ENGINES) != 12:
        problems.append("expected 12 shared engines")
    for name, coll in [("architecture layers", ARCH_LAYERS), ("core apps", CORE_APPS), ("comm apps", COMM_APPS),
                       ("AI apps", AI_APPS), ("Power apps", POWER_APPS), ("employee apps", EMPLOYEE_APPS),
                       ("security apps", SECURITY_APPS), ("dev apps", DEV_APPS), ("availability", AVAILABILITY_MATRIX),
                       ("launcher", COPILOT_WORKSPACE_LAUNCHER), ("content management", COPILOT_WORKSPACE_CONTENT),
                       ("Word creation", WORD_CREATION), ("Word objects", WORD_OBJECTS), ("Word research", WORD_RESEARCH),
                       ("Word review", WORD_REVIEW), ("Word intelligence", WORD_INTELLIGENCE), ("Word automation", WORD_AUTOMATION),
                       ("Excel engine", EXCEL_ENGINE), ("Excel functions", EXCEL_FUNCTIONS), ("Excel analysis", EXCEL_ANALYSIS),
                       ("Excel visuals", EXCEL_VISUALS), ("Excel data", EXCEL_DATA), ("Excel automation", EXCEL_AUTOMATION),
                       ("PowerPoint creation", PPT_CREATION), ("PowerPoint media", PPT_MEDIA), ("PowerPoint animation", PPT_ANIMATION),
                       ("PowerPoint delivery", PPT_DELIVERY), ("PowerPoint AI", PPT_AI), ("OneNote", ONENOTE_FEATURES),
                       ("Outlook email", OUTLOOK_EMAIL), ("Outlook calendar", OUTLOOK_CALENDAR), ("Outlook contacts", OUTLOOK_CONTACTS),
                       ("Exchange infra", EXCHANGE_INFRA), ("Access", ACCESS_FEATURES), ("Visio", VISIO_FEATURES),
                       ("publishing media", PUBLISHING_MEDIA), ("Teams messaging", TEAMS_MESSAGING),
                       ("Teams voice/video", TEAMS_VOICE_VIDEO), ("Teams telephony", TEAMS_TELEPHONY),
                       ("Teams workspaces", TEAMS_WORKSPACES), ("Teams events", TEAMS_EVENTS), ("OneDrive", ONEDRIVE_FEATURES),
                       ("SharePoint intranet", SHAREPOINT_INTRANET), ("SharePoint docs", SHAREPOINT_DOCS),
                       ("SharePoint automation", SHAREPOINT_AUTOMATION), ("Loop", LOOP_FEATURES), ("To Do", TODO_FEATURES),
                       ("Planner", PLANNER_FEATURES), ("Forms", FORMS_FUNCTIONS), ("Lists", LISTS_FUNCTIONS),
                       ("Bookings", BOOKINGS_FUNCTIONS), ("Places", PLACES_FUNCTIONS), ("Approvals", APPROVALS_FUNCTIONS),
                       ("Shifts", SHIFTS_FUNCTIONS), ("Copilot interaction", COPILOT_INTERACTION), ("Copilot app AI", COPILOT_APP_AI),
                       ("Copilot agent dev", COPILOT_AGENT_DEV), ("Copilot data security", COPILOT_DATA_SECURITY),
                       ("Power Apps", POWER_APPS_FEATURES), ("Power Automate", POWER_AUTOMATE_FEATURES),
                       ("Power Pages", POWER_PAGES_FEATURES), ("Dataverse", DATAVERSE_FEATURES), ("Fabric components", FABRIC_COMPONENTS),
                       ("Fabric mechanisms", FABRIC_MECHANISMS), ("Viva modules", VIVA_MODULES), ("education", EDUCATION_FEATURES),
                       ("settings account", SETTINGS_ACCOUNT), ("settings appearance", SETTINGS_APPEARANCE),
                       ("settings language", SETTINGS_LANGUAGE), ("settings document", SETTINGS_DOCUMENT),
                       ("settings accessibility", SETTINGS_ACCESSIBILITY), ("settings notifications", SETTINGS_NOTIFICATIONS),
                       ("settings mobile", SETTINGS_MOBILE), ("admin portals", ADMIN_PORTALS), ("org management", ORG_MANAGEMENT),
                       ("app deployment", APP_DEPLOYMENT), ("Entra", ENTRA_MECHANISMS), ("Defender endpoint", DEFENDER_ENDPOINT),
                       ("Defender email", DEFENDER_EMAIL), ("Defender ops", DEFENDER_OPS), ("Purview", PURVIEW_FEATURES),
                       ("Intune environments", INTUNE_ENVIRONMENTS), ("Intune mechanisms", INTUNE_MECHANISMS),
                       ("Graph APIs", GRAPH_APIS), ("dev languages", DEV_LANGUAGES), ("extension mechanisms", EXTENSION_MECHANISMS),
                       ("cloud infra", CLOUD_INFRA), ("realtime collab", REALTIME_COLLAB), ("file standards", FILE_STANDARDS),
                       ("adjacent platforms", ADJACENT_PLATFORMS), ("historical", HISTORICAL), ("EXT proposals", EXT_PROPOSALS),
                       ("shared engines", SHARED_ENGINES), ("tech stack", TECH_STACK), ("registry fields", REGISTRY_FIELDS),
                       ("resources", RESOURCES)]:
        if not coll:
            problems.append(f"empty {name}")
    for idx, line in enumerate(EXT_PROPOSALS, 1):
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
    return {"sections": len(SECTIONS), "all_apps": len(ALL_APPS), "core_apps": len(CORE_APPS),
            "comm_apps": len(COMM_APPS), "ai_apps": len(AI_APPS), "power_apps": len(POWER_APPS),
            "employee_apps": len(EMPLOYEE_APPS), "security_apps": len(SECURITY_APPS), "dev_apps": len(DEV_APPS),
            "availability_matrix": len(AVAILABILITY_MATRIX), "arch_layers": len(ARCH_LAYERS),
            "launcher": len(COPILOT_WORKSPACE_LAUNCHER), "content_management": len(COPILOT_WORKSPACE_CONTENT),
            "word_creation": len(WORD_CREATION), "word_objects": len(WORD_OBJECTS), "word_research": len(WORD_RESEARCH),
            "word_review": len(WORD_REVIEW), "word_intelligence": len(WORD_INTELLIGENCE), "word_automation": len(WORD_AUTOMATION),
            "excel_engine": len(EXCEL_ENGINE), "excel_functions": len(EXCEL_FUNCTIONS), "excel_analysis": len(EXCEL_ANALYSIS),
            "excel_visuals": len(EXCEL_VISUALS), "excel_data": len(EXCEL_DATA), "excel_automation": len(EXCEL_AUTOMATION),
            "ppt_creation": len(PPT_CREATION), "ppt_media": len(PPT_MEDIA), "ppt_animation": len(PPT_ANIMATION),
            "ppt_delivery": len(PPT_DELIVERY), "ppt_ai": len(PPT_AI), "onenote": len(ONENOTE_FEATURES),
            "outlook_email": len(OUTLOOK_EMAIL), "outlook_calendar": len(OUTLOOK_CALENDAR), "outlook_contacts": len(OUTLOOK_CONTACTS),
            "exchange_infra": len(EXCHANGE_INFRA), "access": len(ACCESS_FEATURES), "visio": len(VISIO_FEATURES),
            "publishing_media": len(PUBLISHING_MEDIA), "teams_messaging": len(TEAMS_MESSAGING),
            "teams_voice_video": len(TEAMS_VOICE_VIDEO), "teams_telephony": len(TEAMS_TELEPHONY),
            "teams_workspaces": len(TEAMS_WORKSPACES), "teams_events": len(TEAMS_EVENTS), "onedrive": len(ONEDRIVE_FEATURES),
            "sharepoint_intranet": len(SHAREPOINT_INTRANET), "sharepoint_docs": len(SHAREPOINT_DOCS),
            "sharepoint_automation": len(SHAREPOINT_AUTOMATION), "loop": len(LOOP_FEATURES), "todo": len(TODO_FEATURES),
            "planner": len(PLANNER_FEATURES), "forms": len(FORMS_FUNCTIONS), "lists": len(LISTS_FUNCTIONS),
            "bookings": len(BOOKINGS_FUNCTIONS), "places": len(PLACES_FUNCTIONS), "approvals": len(APPROVALS_FUNCTIONS),
            "shifts": len(SHIFTS_FUNCTIONS), "copilot_interaction": len(COPILOT_INTERACTION),
            "copilot_app_ai": len(COPILOT_APP_AI), "copilot_agent_dev": len(COPILOT_AGENT_DEV),
            "copilot_data_security": len(COPILOT_DATA_SECURITY), "power_apps": len(POWER_APPS_FEATURES),
            "power_automate": len(POWER_AUTOMATE_FEATURES), "power_pages": len(POWER_PAGES_FEATURES),
            "dataverse": len(DATAVERSE_FEATURES), "fabric_components": len(FABRIC_COMPONENTS),
            "fabric_mechanisms": len(FABRIC_MECHANISMS), "viva_modules": len(VIVA_MODULES),
            "education": len(EDUCATION_FEATURES), "settings_account": len(SETTINGS_ACCOUNT),
            "settings_appearance": len(SETTINGS_APPEARANCE), "settings_language": len(SETTINGS_LANGUAGE),
            "settings_document": len(SETTINGS_DOCUMENT), "settings_accessibility": len(SETTINGS_ACCESSIBILITY),
            "settings_notifications": len(SETTINGS_NOTIFICATIONS), "settings_mobile": len(SETTINGS_MOBILE),
            "admin_portals": len(ADMIN_PORTALS), "org_management": len(ORG_MANAGEMENT),
            "app_deployment": len(APP_DEPLOYMENT), "entra": len(ENTRA_MECHANISMS),
            "defender_endpoint": len(DEFENDER_ENDPOINT), "defender_email": len(DEFENDER_EMAIL),
            "defender_ops": len(DEFENDER_OPS), "purview": len(PURVIEW_FEATURES),
            "intune_environments": len(INTUNE_ENVIRONMENTS), "intune_mechanisms": len(INTUNE_MECHANISMS),
            "graph_apis": len(GRAPH_APIS), "dev_languages": len(DEV_LANGUAGES),
            "extension_mechanisms": len(EXTENSION_MECHANISMS), "cloud_infra": len(CLOUD_INFRA),
            "realtime_collab": len(REALTIME_COLLAB), "file_standards": len(FILE_STANDARDS),
            "adjacent_platforms": len(ADJACENT_PLATFORMS), "historical": len(HISTORICAL),
            "ext_proposals": len(EXT_PROPOSALS), "shared_engines": len(SHARED_ENGINES),
            "tech_stack": len(TECH_STACK), "registry_fields": len(REGISTRY_FIELDS), "resources": len(RESOURCES), "problems": []}


def catalog() -> list[dict[str, Any]]:
    return [{"id": sid, "section": title, "architecture_layer": layer, "namespace": ns, "proposed_owner": owner, "status": status, "implementation_claim": False}
            for sid, title, layer, ns, owner, status in SECTIONS]


def gap_summary() -> dict[str, Any]:
    return {
        "by_status": dict(sorted(Counter(s[5] for s in SECTIONS).items())),
        "reference_only": [s[0] for s in SECTIONS if s[5] == "REFERENCE_BASELINE_ONLY"],
        "partial_local_analogue": [s[0] for s in SECTIONS if s[5] == "PARTIAL_LOCAL_ANALOGUE"],
        "proposed_extension": [s[0] for s in SECTIONS if s[5] == "PROPOSED_EXTENSION"],
        "note": "Reference inventory crosswalk only; not a Microsoft parity or implementation claim.",
    }


def render_markdown() -> str:
    v = validate()
    md = ["# Microsoft 365 / Office ecosystem reference baseline — Aetherius OS crosswalk", "",
          "**Status:** owner-supplied Microsoft 365 inventory mapped to Aetherius architecture. **No Microsoft parity, internal-service audit or implementation completion is claimed.**", "",
          f"Sections: {v['sections']} · Apps/services: {v['all_apps']} · Architectural layers: {v['arch_layers']} · EXT proposals: {v['ext_proposals']} · Shared engines: {v['shared_engines']} · Registry fields: {v['registry_fields']}", "",
          "## Section crosswalk", "", "| Ref ID | Microsoft 365 inventory section | Architecture layer | Namespace | Proposed owner | Status |", "|---|---|---|---|---|---|"]
    for row in catalog():
        md.append(f"| {row['id']} | {row['section']} | `{row['architecture_layer']}` | `{row['namespace']}` | {row['proposed_owner']} | {row['status']} |")
    md += ["", "## Reference inventory families", "",
           f"- Apps total: {len(ALL_APPS)} (core {len(CORE_APPS)}, comm {len(COMM_APPS)}, AI {len(AI_APPS)}, Power {len(POWER_APPS)}, employee/edu {len(EMPLOYEE_APPS)}, security/admin {len(SECURITY_APPS)}, dev/support {len(DEV_APPS)}); availability rows: {len(AVAILABILITY_MATRIX)}",
           f"- Copilot workspace launcher: {len(COPILOT_WORKSPACE_LAUNCHER)}; content management: {len(COPILOT_WORKSPACE_CONTENT)}",
           f"- Word creation/objects/research/review/intelligence/automation: {len(WORD_CREATION)}/{len(WORD_OBJECTS)}/{len(WORD_RESEARCH)}/{len(WORD_REVIEW)}/{len(WORD_INTELLIGENCE)}/{len(WORD_AUTOMATION)}",
           f"- Excel engine/functions/analysis/visuals/data/automation: {len(EXCEL_ENGINE)}/{len(EXCEL_FUNCTIONS)}/{len(EXCEL_ANALYSIS)}/{len(EXCEL_VISUALS)}/{len(EXCEL_DATA)}/{len(EXCEL_AUTOMATION)}",
           f"- PowerPoint creation/media/animation/delivery/AI: {len(PPT_CREATION)}/{len(PPT_MEDIA)}/{len(PPT_ANIMATION)}/{len(PPT_DELIVERY)}/{len(PPT_AI)}; OneNote features: {len(ONENOTE_FEATURES)}",
           f"- Outlook email/calendar/contacts: {len(OUTLOOK_EMAIL)}/{len(OUTLOOK_CALENDAR)}/{len(OUTLOOK_CONTACTS)}; Exchange infra: {len(EXCHANGE_INFRA)}; Access: {len(ACCESS_FEATURES)}; Visio: {len(VISIO_FEATURES)}",
           f"- Publishing/media entries: {len(PUBLISHING_MEDIA)}; Teams messaging/voice-video/telephony/workspaces/events: {len(TEAMS_MESSAGING)}/{len(TEAMS_VOICE_VIDEO)}/{len(TEAMS_TELEPHONY)}/{len(TEAMS_WORKSPACES)}/{len(TEAMS_EVENTS)}",
           f"- OneDrive: {len(ONEDRIVE_FEATURES)}; SharePoint intranet/docs/automation: {len(SHAREPOINT_INTRANET)}/{len(SHAREPOINT_DOCS)}/{len(SHAREPOINT_AUTOMATION)}; Loop: {len(LOOP_FEATURES)}",
           f"- To Do/Planner: {len(TODO_FEATURES)}/{len(PLANNER_FEATURES)}; Forms/Lists/Bookings/Places/Approvals/Shifts: {len(FORMS_FUNCTIONS)}/{len(LISTS_FUNCTIONS)}/{len(BOOKINGS_FUNCTIONS)}/{len(PLACES_FUNCTIONS)}/{len(APPROVALS_FUNCTIONS)}/{len(SHIFTS_FUNCTIONS)}",
           f"- Copilot interaction/app-AI/agent-dev/data-security: {len(COPILOT_INTERACTION)}/{len(COPILOT_APP_AI)}/{len(COPILOT_AGENT_DEV)}/{len(COPILOT_DATA_SECURITY)}",
           f"- Power Apps/Automate/Pages/Dataverse: {len(POWER_APPS_FEATURES)}/{len(POWER_AUTOMATE_FEATURES)}/{len(POWER_PAGES_FEATURES)}/{len(DATAVERSE_FEATURES)}; Fabric components/mechanisms: {len(FABRIC_COMPONENTS)}/{len(FABRIC_MECHANISMS)}; Viva modules: {len(VIVA_MODULES)}; education: {len(EDUCATION_FEATURES)}",
           f"- Settings: account {len(SETTINGS_ACCOUNT)}, appearance {len(SETTINGS_APPEARANCE)}, language {len(SETTINGS_LANGUAGE)}, document {len(SETTINGS_DOCUMENT)}, accessibility {len(SETTINGS_ACCESSIBILITY)}, notifications {len(SETTINGS_NOTIFICATIONS)}, mobile {len(SETTINGS_MOBILE)}",
           f"- Admin portals: {len(ADMIN_PORTALS)}; org management: {len(ORG_MANAGEMENT)}; app deployment: {len(APP_DEPLOYMENT)}; Entra: {len(ENTRA_MECHANISMS)}; Defender endpoint/email/ops: {len(DEFENDER_ENDPOINT)}/{len(DEFENDER_EMAIL)}/{len(DEFENDER_OPS)}",
           f"- Purview: {len(PURVIEW_FEATURES)}; Intune environments/mechanisms: {len(INTUNE_ENVIRONMENTS)}/{len(INTUNE_MECHANISMS)}; Graph APIs: {len(GRAPH_APIS)}; languages: {len(DEV_LANGUAGES)}; extensions: {len(EXTENSION_MECHANISMS)}",
           f"- Cloud infra: {len(CLOUD_INFRA)}; realtime collaboration: {len(REALTIME_COLLAB)}; file standards: {len(FILE_STANDARDS)}; adjacent platforms: {len(ADJACENT_PLATFORMS)}; historical: {len(HISTORICAL)}; EXT proposals: {len(EXT_PROPOSALS)}; shared engines: {len(SHARED_ENGINES)}; tech stack candidates: {len(TECH_STACK)}; registry fields: {len(REGISTRY_FIELDS)}; resources: {len(RESOURCES)}", "",
           "## Key limitation notes", "",
           f"- Apps IDs: {APPS_NOTE}", f"- Availability: {AVAILABILITY_NOTE}",
           f"- Excel Python: {EXCEL_PYTHON_NOTE}", f"- Publisher: {PUBLISHER_NOTE}",
           f"- Loop: {LOOP_NOTE}", f"- Mobile settings: {MOBILE_SETTINGS_NOTE}",
           f"- Collaboration: {COLLAB_NOTE}", "",
           "## Master application inventory", "", *[f"- {x}" for x in ALL_APPS], "",
           "## Proposed integration architecture shared engines", "", ", ".join(SHARED_ENGINES), "",
           "## EXT-001–040 proposed capabilities beyond Microsoft 365", "", *[f"- {x}" for x in EXT_PROPOSALS], "",
           "## Suggested common technology stack (candidates for evaluation)", "", *[f"- {x}" for x in TECH_STACK], "",
           "## Engineering requirements registry fields", "", ", ".join(REGISTRY_FIELDS), "",
           "## Explicit limitations", "",
           "- Microsoft 365 is an integrated productivity/enterprise cloud ecosystem, not an OS; no Microsoft parity or internal-service audit is claimed.",
           "- Inventory includes adjacent products and historical technologies; individual lifecycle, licence and subscription availability require verification.",
           "- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (AI registry/protocols, communication/mesh sim, agent approval/automation sim, governance/security tooling, resource fabric, IDE workspace) — not productivity suite parity.",
           "- Tech stack candidates are evaluation options, not final architecture decisions or implemented components.",
           "- EXT-001–040, MS365 IDs, shared engines and integration architecture are provisional/proposed references, not canonical IDs or existing features.",
           "- Real-time collaboration implementation algorithms are not assumed; evaluate OT/CRDT/event sourcing independently.",
           "- All 41 sections remain L0 reference items until implemented/tested/independently verified; L0 seeding blocks release; 620/620 registry unchanged."]
    md += ["", "## Official references", "", ", ".join(RESOURCES)]
    return "\n".join(md) + "\n"


__all__ = [name for name in globals() if name.isupper()] + ["validate", "catalog", "gap_summary", "render_markdown"]
