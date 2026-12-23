# Service, Plugin & Port Activation Map

**Date:** 2026-12-23 · **Machine-readable:** `registry/estate-services.json`
**Validator/simulator/live prober:** `tools/estate_activation.py`

## Honest status statement

- **24 services** are registered with explicit loopback hosts, ports, health paths, dependencies and security notes.
- **All 24 pass offline validation and deterministic start-order simulation** (`24/24 active_simulated`) — this is a planning simulation, not process execution.
- **All 5 plugin groups validate against the workspace** (1 Aetherius graphify plugin, 8 Pi-Agent extensions, 3 Pi-Agent skills, 17 Agent-Bridge tool modules, 11 Agent-Bridge provider adapters).
- **On the iPad, 0/24 local service ports are listening** because there is no Node/npm, Docker or process runner on this device. This is reported honestly by `--live`, never shown as active.
- **Public connections verified HTTP 200** with real data:
  - Aetherius-OS Pages, IDE-Workspace Pages, genesis-ui.html
  - Nostr NIP-11 from `relay.damus.io` (`damus.io`, strfry 1.1.0-158)
  - Bitcoin tip height from mempool.space (`981257` at check time)
  - Ethereum block height from Cloudflare Ethereum RPC (`26689867` at check time)
- To make the local services active, run the owner stack on a real desktop/Linux host or Crabbox: bring up `deploy/selfhost/docker-compose.yml`, start Agent-Bridge (`:8471`), MAT (`:8472`), IDE (`:5199`), Ollama (`:11434`) and/or LM Studio (`:1234`), then rerun `python3 tools/estate_activation.py --live`. Do not expose loopback ports publicly without an owner-approved TLS/auth reverse proxy.

## Port allocation (all 127.0.0.1 loopback)

| Service | Port | Health | Source / note |
|---|---:|---|---|
| Agent-Bridge | 8471 | `/health` | policy/tool/audit authority |
| MAT query service | 8472 | `/health` | read-only materials data |
| Aetherius protocol bridge (ATSM/Nostr/ledger/onion) | 8473 | `/health` | reserved; library + simulation implemented, daemon owner-stack gated |
| Nostr relay adapter | 8474 | `/health` | reserved; NIP-01 sign/verify implemented, publish owner-gated |
| Onion router sim / Arti slot | 8475 | `/health` | reserved; SIM ONLY, live Tor owner-gated |
| IDE-Workspace dev | 5199 | `/` | loopback binding |
| Engineering Studio dev / preview | 5174 / 4174 | `/` | Vite ports in repo config |
| Ollama | 11434 | `/api/tags` | local inference |
| LM Studio | 1234 | `/v1/models` | external host process |
| PostgreSQL | 5432 | TCP | self-host compose |
| Valkey/Redis | 6379 | TCP | self-host compose |
| Keycloak | 8080 | `/realms` | identity; secrets only in env/Keychain |
| Nextcloud | 8081 | `/` | self-host compose |
| Collabora | 9980 | `/` | self-host compose |
| SeaweedFS S3 / master | 8333 / 9333 | `/` | self-host compose |
| Metabase | 3000 | `/api/health` | self-host compose |
| Forgejo | 3001 | `/api/healthz` | self-host compose |
| Prometheus / Grafana | 9090 / 3002 | `/-/healthy`, `/api/health` | observability |
| Uptime Kuma | 3003 | `/` | monitoring |
| Qdrant | 6333 | `/readyz` | vector store |
| SearXNG | 8088 | `/` | private search |

## Plugin activation inventory

| Plugin group | Repo | Files | Kind | Status |
|---|---|---:|---|---|
| aetherius-graphify | Aetherius-OS | 1 | `.opencode/plugins/graphify.js` | present/validated |
| pi-agent-extensions | Pi-Agent | 8 | extensions `.ts` | present/validated; runtime activation belongs to Pi app/Aetherius One |
| pi-agent-skills | Pi-Agent | 3 | `skills/*/SKILL.md` | present/validated |
| agent-bridge-tools | Agent-Bridge | 17 | runtime tool catalog | present/validated; policy-gated |
| agent-bridge-providers | Agent-Bridge | 11 | provider adapters | present/validated; credentials only at runtime |

## Commands

```bash
python3 tools/estate_activation.py --validate --workspace /path/to/estate
python3 tools/estate_activation.py --simulate
python3 tools/estate_activation.py --live --workspace /path/to/estate
```

## Security rules

- Loopback only by default; no service auto-exposed to `0.0.0.0`.
- Service manifest contains no secret values, only names/paths.
- Service requests carry no authority by themselves: Agent-Bridge approvals/policy remain authoritative.
- Port conflicts and dependency cycles fail validation.
- `--live` performs read-only probes only; it never starts a service, sends a chain transaction or publishes a Nostr event.
