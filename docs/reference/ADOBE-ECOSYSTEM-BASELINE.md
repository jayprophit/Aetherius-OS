# Adobe creative, document and enterprise ecosystem reference baseline — Aetherius OS crosswalk

**Status:** owner-supplied Adobe inventory mapped to Aetherius architecture. **No Adobe parity, proprietary-source audit or implementation completion is claimed.**

Sections: 32 · Creative Cloud apps: 24 · Firefly capabilities: 41 · Experience Cloud products: 32 · Background services: 23 · Open-source foundations: 58 · Proposed studios: 16 · ADB domains: 50

## Section crosswalk

| Ref ID | Adobe inventory section | Architecture layer | Namespace | Proposed owner | Status |
|---|---|---|---|---|---|
| ADB-01 | Creative Cloud core application ecosystem | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADB-02 | Image editing and graphics architecture | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADB-03 | Photography architecture | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADB-04 | Video production architecture | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADB-05 | Audio and sound engineering | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADB-06 | Animation and visual effects | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADB-07 | Substance 3D ecosystem | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADB-08 | Firefly artificial intelligence architecture | `aetherius_one_ai_intelligence` | `AI` | Aetherius-One | PARTIAL_LOCAL_ANALOGUE |
| ADB-09 | Document Cloud and Acrobat architecture | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADB-10 | Publishing, typography and printing | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADB-11 | Web development and UI/UX design | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| ADB-12 | E-learning and education architecture | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADB-13 | Creative communities, marketplaces and resource libraries | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADB-14 | Adobe Experience Cloud enterprise architecture | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADB-15 | E-commerce architecture | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADB-16 | Marketing, advertising and analytics | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADB-17 | Enterprise project management and automation | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADB-18 | Cloud infrastructure and collaboration | `networking_and_distributed_computing` | `DIST` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADB-19 | Settings, configurations and preferences | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADB-20 | Application installation and lifecycle management | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADB-21 | Background services and supporting components | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADB-22 | Developer architecture, APIs and SDKs | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| ADB-23 | Security, identity and administration | `security_privacy_sovereignty` | `SEC` | Agent-Bridge | PARTIAL_LOCAL_ANALOGUE |
| ADB-24 | File formats and interoperability | `data_and_storage` | `DATA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADB-25 | Adobe research, standards and emerging technologies | `development_environment` | `QA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADB-26 | Historical, discontinued and superseded applications | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADB-27 | Cross-device architecture | `ui_ux` | `UI` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADB-28 | Open-source technologies worth researching alongside Adobe | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| ADB-29 | Additional capabilities Adobe does not comprehensively cover | `system_services` | `INF` | Aetherius-OS | PROPOSED_EXTENSION |
| ADB-30 | Proposed Aetherius OS creative ecosystem | `system_services` | `SYS` | Aetherius-OS | PROPOSED_EXTENSION |
| ADB-31 | Master architecture registry (ADB-001–050 domains) | `system_services` | `SYS` | Aetherius-OS | PROPOSED_EXTENSION |
| ADB-32 | Official research sources | `development_environment` | `QA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |

## Reference inventory families

- Creative Cloud apps: 24; raster: 40; vector: 27; painting: 19
- Photography apps/mechanisms: 7/31; video: 9/43; audio: 4/36; animation: 30
- Substance apps/mechanisms: 12/38; Firefly capabilities: 41; AI platforms: 10
- Document apps/mechanisms: 16/63; publishing apps/mechanisms: 14/46; web apps/mechanisms: 13/31
- Education apps/mechanisms: 8/32; community platforms/mechanisms: 12/36; Experience Cloud products: 32
- E-commerce mechanisms: 53; marketing mechanisms: 29; analytics mechanisms: 24; Workfront mechanisms: 35
- Cloud functional layers: 9; shared cloud mechanisms: 31; settings categories: 30; lifecycle mechanisms: 28; background services/components: 23
- Developer platforms: 15; API/integration mechanisms: 36; identity: 18; security: 26; enterprise admin: 18
- File format categories: 18; research/emerging: 35; historical apps: 46; cross-device rows: 20
- Open-source technologies: 58; beyond-Adobe proposals: 29; proposed studios: 16; shared engines: 8; ADB domains: 50; resources: 7

## Key limitation notes

- Historical: Historical inclusion does not imply an application remains downloadable, supported or commercially available.
- Cross-device: Functional coverage illustration, not identical native implementations.
- Open-source: Each technology requires licence compatibility, security, performance and cross-platform assessment before incorporation.
- ADB domains: ADB-001–050 are proposed research/architecture domains, not replacements for canonical requirement IDs.

## Proposed 16 specialist studios and shared engines

- Creative Studio
- Photo Studio
- Video Studio
- Audio Studio
- 3D Studio
- Animation Studio
- Document Studio
- Publishing Studio
- Web Studio
- Education Studio
- Commerce Studio
- Marketing Studio
- Engineering Studio
- Research Studio
- Developer Studio
- Business Studio

Shared engines: Graphics, Audio, Video, 3D, Documents, Typography, Simulation, Search

## Proposed Aetherius architecture integration

Aetherius OS universal environment + studios + Aetherius ONE assistance/orchestration + Genesis intelligence/memory + Agent Bridge secure tools/APIs/plugins/devices + universal system services + kernel/platform abstraction. Proposed integration only.

## Research, standards and emerging technologies

Adobe Research, Computational photography, Computational imaging, Computer vision, Generative artificial intelligence, Multimodal AI, Neural rendering, Neural image processing, Neural video processing, Neural audio processing, Procedural graphics, Procedural material synthesis, Differentiable rendering research, 3D reconstruction, Image-based modelling, Motion estimation, Human pose estimation, Facial animation, Speech processing, Natural language processing, Document intelligence, Semantic content understanding, Intelligent search, Human-computer interaction, Creative assistance, Accessibility research, Digital content authentication, Content Authenticity Initiative (CAI), Coalition for Content Provenance and Authenticity (C2PA), Content Credentials, Digital watermarking, Cryptographic provenance, Open-source graphics and metadata libraries, Automated creative production, AI-powered digital experience personalisation

## Open-source technologies worth researching

GIMP, Krita, Inkscape, Blender, Scribus, Darktable, RawTherapee, digiKam, OpenColorIO, Little CMS, OpenImageIO, ImageMagick, libvips, OpenCV, Skia, Cairo, FreeType, HarfBuzz, FontForge, FFmpeg, GStreamer, Kdenlive, Shotcut, OpenTimelineIO, Natron, OpenToonz, Synfig, Audacity, Ardour, PipeWire, JUCE, MaterialX, OpenUSD, OpenVDB, Godot, PDFium, Apache PDFBox, Tesseract, OCRmyPDF, LibreOffice, Pandoc, Moodle, H5P, BigBlueButton, Jitsi, Penpot, OpenMage, Medusa, Saleor, Matomo, Apache Superset, Mautic, OpenProject, Node-RED, ComfyUI, Hugging Face Diffusers, ONNX Runtime, C2PA SDK

## Additional capabilities beyond Adobe

Native operating system, Universal device support, Universal IDE, Local-first AI, Autonomous AI agents, Multi-agent orchestration, Scientific computing, Engineering CAD, CAE, CAM, Electronics design, Robotics, Laboratory systems, Game development, Extended reality, Geospatial systems, Financial systems, Social networking, Employment systems, Personal education, Cybersecurity, Distributed computing, Blockchain, IoT, Accessibility, Sustainability, Quantum computing, Ternary computing, Digital preservation

## Cross-device functional coverage

- Professional raster editing | Full | Partial | Partial | Partial
- Vector illustration | Full | Yes | Limited | Limited
- Photography | Yes | Yes | Yes | Yes
- Digital painting | Yes | Yes | Supported devices | Limited
- Professional video editing | Full | Limited | Partial | Limited
- Professional audio editing | Full | Limited | Limited | Partial
- Motion graphics | Full | Limited | Limited | Limited
- 3D modelling | Full | Limited | Limited | Limited
- PDF editing | Yes | Yes | Yes | Yes
- Document scanning | Limited | Yes | Yes | Limited
- Electronic signatures | Yes | Yes | Yes | Yes
- Generative AI | Yes | Yes | Yes | Yes
- Asset management | Yes | Yes | Yes | Yes
- Social portfolios | Yes | Yes | Yes | Yes
- Collaboration | Yes | Yes | Yes | Yes
- Enterprise analytics | Yes | Browser | Browser | Yes
- E-commerce administration | Yes | Browser | Browser | Yes
- E-learning delivery | Yes | Yes | Yes | Yes
- Professional course authoring | Yes | Limited | Limited | Limited
- Enterprise administration | Yes | Browser | Browser | Yes

## Historical/discontinued applications

Adobe Flash Player, Adobe Flash Professional, Adobe Flash Builder, Adobe Flex, Adobe AIR, Adobe Shockwave, Adobe Director, Adobe Fireworks, Adobe FreeHand, Adobe PageMaker, Adobe GoLive, Adobe Muse, Adobe Encore, Adobe Prelude, Adobe SpeedGrade, Adobe Soundbooth, Adobe OnLocation, Adobe Ultra, Adobe Story, Adobe Photoshop Touch, Adobe Photoshop Mix, Adobe Photoshop Fix, Adobe Photoshop Camera, Adobe Illustrator Draw, Adobe Photoshop Sketch, Adobe Comp, Adobe Ideas, Adobe Spark, Adobe Fill & Sign, Adobe Send & Track, Adobe FormsCentral, Adobe LiveCycle, Adobe Digital Publishing Suite, Adobe PhoneGap, Adobe Brackets, Adobe Kuler, Adobe Typekit, Adobe Edge Animate, Adobe Edge Reflow, Adobe Edge Code, Adobe Edge Inspect, Adobe Edge Web Fonts, Adobe Font Folio, Adobe Aero, Adobe Premiere Rush, Adobe XD

## Proposed ADB-001–050 architecture domains

- ADB-001 Application management
- ADB-002 Raster graphics
- ADB-003 Vector graphics
- ADB-004 Digital painting
- ADB-005 Photography
- ADB-006 Video production
- ADB-007 Audio production
- ADB-008 Animation
- ADB-009 Visual effects
- ADB-010 3D modelling
- ADB-011 Material generation
- ADB-012 Rendering
- ADB-013 Augmented and virtual reality
- ADB-014 Generative AI
- ADB-015 Document processing
- ADB-016 Electronic signatures
- ADB-017 Publishing
- ADB-018 Typography
- ADB-019 Printing
- ADB-020 Web development
- ADB-021 UI/UX design
- ADB-022 E-learning
- ADB-023 Creative communities
- ADB-024 Digital marketplaces
- ADB-025 E-commerce
- ADB-026 Content management
- ADB-027 Digital asset management
- ADB-028 Marketing automation
- ADB-029 Advertising
- ADB-030 Analytics
- ADB-031 Customer data management
- ADB-032 Project management
- ADB-033 Workflow automation
- ADB-034 Cloud infrastructure
- ADB-035 Collaboration
- ADB-036 Settings and configurations
- ADB-037 Background services
- ADB-038 APIs and SDKs
- ADB-039 Plugins and extensions
- ADB-040 Identity management
- ADB-041 Security and privacy
- ADB-042 Enterprise administration
- ADB-043 File interoperability
- ADB-044 Content authenticity
- ADB-045 Research and emerging technology
- ADB-046 Cross-device continuity
- ADB-047 Licensing and entitlements
- ADB-048 Accessibility
- ADB-049 Historical technology preservation
- ADB-050 Application lifecycle and recovery

## Explicit limitations

- Adobe is a cross-platform creative/document/enterprise software ecosystem, not a standalone general-purpose OS; no native OS or Adobe parity is claimed.
- Inventory combines public documentation and functional engineering decomposition; proprietary source, internal service topology and per-version settings inventories are not publicly accessible.
- Historical/superseded products are research references; availability/lifecycle require verification.
- Open-source dependencies require individual licence compatibility, security, performance and cross-platform assessment before integration.
- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (AI registry/protocols, governance/security tooling, IDE workspace) — not creative media/digital asset/enterprise capability.
- Proposed studios, shared engines, ADB domains and beyond-Adobe capabilities are architectural suggestions, not implemented components.
- Cross-device table illustrates functional coverage, not identical native implementations.
- All 32 sections remain L0 reference items until implemented/tested/independently verified; L0 seeding blocks release; 620/620 canonical registry unchanged.
