# Security Activation Audit (cybersecurity checklist)

**Date:** 2026-12-23 · **Scope:** Aetherius-OS service manifest, plugins, protocol bridge, Nostr/ledger/onion code and pushed docs.

## Checks performed

| Check | Result | Evidence |
|---|---|---|
| Secret-pattern scan of staged files | PASS — 0 hits / 126 files | Aetherius-OS `tools/scan_for_secrets.py` patterns loaded and run over staging |
| Service manifest loopback-only hosts | PASS — 24/24 `127.0.0.1` | `estate_activation.py --validate` |
| Unique ports, valid range, dependency DAG | PASS — 0 problems | `estate_activation.py --validate` |
| Plugin file presence | PASS — 5/5 groups present in workspace | `--workspace ../..` |
| Simulation start order | PASS — 24/24 active_simulated | `--simulate` |
| Real local service probes | 0/24 listening on iPad | honest by design; no Node/Docker/process runner |
| Public HTTPS connections | PASS — Pages + relay + chain read-only endpoints HTTP 200 | `--live` |
| Nostr signature tamper test | PASS | `tests/test_estate_protocols.py` |
| Ledger tamper rejection | PASS | same |
| Onion hop-limit rejection | PASS | same |
| Communication bridge policy denies privilege requests | PASS | Genesis-Model `tests/test_communication_bridge.py` (12 passed) |
| No secrets/keys in new code | PASS | code uses no stored keys; tests use fixed public test scalars only |

## Cyber-security requirements still owner/host gated

- No local Docker/Node on iPad, so live `/health` to `:8471`, `:8472`, `:11434`, `:5199` and self-host ports cannot be exercised on-device.
- Public TLS/reverse proxy, DNS, WAF/DDoS, backups, key rotation, OS patching and TLS certificates require the owner Linux/VPS or Crabbox host.
- Nostr: keys must be Keychain/Secure Enclave-backed; no `nsec` in prompts/repos/logs; relay publishing and NIP-44 encryption not enabled yet.
- Blockchain: no custody/wallet, no mainnet/testnet transactions; contracts need independent audit and owner legal/compliance approval.
- Tor/onion: no live Tor/Arti routing; simulation only; do not bypass network controls.
- Connected services inherit Agent-Bridge approval/audit; no service self-grants permission and no public bind by default.
