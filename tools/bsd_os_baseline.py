"""BSD family operating-system reference baseline mapped to Aetherius OS.

Owner-supplied BSD inventory (FreeBSD/OpenBSD/NetBSD/DragonFly and derivatives).
Reference only; no BSD parity, porting or implementation claim.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

from tools.architecture_registry import NAMESPACE_LAYERS, LAYERS

OS_FAMILY = [
    "FreeBSD", "OpenBSD", "NetBSD", "DragonFly BSD", "GhostBSD", "MidnightBSD", "NomadBSD", "helloSystem",
    "HardenedBSD", "CheriBSD", "pfSense", "OPNsense", "XigmaNAS", "TrueNAS CORE",
    "FreeBSD-based embedded systems", "Darwin", "macOS", "iOS", "iPadOS", "watchOS", "tvOS", "visionOS",
]
APPLE_NOTE = "Apple systems use XNU hybrid kernel and BSD components; not conventional BSD distributions and apps do not automatically run on FreeBSD/OpenBSD/NetBSD."

ARCH_LAYERS = [
    "14 User applications", "13 Desktop and mobile interfaces", "12 Application frameworks",
    "11 Package and application management", "10 System services", "9 Security and identity",
    "8 Virtualisation and isolation", "7 Networking", "6 Storage and filesystems",
    "5 System libraries and APIs", "4 Kernel", "3 Hardware abstraction and drivers",
    "2 Boot and firmware", "1 Physical hardware",
]

KERNEL_MECHANISMS = [
    "Kernel architecture (modular monolithic)", "Process management", "Thread management", "CPU scheduling",
    "Memory management", "Memory protection", "Interrupt management", "System calls", "IPC",
    "Event notification (kqueue/kevent/poll/select)", "Synchronisation", "Hardware abstraction",
    "Multiprocessing (SMP/NUMA)", "Kernel modules", "Resource management", "Device management", "Time management",
    "Kernel debugging (DDB/KGDB/crash dumps)", "Kernel tracing (DTrace/ktrace/KDTrace/PMC)", "Compatibility layers",
    "Power management (ACPI/frequency/suspend)", "Virtualisation", "Entropy management", "Hardware protection (IOMMU/DMA)",
    "Network stack (IPv4/IPv6/TCP/UDP/SCTP)", "Filesystem abstraction", "Capability security (Capsicum)",
    "Memory capability research (CHERI/CheriBSD)",
]

BOOT_MECHANISMS = [
    "FreeBSD Loader", "bsdinstall", "bsdconfig", "sysinst", "OpenBSD installer", "GhostBSD installer", "UEFI",
    "BIOS boot", "PXE", "U-Boot", "Boot environments", "bectl", "Single-user mode", "Rescue utilities", "Live USB",
    "Installation images", "Kernel selection", "Boot menu", "Encrypted disk boot", "Secure Boot",
    "Automated installation", "Recovery console", "Factory recovery", "Network installation",
]

HARDWARE_CATEGORIES = [
    "Processor architectures (x86/x86-64/ARM/ARM64/RISC-V/PowerPC/MIPS/SPARC etc.)", "GPU (DRM/KMS/Mesa/Intel/AMD/NVIDIA)",
    "Display (HDMI/DisplayPort/VGA/multi-monitor)", "USB", "Bluetooth", "Wi-Fi", "Ethernet", "Audio (OSS/sndio)",
    "Microphones", "Cameras", "Printers (CUPS/IPP)", "Scanners (SANE)", "Storage controllers (SATA/AHCI/NVMe/SAS/SCSI)",
    "Touchscreens", "Touchpads", "Keyboards", "Game controllers", "Sensors", "Serial devices", "Embedded interfaces (GPIO/SPI/I2C)",
    "Battery management", "Firmware", "PCI devices", "Thunderbolt", "Hardware diagnostics (pciconf/usbconfig/devinfo/dmesg)",
    "Device events (devd/devfs)", "Hardware virtualisation (VT-x/AMD-V)",
]

DESKTOP_ENVIRONMENTS = [
    "KDE Plasma", "GNOME", "Xfce", "MATE", "Cinnamon", "LXQt", "LXDE", "Lumina", "Window Maker", "CDE",
    "Enlightenment", "IceWM", "Fluxbox", "Openbox", "FVWM", "i3", "Sway", "AwesomeWM", "dwm", "bspwm", "Qtile",
    "Hyprland", "helloSystem desktop", "Xenocara", "X.Org", "Wayland", "XWayland",
]

DESKTOP_SHELL = [
    "Desktop", "Application launcher", "Start menu", "Dock", "Taskbar", "System tray", "Notification centre",
    "Quick settings", "Search", "Virtual desktops", "Window snapping", "Window tiling", "Floating windows",
    "Full-screen mode", "Split-screen", "Window previews", "Desktop widgets", "Lock screen", "Login manager",
    "Session manager", "Clipboard manager", "Screensaver", "Screenshot tools", "Screen recording", "Global shortcuts",
    "Desktop themes", "Icon themes", "Fonts", "Cursor themes", "Display scaling", "Accessibility",
]

SETTINGS_CATEGORIES = [
    "Appearance", "Display", "Multiple displays", "Sound", "Notifications", "Users", "Authentication", "Security",
    "Privacy", "Network", "DNS", "VPN", "Proxy", "Bluetooth", "Printers", "Keyboard", "Mouse", "Touchpad",
    "Touchscreen", "Language", "Date and time", "Accessibility", "Power", "Storage", "Default applications",
    "Startup applications", "Services", "Software repositories", "Software updates", "Backups", "Remote desktop",
    "File sharing", "Developer settings", "Kernel settings", "Virtual machines", "Containers", "Resource limits",
    "System information", "Logging", "Scheduled tasks", "Enterprise management",
]

CONFIG_FILES = [
    "/etc/rc.conf", "/etc/rc.conf.local", "/etc/rc.d/", "/usr/local/etc/rc.d/", "/boot/loader.conf",
    "/etc/sysctl.conf", "/etc/fstab", "/etc/hosts", "/etc/resolv.conf", "/etc/hostname.*", "/etc/mygate",
    "/etc/myname", "/etc/pf.conf", "/etc/ipfw.rules", "/etc/ssh/sshd_config", "/etc/ssh/ssh_config",
    "/etc/doas.conf", "/usr/local/etc/sudoers", "/etc/passwd", "/etc/master.passwd", "/etc/group",
    "/etc/login.conf", "/etc/pam.d/", "/etc/crontab", "/etc/periodic.conf", "/etc/newsyslog.conf",
    "/etc/syslog.conf", "/etc/ntp.conf", "/etc/jail.conf", "/etc/devfs.rules", "/etc/devd.conf", "/etc/exports",
    "/etc/inetd.conf", "/etc/mail/", "/etc/ttys", "/etc/gettytab", "/etc/mtree/", "/etc/make.conf", "/etc/src.conf",
    "/etc/pkg/", "/usr/local/etc/", "/etc/X11/", "~/.config/", "~/.local/share/", "~/.profile", "~/.ssh/",
]

DIRECTORIES = [
    "/", "/boot", "/bin", "/sbin", "/etc", "/dev", "/lib", "/libexec", "/usr", "/usr/bin", "/usr/sbin", "/usr/lib",
    "/usr/include", "/usr/share", "/usr/local", "/usr/ports", "/usr/pkg", "/usr/pkgsrc", "/usr/src", "/usr/obj",
    "/var", "/var/log", "/var/db", "/var/cache", "/var/run", "/var/spool", "/var/crash", "/tmp", "/home", "/root",
    "/rescue", "/mnt", "/media", "/proc", "/compat",
]

FILE_APPS = [
    "Dolphin", "Thunar", "Nautilus", "Caja", "Nemo", "PCManFM", "PCManFM-Qt", "Midnight Commander", "Ranger", "nnn",
    "vifm", "Double Commander", "Krusader", "ROX-Filer", "Ark", "Xarchiver", "File Roller", "7-Zip", "rsync", "rclone",
    "Syncthing", "fdupes", "ncdu", "Tree", "FUSE",
]

FILESYSTEMS = [
    "UFS/UFS2", "FFS", "OpenZFS", "HAMMER", "HAMMER2", "tmpfs", "devfs", "nullfs", "procfs", "NFS", "SMB/CIFS",
    "FAT/exFAT", "NTFS", "ISO 9660", "UDF", "FUSE", "GEOM", "GELI", "softraid", "CCD", "iSCSI", "CTL", "gpart",
    "disklabel", "newfs", "fsck", "smartmontools", "ZFS snapshots", "ZFS clones", "ZFS replication", "ZFS scrub",
    "ZFS compression", "ZFS deduplication", "ZFS quotas", "ZFS encryption", "Boot environments", "RAID", "TRIM",
]

PACKAGE_MANAGEMENT = [
    "pkg", "FreeBSD Ports", "pkg_add", "pkg_delete", "pkg_info", "pkg_check", "pkgin", "pkgsrc", "DPorts", "OctoPkg",
    "Software Station", "Update Station", "Poudriere", "Synth", "Portmaster", "Portupgrade", "Package repositories",
    "Dependency resolution", "Package signing", "Package manifests", "Vulnerability databases", "pkg audit",
    "Build options", "Package mirrors", "Offline repositories", "Local repositories",
]

NATIVE_CLI_CATEGORIES = [
    "Shells (sh/csh/tcsh/ksh; optional bash/zsh/fish)", "File operations", "File inspection", "Searching",
    "Text processing", "Text comparison", "Permissions", "Process control", "System monitoring", "Storage",
    "Compression", "Networking", "Remote access", "Data transfer", "Scheduling", "User management",
    "System information", "Kernel management", "Documentation", "Development", "Cryptography",
    "Terminal management", "System lifecycle", "Calculations", "Date and time", "Environment", "Administrative tools",
]

TERMINAL_EDITORS = [
    "xterm", "Konsole", "GNOME Terminal", "Xfce Terminal", "Alacritty", "kitty", "foot", "tmux", "GNU Screen",
    "vi", "nvi", "ee", "ed", "Vim", "Neovim", "Emacs", "Nano", "Mousepad", "Leafpad", "Kate", "Geany", "FeatherPad",
    "Starship", "fzf", "ripgrep", "bat", "eza", "btop", "htop", "Glances", "tmux plugins/session restoration",
]

INTERNET_APPS = [
    "Firefox", "Chromium", "Falkon", "SeaMonkey", "Dillo", "NetSurf", "Lynx", "Links", "w3m", "Thunderbird",
    "Claws Mail", "Evolution", "KMail", "Mutt", "NeoMutt", "Alpine", "Liferea", "Newsboat", "Akregator", "aria2",
    "wget", "curl", "Transmission", "qBittorrent", "Deluge", "FileZilla", "lftp", "KeePassXC", "pass",
    "Browser extensions (ad blocking/password/accessibility)", "Web applications", "Progressive web apps",
]

COMMUNICATIONS = [
    "Pidgin", "Gajim", "HexChat", "WeeChat", "Irssi", "Nheko", "NeoChat", "Matrix web clients", "Dino", "Prosody",
    "Telegram desktop ports/web", "WhatsApp web", "Discord web", "Signal limited community implementations",
    "Browser video conferencing", "Linphone", "SIP clients", "Asterisk", "FreeSWITCH", "Mattermost", "Rocket.Chat",
    "Discourse", "Mastodon/ActivityPub clients", "Nostr web clients/relay clients", "Remote collaboration tools",
]

OFFICE_APPS = [
    "LibreOffice", "LibreOffice Writer", "AbiWord", "LibreOffice Calc", "Gnumeric", "LibreOffice Impress",
    "LibreOffice Base", "LibreOffice Draw", "LibreOffice Math", "Okular", "Evince", "MuPDF", "Zathura", "qpdf",
    "Ghostscript", "PDFtk", "Joplin", "Zim", "CherryTree", "Pandoc", "Scribus", "Calibre", "FBReader", "KOrganizer",
    "Thunderbird Calendar", "KAddressBook", "Taskwarrior", "Getting Things GNOME", "TaskJuggler", "GnuCash", "HomeBank",
    "KMyMoney", "Timewarrior", "SANE frontends", "Tesseract", "TeX Live/LaTeX/groff", "ImageMagick", "Freeplane",
    "Dia", "Graphviz", "PlantUML", "Org-mode", "Markdown/browser KM systems",
]

MULTIMEDIA = [
    "VLC", "mpv", "MPlayer", "Audacious", "Clementine", "Strawberry", "MPD", "ncmpcpp", "Audacity", "Ardour", "LMMS",
    "MuseScore", "SoX", "FFmpeg", "Kdenlive", "Shotcut", "HandBrake", "OBS Studio", "Jellyfin", "Plex", "sndio",
    "PulseAudio", "JACK", "PipeWire", "K3b", "Brasero", "Gwenview", "Ristretto", "feh", "digiKam", "Shotwell",
    "ExifTool", "Subtitle tools", "Podcast/RSS/media clients", "Webcam capture", "Internet radio clients",
]

CREATIVE_DESIGN = [
    "GIMP", "Inkscape", "Krita", "MyPaint", "Blender", "FreeCAD", "LibreCAD", "OpenSCAD", "KiCad", "ngspice",
    "gEDA tools", "ImageMagick", "GraphicsMagick", "darktable", "RawTherapee", "FontForge", "Synfig", "Scribus",
    "ParaView", "VTK", "MeshLab", "3D printing slicers", "CGAL", "Octave", "Maxima", "QGIS", "GRASS GIS", "Avogadro",
    "CAD/BIM-compatible apps", "CalculiX/compatible FEA", "CFD packages/remote computation",
]

DEV_TECH = [
    "Clang/LLVM/GCC", "rustc/Cargo", "Python/pip/venvs", "Node.js/npm", "TypeScript", "Go", "OpenJDK", "Ruby/RubyGems",
    "PHP/Composer", "Perl/CPAN", "Lua/LuaJIT", "Swift limited/experimental", "Mono/limited .NET", "GFortran",
    "Free Pascal/Lazarus", "GHC/Cabal", "SBCL/Common Lisp", "Guile/Racket", "Erlang/OTP", "Elixir",
    "Julia port-dependent", "NASM/Yasm/LLVM assemblers", "Web development", "Qt Creator", "Geany", "CodeLite",
    "code-server/browser IDE", "Git", "Mercurial", "Subversion", "Fossil", "BSD make", "GNU Make", "CMake", "Meson",
    "Ninja", "GDB", "LLDB", "DTrace", "pmcstat", "Valgrind", "Doxygen", "Sphinx", "MkDocs", "ATF", "Kyua", "pytest",
    "REST/GraphQL/gRPC frameworks", "curl", "HTTPie", "readelf/nm/objdump", "Buildbot", "Jenkins", "Ansible", "Salt",
    "Puppet", "Terraform", "clang-format", "Black", "Prettier", "Clang Static Analyzer", "cppcheck", "Cross-toolchains",
    "Serial/GPIO/firmware tools",
]

SCIENTIFIC = [
    "GNU Octave", "Maxima", "SageMath", "R", "NumPy", "SciPy", "pandas", "Matplotlib", "Gnuplot", "Jupyter",
    "Physics simulation libraries", "Open Babel", "Avogadro", "Bioinformatics/BLAST", "Stellarium", "Celestia", "QGIS",
    "GRASS GIS", "KiCad", "ngspice", "LaTeX/TeX Live", "JabRef", "BibTeX", "Educational web apps", "Anki",
    "Python/Scratch-compatible learning", "GCompris", "Moodle", "Self-hosted LMS", "Calibre/library servers",
    "ROS components/remote robotics", "BLAS", "LAPACK", "MPI", "OpenMP", "HPC/cluster tools",
]

AI_ML = [
    "llama.cpp", "GGUF", "ONNX", "scikit-learn", "NumPy", "SciPy", "PyTorch limited ports/remote", "TensorFlow limited ports/remote",
    "OpenCV", "Tesseract", "whisper.cpp", "eSpeak NG", "Festival", "PostgreSQL vector extensions/vector libraries",
    "Jupyter", "Python agent frameworks where supported", "Cloud AI REST APIs", "SSH/HTTPS/RPC remote inference",
    "ZFS datasets/snapshots for models", "FreeBSD jails/Capsicum/OpenBSD restrictions for AI sandboxing",
    "VMs/isolated networks for worker isolation", "GPU acceleration hardware-dependent",
    "Resource monitoring/logging/metrics", "Custom autonomous agents", "Browser/custom AI assistants",
    "RAG search/embedding/database integrations", "Remote Linux/accelerator workers", "Capability restrictions/audit logs",
]

NETWORKING = [
    "IPv4/IPv6", "TCP/UDP/SCTP", "Unix-domain sockets", "Static/dynamic routing", "Ethernet", "VLAN (802.1Q)",
    "Network bridges", "Link aggregation (LACP/lagg/trunk)", "TAP/TUN/epair/VNET", "FreeBSD Netgraph",
    "Firewall PF/IPFW/NPF", "NAT", "Port forwarding", "VPN WireGuard/IPsec/OpenVPN", "DHCP", "DNS Unbound/BIND/NSD",
    "mDNS service discovery", "CARP", "pfsync", "BGP/OSPF/RIP", "tcpdump", "Wireshark", "BPF/libpcap",
    "Traffic shaping dummynet/ALTQ", "relayd", "HAProxy", "iperf3", "Suricata", "Snort", "Nmap", "RADIUS/LDAP/Kerberos",
    "Squid", "DNS/proxy web filtering", "PXE/TFTP", "netmap", "hostapd/wireless AP", "SSH", "SNMP",
    "Virtual interfaces/programmable network graphs", "NTP/OpenNTPD/chrony", "ping/traceroute/dig/host/mtr",
    "Third-party mesh networking", "Zero-trust WireGuard/identity-aware services",
]

SECURITY = [
    "OpenSSH", "LibreSSL", "OpenSSL", "PF", "IPFW", "NPF", "Capsicum", "Casper", "pledge", "unveil", "W^X", "ASLR",
    "KARL", "Stack protection", "RELRO", "Privilege separation", "Privilege dropping", "chroot", "Jails", "VNET jails",
    "MAC framework", "TrustedBSD", "securelevel", "doas", "sudo", "PAM", "BSD Authentication", "GELI", "softraid crypto",
    "ZFS encryption", "GnuPG", "age", "KeePassXC", "OpenBSM", "mtree/AIDE integrity checking", "pkg audit/vulnerability DBs",
    "ClamAV", "Suricata/Snort", "sshguard/Fail2ban", "FIDO/smart-card tokens", "TLS/ACME/certificate management",
    "Signed updates/package mechanisms", "Package verification/isolated builds", "CHERI research", "HardenedBSD protections",
]

VIRTUALISATION = [
    "bhyve", "vmm/vmd", "Xen", "QEMU", "FreeBSD Jails", "VNET", "Service jails", "BastilleBSD", "CBSD", "Pot",
    "AppJail", "vm-bhyve", "Bhyvemgr", "Linuxulator", "Wine", "DOSBox", "RetroArch", "VirtualBox",
    "UTM/QEMU guests", "chroot", "Virtual disks (raw/QCOW2)", "PCI passthrough", "VM snapshots", "VNC/serial consoles",
    "Cloud-init", "OCI compatibility emerging/partial", "Remote Linux/Docker/Kubernetes workers",
]

SERVER_APPS = [
    "Nginx", "Apache", "Caddy", "OpenBSD httpd", "HAProxy", "relayd", "PHP-FPM", "Gunicorn", "uWSGI",
    "Java application servers", "PostgreSQL", "MariaDB", "MySQL", "SQLite", "Redis", "Valkey", "Search servers",
    "BIND", "Unbound", "NSD", "OpenSMTPD", "Postfix", "Exim", "Dovecot", "Samba", "NFS", "OpenSSH", "vsftpd",
    "ProFTPD", "S3-compatible/object storage", "Gitea", "Forgejo", "Nextcloud", "Jellyfin", "Plex", "Prosody",
    "ejabberd", "IRC servers", "Matrix implementations", "RabbitMQ", "MQTT brokers", "Mosquitto", "Prometheus",
    "Zabbix", "Nagios", "Grafana", "syslog/syslog-ng/rsyslog", "BorgBackup/restic/Bacula", "OpenLDAP", "Kerberos",
    "RADIUS", "acme.sh/acme-client", "CARP/HAProxy/replicated storage", "Jenkins/Buildbot", "NFS/SMB/iSCSI", "Virtual hosts/jails/VMs",
    "MPI/remote workers",
]

MONITORING = [
    "top", "htop", "btop", "systat", "vmstat", "iostat", "netstat", "sockstat", "procstat", "fstat", "lsof", "dmesg",
    "sysctl", "devinfo", "pciconf", "usbconfig", "smartctl", "gstat", "zpool status", "zpool scrub", "zfs list", "DTrace",
    "ktrace", "kdump", "truss", "pmcstat", "crashinfo", "newsyslog", "periodic", "pkg audit", "stress-ng", "fio", "iperf3",
    "sensor tools", "watchdog", "powerd",
]

BACKUP = [
    "dump/restore", "tar", "rsync", "BorgBackup", "restic", "rclone", "Bacula", "Amanda", "Duplicity", "ZFS snapshots",
    "ZFS send/receive", "Boot environments", "RAID", "Filesystem scrubbing", "Checksums", "TestDisk", "PhotoRec",
    "ddrescue", "Off-site backup", "Immutable backups", "Scheduled backups", "Bare-metal recovery", "Recovery images",
    "Configuration backup",
]

GAMING = [
    "Native BSD-compatible open-source games", "Godot", "SDL-based engines", "OpenTTD", "Freeciv", "Wesnoth",
    "ioquake3/compatible engines", "Luanti", "0 A.D. where supported", "KDE Games", "GNOME Games", "RetroArch/emulators",
    "DOSBox", "Wine where compatible", "Linuxulator where compatible", "Community Steam compatibility approaches",
    "Cloud gaming/browser/remote", "OpenGL/Vulkan where supported", "USB/Bluetooth controllers", "Networked game servers",
    "Godot/SDL development", "VR limited experimental", "AR limited research/custom",
]

BUSINESS = [
    "WooCommerce", "PrestaShop", "OpenCart", "Self-hosted marketplace frameworks", "Compatible ERP platforms", "SuiteCRM",
    "GnuCash", "Web accounting", "Self-hosted invoicing", "Database-backed inventory", "Browser POS",
    "Payment gateway APIs", "Secure banking web apps", "Python/R financial analysis", "Custom trading automation",
    "Compatible wallets/blockchain nodes", "Remote smart-contract dev toolchains", "Moodle/e-learning", "Mastodon/federated social",
    "Job platforms/custom apps", "Applicant tracking systems", "WordPress/Ghost/static site generators", "CMS/RSS publishing",
    "Calendar/event platforms", "Self-hosted booking", "Ticketing/helpdesk", "Digital product distribution",
    "Billing APIs/membership platforms", "Auth/identity servers", "Grafana/databases/BI", "Nextcloud/document management",
    "Scripts/schedulers/workflow engines", "Cryptographic signing/document services",
]

MOBILE_MECHANISMS = [
    "ARM64 OS support selected BSD platforms", "ARM32 support selected platforms", "Touchscreen input hardware-dependent",
    "Multi-touch limited/driver-dependent", "Gesture navigation desktop/custom shell", "Virtual keyboard optional",
    "Screen rotation hardware/compositor-dependent", "Accelerometer limited", "Gyroscope limited", "Proximity sensor limited",
    "Ambient light sensor limited", "GPS/GNSS external devices/selected hardware", "Cellular modem selected support",
    "SIM management limited", "eSIM no general integrated ecosystem", "SMS/MMS modem/custom software dependent",
    "Phone dialler no standard integrated BSD dialler", "VoLTE/VoWiFi no general framework",
    "Mobile data modem/network configs", "Camera app limited hardware support", "NFC limited", "UWB limited",
    "Bluetooth accessories hardware-dependent", "Fingerprint authentication limited", "Facial authentication no standard mobile framework",
    "Battery optimisation general power mgmt", "Mobile push notifications app-specific",
    "Application permissions Unix/app-specific", "Mobile application store no unified store",
    "Parental controls custom/third-party", "Emergency calling no certified smartphone implementation",
    "Wireless charging hardware-dependent", "Mobile device management custom enterprise", "App lifecycle management no unified mobile framework",
    "Background task restrictions general process mgmt", "Device location services custom integration",
    "Mobile accessibility desktop/app-dependent", "Mobile payment no general integrated wallet",
    "Foldable display management no standard framework",
]
MOBILE_INTERFACES = [
    "Qt/QML", "GTK", "KDE Plasma", "Plasma Mobile potential target", "Phosh potential target", "Wayland", "Onboard",
    "Browser/PWA", "Remote desktop", "SSH", "VNC", "QEMU/UTM", "Custom mobile shell",
]

EMBEDDED = [
    "Supported ARM/other development boards", "FreeBSD/OpenBSD networking routers", "pfSense", "OPNsense", "XigmaNAS",
    "BSD-based storage systems", "Edge computing", "Custom industrial control", "GPIO/serial/remote robotics",
    "MQTT/compatible smart-home automation", "GPIO/SPI/I2C/USB sensors", "Serial/network data acquisition",
    "Routing/SIP/network services", "DNS/DHCP/VPN/filtering appliances", "Thin clients", "Restricted graphical kiosks",
    "Browser-based digital signage", "Embedded infotainment research", "Maritime navigation/monitoring",
    "Aerospace specialised research", "Sensor/telemetry energy monitoring", "Distributed environmental monitoring",
    "Hardware watchdogs/automated fault recovery", "Device-specific firmware management", "Read-only appliance deployments",
    "Custom signed OTA updates", "Secure distributed edge networks",
]

UNIQUE_TECH = [
    "FreeBSD Jails", "Capsicum", "Casper", "bhyve", "Netgraph", "VNET", "GEOM", "OpenZFS integration", "pledge", "unveil",
    "KARL", "PF", "CARP and pfsync", "HAMMER2", "NetBSD portability architecture", "pkgsrc", "rump kernels", "kqueue",
    "CheriBSD", "Poudriere", "Integrated base system", "BSD licensing",
]

MISSING_CAPABILITIES = [
    "Unified desktop settings", "Universal application store", "Smartphone ecosystem", "Tablet ecosystem",
    "Wearable operating system", "Spatial computing", "AR/VR", "Native AI assistant", "Autonomous AI agents",
    "AI neural processing", "CUDA ecosystem", "Universal hardware drivers", "Cross-device continuity",
    "Universal clipboard", "Device handoff", "Universal notifications", "Biometric identity", "Passwordless authentication",
    "Mobile wallet", "Parental controls", "Family accounts", "Digital wellbeing", "Consumer cloud synchronisation",
    "Universal backup interface", "Modern gaming", "Commercial creative software", "Android application compatibility",
    "iOS application compatibility", "Windows application compatibility", "Linux application compatibility",
    "Docker compatibility", "Kubernetes", "Universal application sandbox", "Per-app sensor permissions",
    "Unified privacy dashboard", "Graphical driver management", "Firmware update centre", "Enterprise device management",
    "App subscriptions and payments", "Voice assistant", "On-device language models", "AI-generated workflows",
    "Quantum computing integration", "Ternary computing", "Decentralised identity", "Blockchain integration",
    "Universal device interoperability", "Universal browser OS access",
]

# (technology, priority, target)
ADOPTION_PRIORITIES = [
    ("Capability-based security", "Critical", "Kernel, Agent Bridge"),
    ("Process isolation", "Critical", "Kernel, Aetherius ONE"),
    ("Jail-inspired containers", "Critical", "Runtime, AI workers"),
    ("Privilege separation", "Critical", "Entire ecosystem"),
    ("Memory protection", "Critical", "Kernel, application runtime"),
    ("Integrated base system", "Critical", "Aetherius OS"),
    ("Hardware abstraction", "Critical", "Cross-device platform"),
    ("Signed package management", "Critical", "Aetherius Store"),
    ("Network isolation", "Critical", "Agent Bridge"),
    ("ZFS-inspired snapshots", "Critical", "Storage, recovery"),
    ("Boot environments", "Critical", "Updates and rollback"),
    ("System auditing", "Critical", "Security and governance"),
    ("PF-inspired firewall", "High", "Network security"),
    ("bhyve-inspired virtualisation", "High", "Virtual-machine subsystem"),
    ("pkgsrc portability", "High", "Cross-platform applications"),
    ("CHERI memory capabilities", "High, research", "Future hardware and kernel"),
    ("Netgraph-inspired networking", "High", "Network architecture"),
    ("kqueue-style events", "High", "Runtime and system services"),
    ("HAMMER2-inspired storage", "High, research", "Filesystem architecture"),
    ("CARP/pfsync", "High", "Distributed infrastructure"),
    ("Isolated package building", "High", "Store and development pipelines"),
    ("Rump kernel concepts", "Research", "Modular compatibility"),
    ("Linux compatibility", "High", "Application ecosystem"),
    ("Mobile BSD adaptation", "Research", "Tablet and smartphone platforms"),
]

RESOURCES = [
    "freebsd.org", "FreeBSD Handbook", "FreeBSD source", "FreeBSD Ports", "FreeBSD man pages", "FreshPorts",
    "openbsd.org", "OpenBSD innovations", "OpenBSD man pages", "OpenBSD source", "netbsd.org", "NetBSD platforms",
    "pkgsrc.org", "NetBSD source", "dragonflybsd.org", "HAMMER2 documentation", "cheribsd.org", "openzfs.org",
    "ghostbsd.org", "hardenedbsd.org", "midnightbsd.org", "nomadbsd.org", "opnsense.org", "pfsense.org",
]

# Qualitative 1-5 scores, not measured benchmarks.
ASSESSMENT = [
    ("Networking", 5), ("Security architecture", 5), ("Server infrastructure", 5), ("Storage and data integrity", 5),
    ("Hardware portability", 4), ("Virtualisation and isolation", 4), ("Embedded computing", 4),
    ("Software development", 4), ("Desktop productivity", 3), ("Enterprise integration", 3),
    ("Consumer multimedia", 3), ("AI and machine learning", 2), ("Commercial gaming", 2), ("Tablet integration", 1),
    ("Smartphone integration", 1), ("Wearable integration", 1), ("Spatial computing", 1),
]

# (id, inventory section, architecture layer, namespace, proposed owner, status)
SECTIONS: list[tuple[str, str, str, str, str, str]] = [
    ("BSD-01", "BSD operating-system family", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("BSD-02", "Operating-system architecture kernel upwards", "kernel", "KRN", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("BSD-03", "Kernel-level mechanisms", "kernel", "KRN", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("BSD-04", "Boot, installation and recovery systems", "kernel", "KRN", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("BSD-05", "Hardware and device management", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("BSD-06", "Desktop environments and graphical interfaces", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("BSD-07", "Desktop shell mechanisms", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("BSD-08", "System settings and control panels", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("BSD-09", "Operating-system configuration files", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("BSD-10", "System directory architecture", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("BSD-11", "File management applications", "data_and_storage", "DATA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("BSD-12", "Filesystems and storage mechanisms", "data_and_storage", "DATA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("BSD-13", "Package management and application stores", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("BSD-14", "Native command-line applications", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("BSD-15", "Terminal applications and text editors", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("BSD-16", "Internet and web applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("BSD-17", "Communications and social applications", "networking_and_distributed_computing", "NET", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("BSD-18", "Office and productivity applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("BSD-19", "Multimedia, music and video", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("BSD-20", "Creative design, CAD and engineering", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("BSD-21", "Software development applications", "development_environment", "IDE", "IDE-Workspace", "PARTIAL_LOCAL_ANALOGUE"),
    ("BSD-22", "Scientific research and educational applications", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("BSD-23", "Artificial intelligence and machine learning", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("BSD-24", "Networking mechanisms and applications", "networking_and_distributed_computing", "NET", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("BSD-25", "Cybersecurity, privacy and system protection", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("BSD-26", "Virtualisation, containers and compatibility", "virtualisation_compatibility", "VIRT", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("BSD-27", "Server applications and infrastructure", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("BSD-28", "System monitoring, diagnostics and maintenance", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("BSD-29", "Backup, recovery and data protection", "data_and_storage", "DATA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("BSD-30", "Gaming and entertainment", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("BSD-31", "Business, commerce and online services", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("BSD-32", "Tablet and mobile BSD ecosystem", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("BSD-33", "Embedded systems, appliances and IoT", "networking_and_distributed_computing", "NET", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("BSD-34", "Unique and distinguishing BSD technologies", "kernel", "KRN", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("BSD-35", "Capabilities missing or less developed in conventional BSD", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("BSD-36", "BSD technology adoption priorities for Aetherius OS", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("BSD-37", "Official BSD software and research repositories", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("BSD-38", "Overall BSD capability assessment", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
]

VALID_STATUS = {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"}


def validate() -> dict[str, Any]:
    problems: list[str] = []
    layers = {lid for lid, _ in LAYERS}
    ids = [s[0] for s in SECTIONS]
    if len(SECTIONS) != 38 or len(set(ids)) != 38:
        problems.append("expected 38 unique BSD sections")
    for m in ADOPTION_PRIORITIES:
        if m[1] not in {"Critical", "High", "High, research", "Research"}:
            problems.append(f"invalid adoption priority {m[1]}")
    for name, coll in [("OS family", OS_FAMILY), ("architecture layers", ARCH_LAYERS),
                       ("kernel mechanisms", KERNEL_MECHANISMS), ("boot mechanisms", BOOT_MECHANISMS),
                       ("hardware categories", HARDWARE_CATEGORIES), ("desktop environments", DESKTOP_ENVIRONMENTS),
                       ("desktop shell", DESKTOP_SHELL), ("settings categories", SETTINGS_CATEGORIES),
                       ("config files", CONFIG_FILES), ("directories", DIRECTORIES), ("file apps", FILE_APPS),
                       ("filesystems", FILESYSTEMS), ("package management", PACKAGE_MANAGEMENT),
                       ("CLI categories", NATIVE_CLI_CATEGORIES), ("terminal/editors", TERMINAL_EDITORS),
                       ("internet apps", INTERNET_APPS), ("communications", COMMUNICATIONS),
                       ("office apps", OFFICE_APPS), ("multimedia", MULTIMEDIA), ("creative/design", CREATIVE_DESIGN),
                       ("dev tech", DEV_TECH), ("scientific", SCIENTIFIC), ("AI/ML", AI_ML),
                       ("networking", NETWORKING), ("security", SECURITY), ("virtualisation", VIRTUALISATION),
                       ("server apps", SERVER_APPS), ("monitoring", MONITORING), ("backup", BACKUP),
                       ("gaming", GAMING), ("business", BUSINESS), ("mobile mechanisms", MOBILE_MECHANISMS),
                       ("mobile interfaces", MOBILE_INTERFACES), ("embedded", EMBEDDED), ("unique tech", UNIQUE_TECH),
                       ("missing capabilities", MISSING_CAPABILITIES), ("adoption priorities", ADOPTION_PRIORITIES),
                       ("resources", RESOURCES), ("assessment", ASSESSMENT)]:
        if not coll:
            problems.append(f"empty {name}")
    if len(UNIQUE_TECH) != 22:
        problems.append(f"expected 22 unique BSD technologies, got {len(UNIQUE_TECH)}")
    if len(ADOPTION_PRIORITIES) != 24:
        problems.append(f"expected 24 adoption priorities, got {len(ADOPTION_PRIORITIES)}")
    if len(OS_FAMILY) != 22:
        problems.append("expected 22 OS family entries")
    if len(ARCH_LAYERS) != 14:
        problems.append("expected 14 architecture layers")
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
    return {"sections": len(SECTIONS), "os_family": len(OS_FAMILY), "arch_layers": len(ARCH_LAYERS),
            "kernel_mechanisms": len(KERNEL_MECHANISMS), "boot_mechanisms": len(BOOT_MECHANISMS),
            "hardware_categories": len(HARDWARE_CATEGORIES), "desktop_environments": len(DESKTOP_ENVIRONMENTS),
            "desktop_shell": len(DESKTOP_SHELL), "settings_categories": len(SETTINGS_CATEGORIES),
            "config_files": len(CONFIG_FILES), "directories": len(DIRECTORIES), "file_apps": len(FILE_APPS),
            "filesystems": len(FILESYSTEMS), "package_management": len(PACKAGE_MANAGEMENT),
            "cli_categories": len(NATIVE_CLI_CATEGORIES), "terminal_editors": len(TERMINAL_EDITORS),
            "internet_apps": len(INTERNET_APPS), "communications": len(COMMUNICATIONS),
            "office_apps": len(OFFICE_APPS), "multimedia": len(MULTIMEDIA), "creative_design": len(CREATIVE_DESIGN),
            "dev_tech": len(DEV_TECH), "scientific": len(SCIENTIFIC), "ai_ml": len(AI_ML),
            "networking": len(NETWORKING), "security": len(SECURITY), "virtualisation": len(VIRTUALISATION),
            "server_apps": len(SERVER_APPS), "monitoring": len(MONITORING), "backup": len(BACKUP),
            "gaming": len(GAMING), "business": len(BUSINESS), "mobile_mechanisms": len(MOBILE_MECHANISMS),
            "mobile_interfaces": len(MOBILE_INTERFACES), "embedded": len(EMBEDDED), "unique_tech": len(UNIQUE_TECH),
            "missing_capabilities": len(MISSING_CAPABILITIES), "adoption_priorities": len(ADOPTION_PRIORITIES),
            "resources": len(RESOURCES), "assessment": len(ASSESSMENT), "problems": []}


def catalog() -> list[dict[str, Any]]:
    return [{"id": sid, "section": title, "architecture_layer": layer, "namespace": ns, "proposed_owner": owner, "status": status, "implementation_claim": False}
            for sid, title, layer, ns, owner, status in SECTIONS]


def gap_summary() -> dict[str, Any]:
    return {
        "by_status": dict(sorted(Counter(s[5] for s in SECTIONS).items())),
        "reference_only": [s[0] for s in SECTIONS if s[5] == "REFERENCE_BASELINE_ONLY"],
        "partial_local_analogue": [s[0] for s in SECTIONS if s[5] == "PARTIAL_LOCAL_ANALOGUE"],
        "proposed_extension": [s[0] for s in SECTIONS if s[5] == "PROPOSED_EXTENSION"],
        "note": "Reference inventory crosswalk only; not a BSD parity, porting or implementation claim.",
    }


def render_markdown() -> str:
    v = validate()
    md = ["# BSD family reference baseline — Aetherius OS crosswalk", "",
          "**Status:** owner-supplied BSD family inventory mapped to Aetherius architecture. **No BSD parity, porting or implementation completion is claimed.**", "",
          f"Sections: {v['sections']} · OS family entries: {v['os_family']} · Architecture layers: {v['arch_layers']} · Kernel mechanisms: {v['kernel_mechanisms']} · Desktop environments: {v['desktop_environments']} · Security entries: {v['security']} · Networking entries: {v['networking']} · Unique BSD technologies: {v['unique_tech']} · Adoption priorities: {v['adoption_priorities']}", "",
          "## Section crosswalk", "", "| Ref ID | BSD inventory section | Architecture layer | Namespace | Proposed owner | Status |", "|---|---|---|---|---|---|"]
    for row in catalog():
        md.append(f"| {row['id']} | {row['section']} | `{row['architecture_layer']}` | `{row['namespace']}` | {row['proposed_owner']} | {row['status']} |")
    md += ["", "## Reference inventory families", "",
           f"- OS family: {len(OS_FAMILY)}; architecture layers: {len(ARCH_LAYERS)} (kernel to user apps)",
           f"- Kernel mechanisms: {len(KERNEL_MECHANISMS)}; boot/recovery: {len(BOOT_MECHANISMS)}; hardware categories: {len(HARDWARE_CATEGORIES)}",
           f"- Desktop environments: {len(DESKTOP_ENVIRONMENTS)}; desktop shell mechanisms: {len(DESKTOP_SHELL)}; settings categories: {len(SETTINGS_CATEGORIES)}",
           f"- Config files: {len(CONFIG_FILES)}; directories: {len(DIRECTORIES)}; file apps: {len(FILE_APPS)}; filesystems/storage: {len(FILESYSTEMS)}",
           f"- Package management: {len(PACKAGE_MANAGEMENT)}; CLI categories: {len(NATIVE_CLI_CATEGORIES)}; terminal/editors: {len(TERMINAL_EDITORS)}",
           f"- Internet/web apps: {len(INTERNET_APPS)}; communications: {len(COMMUNICATIONS)}; office/productivity: {len(OFFICE_APPS)}",
           f"- Multimedia: {len(MULTIMEDIA)}; creative/CAD/engineering: {len(CREATIVE_DESIGN)}; development: {len(DEV_TECH)}",
           f"- Scientific/education: {len(SCIENTIFIC)}; AI/ML: {len(AI_ML)}; networking: {len(NETWORKING)}",
           f"- Cybersecurity/privacy: {len(SECURITY)}; virtualisation/containers: {len(VIRTUALISATION)}; server apps: {len(SERVER_APPS)}",
           f"- Monitoring/diagnostics: {len(MONITORING)}; backup/recovery: {len(BACKUP)}; gaming: {len(GAMING)}; business/commerce: {len(BUSINESS)}",
           f"- Mobile mechanisms: {len(MOBILE_MECHANISMS)}; mobile interfaces: {len(MOBILE_INTERFACES)}; embedded/IoT: {len(EMBEDDED)}",
           f"- Unique BSD technologies: {len(UNIQUE_TECH)}; missing/less-developed capabilities: {len(MISSING_CAPABILITIES)}; adoption priorities: {len(ADOPTION_PRIORITIES)}",
           f"- Official repositories/resources: {len(RESOURCES)}; assessment areas: {len(ASSESSMENT)} (qualitative 1–5 scores, not benchmarks / not measured benchmarks)", "",
           "## Apple/BSD distinction", "", APPLE_NOTE, "",
           "## Communications and social reference entries", "", ", ".join(COMMUNICATIONS), "",
           "## Unique BSD technologies to investigate", "", ", ".join(UNIQUE_TECH), "",
           "## Adoption priorities", "", "| Technology | Priority | Target component |", "|---|---|---|"]
    for tech, prio, target in ADOPTION_PRIORITIES:
        md.append(f"| {tech} | {prio} | {target} |")
    md += ["", "## Missing or less-developed capabilities proposed for Aetherius OS", "", ", ".join(MISSING_CAPABILITIES), "",
           "## Explicit limitations", "",
           "- BSD is a family, not one OS; there is no universal preinstalled application list; distribution/architecture-dependent availability is not claimed.",
           "- Apple systems use XNU with BSD components and are not conventional BSD distributions; no automatic app compatibility between Apple and BSD is claimed.",
           "- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (kernel/HAL simulation, communication/mesh simulation, AI registry/protocols, security/governance tooling, dev workspace) — not parity.",
           "- All sections remain L0 reference items until implemented/tested/independently verified; seeding as L0 blocks release.",
           "- Adoption priorities and missing-capability proposals are reference/design inputs; 620/620 registry and existing canonical IDs unchanged.",
           "- Assessment scores are qualitative engineering judgements, not measured benchmarks; experimental/porting targets are not completed BSD capabilities.",
           "- Mobile/tablet BSD availability is limited and hardware-dependent; no general smartphone/tablet ecosystem is claimed."]
    return "\n".join(md) + "\n"


__all__ = ["OS_FAMILY", "APPLE_NOTE", "ARCH_LAYERS", "KERNEL_MECHANISMS", "BOOT_MECHANISMS", "HARDWARE_CATEGORIES", "DESKTOP_ENVIRONMENTS", "DESKTOP_SHELL", "SETTINGS_CATEGORIES", "CONFIG_FILES", "DIRECTORIES", "FILE_APPS", "FILESYSTEMS", "PACKAGE_MANAGEMENT", "NATIVE_CLI_CATEGORIES", "TERMINAL_EDITORS", "INTERNET_APPS", "COMMUNICATIONS", "OFFICE_APPS", "MULTIMEDIA", "CREATIVE_DESIGN", "DEV_TECH", "SCIENTIFIC", "AI_ML", "NETWORKING", "SECURITY", "VIRTUALISATION", "SERVER_APPS", "MONITORING", "BACKUP", "GAMING", "BUSINESS", "MOBILE_MECHANISMS", "MOBILE_INTERFACES", "EMBEDDED", "UNIQUE_TECH", "MISSING_CAPABILITIES", "ADOPTION_PRIORITIES", "RESOURCES", "ASSESSMENT", "SECTIONS", "VALID_STATUS", "validate", "catalog", "gap_summary", "render_markdown"]
