"""Cybersecurity operating-system reference baseline for Aetherius OS.

Owner-supplied cybersecurity architecture, application, mechanism, setting,
governance, AI-security and roadmap inventory. Reference only; no security
certification, tool parity or implementation claim.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

from tools.architecture_registry import NAMESPACE_LAYERS, LAYERS

def _lines(text: str) -> list[str]:
    return [line.strip() for line in text.strip().splitlines() if line.strip()]

REFERENCE_PLATFORMS = _lines("""
Kali Linux
Kali NetHunter
Parrot Security OS
BlackArch Linux
BackBox Linux
Pentoo
Fedora Security Lab
Qubes OS
Tails
Whonix
Kicksecure
Security Onion
REMnux
SIFT Workstation
CAINE
FLARE-VM
OpenBSD
HardenedBSD
Alpine Linux
GrapheneOS
CalyxOS
DivestOS
Android
Apple iOS and iPadOS
macOS
Windows
pfSense
OPNsense
OpenWrt
IPFire
SELKS
Wazuh
Tsurugi Linux
Talos Linux
Bottlerocket
""")

ARCH_STACK = _lines("""
15 AI security and autonomous defence
14 User applications and security centre
13 Governance and security operations
12 Research and security testing
11 Cloud and distributed security
10 Application and software security
09 Identity and access management
08 Data protection
07 Network and communication security
06 System security services
05 Virtualisation and isolation
04 Kernel security
03 Boot and firmware security
02 Hardware security
01 Physical security
""")

HW_MECHANISMS = _lines("""
HW-001 Trusted Platform Module — TPM 2.0
HW-002 Hardware security modules — HSM
HW-003 Secure Enclave architecture
HW-004 ARM TrustZone
HW-005 Trusted execution environments
HW-006 Hardware root of trust
HW-007 Hardware-backed cryptographic keys
HW-008 Hardware random number generation
HW-009 Hardware memory encryption
HW-010 Intel TDX
HW-011 AMD SEV-SNP
HW-012 ARM confidential computing
HW-013 IOMMU protection
HW-014 DMA attack protection
HW-015 Hardware device attestation
HW-016 Physical tamper detection
HW-017 Secure biometric processors
HW-018 USB hardware security controls
HW-019 Hardware camera and microphone switches
HW-020 Hardware security tokens
HW-021 Smart card authentication
HW-022 Secure element management
HW-023 Hardware integrity monitoring
HW-024 Hardware vulnerability identification
HW-025 Side-channel attack mitigation
HW-026 Memory tagging extensions
HW-027 CHERI capability-based hardware research
HW-028 RISC-V security extensions
HW-029 Hardware debugging restrictions
HW-030 Peripheral authentication
""")

BOOT_MECHANISMS = _lines("""
Secure Boot
Verified Boot
Measured Boot
Trusted Boot
Boot attestation
Firmware signing
Firmware integrity scanner
UEFI protection
BIOS password manager
Bootloader locking
Rollback protection
Recovery boot
A/B system partitions
Firmware update manager
Option ROM verification
Secure boot key manager
Firmware inventory
Boot event logging
USB boot restrictions
Secure recovery images
""")
BOOT_REFERENCES = ["coreboot", "LinuxBoot", "Heads", "CHIPSEC", "fwupd", "LVFS", "UEFI Secure Boot", "Android Verified Boot", "U-Boot"]

KERNEL_MECHANISMS = _lines("""
Mandatory access control
Discretionary access control
Role-based access control
Attribute-based access control
Capability-based security
SELinux
AppArmor
Landlock
Seccomp
Linux Security Modules
eBPF security monitoring
ASLR
KASLR
NX/DEP
Control Flow Integrity
Stack protection
Kernel lockdown
Kernel module signing
Memory tagging
Hardened memory allocator
Process isolation
User namespaces
Network namespaces
Control groups
Kernel integrity monitoring
Kernel live patching
Driver sandboxing
Filesystem integrity
Immutable system partitions
Secure IPC
Resource quotas
System call auditing
Kernel crash protection
Memory zeroisation
Speculative execution mitigations
Memory-safe kernel components
""")
KERNEL_REFERENCES = ["seL4", "Zircon", "Redox OS", "Rust-based Linux components", "capability-oriented microkernel designs"]

VIRT_TECH = _lines("""
Xen
KVM
QEMU
Hyper-V
VirtualBox
VMware
Firecracker
Cloud Hypervisor
Kata Containers
gVisor
Docker
Podman
LXC/LXD
Bubblewrap
Firejail
Flatpak
Windows Sandbox
WebAssembly
Wasmtime
Android work profiles
Qubes compartments
""")
VIRT_MECHANISMS = _lines("""
Disposable virtual machines
Isolated browsers
Isolated USB controllers
Secure clipboard transfers
Compartment-specific networking
Snapshot recovery
Restricted inter-compartment communication
Resource limits
Separate security identities
""")

NATIVE_APPS = _lines("""
Aetherius Security Centre
Aetherius Defender
Aetherius Firewall
Aetherius Vault
Aetherius Privacy
Aetherius Identity
Aetherius Sentinel
Aetherius Network
Aetherius VPN
Aetherius DNS
Aetherius Inspector
Aetherius Scanner
Aetherius Forensics
Aetherius Threat Intelligence
Aetherius SOC
Aetherius Incident Response
Aetherius Recovery
Aetherius Sandbox
Aetherius Secure Browser
Aetherius Secure Mail
Aetherius Secure Messenger
Aetherius Secure Files
Aetherius Cyber Lab
Aetherius Cyber Academy
Aetherius Compliance
Aetherius Device Guard
Aetherius Family Security
Aetherius Cloud Guard
Aetherius Code Guard
Aetherius Firmware Guard
Aetherius IoT Guard
Aetherius Certificate Manager
Aetherius Permission Manager
Aetherius Security Reports
Aetherius Security Automation
Aetherius AI Guard
Aetherius Security Store
""")
NATIVE_APPS_NOTE = "Architectural proposals, not claims of currently existing applications."

ENDPOINT_TOOLS = _lines("""
ClamAV
ClamTk
Microsoft Defender
Malwarebytes
Bitdefender
ESET
Sophos
CrowdStrike Falcon
SentinelOne
Wazuh
osquery
Velociraptor
YARA
YARA-X
Linux Malware Detect
Lynis
AIDE
Tripwire
Falco
Tetragon
""")
ENDPOINT_CAPABILITIES = _lines("""
Real-time scanning
Behavioural analysis
Ransomware protection
Application reputation
Memory scanning
Quarantine
File integrity monitoring
Removable media scanning
Offline scanning
Detection updates
Controlled remediation
False-positive management
""")

NETWORK_TOOLS = _lines("""
Wireshark
TShark
tcpdump
Nmap
Zeek
Suricata
Snort
ntopng
NetFlow
IPFIX
Arkime
NetworkMiner
NetBox
LibreNMS
Zabbix
Nagios
Prometheus
Grafana
MTR
iperf3
OpenSSL
testssl.sh
Cilium
Calico
""")
NETWORK_MECHANISMS = _lines("""
Network segmentation
Microsegmentation
VLANs
Software-defined networking
Network access control
Zero-trust networking
Intrusion detection
Intrusion prevention
Deep packet inspection where authorised
Traffic filtering
Bandwidth management
Encrypted tunnels
Network anomaly detection
DNS protection
DDoS mitigation
Device discovery
Certificate validation
Network isolation
""")

FIREWALL_TECH = _lines("""
nftables
iptables
UFW
firewalld
PF
OPNsense
pfSense
OpenWrt
IPFire
ModSecurity
Coraza
CrowdSec
Fail2ban
Open Policy Agent
Envoy
HAProxy
NGINX
""")
FIREWALL_SETTINGS = _lines("""
Inbound and outbound rules
Application-specific rules
Default-deny policies
Network profiles
Temporary permissions
IPv4/IPv6 filtering
Interface restrictions
Rate limits
Connection logging
Emergency network isolation
Configuration rollback
""")

VPN_PRIVACY = _lines("""
WireGuard
OpenVPN
strongSwan
Tailscale
Headscale
NetBird
ZeroTier
Tor Browser
Orbot
I2P
Unbound
DNSCrypt
Pi-hole
AdGuard Home
NextDNS
OpenSSH
mTLS
SPIFFE/SPIRE
""")
PRIVACY_MECHANISMS = _lines("""
DNS over HTTPS
DNS over TLS
DNSSEC validation
Per-application network permissions
VPN kill switches
Split tunnelling
MAC address randomisation
Tracker blocking
Metadata reduction
Isolated network profiles
Leak detection
""")

IDENTITY_TECH = _lines("""
KeePassXC
KeePassDX
Bitwarden
Vaultwarden
1Password
Strongbox
Aegis Authenticator
Ente Auth
FreeOTP
Keycloak
authentik
Authelia
FreeIPA
OpenLDAP
Kerberos
HashiCorp Vault
OpenBao
CyberArk
FIDO2
WebAuthn
Passkeys
PAM
""")
IDENTITY_MECHANISMS = _lines("""
Single sign-on
Multi-factor authentication
Biometrics
Hardware security keys
Recovery codes
Temporary credentials
Privilege elevation
Session expiration
Device trust
Risk-based authentication
Account recovery
Service identities
Least-privilege access
""")

ENCRYPTION_TECH = _lines("""
VeraCrypt
LUKS/dm-crypt
BitLocker
FileVault
Cryptomator
GnuPG
age
OpenSSL
LibreSSL
BoringSSL
libsodium
Botan
Open Quantum Safe
OpenPGP
S/MIME
PKCS#11
SoftHSM
step-ca
OpenXPKI
cert-manager
""")
CRYPTO_MECHANISMS = _lines("""
AES-256
ChaCha20
AES-GCM
ChaCha20-Poly1305
RSA
Elliptic-curve cryptography
X25519
ECDH
Ed25519
ECDSA
RSA-PSS
SHA-256
SHA-3
BLAKE3
Argon2id
scrypt
bcrypt
ML-KEM
ML-DSA
SLH-DSA
Zero-knowledge proofs
Homomorphic encryption
Secure multiparty computation
Threshold cryptography
Secret sharing
Quantum key distribution
""")
CRYPTO_NOTE = "Post-quantum cryptography and experimental quantum communication hardware are distinct; they are not interchangeable."

VULN_TOOLS = _lines("""
Greenbone/OpenVAS
Nessus
Qualys
Rapid7 InsightVM
Nuclei
Nikto
Lynis
OpenSCAP
Trivy
Grype
OSV-Scanner
Dependency-Check
Snyk
Dependabot
Renovate
DefectDojo
Faraday
Vulners
""")
VULN_MECHANISMS = _lines("""
CVE tracking
CVSS scoring
EPSS prioritisation
Asset inventories
Vulnerability deduplication
Remediation tracking
Patch verification
Security exceptions
Responsible disclosure
False-positive review
Continuous reassessment
""")

PENTEST_CATEGORIES = _lines("""
Web application assessment | Burp Suite, OWASP ZAP
Network assessment | Nmap, Wireshark
API assessment | Postman, Schemathesis
Application reverse engineering | Ghidra, Cutter, radare2
Binary analysis | Binary Ninja, IDA
Debugging | GDB, LLDB, WinDbg
Software instrumentation | Frida
Fuzz testing | AFL++, libFuzzer, Honggfuzz
Security validation | Metasploit Framework
Password policy auditing | John the Ripper, Hashcat
Wireless security research | Aircrack-ng, Kismet
Mobile application assessment | MobSF, JADX, Apktool
Firmware assessment | Binwalk, CHIPSEC
Android debugging | ADB
Security reporting | Dradis, Faraday, DefectDojo
Training environments | OWASP Juice Shop, WebGoat, DVWA
Cyber ranges | Isolated virtual lab environments
""")
PENTEST_GOVERNANCE = _lines("""
Explicit authorisation
Target scope restrictions
Isolated test environments
Activity logging
Resource limits
Human approval for consequential operations
""")

FORENSICS_TOOLS = _lines("""
Autopsy
The Sleuth Kit
Volatility
Plaso
Timesketch
FTK Imager
Guymager
Magnet AXIOM
X-Ways Forensics
Cellebrite
ALEAPP
iLEAPP
ExifTool
PhotoRec
TestDisk
Foremost
Bulk Extractor
RegRipper
Hayabusa
Chainsaw
KAPE
CyberChef
Velociraptor
""")
EVIDENCE_MECHANISMS = _lines("""
Evidence acquisition
Write protection
Cryptographic hashing
Chain of custody
Timestamp verification
Forensic images
Immutable evidence storage
Case management
Event correlation
Evidence provenance
Investigator permissions
Legal holds
Data retention
Redaction
Forensic report generation
""")

MALWARE_TOOLS = _lines("""
Ghidra
radare2
Cutter
IDA
Binary Ninja
Detect It Easy
PEStudio
FLOSS
capa
YARA
CAPE Sandbox
Cuckoo Sandbox
REMnux
FLARE-VM
INetSim
FakeNet-NG
Procmon
Process Explorer
Sysmon
strace
ltrace
Frida
angr
Unicorn
Capstone
""")
MALWARE_LAB_NOTE = "Isolated networking, disposable snapshots, controlled sample storage, restricted export, execution logging and independent recovery required."

THREAT_INTEL = _lines("""
MISP
OpenCTI
MITRE ATT&CK
MITRE D3FEND
MITRE ATLAS
AlienVault OTX
VirusTotal
URLhaus
MalwareBazaar
AbuseIPDB
GreyNoise
Shodan
Censys
Maltego
SpiderFoot
OpenSanctions
STIX
TAXII
Sigma
""")
THREAT_INTEL_MECHANISMS = _lines("""
Threat feeds
Indicators of compromise
Indicator expiration
Confidence scoring
Source reliability
Attack-pattern mapping
Attribution uncertainty
Threat graphs
Asset exposure monitoring
Intelligence correlation
""")
THREAT_INTEL_NOTE = "Personal information collection must remain proportionate, lawful and subject to privacy controls."

SOC_PLATFORMS = _lines("""
Security Onion
Wazuh
Elastic Security
OpenSearch Security Analytics
Splunk
Microsoft Sentinel
IBM QRadar
Graylog
TheHive
Cortex
Shuffle
StackStorm
Grafana Loki
Fluent Bit
Vector
OpenTelemetry
""")
SOC_FUNCTIONS = _lines("""
SIEM
SOAR
EDR
XDR
NDR
MDR
UEBA
TIP
ASM
CTEM
DLP
CASB
ZTNA
ITDR
Deception security
Detection engineering
""")

INCIDENT_RESPONSE = _lines("""
Incident detection
Incident triage
Device isolation
Network isolation
Credential revocation
Session revocation
Malware quarantine
Evidence preservation
Root cause analysis
Remediation
Patch management
Recovery
Business continuity
Disaster recovery
Incident notification
Post-incident review
Automated playbooks
Emergency stop
""")
BACKUP_TOOLS = _lines("""
BorgBackup
Restic
Kopia
Duplicati
Veeam
Timeshift
Snapper
Clonezilla
Rescuezilla
ReaR
ZFS/Btrfs snapshots
""")

CLOUD_SEC_TOOLS = _lines("""
Kubernetes
Falco
Tetragon
Trivy
Grype
Syft
Cosign
Sigstore
Notary
Harbor
Kyverno
OPA Gatekeeper
kube-bench
Prowler
ScoutSuite
Checkov
KICS
Cloud Custodian
Istio
Linkerd
SPIRE
cert-manager
""")
CLOUD_MECHANISMS = _lines("""
CSPM
CNAPP
CWPP
CIEM
DSPM
Workload identity
Service isolation
Tenant isolation
Cloud audit logging
Encrypted storage
Immutable infrastructure
Private endpoints
Disaster recovery
Confidential computing
""")

DEV_SEC_TOOLS = _lines("""
Semgrep
CodeQL
SonarQube
Bandit
Ruff
Clippy
ESLint security plugins
Gitleaks
TruffleHog
detect-secrets
OWASP ZAP
Schemathesis
AFL++
libFuzzer
AddressSanitizer
ThreadSanitizer
Valgrind
OpenSSF Scorecard
in-toto
SLSA
SPDX
CycloneDX
GUAC
The Update Framework
Uptane
Reproducible Builds
""")
DEV_SEC_MECHANISMS = _lines("""
Secure development environments
Signed commits
Protected branches
Dependency pinning
Isolated build workers
Provenance verification
Secret rotation
Security gates
Reproducible builds
Artifact signing
Independent verification
Controlled release publication
""")

BROWSER_SEC = _lines("""
Firefox
Chromium
Brave
Tor Browser
Vanadium
uBlock Origin
NoScript
HTTPS-only mode
Site isolation
Cookie partitioning
Browser sandbox
Extension permissions
Download scanning
Certificate validation
Content Security Policy
Trusted Types
WebAuthn
Private browsing
Remote browser isolation
Disposable browsing
""")

SECURE_COMM = _lines("""
Signal
SimpleX Chat
Element/Matrix
Briar
Session
Jami
Wire
Thunderbird
Proton Mail
Tuta
OpenPGP
S/MIME
OMEMO
MLS
SRTP
WebRTC security
DKIM
SPF
DMARC
MTA-STS
""")
SECURE_COMM_EXTENSIONS = _lines("""
Secure voice calls
Video calls
File transfers
Group messaging
Contact verification
Encryption key management
Message expiration
Phishing warnings
Spam filtering
Configurable metadata retention
""")

MOBILE_APPS = _lines("""
Bitwarden
Signal
Proton VPN
WireGuard
Tailscale
Ente Auth
Cryptomator
Orbot
Microsoft Defender
Aegis Authenticator
KeePassDX
Strongbox
RethinkDNS
NetGuard
PCAPdroid
TrackerControl
Termux
Kali NetHunter
GrapheneOS Auditor
Apple Lockdown Mode
Apple Safety Check
Google Play Protect
Apple Passwords
""")
MOBILE_MECHANISMS = _lines("""
Device locking
Application permissions
Sensor protection
Cellular security
eSIM security
Wi-Fi security
Bluetooth security
NFC security
UWB security
USB security
Mobile storage
Clipboard security
Notification privacy
Screen security
Application isolation
Device recovery
Mobile threat detection
Anti-stalking
Application installation
Mobile payments
Emergency security
Device attestation
""")

IOT_TECH = _lines("""
Eclipse Mosquitto
EMQX
EdgeX Foundry
SROS2
DDS Security
OPC UA Security
OpenPLC
GRASSMARLIN
Claroty
Nozomi Networks
Dragos
FIDO Device Onboard
Matter security
Thread security
Uptane
""")
IOT_MECHANISMS = _lines("""
Smart-home protection
Industrial network segmentation
PLC security
SCADA monitoring
Robot authentication
Drone communication security
Automotive cybersecurity
Medical device security
Embedded firmware validation
Satellite communication protection
Secure device provisioning
Digital twin security
""")

WIRELESS_TECH = _lines("""
Wi-Fi
Bluetooth/BLE
NFC
RFID
Zigbee
Z-Wave
Thread
LoRaWAN
Cellular 4G/5G
UWB
SDR
GNSS
Satellite networks
Kismet
GNU Radio
SigMF
Wireshark
""")
WIRELESS_NOTE = "Radio research must respect spectrum regulations, device ownership and communication privacy."

BLOCKCHAIN_SEC = _lines("""
Slither
Mythril
Echidna
Foundry
Hardhat
OpenZeppelin
Certora
Safe
Hardware wallets
Blockchain explorers
Chain monitoring
Wallet security scanners
""")
BLOCKCHAIN_MECHANISMS = _lines("""
Wallet isolation
Private key protection
Transaction simulation
Transaction approval
Smart contract auditing
Bridge security
Oracle integrity
Decentralised identity
Verifiable credentials
Fraud detection
Phishing protection
Recovery mechanisms
Blockchain node security
""")

AI_SEC_TOOLS = _lines("""
MITRE ATLAS
OWASP GenAI Security Project
Garak
PyRIT
promptfoo
NeMo Guardrails
Llama Guard
Guardrails AI
Presidio
ModelScan
ART
SecML
Open Policy Agent
""")
AI_SEC_MECHANISMS = _lines("""
AISEC-001 Prompt injection detection
AISEC-002 Indirect prompt injection protection
AISEC-003 Tool permission management
AISEC-004 Agent identity verification
AISEC-005 Agent-to-agent authentication
AISEC-006 Model integrity verification
AISEC-007 Model provenance tracking
AISEC-008 Training data provenance
AISEC-009 Training data poisoning detection
AISEC-010 Sensitive data leakage prevention
AISEC-011 Model extraction protection
AISEC-012 Adversarial input assessment
AISEC-013 Model artifact scanning
AISEC-014 Agent memory integrity
AISEC-015 Memory poisoning detection
AISEC-016 RAG document trust verification
AISEC-017 Retrieval access controls
AISEC-018 Secure vector databases
AISEC-019 AI-generated code verification
AISEC-020 Human approval gates
AISEC-021 Autonomous agent sandboxing
AISEC-022 Agent resource budgets
AISEC-023 Agent network restrictions
AISEC-024 Agent filesystem restrictions
AISEC-025 Agent execution monitoring
AISEC-026 Agent emergency stop
AISEC-027 Agent action rollback where feasible
AISEC-028 Agent audit trails
AISEC-029 Agent delegation restrictions
AISEC-030 Multi-agent trust management
AISEC-031 AI security regression testing
AISEC-032 AI provider security management
AISEC-033 AI supply-chain security
AISEC-034 Model signing
AISEC-035 Independent agent verification
AISEC-036 Untrusted output handling
AISEC-037 Tool response integrity
AISEC-038 Agent privilege expiration
AISEC-039 Autonomous security monitoring
AISEC-040 Approved automated incident response
AISEC-041 AI-generated phishing detection
AISEC-042 Deepfake detection
AISEC-043 Synthetic media provenance
AISEC-044 AI impersonation protection
AISEC-045 AI policy enforcement
AISEC-046 AI model version rollback
AISEC-047 Cross-model information isolation
AISEC-048 Secure local inference
AISEC-049 Confidential cloud inference
AISEC-050 AI capability and authority separation
""")
AI_SECURITY_RULE = "AI must never independently grant itself additional permissions, modify its own security authority or disable its independent monitoring systems."

SETTINGS_CATEGORIES = _lines("""
General security
Accounts and identity
Privacy
Application security
Network security
Data protection
Hardware and firmware
Endpoint protection
Updates and recovery
Virtualisation
AI security
Enterprise security
Research mode
Family security
Advanced security
""")

SECURITY_SERVICES = _lines("""
Security policy daemon
Authentication service
Authorisation service
Credential broker
Certificate service
Encryption service
Firewall daemon
VPN service
DNS security service
Endpoint monitoring service
Integrity monitoring service
Malware scanning service
Quarantine service
Update verification service
Patch management service
Device attestation service
Audit service
Log forwarding service
Threat intelligence service
Incident response service
Backup service
Recovery service
Sandbox broker
Permission broker
USB security service
Sensor security service
DLP service
Agent security broker
Compliance service
Security notification service
Time verification service
Secure synchronisation service
Vulnerability service
Security plugin manager
Evidence service
""")

PLUGIN_CATEGORIES = _lines("""
Antivirus engines
YARA rule packs
Sigma rule packs
IDS signatures
Threat intelligence feeds
Vulnerability scanners
Forensic parsers
Cryptographic providers
Authentication providers
Hardware security drivers
VPN providers
DNS providers
Cloud security adapters
Browser security extensions
Compliance policy packs
Security report templates
AI security evaluators
Incident response playbooks
IoT security adapters
Industrial security adapters
Blockchain security adapters
Backup providers
Security education modules
""")
PLUGIN_REQUIREMENTS = _lines("""
Signed manifest
Version information
Declared permissions
Dependency inventory
Publisher identity
Security review status
Isolation policy
Update channel
Revocation mechanism
Uninstall procedure
""")

SECURITY_MODES = _lines("""
Standard mode
Hardened mode
Maximum security mode
Privacy mode
Anonymous networking mode
Offline mode
Cyber research mode
Forensic mode
Enterprise mode
Family mode
Developer mode
Autonomous defence mode
Emergency lockdown mode
Recovery mode
Disposable mode
Air-gapped mode
""")

GOVERNANCE_STANDARDS = _lines("""
NIST CSF 2.0
NIST SP 800-53
NIST SP 800-207
NIST SP 800-218
ISO/IEC 27001
ISO/IEC 27002
ISO/IEC 27017
ISO/IEC 27018
ISO/IEC 27701
ISO 22301
ISO/IEC 42001
CIS Controls
CIS Benchmarks
Cyber Essentials
Cyber Essentials Plus
UK GDPR
EU GDPR
EU Cyber Resilience Act
NIS2
PCI DSS
SOC 2
HIPAA
IEC 62443
ISO/SAE 21434
UNECE R155
UNECE R156
OWASP ASVS
OWASP MASVS
OWASP SAMM
MITRE ATT&CK
MITRE D3FEND
Common Criteria
FIPS 140-3
""")
NIST_CSF_FUNCTIONS = _lines("""
Govern
Identify
Protect
Detect
Respond
Recover
""")

EDUCATION_PLATFORMS = _lines("""
TryHackMe
Hack The Box Academy
PortSwigger Web Security Academy
OverTheWire
picoCTF
CyberDefenders
Blue Team Labs Online
LetsDefend
OWASP Juice Shop
WebGoat
Cyber ranges
Capture the Flag platform
Digital forensic simulator
Incident response simulator
AI security simulator
""")
EDUCATION_MECHANISMS = _lines("""
Interactive lessons
Virtual laboratories
Certifications
Skill assessments
Progress tracking
Defensive exercises
AI tutoring
Professional training pathways
Controlled collaborative research
""")

EMERGING_SECURITY = _lines("""
Post-quantum cryptography
Cryptographic agility
Confidential computing
Memory-safe operating systems
Capability-based hardware
Formally verified microkernels
Formally verified applications
Homomorphic encryption
Secure multiparty computation
Zero-knowledge proofs
Differential privacy
Federated learning security
Quantum key distribution
Quantum random number generation
Privacy-preserving biometrics
Continuous device attestation
Continuous authentication
Moving target defence
Cyber deception networks
Digital twin cybersecurity
Autonomous cyber defence
Self-healing infrastructure
Security knowledge graphs
Neuromorphic security processors
Photonic security computing
Ternary computing security
Decentralised identity
Verifiable credentials
Content provenance
C2PA media authentication
AI-assisted formal verification
Automated vulnerability remediation
Automated security proof generation
Privacy-preserving threat intelligence
Hardware-enforced information flow
Cross-device distributed trust
""")

MISSED_CAPABILITIES = _lines("""
Accessibility security
Printer security
Peripheral security
GPU security
Gaming security
Payment security
E-commerce security
E-learning security
Social media security
Job platform security
Collaboration security
Database security
API security
Webhook security
Time security
Geolocation security
Physical security
Insider threat protection
Supply-chain governance
Licence security
Digital inheritance
Emergency access
Offline security
Cross-device security
Sustainability
Security usability
Security localisation
Legal evidence
Security economics
Security testing
Security observability
Policy conflict detection
Security self-protection
Cryptographic migration
End-of-life management
Secure decommissioning
Accessibility of recovery
Multi-tenant security
Security data portability
Independent assurance
""")

CROSS_DEVICE = _lines("""
Kernel security management | Full* | Limited* | Restricted | - | Full*
Firmware management | Supported* | Restricted | Restricted | - | Host-dependent
Endpoint scanning | Yes | Limited | Restricted | File-level | Yes
Security dashboard | Yes | Yes | Yes | Yes | Yes
Credential vault | Yes | Yes | Yes | Yes | Yes
VPN management | Yes | Yes | Yes | Restricted | Yes
Network monitoring | Yes | Limited | Limited | Remote | Yes
Digital forensics | Yes | Limited | Limited | Remote | Yes
Virtual machines | Yes | Limited | Restricted | Remote/emulated | Yes
Security research labs | Yes | Limited | Remote | Remote | Yes
AI security assistant | Yes | Yes | Yes | Yes | Yes
SOC management | Yes | Yes | Yes | Yes | Yes
Secure messaging | Yes | Yes | Yes | Yes | Yes
Backup management | Yes | Yes | Limited | Remote | Yes
Security education | Yes | Yes | Yes | Yes | Yes
Device management | Yes | Supported | Supported | Remote | Yes
""")
CROSS_DEVICE_NOTE = "Browser apps cannot independently access kernel/firmware/unrestricted hardware; native components or remote execution required."

INTEGRATION_ARCH = _lines("""
Aetherius OS (Native/Hosted/Virtual/Web-PWA)
Aetherius Security Architecture (central policy/security services/protection)
Aetherius ONE (AI security orchestration)
Agent Bridge (secure execution boundary)
Genesis Organism (security reasoning/planning)
Genesis Model (native intelligence/analysis)
Genesis Human (human interaction/assistance)
IDE Workspace (secure engineering environment)
Independent security enforcement (kernel/hypervisor/identity/policy engine/audit/hardware trust)
""")
INTEGRATION_DEVICES = _lines("""
Desktop
Laptop
Tablet
Mobile
Server
Cloud
Browser
Robotics
IoT
""")
INTEGRATION_RULE = "Genesis and Aetherius ONE may assist cybersecurity management, but independent security enforcement remains authoritative over their permissions and actions."

DEVELOPMENT_PHASES = _lines("""
Phase 1 Security architecture, threat modelling and trust boundaries
Phase 2 Hardware, firmware, boot and kernel security
Phase 3 Identity, permissions, encryption and secrets
Phase 4 Virtualisation, sandboxing and Agent Bridge isolation
Phase 5 Network security, firewall, VPN and DNS
Phase 6 Endpoint protection and integrity monitoring
Phase 7 Secure applications and privacy controls
Phase 8 Software supply-chain and development security
Phase 9 Threat intelligence and security operations
Phase 10 Incident response, backup and recovery
Phase 11 Desktop, tablet and mobile integration
Phase 12 Cloud, IoT, robotics and industrial security
Phase 13 AI security and bounded autonomous defence
Phase 14 Cybersecurity research and education
Phase 15 Post-quantum and emerging security technologies
Phase 16 Independent verification, compliance and continuous improvement
""")

RESOURCES = _lines("""
Kali Linux complete tool catalogue
Kali NetHunter
BlackArch tool catalogue
Parrot Security
Qubes OS architecture
GrapheneOS security features
Security Onion
NIST Cybersecurity Framework
MITRE ATT&CK
MITRE D3FEND
MITRE ATLAS
OWASP
OpenSSF
CIS
UK National Cyber Security Centre
CISA
CVE
National Vulnerability Database
Open Quantum Safe
SLSA
Sigstore
""")

# (id, inventory section, architecture layer, namespace, proposed owner, status)
SECTIONS: list[tuple[str, str, str, str, str, str]] = [
    ("CSEC-01", "Cybersecurity operating systems and reference platforms", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("CSEC-02", "Complete cybersecurity architecture stack (15 layers)", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "PROPOSED_EXTENSION"),
    ("CSEC-03", "Hardware-level security (HW-001–030)", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("CSEC-04", "Bootloader, BIOS, UEFI and firmware security", "kernel", "KRN", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("CSEC-05", "Kernel-level cybersecurity", "kernel", "KRN", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("CSEC-06", "Virtualisation, sandboxing and compartmentalisation", "virtualisation_compatibility", "VIRT", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("CSEC-07", "Native cybersecurity applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("CSEC-08", "Antivirus, endpoint detection and malware protection", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("CSEC-09", "Network security applications", "networking_and_distributed_computing", "NET", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("CSEC-10", "Firewalls and gateway security", "networking_and_distributed_computing", "NET", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("CSEC-11", "VPN, privacy and secure networking", "networking_and_distributed_computing", "NET", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("CSEC-12", "Passwords, authentication and identity management", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("CSEC-13", "Encryption and cryptography", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("CSEC-14", "Vulnerability assessment and management", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("CSEC-15", "Authorised penetration testing and security research", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("CSEC-16", "Digital forensics and incident investigation", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("CSEC-17", "Malware analysis and reverse engineering", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("CSEC-18", "Threat intelligence and OSINT", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("CSEC-19", "Security Operations Centre (SOC)", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("CSEC-20", "Incident response and disaster recovery", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("CSEC-21", "Cloud, server and container security", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("CSEC-22", "Software development and supply-chain security", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("CSEC-23", "Browser and internet security", "networking_and_distributed_computing", "NET", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("CSEC-24", "Secure communication applications", "networking_and_distributed_computing", "NET", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("CSEC-25", "Mobile and tablet cybersecurity applications", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("CSEC-26", "IoT, robotics and industrial cybersecurity", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("CSEC-27", "Wireless and radio security", "networking_and_distributed_computing", "NET", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("CSEC-28", "Blockchain, cryptocurrency and Web3 security", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("CSEC-29", "AI and autonomous agent cybersecurity (AISEC-001–050)", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("CSEC-30", "Complete cybersecurity settings and configuration centre", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("CSEC-31", "Cybersecurity services, APIs and background processes", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("CSEC-32", "Cybersecurity plugins and extension architecture", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("CSEC-33", "Security operating modes", "security_privacy_sovereignty", "SEC", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("CSEC-34", "Governance, compliance and security standards", "security_privacy_sovereignty", "GOV", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("CSEC-35", "Cybersecurity education and training", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("CSEC-36", "Advanced and emerging cybersecurity technologies", "development_environment", "QA", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("CSEC-37", "Additional capabilities frequently missed", "security_privacy_sovereignty", "SEC", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("CSEC-38", "Cross-platform and cross-device deployment", "security_privacy_sovereignty", "SEC", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("CSEC-39", "Proposed integration with Aetherius OS and Genesis", "security_privacy_sovereignty", "GOV", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("CSEC-40", "Recommended security development priorities", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("CSEC-41", "Official research and reference repositories", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
]

VALID_STATUS = {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"}


def validate() -> dict[str, Any]:
    problems: list[str] = []
    layers = {lid for lid, _ in LAYERS}
    ids = [s[0] for s in SECTIONS]
    if len(SECTIONS) != 41 or len(set(ids)) != 41:
        problems.append("expected 41 unique cybersecurity sections")
    if len(HW_MECHANISMS) != 30:
        problems.append(f"expected 30 HW mechanisms, got {len(HW_MECHANISMS)}")
    if len(AI_SEC_MECHANISMS) != 50:
        problems.append(f"expected 50 AISEC mechanisms, got {len(AI_SEC_MECHANISMS)}")
    if len(ARCH_STACK) != 15:
        problems.append("expected 15 architecture stack layers")
    if len(NATIVE_APPS) != 37:
        problems.append(f"expected 37 native app proposals, got {len(NATIVE_APPS)}")
    if len(SECURITY_MODES) != 16:
        problems.append(f"expected 16 security modes, got {len(SECURITY_MODES)}")
    if len(DEVELOPMENT_PHASES) != 16:
        problems.append("expected 16 development phases")
    if len(RESOURCES) != 21:
        problems.append(f"expected 21 resources, got {len(RESOURCES)}")
    for name, coll in [("reference platforms", REFERENCE_PLATFORMS), ("architecture stack", ARCH_STACK),
                       ("HW mechanisms", HW_MECHANISMS), ("boot mechanisms", BOOT_MECHANISMS),
                       ("boot references", BOOT_REFERENCES), ("kernel mechanisms", KERNEL_MECHANISMS),
                       ("kernel references", KERNEL_REFERENCES), ("virt tech", VIRT_TECH), ("virt mechanisms", VIRT_MECHANISMS),
                       ("native apps", NATIVE_APPS), ("endpoint tools", ENDPOINT_TOOLS), ("endpoint capabilities", ENDPOINT_CAPABILITIES),
                       ("network tools", NETWORK_TOOLS), ("network mechanisms", NETWORK_MECHANISMS), ("firewall tech", FIREWALL_TECH),
                       ("firewall settings", FIREWALL_SETTINGS), ("VPN/privacy", VPN_PRIVACY), ("privacy mechanisms", PRIVACY_MECHANISMS),
                       ("identity tech", IDENTITY_TECH), ("identity mechanisms", IDENTITY_MECHANISMS),
                       ("encryption tech", ENCRYPTION_TECH), ("crypto mechanisms", CRYPTO_MECHANISMS),
                       ("vuln tools", VULN_TOOLS), ("vuln mechanisms", VULN_MECHANISMS), ("pentest categories", PENTEST_CATEGORIES),
                       ("pentest governance", PENTEST_GOVERNANCE), ("forensics tools", FORENSICS_TOOLS),
                       ("evidence mechanisms", EVIDENCE_MECHANISMS), ("malware tools", MALWARE_TOOLS),
                       ("threat intel", THREAT_INTEL), ("threat intel mechanisms", THREAT_INTEL_MECHANISMS),
                       ("SOC platforms", SOC_PLATFORMS), ("SOC functions", SOC_FUNCTIONS),
                       ("incident response", INCIDENT_RESPONSE), ("backup tools", BACKUP_TOOLS),
                       ("cloud security tools", CLOUD_SEC_TOOLS), ("cloud mechanisms", CLOUD_MECHANISMS),
                       ("dev security tools", DEV_SEC_TOOLS), ("dev security mechanisms", DEV_SEC_MECHANISMS),
                       ("browser security", BROWSER_SEC), ("secure comm", SECURE_COMM), ("secure comm extensions", SECURE_COMM_EXTENSIONS),
                       ("mobile apps", MOBILE_APPS), ("mobile mechanisms", MOBILE_MECHANISMS), ("IoT tech", IOT_TECH),
                       ("IoT mechanisms", IOT_MECHANISMS), ("wireless tech", WIRELESS_TECH), ("blockchain tech", BLOCKCHAIN_SEC),
                       ("blockchain mechanisms", BLOCKCHAIN_MECHANISMS), ("AI security tools", AI_SEC_TOOLS),
                       ("AI security mechanisms", AI_SEC_MECHANISMS), ("settings categories", SETTINGS_CATEGORIES),
                       ("security services", SECURITY_SERVICES), ("plugin categories", PLUGIN_CATEGORIES),
                       ("plugin requirements", PLUGIN_REQUIREMENTS), ("security modes", SECURITY_MODES),
                       ("governance standards", GOVERNANCE_STANDARDS), ("NIST CSF functions", NIST_CSF_FUNCTIONS),
                       ("education platforms", EDUCATION_PLATFORMS), ("education mechanisms", EDUCATION_MECHANISMS),
                       ("emerging security", EMERGING_SECURITY), ("missed capabilities", MISSED_CAPABILITIES),
                       ("cross-device", CROSS_DEVICE), ("integration architecture", INTEGRATION_ARCH),
                       ("integration devices", INTEGRATION_DEVICES), ("development phases", DEVELOPMENT_PHASES),
                       ("resources", RESOURCES)]:
        if not coll:
            problems.append(f"empty {name}")
    for idx, line in enumerate(HW_MECHANISMS, 1):
        if not line.startswith(f"HW-{idx:03d} "):
            problems.append(f"bad HW ordering at {idx}")
    for idx, line in enumerate(AI_SEC_MECHANISMS, 1):
        if not line.startswith(f"AISEC-{idx:03d} "):
            problems.append(f"bad AISEC ordering at {idx}")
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
    return {"sections": len(SECTIONS), "reference_platforms": len(REFERENCE_PLATFORMS), "arch_stack": len(ARCH_STACK),
            "hw_mechanisms": len(HW_MECHANISMS), "boot_mechanisms": len(BOOT_MECHANISMS),
            "kernel_mechanisms": len(KERNEL_MECHANISMS), "virt_tech": len(VIRT_TECH),
            "virt_mechanisms": len(VIRT_MECHANISMS), "native_apps": len(NATIVE_APPS),
            "endpoint_tools": len(ENDPOINT_TOOLS), "endpoint_capabilities": len(ENDPOINT_CAPABILITIES),
            "network_tools": len(NETWORK_TOOLS), "network_mechanisms": len(NETWORK_MECHANISMS),
            "firewall_tech": len(FIREWALL_TECH), "firewall_settings": len(FIREWALL_SETTINGS),
            "vpn_privacy": len(VPN_PRIVACY), "privacy_mechanisms": len(PRIVACY_MECHANISMS),
            "identity_tech": len(IDENTITY_TECH), "identity_mechanisms": len(IDENTITY_MECHANISMS),
            "encryption_tech": len(ENCRYPTION_TECH), "crypto_mechanisms": len(CRYPTO_MECHANISMS),
            "vuln_tools": len(VULN_TOOLS), "vuln_mechanisms": len(VULN_MECHANISMS),
            "pentest_categories": len(PENTEST_CATEGORIES), "pentest_governance": len(PENTEST_GOVERNANCE),
            "forensics_tools": len(FORENSICS_TOOLS), "evidence_mechanisms": len(EVIDENCE_MECHANISMS),
            "malware_tools": len(MALWARE_TOOLS), "threat_intel": len(THREAT_INTEL),
            "threat_intel_mechanisms": len(THREAT_INTEL_MECHANISMS), "soc_platforms": len(SOC_PLATFORMS),
            "soc_functions": len(SOC_FUNCTIONS), "incident_response": len(INCIDENT_RESPONSE),
            "backup_tools": len(BACKUP_TOOLS), "cloud_sec_tools": len(CLOUD_SEC_TOOLS),
            "cloud_mechanisms": len(CLOUD_MECHANISMS), "dev_sec_tools": len(DEV_SEC_TOOLS),
            "dev_sec_mechanisms": len(DEV_SEC_MECHANISMS), "browser_sec": len(BROWSER_SEC),
            "secure_comm": len(SECURE_COMM), "secure_comm_extensions": len(SECURE_COMM_EXTENSIONS),
            "mobile_apps": len(MOBILE_APPS), "mobile_mechanisms": len(MOBILE_MECHANISMS),
            "iot_tech": len(IOT_TECH), "iot_mechanisms": len(IOT_MECHANISMS),
            "wireless_tech": len(WIRELESS_TECH), "blockchain_sec": len(BLOCKCHAIN_SEC),
            "blockchain_mechanisms": len(BLOCKCHAIN_MECHANISMS), "ai_sec_tools": len(AI_SEC_TOOLS),
            "ai_sec_mechanisms": len(AI_SEC_MECHANISMS), "settings_categories": len(SETTINGS_CATEGORIES),
            "security_services": len(SECURITY_SERVICES), "plugin_categories": len(PLUGIN_CATEGORIES),
            "plugin_requirements": len(PLUGIN_REQUIREMENTS), "security_modes": len(SECURITY_MODES),
            "governance_standards": len(GOVERNANCE_STANDARDS), "nist_csf_functions": len(NIST_CSF_FUNCTIONS),
            "education_platforms": len(EDUCATION_PLATFORMS), "education_mechanisms": len(EDUCATION_MECHANISMS),
            "emerging_security": len(EMERGING_SECURITY), "missed_capabilities": len(MISSED_CAPABILITIES),
            "cross_device": len(CROSS_DEVICE), "integration_architecture": len(INTEGRATION_ARCH),
            "integration_devices": len(INTEGRATION_DEVICES), "development_phases": len(DEVELOPMENT_PHASES),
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
        "note": "Reference inventory crosswalk only; not a security certification, tool parity or implementation claim.",
    }


def render_markdown() -> str:
    v = validate()
    md = ["# Cybersecurity operating-system reference baseline — Aetherius OS crosswalk", "",
          "**Status:** owner-supplied cybersecurity architecture inventory mapped to Aetherius architecture. **No security certification, tool parity, audit or implementation completion is claimed.**", "",
          f"Sections: {v['sections']} · Reference platforms: {v['reference_platforms']} · Architecture stack: {v['arch_stack']} · HW mechanisms: {v['hw_mechanisms']} · AI security mechanisms: {v['ai_sec_mechanisms']} · Native app proposals: {v['native_apps']} · Security modes: {v['security_modes']} · Development phases: {v['development_phases']}", "",
          "## Section crosswalk", "", "| Ref ID | Cybersecurity inventory section | Architecture layer | Namespace | Proposed owner | Status |", "|---|---|---|---|---|---|"]
    for row in catalog():
        md.append(f"| {row['id']} | {row['section']} | `{row['architecture_layer']}` | `{row['namespace']}` | {row['proposed_owner']} | {row['status']} |")
    md += ["", "## Reference inventory families", "",
           f"- Reference platforms: {len(REFERENCE_PLATFORMS)}; architecture stack layers: {len(ARCH_STACK)}; HW mechanisms: {len(HW_MECHANISMS)}; boot mechanisms: {len(BOOT_MECHANISMS)}",
           f"- Kernel mechanisms: {len(KERNEL_MECHANISMS)}; virtualisation tools: {len(VIRT_TECH)} + {len(VIRT_MECHANISMS)} isolation mechanisms; native cybersecurity app proposals: {len(NATIVE_APPS)}",
           f"- Endpoint tools: {len(ENDPOINT_TOOLS)}; endpoint capabilities: {len(ENDPOINT_CAPABILITIES)}; network tools: {len(NETWORK_TOOLS)}; network mechanisms: {len(NETWORK_MECHANISMS)}",
           f"- Firewall technologies: {len(FIREWALL_TECH)}; firewall settings: {len(FIREWALL_SETTINGS)}; VPN/privacy tools: {len(VPN_PRIVACY)}; privacy mechanisms: {len(PRIVACY_MECHANISMS)}",
           f"- Identity tools: {len(IDENTITY_TECH)}; identity mechanisms: {len(IDENTITY_MECHANISMS)}; encryption tools: {len(ENCRYPTION_TECH)}; cryptographic mechanisms: {len(CRYPTO_MECHANISMS)}",
           f"- Vulnerability tools: {len(VULN_TOOLS)}; vulnerability mechanisms: {len(VULN_MECHANISMS)}; pentest categories: {len(PENTEST_CATEGORIES)}; pentest governance: {len(PENTEST_GOVERNANCE)}",
           f"- Forensics tools: {len(FORENSICS_TOOLS)}; evidence mechanisms: {len(EVIDENCE_MECHANISMS)}; malware tools: {len(MALWARE_TOOLS)}; threat intelligence sources: {len(THREAT_INTEL)}",
           f"- Threat-intel mechanisms: {len(THREAT_INTEL_MECHANISMS)}; SOC platforms: {len(SOC_PLATFORMS)}; SOC functions: {len(SOC_FUNCTIONS)}; incident response functions: {len(INCIDENT_RESPONSE)}; backup tools: {len(BACKUP_TOOLS)}",
           f"- Cloud security tools: {len(CLOUD_SEC_TOOLS)}; cloud mechanisms: {len(CLOUD_MECHANISMS)}; DevSecOps tools: {len(DEV_SEC_TOOLS)}; dev-security mechanisms: {len(DEV_SEC_MECHANISMS)}",
           f"- Browser security entries: {len(BROWSER_SEC)}; secure communications: {len(SECURE_COMM)} + {len(SECURE_COMM_EXTENSIONS)} capability extensions",
           f"- Mobile apps: {len(MOBILE_APPS)}; mobile mechanisms: {len(MOBILE_MECHANISMS)}; IoT tools: {len(IOT_TECH)}; IoT mechanisms: {len(IOT_MECHANISMS)}",
           f"- Wireless entries: {len(WIRELESS_TECH)}; blockchain security tools: {len(BLOCKCHAIN_SEC)}; blockchain mechanisms: {len(BLOCKCHAIN_MECHANISMS)}",
           f"- AI security tools: {len(AI_SEC_TOOLS)}; AISEC mechanisms: {len(AI_SEC_MECHANISMS)}; settings categories: {len(SETTINGS_CATEGORIES)}; security services: {len(SECURITY_SERVICES)}",
           f"- Plugin categories: {len(PLUGIN_CATEGORIES)}; plugin requirements: {len(PLUGIN_REQUIREMENTS)}; security modes: {len(SECURITY_MODES)}; governance standards: {len(GOVERNANCE_STANDARDS)}",
           f"- Education platforms: {len(EDUCATION_PLATFORMS)}; education mechanisms: {len(EDUCATION_MECHANISMS)}; emerging security entries: {len(EMERGING_SECURITY)}; missed-capability domains: {len(MISSED_CAPABILITIES)}",
           f"- Cross-device rows: {len(CROSS_DEVICE)}; integration architecture entries: {len(INTEGRATION_ARCH)}; device classes: {len(INTEGRATION_DEVICES)}; development phases: {len(DEVELOPMENT_PHASES)}; resources: {len(RESOURCES)}", "",
           "## Key limitation notes", "",
           f"- Native apps: {NATIVE_APPS_NOTE}", f"- Cryptography: {CRYPTO_NOTE}",
           f"- Malware analysis: {MALWARE_LAB_NOTE}", f"- Threat intelligence: {THREAT_INTEL_NOTE}",
           f"- AI security rule: {AI_SECURITY_RULE}", f"- Cross-device: {CROSS_DEVICE_NOTE}",
           f"- Integration authority: {INTEGRATION_RULE}", f"- Wireless: {WIRELESS_NOTE}", "",
           "## Reference cybersecurity platforms", "", ", ".join(REFERENCE_PLATFORMS), "",
           "## Hardware-level security mechanisms", "", *[f"- {x}" for x in HW_MECHANISMS], "",
           "## Proposed native cybersecurity applications", "", *[f"- {x}" for x in NATIVE_APPS], "",
           "## Security architecture stack", "", *[f"- {x}" for x in ARCH_STACK], "",
           "## Security modes", "", ", ".join(SECURITY_MODES), "",
           "## AISEC-001–050 AI security mechanisms", "", *[f"- {x}" for x in AI_SEC_MECHANISMS], "",
           "## Governance and compliance standards", "", ", ".join(GOVERNANCE_STANDARDS), "",
           "## NIST CSF 2.0 functions", "", ", ".join(NIST_CSF_FUNCTIONS), "",
           "## Recommended development phases", "", *[f"- {x}" for x in DEVELOPMENT_PHASES], "",
           "## Proposed integration architecture", "", *[f"- {x}" for x in INTEGRATION_ARCH], "",
           "Device classes: " + ", ".join(INTEGRATION_DEVICES), "",
           "## Explicit limitations", "",
           "- This is a broad architectural reference baseline, not an enumeration of every cybersecurity package, certification or current product release.",
           "- Availability, licensing, maintenance status and platform compatibility change; entry names are research references unless explicitly implemented.",
           "- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (governance/security tooling, protocol/AI registry, communication/mesh sim, agent approval/automation sim) — not security OS parity.",
           "- Native Aetherius security apps, AISEC mechanisms, security modes, plugins and security services are proposed architecture, not existing functionality.",
           "- Safety-critical industrial/automotive/medical security requires specialised certification and independent safety controls beyond this inventory.",
           "- Model/security claims are not independently verified here; no licence, compliance or penetration-testing authorisation is granted.",
           "- AI assistance cannot grant itself permissions or disable independent enforcement; independent security layer remains authoritative.",
           "- All 41 sections remain L0 reference items until implemented/tested/independently verified; L0 seeding blocks release; 620/620 registry unchanged."]
    return "\n".join(md) + "\n"


__all__ = [name for name in globals() if name.isupper()] + ["validate", "catalog", "gap_summary", "render_markdown"]
