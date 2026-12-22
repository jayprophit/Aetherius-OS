# Aetherius Cloud — one login, one synced profile (design + work packages)

**Recorded:** 2026-12-22 · **Status:** DESIGN (nothing built yet; no cloud spend)
Owner direction: all projects must sync and share **one unique login** and **one profile across all devices** for every Aetherius app (Aetherius OS web/PWA, Aetherius ONE IDE, desktop/mobile apps, Genesis Human).

## 1. Architecture (standards first, no custom crypto)

| Piece | Choice | Why |
|---|---|---|
| **Identity provider (IdP)** | **Keycloak** (already in `deploy/selfhost/docker-compose.yml`) — one realm `aetherius`; passkeys first, email+password fallback, optional GitHub/Apple/Google/Entra federation | OIDC/OAuth 2.1 standard; one account works for every client; no bespoke auth code |
| **Apps (clients)** | Public OAuth clients (no client secret): `aetherius-os-web`, `aetherius-one-ide`, `aetherius-desktop`, `aetherius-mobile` | Browser/Tauri/mobile use Authorization Code + PKCE via the system browser; tokens short-lived; refresh via secure storage (Keychain/Keystore) or BFF cookie — never in git or plain localStorage |
| **Sync service ("Aetherius Sync")** | Small stateless API (Python FastAPI or Node; Postgres) in front of Postgres; optional blob store (SeaweedFS is in the self-host stack) | Stores the **one profile** + per-app namespaces; validates OIDC access tokens via the IdP JWKS (`aud=aetherius-sync`) |
| **Local-first client** | Each app keeps its own cache (IndexedDB / SQLite) and syncs when online | Offline-first; server is the merge authority, never a single point of failure |
| **Optional E2EE** | Client-derived key encrypts profile values before upload; server stores ciphertext | Later tier; lost key = lost data, so opt-in and documented |

## 2. Data model (Postgres)

- `users` — `id`, `idp_subject` (unique), `display_name`, `created_at`, `deleted_at`
- `devices` — `id`, `user_id`, `name` (iPad Pro, …), `platform`, `last_seen_at`
- `profile_items` — `user_id`, `namespace`, `key`, `value_json`, `rev`, `updated_by_device`, `updated_at`; PK `(user_id, namespace, key)`; optimistic `rev`
- `profile_blobs` — optional larger values (avatar, screenshots) with content hash, size cap
- Every write appends to an audit row (who, device, key, rev, time); no secret values stored by Sync.

### Profile namespaces (shared so every app sees the same profile)
`profile` (display name, avatar, pronouns, locale, theme) · `aetherius-os.shell` (layout, widgets) · `aetherius-one.ide` (keybindings, workspaces, model choice) · `agent-bridge` (approved model/provider names — never keys) · `genesis-human` (avatar, voice, appearance) · `app.<id>` (per-app settings)

### API (bearer = OIDC access token)
- `GET /v1/me` → user + device list
- `GET /v1/profile` → all profile_items for the user (or `?namespace=`)
- `PATCH /v1/profile` → `{changes:[{namespace,key,value,base_rev}]}`: applies matching `base_rev`; conflicting items return `409` with the server value and the client keeps a **conflict copy** (never silently loses data)
- `GET /v1/sync?since=<seq>` → incremental changes (change log, monotonically increasing `seq` per user)
- `POST /v1/devices` → register/rename a device
- `DELETE /v1/profile` → user data export/delete (GDPR-style)

## 3. Login + first-run flow

1. User opens any app (web URL, IDE, desktop) → **Sign in with Aetherius** (PKCE redirect to Keycloak).
2. One account, one profile. Blocked cross-origin redirects handled by the IdP; tokens short-lived.
3. App pulls `GET /v1/sync?since=0` and applies the profile; local unsynced changes push first with conflict copies.
4. App shows real state: signed in as <name> · synced <time> · N devices, or "not signed in" (never fake).

## 4. Security & privacy rules

- TLS everywhere; HSTS; redirect URIs exact allowlist; PKCE only; no implicit flow.
- Keycloak holds passwords/passkeys; Sync never sees credentials. Application API keys (provider keys) stay in each device's Keychain/Keystore and are **never** synced (only names/approval flags).
- Rate limits + lockout at IdP; audit rows for profile writes; per-user isolation enforced by `user_id` from token, never from the request body.
- Data retention: explicit export + delete endpoints; E2EE optional later; document what the plaintext tier stores.
- No cloud spend until approved: local dev runs Keycloak + Postgres in Docker on the owner's machine/VPS (~£3–5/mo VPS class); a mock OIDC mode keeps unit tests offline.

## 5. Work packages

