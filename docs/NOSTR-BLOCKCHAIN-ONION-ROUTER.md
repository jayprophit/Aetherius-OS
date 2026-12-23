# Nostr, Blockchain & Onion Router — implementation and connection status

**Date:** 2026-12-23 · **Module:** `tools/estate_protocols.py` · **Tests:** `tests/test_estate_protocols.py` (**4 passed**)

## What is implemented and tested (real local crypto/ledger)

1. **Internal evidence ledger (BCH-1)** — `EvidenceLedger` append-only hash chain with seq/prev_hash/hash, JSON export, load-time integrity check, tamper detection. No blockchain node, wallet or token required. Replaces need for chain writes for default evidence.
2. **Nostr NIP-01 event id + BIP340 Schnorr signatures** — pure-stdlib secp256k1/BIP340 sign/verify plus NIP-01 event id serialization and event signing/verification. Tampered content fails verification.
3. **Read-only live chain data** — Bitcoin tip height and Ethereum block height fetched from public endpoints by `tools/estate_activation.py --live`; no private keys, no signing, no transactions.
4. **Nostr live relay metadata (NIP-11)** — `relay.damus.io` returned HTTP 200 with relay info (strfry 1.1.0-158); no event published and no key stored.
5. **Simulated onion router** — deterministic 3-hop wrapping/peeling, hop-limit rejection, integrity digest; explicitly marked `SIM_ONLY` and **not** Tor/Arti encryption.

## Boundaries / not done live (honest)

- **No wallet, seed phrase, nsec or private key** is created/stored/logged in repos, prompts or logs; runtime keys belong in Keychain/Secure Enclave with owner approval.
- **No Nostr publishing, relay join or DM transport**; NIP-01/BIP340 sign/verify is ready, but WebSocket relay pool and NIP-44 DMs remain owner-approved work.
- **No blockchain writes/mainnet/testnet transactions/contracts**; read-only public height probes only. Smart-contract adapters remain practice/testnet-only and owner-gated.
- **No live Tor/onion connection**; Tor/Arti binary is unavailable on the iPad and no network control bypass is attempted. The onion router is a local simulation with an adapter slot for Arti later.
- **Libraries are library-level implementations, not a running HTTP daemon**; ports 8473/8474/8475 are reserved loopback slots in `registry/estate-services.json`, and live probing shows 0 listening on iPad until owner stack runs them.

## Security and cyber checks

- 0 credential-shaped hits across 126 staged files (loaded Aetherius-OS `scan_for_secrets.py` patterns).
- Protocol module stores no keys; no eval/exec/network writes; tests cover tampering and replay/dedupe-adjacent integrity.
- Agent-Bridge remains the authority for any future `nostr_publish` / `chain_write` / `sign_request` tool.
- All service/protocol ports are loopback-only; public exposure requires owner-approved reverse proxy + TLS/auth.
- See `docs/SECURITY-ACTIVATION-AUDIT.md` and `SECURITY.md`.
