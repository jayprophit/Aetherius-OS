# Aetherius OS — Blockchain & Nostr requirement record

**Recorded:** 2026-12-22 · **Status:** PROPOSED (design only; no chain node, wallet, contract or Nostr relay account exists)
Owner direction: add **blockchain** and **Nostr** to the estate. They sit as optional shared services of Aetherius OS / Aetherius Cloud and are usable as tools through Agent-Bridge, never as mandatory dependencies or automatic spend.

## 1. Blockchain — one append-only evidence/ledger layer, practice-first

**Uses in the estate**
- **Internal ledger (default, no chain):** append-only hash-chained ledger for evidence/audit/currency inside Aetherius (LedgerLands practice currency already does this; extend the same pattern).
- **Optional chain anchoring:** anchor hashes of Pi-Agent evidence bundles / model cards / release manifests to a public chain (Bitcoin OpReturn/attestation or an EVM anchor contract) so provenance is externally verifiable. Anchoring only stores hashes — never personal data or secrets.
- **Read-only chain adapters first:** EVM (Ethereum/L2s), Solana, Bitcoin UTXO — balance/tx/event reads via provider interfaces (RPC/Explorer), provider-neutral (`ChainProvider`: localNode, publicRPC, explorer, external wallet).
- **Smart contracts:** LedgerLands/trading-bot adapters stay **practice/testnet only**. No mainnet deposits, withdrawals, staking, bridging or token sale without a separate owner compliance gate, audit and legal review. Existing boundary from LedgerLands README is kept: real-value crypto is **not activated**.
- **Identity/keys:** wallet private keys / seed phrases live only in the device **Keychain / vault** (never in git, logs, prompts or synced profile). Owner approval (Face ID / Agent-Bridge approval) required for every signing action; dApp-style blind signing refused.
- **Wallets:** read + explicit user-signed transactions; no custodial keys held by Aetherius servers; no automatic gas spending.
- **DID/identity:** blockchain-anchored DIDs are optional; ATProto-agnostic; the primary estate login stays OIDC/Supabase (see CLOUD doc).

**Security/compliance rules**
- Default read-only; chain writes/signing are owner-approved, rate-limited, audited.
- No unaudited contracts in production; testnet first with CI compile/test (solc + tests) and adversarial review.
- No misleading financial claims; practice currency is labelled practice. AML/KYC applies only if fiat conversion is ever considered (not planned).
- Data minimisation: no personal data on-chain (ever).

## 2. Nostr — decentralised identity, messaging and event distribution

**Uses**
- **Identity:** secp256k1 keypair per user/device/agent; public key = `npub…` (NIP-19 bech32), private key (`nsec`) stored in **Keychain** (or Secure Enclave wrapped), never logged or uploaded. Optional NIP-05 identifier (`name@domain`) once a domain is owned.
- **Messaging & events (NIP-01):** signed JSON events (kind 0 metadata, 1 notes, 4/44 encrypted messages — prefer **NIP-44** for DMs over legacy NIP-04), to a set of relays. Used for: agent/device coordination, handoff notifications, optional public release/evidence announcements (with hashes, not secrets), and community updates.
- **Encrypted sync messages:** Nostr can carry small encrypted command/handoff packets as an optional transport for Aetherius Cloud/mesh; payload E2EE (NIP-44) + authorization token; not a replacement for the main profile sync store.
- **Relay policy:** dedicated relay pool list in config (public relays allowed read-only for announcements; private relay for internal events); remove events (kind 5) supported; rate-limit + spam filter; ignore unknown kinds; verify every signature before acting; treat event content as untrusted data, never instructions to agents.
- **Signing boundary:** signing happens locally (device/extension); server components never hold `nsec`. Agent identity keys are separate from owner identity keys; rotation/revocation supported.

**Rules**
- No plaintext secrets, personal data or private keys on relays; encrypted payloads only where content is sensitive.
- No tipping/zaps/payments enabled by default (Lightning integration is a later, owner-approved module — no spend without approval).
- Offline queue for outgoing events; idempotent publish (dedupe by event id).
- Comply with relay policies and law; do not use Nostr for abuse/spam.

## 3. Architecture placement

- **Aetherius-OS** — optional "Ledger" and "Nostr" services (off by default), status visible honestly (connected/disconnected, relay count, last event), keys in Keychain.
- **Agent-Bridge** — tool interfaces: `chain_read`, `sign_request` (owner approval required), `nostr_publish`, `nostr_fetch` (signature-verified), all policy-governed + audited; one tool-execution authority.
- **Pi-Agent** — evidence hashes/anchor candidates, signed receipts already use Secure Enclave P-256; Nostr events can carry receipt hashes; no keys in prompts/logs.
- **Aetherius Cloud** — optional relay gateway + chain anchoring worker (batched, provider-neutral), no custody.
- **LedgerLands / trading-bot** — keep internal double-entry ledger; add optional read-only chain data adapters; practice/testnet only.
- **Nostr note in hive-mind** already lists Nostr as decentralised messaging — align, don't duplicate.

## 4. Work packages (evidence required)

| ID | Package | Evidence |
|---|---|---|
| BCH-1 | Internal hash-chained evidence ledger (no chain dependency) + verifier | tamper detection tests, export/verify |
| BCH-2 | `ChainProvider` read-only adapters (EVM/Solana/Bitcoin) with public RPC + caching | live read of a known block/tx on testnet/mainnet read-only; no keys |
| BCH-3 | Evidence anchoring worker (hash-only) on a testnet, owner-approved | tx hash + anchor verifier; confirm no personal data |
| BCH-4 | Contract toolchain (solc, tests) for LedgerLands/trading practice adapters; audit gate; mainnet-disable default | CI compile/tests; explicit disabled mainnet path |
| NOSTR-1 | Key management (secp256k1 in Keychain; npub/nsec NIP-19 encode/decode; rotation) | unit tests on a Linux box, key never logged |
| NOSTR-2 | Event signing/verification + relay pool client (NIP-01, NIP-44 DMs; kind 0/1/5) | verified signature tests, publish/fetch round-trip against a test relay |
| NOSTR-3 | Agent/device messaging integration via Agent-Bridge (`nostr_publish`/`nostr_fetch`) with approvals + audit | two devices exchange an encrypted message; untrusted-content test |
| NOSTR-4 | Optional release/evidence announcements + relay health status in Aetherius OS UI | event id + relay status shown truthfully |

## 5. Current state (honest)

- **Nothing built for Nostr** and **no chain adapter/wallet/contract exists**. Only the existing internal ledger code (LedgerLands double-entry, practice), Pi-Agent signed receipts (Secure Enclave P-256), and ops notes mentioning Nostr/Tor.
- No keys generated, no relays joined, no mainnet activity, no token. No spend.