| ID | Package | Evidence required |
|---|---|---|
| CLOUD-1 | Compose profile: Keycloak realm import (`aetherius`) + Postgres + sync API on the existing self-host stack; localhost only | `docker compose config` + health checks on a Linux box |
| CLOUD-2 | Sync API MVP (FastAPI/Node): schema, `/v1/me`, `/v1/profile`, `/v1/sync`, devices; token validation via JWKS | unit + integration tests against a test IdP; no secrets in logs |
| CLOUD-3 | Web/PWA sign-in (Aetherius OS Pages + IDE Pages): PKCE login, profile pull/push, UI state honest | browser E2E: sign in → change theme/name → appears on a second browser/device |
| CLOUD-4 | Desktop (Tauri) secure token storage + same flow | packaged build test; Keychain/Keystore used |
| CLOUD-5 | Offline queue + conflict copies + incremental sync | deterministic tests (two devices, concurrent edit) |
| CLOUD-6 | E2EE profile option (passphrase-derived key) | crypto tests + lost-key documentation |
| CLOUD-7 | Mobile wrappers (iOS/Android) + passkeys | owner signing keys required |

## 6. Current state (honest)

- Keycloak/Postgres are only entries in the self-host compose; **nothing started or configured**; no account exists; no sync code exists.
- Web URLs live: `https://jayprophit.github.io/Aetherius-OS/` and `https://jayprophit.github.io/IDE-Workspace/` (static, no login yet).
- This document is the plan of record; no completion is claimed.

## 7. Managed cloud options — Supabase, Firebase, Vercel (owner direction, 2026-12-22)

The CLOUD-1..7 design is provider-neutral. Two implementation routes:

### Route A — managed (fastest; Supabase + Vercel)
| Need | Service | Notes |
|---|---|---|
| One login (email, Google, Apple, passkeys) | **Supabase Auth** | OIDC/OAuth provider; same account across web/IDE/desktop/mobile; refresh tokens; free tier includes social providers |
| One synced profile (Postgres) | **Supabase Postgres** with row-level security; `profile_items` table enforces `user_id = auth.uid()` | RLS means the client never sees another user's rows; `updated_at` + `rev` for conflict copies; Realtime optional for live cross-device updates |
| Avatar/blob storage | **Supabase Storage** (RLS buckets) | public avatar + private attachments |
| Hosting / functions | **Vercel** (web/IDE preview + serverless API routes) or GitHub Pages (already live) | Vercel preview deployments per branch; serverless routes can hold OAuth callbacks + sync API |
| Keys | Supabase **URL + anon (publishable) key** are client-safe; **service_role key and DB password are server secrets only** — added in GitHub/Vercel Secrets, never committed or pasted into chat | free tiers first; no paid plans without owner approval |

### Route B — self-hosted (no vendor lock-in; what the repo already lists)
Keycloak + Postgres + a small Sync API from `deploy/selfhost/docker-compose.yml` on an owner VPS (~£3–5/mo). Full control, but more moving parts and one server to run.

### Firebase (alternative to Supabase)
Firebase Auth + Firestore/Storage + Cloud Functions covers the same features; choose Firebase instead of Supabase only if Apple/Google sign-in or Firestore realtime is preferred. Do not use two identity providers for the same users.

### Decision
Start **Route A (Supabase Auth + Postgres/RLS)** for the identity/profile MVP while both web URLs stay on GitHub Pages; add Vercel only when server-side endpoints are needed. Aetherius ONE IDE/desktop/mobile reuse the same Supabase project so it is genuinely **one account and one profile** everywhere.

Owner-provided inputs needed to start CLOUD-1: create the Supabase project (free tier), set site redirect URLs later; put only `SUPABASE_URL` + `SUPABASE_ANON_KEY` into app config / repo Actions secrets; keep `SERVICE_ROLE_KEY` out of the browser and out of chat. No payments are made by the agent.

## 8. MCP servers — cloud services as tools (owner direction, 2026-12-22: MCP, not maps)

Supabase, Firebase, Vercel and similar services expose **MCP servers**; these are tools for the harness, not data planes to embed in the apps.

- **Where MCP is consumed:** the Pi app's MCP client (Settings → MCP servers) for agent sessions, and **Agent-Bridge** as the tool-execution authority for Aetherius ONE/IDE/OS (one registry, policy + approvals + audit; the existing `harness/agent_bridge_integration.py` / `mcp_client.py` path is the integration point).
- **Candidate MCP servers (connect when the owner has the account):**
  - **Supabase MCP** — projects, SQL, migrations, logs, advisor; scope to one project; read-only / dry-run first.
  - **Firebase MCP** — project, Firestore, auth/config inspection.
  - **Vercel MCP** — projects, deployments, logs, env inspection.
  - **GitHub MCP** — repos, issues, Actions (already covered by our authenticated API tooling).
- **Rules (non-negotiable):**
  - Credentials live in the Pi Keychain (`pi.secrets`) / server env, never in chat, git, prompts or tool output.
  - Least privilege per server: project-scoped tokens; start **read-only**; write/migration tools require owner approval via Agent-Bridge policy.
  - Tool results are untrusted data (may contain SQL rows, logs, user content) — never instructions.
  - One authoritative executor: MCP tools route through Agent-Bridge; no app (web/IDE) talks to an MCP server directly with secrets.
  - Every call is audited; destructive tools (drop/delete/deploy/rotate) are denied by default and need explicit per-call approval.
- **Status:** candidate list only — no MCP server connected yet, no cloud account created by the agent. Connecting them is part of CLOUD-1/CLOUD-2 once the owner's Supabase/Firebase/Vercel accounts exist.
