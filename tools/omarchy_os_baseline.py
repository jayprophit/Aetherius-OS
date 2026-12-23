"""Omarchy OS desktop/Linux reference baseline mapped to Aetherius OS.

Owner-supplied Omarchy inventory (Arch Linux + Hyprland desktop). Reference
only; no Omarchy parity, installed-package or implementation claim.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

from tools.architecture_registry import NAMESPACE_LAYERS, LAYERS

CORE_STACK = [
    "Arch Linux", "Linux kernel", "x86-64 PC architecture", "Wayland", "XWayland", "Hyprland", "systemd",
    "Pacman", "Arch User Repository (AUR)", "glibc and Linux libraries", "Bash and configurable alternatives",
    "Btrfs and Linux filesystems", "Filesystem snapshots and recovery tools", "Mesa, Vulkan, OpenGL and GPU drivers",
    "PipeWire audio", "Linux networking and NetworkManager", "Dotfiles, scripts and system configuration",
    "Shell scripts and Omarchy CLI", "Omarchy-specific MIT licence",
]

DESKTOP_MECHANISMS = [
    "Hyprland", "Omarchy Menu", "Application grid", "Top bar", "Workspaces", "Dynamic tiling", "Floating windows",
    "Fullscreen mode", "Window grouping", "Window switching", "Workspace switching", "Multi-monitor management",
    "Notification system", "System notices", "Lock screen", "Screensaver", "Clipboard manager", "Emoji picker",
    "Theme manager", "Wallpaper manager", "Application hotkeys", "Quick actions", "System panels", "Calendar panel",
    "World clock", "Agent panel",
]

NATIVE_APPS = [
    "Nautilus / Files", "GNOME Disks", "Document Viewer", "imv", "mpv", "Pinta", "Obsidian", "Omawrite", "Plain",
    "Hype", "Signed", "Omacalc", "Aether", "Fantasi", "Flowtunes", "LibreOffice", "LocalSend", "Signal", "Spotify",
    "1Password", "btop", "Neovim", "Herdr", "cliamp",
]

WEB_APPS_DEFAULT = [
    "HEY Email", "HEY Calendar", "Basecamp", "ChatGPT", "Grok", "WhatsApp", "Google Messages", "Google Photos",
    "Google Maps", "Google Contacts", "X", "YouTube", "Netflix", "Zoom", "Discord",
]
WEB_APPS_OPTIONAL = [
    "Microsoft Outlook", "Microsoft Word", "Microsoft Excel", "Microsoft PowerPoint", "Microsoft Teams",
    "Microsoft OneDrive",
]

BROWSERS = [
    "Chromium", "Google Chrome", "Firefox", "Brave", "Microsoft Edge", "Vivaldi", "Tor Browser", "Zen Browser",
    "WebKitGTK-based browsers",
]
BROWSER_MECHANISMS = [
    "Tab management", "Profiles", "Private browsing", "Extensions", "Developer tools", "Bookmarks",
    "Password integration", "Downloads", "Web application wrappers", "Browser permissions", "Website notifications",
]

OFFICE_APPS = [
    "LibreOffice Writer", "LibreOffice Calc", "LibreOffice Impress", "LibreOffice Draw", "LibreOffice Base",
    "LibreOffice Math", "Omawrite", "Hype", "Signed", "Obsidian", "Plain", "OnlyOffice", "Thunderbird", "Joplin",
    "Logseq", "Zotero", "Calibre", "Freeplane", "Xournal++", "Taskwarrior", "Super Productivity",
]

STORAGE_MECHANISMS = [
    "Nautilus", "Yazi", "Ranger", "Midnight Commander", "GNOME Disks", "GParted", "Btrfs utilities", "Snapper",
    "Rsync", "Rclone", "Syncthing", "LocalSend", "Archive utilities", "7-Zip", "FUSE", "GVfs", "SMB", "NFS", "SFTP",
    "WebDAV", "LUKS", "SMART tools", "TestDisk", "PhotoRec", "Restic", "BorgBackup",
]

DEV_EDITORS = [
    "Neovim", "LazyVim", "Plain", "Vim", "Vi", "Visual Studio Code", "VSCodium", "Zed", "Grok Build / Cursor",
    "Sublime Text", "Helix", "Emacs", "JetBrains IDEs", "Eclipse", "Android Studio", "Qt Creator", "GNOME Builder",
    "JupyterLab",
]
LANGUAGE_CATEGORIES = [
    "Systems (C, C++, Rust, Zig)", "Application (Python, Java, Kotlin, C#)",
    "Web (JavaScript, TypeScript, PHP)", "Scripting (Bash, Lua, Perl, Ruby)",
    "Scientific (Julia, R, Python, Fortran)", "Functional (Haskell, Elixir, Erlang, OCaml)",
    "Mobile (Dart, Flutter, Kotlin, React Native)", "Runtimes (Node.js, Bun, Deno, JVM, .NET)",
    "WebAssembly (WASM, WASI)", "Database languages (SQL, PL/SQL)",
    "Hardware (Verilog, SystemVerilog, VHDL)",
]
DEV_MECHANISMS = [
    "Git", "GitHub CLI", "LazyGit", "GCC", "LLVM / Clang", "CMake", "Make", "Ninja", "GDB", "LLDB",
    "Language Server Protocol", "Tree-sitter", "Debug Adapter Protocol", "Docker", "Podman", "LazyDocker",
    "Kubernetes", "Terraform / OpenTofu", "Ansible", "Vagrant", "QEMU", "KVM",
]

TERMINAL_APPS = [
    "Ghostty", "Alacritty", "Kitty", "Bash", "Zsh", "Fish", "Tmux", "Zellij", "Starship", "fzf", "Zoxide", "ripgrep",
    "fd", "eza", "bat", "btop", "htop", "fastfetch", "jq", "yq", "curl", "wget", "ncdu", "dust", "tldr", "man", "SSH",
    "SCP", "sed", "awk", "grep", "systemctl", "journalctl", "Omarchy CLI",
]

AI_APPLICATIONS = [
    "ChatGPT", "Grok", "Herdr", "Fantasi", "Flowtunes", "Claude Code", "OpenAI Codex", "OpenCode", "Gemini CLI",
    "Aider", "Ollama", "llama.cpp", "Open WebUI", "Hugging Face libraries", "PyTorch", "TensorFlow", "ONNX Runtime",
    "ComfyUI", "Whisper", "Piper", "MCP servers", "Vector databases",
]
AI_POTENTIAL_EXTENSIONS = [
    "Autonomous multi-agent orchestration", "Persistent AI memory", "System-wide semantic search",
    "Local knowledge graphs", "AI-controlled workflows", "Personal intelligence", "Secure agent-to-agent communication",
]

GRAPHICS_ENG_SCI = [
    "GIMP", "Krita", "Inkscape", "Blender", "FreeCAD", "OpenSCAD", "LibreCAD", "SolveSpace", "KiCad", "Fritzing",
    "ngspice", "GNU Octave", "Scilab", "Maxima", "SageMath", "ParaView", "OpenFOAM", "CalculiX", "Elmer", "QGIS",
    "GRASS GIS", "Stellarium", "Celestia", "Avogadro", "GROMACS", "Quantum ESPRESSO", "ROS 2", "Gazebo", "Webots",
    "PrusaSlicer", "OrcaSlicer", "Cura", "Arduino IDE", "PlatformIO", "GNU Radio",
]

MULTIMEDIA_CREATIVE = [
    "mpv", "VLC", "Spotify", "cliamp", "Audacity", "Ardour", "LMMS", "REAPER", "OBS Studio", "Kdenlive", "Shotcut",
    "DaVinci Resolve", "HandBrake", "FFmpeg", "ImageMagick", "Darktable", "RawTherapee", "digiKam", "Scribus",
    "FontForge", "PipeWire", "WirePlumber", "EasyEffects", "Helvum",
]

GAMING = [
    "Steam", "Proton", "Wine", "Lutris", "Heroic Games Launcher", "RetroArch", "Moonlight", "Sunshine", "Minecraft",
    "Xbox Cloud Gaming", "GeForce NOW", "Gamescope", "MangoHud", "GameMode", "DXVK", "VKD3D-Proton", "Dolphin",
    "PCSX2", "RPCS3", "PPSSPP", "DOSBox", "ScummVM",
]

SETTINGS_GROUPS = [
    "14.1 Appearance and personalisation", "14.2 Display settings", "14.3 Window and workspace settings",
    "14.4 Keyboard, mouse and input settings", "14.5 Network and connectivity settings",
    "14.6 Audio, microphone and camera settings", "14.7 Power and battery settings",
    "14.8 Security and privacy settings", "14.9 Application management settings",
    "14.10 Updates, recovery and maintenance", "14.11 Regional and accessibility settings",
]

CONFIG_LOCATIONS = [
    "~/.config/", "~/.config/hypr/", "~/.config/hypr/bindings.lua", "~/.config/hypr/hyprland.conf",
    "~/.config/waybar/", "~/.config/nvim/", "~/.config/ghostty/", "~/.config/alacritty/", "~/.config/kitty/",
    "~/.config/omarchy/", "~/.local/share/omarchy/", "~/.local/share/applications/", "~/.local/bin/", "~/.bashrc",
    "~/.ssh/", "~/.config/systemd/user/", "/etc/", "/etc/pacman.conf", "/etc/fstab", "/etc/systemd/",
    "/etc/udev/rules.d/", "/etc/modprobe.d/", "/etc/sysctl.d/", "/etc/security/", "/var/log/", "/var/cache/",
    "/usr/share/", "/usr/lib/", "/boot/", "/proc/", "/sys/", "/dev/",
]

CLI_EXAMPLES = ["omarchy pkg add [package]", "omarchy pkg drop [package]"]
SHORTCUT_MODIFIERS = [
    "Super — operating-system navigation", "Super + Shift — launch applications", "Super + Ctrl — system panels",
    "Super + Ctrl + Alt — immediate system actions", "Alt added to a shortcut — alternative behaviour",
]
SHORTCUTS = [
    "Super + Space — Main menu", "Super + Return — Terminal", "Super + K — Shortcut reference",
    "Super + W — Close window", "Super + F — Fullscreen", "Super + Shift + B — Browser", "Super + Shift + F — Files",
    "Super + Shift + N — Editor", "Super + Shift + A — AI assistant", "Super + Shift + Q — Calculator",
    "Super + Ctrl + A — Audio panel", "Super + Ctrl + B — Bluetooth panel", "Super + Ctrl + N — Network panel",
    "Super + Ctrl + D — Display panel", "Super + Ctrl + P — Power panel", "Super + Ctrl + X — Agents panel",
]

TABLET_CAPABILITIES = [
    "Touchscreen input", "Multi-touch", "Screen rotation", "Accelerometer", "Gyroscope", "Automatic orientation",
    "On-screen keyboard", "Handwriting recognition", "Stylus input", "Pressure sensitivity", "Palm rejection",
    "Split-screen multitasking", "Floating windows", "External monitor", "External keyboard", "External mouse",
    "USB-C docking", "Tablet application launcher", "Touch-friendly settings", "Camera", "Video conferencing",
    "Drawing and illustration", "Document annotation", "Digital notebooks", "Mobile broadband",
    "Battery optimisation", "Tablet mode detection", "Desktop mode switching", "Biometric authentication",
    "Touch accessibility",
]
TABLET_APPS = [
    "Xournal++", "Rnote", "Krita", "MyPaint", "Squeekboard", "Maliit", "iio-sensor-proxy", "Waydroid", "KDE Connect",
    "GNOME applications", "KDE Kirigami applications",
]

MOBILE_CAPABILITIES = [
    "Mobile compositor (Phoc/KWin/adapted Hyprland)", "Mobile shell (Phosh/Plasma Mobile)", "ARM64 platform",
    "Cellular modem management (ModemManager)", "Telephony (Calls or equivalent)", "SMS (Chatty or equivalent)",
    "MMS daemon integration", "Contacts", "Mobile data (NetworkManager + modem)", "SIM management", "eSIM",
    "VoLTE", "Wi-Fi calling", "Emergency calling", "GPS (GeoClue/GNSS)", "Navigation", "Camera (libcamera)",
    "Flashlight", "Proximity sensor", "Accelerometer", "Gyroscope", "NFC", "Bluetooth (BlueZ)", "Mobile hotspot",
    "Mobile notifications", "Push notifications", "App permissions", "Mobile application store", "Touch keyboard",
    "Android applications (Waydroid)", "Mobile payments", "Digital wallet", "Mobile backup", "Device tracking",
    "Remote wipe", "Battery optimisation", "Background restrictions", "Over-the-air updates", "Recovery mode",
    "Bootloader security",
]
MOBILE_LINUX_PROJECTS = ["postmarketOS", "Plasma Mobile", "Phosh", "Ubuntu Touch", "Mobian", "Sailfish OS"]

CROSS_PLATFORM = [
    "Desktop PC", "Laptop", "Mini PC", "Workstation", "Server", "Virtual machine", "x86 tablet",
    "Convertible laptop", "ARM tablet", "Android smartphone", "iPhone", "iPad", "Intel Mac", "Apple Silicon Mac",
    "Smart television", "Smartwatch", "Smart glasses", "VR headset", "AR headset", "Automotive systems", "IoT devices",
    "Web browser", "Windows host", "macOS host",
]

# (OMA id, mechanism, priority)
OMA_MECHANISMS = [
    ("OMA-001", "Unified graphical and terminal system management", "Critical"),
    ("OMA-002", "Configuration-as-code", "Critical"),
    ("OMA-003", "Automated installation", "Critical"),
    ("OMA-004", "Modular package management", "Critical"),
    ("OMA-005", "User/system configuration separation", "Critical"),
    ("OMA-006", "System snapshots and rollback", "Critical"),
    ("OMA-007", "Secure update channels", "Critical"),
    ("OMA-008", "Unified application launcher", "High"),
    ("OMA-009", "Web-to-desktop application conversion", "High"),
    ("OMA-010", "Dynamic window tiling", "High"),
    ("OMA-011", "Floating window management", "High"),
    ("OMA-012", "Intelligent workspace organisation", "High"),
    ("OMA-013", "Keyboard shortcut architecture", "High"),
    ("OMA-014", "Unified clipboard history", "High"),
    ("OMA-015", "System-wide theme synchronisation", "High"),
    ("OMA-016", "Wallpaper-derived themes", "Medium"),
    ("OMA-017", "Local network file sharing", "High"),
    ("OMA-018", "Automated developer environment provisioning", "High"),
    ("OMA-019", "Integrated AI agent panel", "Critical"),
    ("OMA-020", "Local AI model integration", "Critical"),
    ("OMA-021", "AI media generation", "High"),
    ("OMA-022", "System-wide OCR", "High"),
    ("OMA-023", "System-wide dictation", "High"),
    ("OMA-024", "Integrated screen capture", "High"),
    ("OMA-025", "Media transcoding", "Medium"),
    ("OMA-026", "Markdown-first productivity", "High"),
    ("OMA-027", "Portable user configurations", "High"),
    ("OMA-028", "Application-specific window rules", "High"),
    ("OMA-029", "Extensible system panels", "High"),
    ("OMA-030", "Lightweight desktop operation", "High"),
    ("OMA-031", "Hardware authentication", "Critical"),
    ("OMA-032", "Reproducible system provisioning", "Critical"),
    ("OMA-033", "Native and web application coexistence", "Critical"),
    ("OMA-034", "Developer-first terminal environment", "High"),
    ("OMA-035", "Gaming compatibility layer", "High"),
    ("OMA-036", "Custom distribution branding", "Medium"),
    ("OMA-037", "Community package ecosystem", "High"),
    ("OMA-038", "System configuration migration", "Critical"),
    ("OMA-039", "Automated service installation", "High"),
    ("OMA-040", "Open-source modular architecture", "Critical"),
]

MISSING_ECOSYSTEM = [
    "First-party smartphone OS", "First-party tablet OS", "Browser-native OS", "Universal application framework",
    "Unified app marketplace", "Persistent personal intelligence", "Autonomous agent orchestration",
    "Universal tool interoperability", "Integrated development environment", "Cross-device AI memory", "E-commerce",
    "E-learning", "Social networking", "Job searching", "Business management", "Financial management",
    "Investment analysis", "Digital identity", "Blockchain", "Nostr", "Digital wallet", "Parental controls",
    "Child education", "Family management", "Health integration", "Smart home", "Robotics", "Automotive",
    "Wearables", "Spatial computing", "Scientific computing", "Engineering", "Quantum computing",
    "Ternary computing", "Distributed computing", "Cloud computing", "Universal search", "Cross-device continuity",
    "AI accessibility", "Disaster recovery", "Sustainability", "Enterprise management", "Digital twin",
    "Universal automation", "Knowledge graphs", "Offline-first operation",
]

COMPARISON_PROFILE = [
    ("Developer productivity", "Very strong"), ("Desktop customisation", "Very strong"),
    ("Terminal integration", "Very strong"), ("Open-source extensibility", "Very strong"),
    ("System automation", "Very strong"), ("Desktop multitasking", "Very strong"),
    ("Application availability", "Strong"), ("Gaming ecosystem", "Strong"), ("AI integration", "Strong"),
    ("System recovery", "Strong"), ("Enterprise management", "Basic"), ("Cross-device continuity", "Basic"),
    ("Accessibility integration", "Basic"), ("Tablet optimisation", "Limited"),
    ("Smartphone ecosystem", "Limited"), ("Wearable ecosystem", "Limited"),
]

RESOURCES = [
    "omarchy.org", "github.com/omacom/omarchy", "omarchy.org/manual", "archlinux.org", "wiki.archlinux.org",
    "archlinux.org/packages", "aur.archlinux.org", "hypr.land", "wiki.hypr.land", "wayland.freedesktop.org",
    "kernel.org", "pipewire.org", "freedesktop.org", "flatpak.org", "flathub.org", "postmarketos.org",
    "plasma-mobile.org", "waydro.id",
]
INVENTORY_COMMANDS = [
    "pacman -Q", "pacman -Qe", "pacman -Qm", "pacman -Sl", "pacman -Qd", "systemctl list-unit-files",
    "systemctl --user list-unit-files", "systemctl list-units --type=service",
    "find /usr/share/applications ~/.local/share/applications -name '*.desktop'",
    "find ~/.config -maxdepth 3 -type f", "find ~/.local/share/omarchy/bin -type f", "lspci", "lsusb", "lsmod",
    "lsblk -f", "ip link", "uname -a", "zcat /proc/config.gz", "hyprctl monitors", "hyprctl binds",
    "hyprctl devices", "hyprctl workspaces",
]

# (id, inventory section, architecture layer, namespace, proposed owner, status)
SECTIONS: list[tuple[str, str, str, str, str, str]] = [
    ("OMR-01", "Core operating-system architecture", "kernel", "KRN", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("OMR-02", "Desktop environment and graphical interface", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OMR-03", "Native and graphical applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OMR-04", "Web applications and cloud services", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OMR-05", "Web browsers", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OMR-06", "Office and productivity applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OMR-07", "File and storage management", "data_and_storage", "DATA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OMR-08", "Software development and programming", "development_environment", "IDE", "IDE-Workspace", "PARTIAL_LOCAL_ANALOGUE"),
    ("OMR-09", "Terminal applications and command-line mechanisms", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OMR-10", "Artificial intelligence and autonomous agents", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("OMR-11", "Graphics, design, engineering and scientific applications", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("OMR-12", "Multimedia and creative applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OMR-13", "Gaming and entertainment", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OMR-14", "Complete system settings and configuration inventory", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OMR-15", "Configuration files and internal mechanisms", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OMR-16", "Central system command interface", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OMR-17", "Keyboard shortcut architecture", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OMR-18", "Tablet operating-system capabilities", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OMR-19", "Mobile operating-system capabilities", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OMR-20", "Cross-platform and cross-device compatibility", "virtualisation_compatibility", "VIRT", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OMR-21", "Omarchy mechanisms worth incorporating (OMA-001–040)", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("OMR-22", "Missing ecosystem capabilities for Aetherius OS", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("OMR-23", "Overall architectural comparison", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OMR-24", "Official resources and technical references", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("OMR-25", "Read-only installed inventory commands", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
]

VALID_STATUS = {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"}


def validate() -> dict[str, Any]:
    problems: list[str] = []
    layers = {lid for lid, _ in LAYERS}
    ids = [s[0] for s in SECTIONS]
    if len(SECTIONS) != 25 or len(set(ids)) != 25:
        problems.append("expected 25 unique Omarchy sections")
    if len(OMA_MECHANISMS) != 40 or [m[0] for m in OMA_MECHANISMS] != [f"OMA-{i:03d}" for i in range(1, 41)]:
        problems.append("expected OMA-001–040 mechanisms")
    for m in OMA_MECHANISMS:
        if m[2] not in {"Critical", "High", "Medium"}:
            problems.append(f"{m[0]}: invalid priority")
    for name, coll in [("core stack", CORE_STACK), ("desktop mechanisms", DESKTOP_MECHANISMS),
                       ("native apps", NATIVE_APPS), ("web apps default", WEB_APPS_DEFAULT),
                       ("web apps optional", WEB_APPS_OPTIONAL), ("browsers", BROWSERS),
                       ("browser mechanisms", BROWSER_MECHANISMS), ("office apps", OFFICE_APPS),
                       ("storage mechanisms", STORAGE_MECHANISMS), ("dev editors", DEV_EDITORS),
                       ("language categories", LANGUAGE_CATEGORIES), ("dev mechanisms", DEV_MECHANISMS),
                       ("terminal apps", TERMINAL_APPS), ("AI apps", AI_APPLICATIONS),
                       ("AI extensions", AI_POTENTIAL_EXTENSIONS), ("graphics/eng/sci", GRAPHICS_ENG_SCI),
                       ("multimedia", MULTIMEDIA_CREATIVE), ("gaming", GAMING), ("settings groups", SETTINGS_GROUPS),
                       ("config locations", CONFIG_LOCATIONS), ("shortcuts", SHORTCUTS),
                       ("tablet capabilities", TABLET_CAPABILITIES), ("tablet apps", TABLET_APPS),
                       ("mobile capabilities", MOBILE_CAPABILITIES), ("mobile projects", MOBILE_LINUX_PROJECTS),
                       ("cross-platform", CROSS_PLATFORM), ("missing ecosystem", MISSING_ECOSYSTEM),
                       ("comparison profile", COMPARISON_PROFILE), ("resources", RESOURCES),
                       ("inventory commands", INVENTORY_COMMANDS)]:
        if not coll:
            problems.append(f"empty {name}")
    if len(SETTINGS_GROUPS) != 11:
        problems.append("expected 11 settings groups")
    if len(CLI_EXAMPLES) != 2:
        problems.append("expected 2 Omarchy CLI examples")
    if len(TABLET_CAPABILITIES) != 30:
        problems.append(f"expected 30 tablet capabilities, got {len(TABLET_CAPABILITIES)}")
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
    return {"sections": len(SECTIONS), "core_stack": len(CORE_STACK), "desktop_mechanisms": len(DESKTOP_MECHANISMS),
            "native_apps": len(NATIVE_APPS), "web_apps": len(WEB_APPS_DEFAULT) + len(WEB_APPS_OPTIONAL),
            "browsers": len(BROWSERS), "office_apps": len(OFFICE_APPS), "storage_mechanisms": len(STORAGE_MECHANISMS),
            "dev_editors": len(DEV_EDITORS), "language_categories": len(LANGUAGE_CATEGORIES),
            "dev_mechanisms": len(DEV_MECHANISMS), "terminal_apps": len(TERMINAL_APPS),
            "ai_applications": len(AI_APPLICATIONS), "graphics_eng_sci": len(GRAPHICS_ENG_SCI),
            "multimedia": len(MULTIMEDIA_CREATIVE), "gaming": len(GAMING), "settings_groups": len(SETTINGS_GROUPS),
            "config_locations": len(CONFIG_LOCATIONS), "shortcuts": len(SHORTCUTS),
            "tablet_capabilities": len(TABLET_CAPABILITIES), "tablet_apps": len(TABLET_APPS),
            "mobile_capabilities": len(MOBILE_CAPABILITIES), "mobile_projects": len(MOBILE_LINUX_PROJECTS),
            "cross_platform": len(CROSS_PLATFORM), "oma_mechanisms": len(OMA_MECHANISMS),
            "missing_ecosystem": len(MISSING_ECOSYSTEM), "resources": len(RESOURCES),
            "inventory_commands": len(INVENTORY_COMMANDS), "problems": []}


def catalog() -> list[dict[str, Any]]:
    return [{"id": sid, "section": title, "architecture_layer": layer, "namespace": ns, "proposed_owner": owner, "status": status, "implementation_claim": False}
            for sid, title, layer, ns, owner, status in SECTIONS]


def gap_summary() -> dict[str, Any]:
    return {
        "by_status": dict(sorted(Counter(s[5] for s in SECTIONS).items())),
        "reference_only": [s[0] for s in SECTIONS if s[5] == "REFERENCE_BASELINE_ONLY"],
        "partial_local_analogue": [s[0] for s in SECTIONS if s[5] == "PARTIAL_LOCAL_ANALOGUE"],
        "proposed_extension": [s[0] for s in SECTIONS if s[5] == "PROPOSED_EXTENSION"],
        "note": "Reference inventory crosswalk only; not an Omarchy parity, installed-package or implementation claim.",
    }


def render_markdown() -> str:
    v = validate()
    md = ["# Omarchy OS reference baseline — Aetherius OS crosswalk", "",
          "**Status:** owner-supplied Omarchy desktop/Linux inventory mapped to Aetherius architecture. **No Omarchy parity, installed-package or implementation completion is claimed.**", "",
          f"Sections: {v['sections']} · Core stack: {v['core_stack']} · Desktop mechanisms: {v['desktop_mechanisms']} · Native apps: {v['native_apps']} · Web apps: {v['web_apps']} · Browsers: {v['browsers']} · Office apps: {v['office_apps']} · Terminal apps: {v['terminal_apps']} · AI apps: {v['ai_applications']} · OMA mechanisms: {v['oma_mechanisms']}", "",
          "## Section crosswalk", "", "| Ref ID | Omarchy inventory section | Architecture layer | Namespace | Proposed owner | Status |", "|---|---|---|---|---|---|"]
    for row in catalog():
        md.append(f"| {row['id']} | {row['section']} | `{row['architecture_layer']}` | `{row['namespace']}` | {row['proposed_owner']} | {row['status']} |")
    md += ["", "## Key reference families", "",
           f"- Native apps: {len(NATIVE_APPS)}; web apps: {len(WEB_APPS_DEFAULT)} default + {len(WEB_APPS_OPTIONAL)} optional",
           f"- Browsers: {len(BROWSERS)}; office/productivity apps: {len(OFFICE_APPS)}; storage mechanisms: {len(STORAGE_MECHANISMS)}",
           f"- Dev editors/IDEs: {len(DEV_EDITORS)}; language categories: {len(LANGUAGE_CATEGORIES)}; dev mechanisms: {len(DEV_MECHANISMS)}",
           f"- Terminal apps/tools: {len(TERMINAL_APPS)}; AI apps/mechanisms: {len(AI_APPLICATIONS)}; potential AI extensions: {len(AI_POTENTIAL_EXTENSIONS)}",
           f"- Graphics/engineering/science apps: {len(GRAPHICS_ENG_SCI)}; multimedia/creative: {len(MULTIMEDIA_CREATIVE)}; gaming: {len(GAMING)}",
           f"- Settings groups: {len(SETTINGS_GROUPS)}; config locations: {len(CONFIG_LOCATIONS)}; shortcuts: {len(SHORTCUTS)}",
           f"- Tablet capabilities: {len(TABLET_CAPABILITIES)}; tablet apps: {len(TABLET_APPS)}; mobile capabilities: {len(MOBILE_CAPABILITIES)}; mobile Linux projects: {len(MOBILE_LINUX_PROJECTS)}",
           f"- Cross-platform/device scenarios: {len(CROSS_PLATFORM)}; OMA mechanisms: {len(OMA_MECHANISMS)}; missing ecosystem items: {len(MISSING_ECOSYSTEM)}",
           f"- Official resources: {len(RESOURCES)}; read-only inventory commands: {len(INVENTORY_COMMANDS)}", "",
           "## OMA mechanisms proposed for Aetherius OS", "", "| ID | Mechanism | Priority |", "|---|---|---|"]
    for oid, name, prio in OMA_MECHANISMS:
        md.append(f"| {oid} | {name} | {prio} |")
    md += ["", "## Missing ecosystem capabilities proposed for Aetherius OS", "", ", ".join(MISSING_ECOSYSTEM), "",
           "## Explicit limitations", "",
           "- Omarchy is an Arch Linux + Hyprland desktop distribution, not a tablet/smartphone OS; tablet and mobile sections are potential adaptations/extensions.",
           "- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (kernel/HAL simulation, dev workspace, AI protocol/registry/hybrid knowledge simulation) — not parity.",
           "- `PARTIAL_LOCAL_ANALOGUE` and all sections remain L0 reference items until implemented/tested/independently verified.",
           "- Many listed apps/tools are optional or inherited Linux/AUR capabilities, not Omarchy defaults; no installed package manifest is claimed.",
           "- OMA-001–040 are proposed reference mechanisms for this inventory, not verified existing requirement IDs; 620/620 registry unchanged.",
           "- Qualitative comparison profile is not a measured benchmark; quantum/ternary items are experimental research, not inherited kernel features."]
    return "\n".join(md) + "\n"


__all__ = ["CORE_STACK", "DESKTOP_MECHANISMS", "NATIVE_APPS", "WEB_APPS_DEFAULT", "WEB_APPS_OPTIONAL", "BROWSERS", "BROWSER_MECHANISMS", "OFFICE_APPS", "STORAGE_MECHANISMS", "DEV_EDITORS", "LANGUAGE_CATEGORIES", "DEV_MECHANISMS", "TERMINAL_APPS", "AI_APPLICATIONS", "AI_POTENTIAL_EXTENSIONS", "GRAPHICS_ENG_SCI", "MULTIMEDIA_CREATIVE", "GAMING", "SETTINGS_GROUPS", "CONFIG_LOCATIONS", "CLI_EXAMPLES", "SHORTCUT_MODIFIERS", "SHORTCUTS", "TABLET_CAPABILITIES", "TABLET_APPS", "MOBILE_CAPABILITIES", "MOBILE_LINUX_PROJECTS", "CROSS_PLATFORM", "OMA_MECHANISMS", "MISSING_ECOSYSTEM", "COMPARISON_PROFILE", "RESOURCES", "INVENTORY_COMMANDS", "SECTIONS", "VALID_STATUS", "validate", "catalog", "gap_summary", "render_markdown"]
