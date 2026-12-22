# Owner actions — unblock the remaining build chain (2026-12-22)

Everything that can be done without the owner is done and pushed (see Pi-Agent/Aetherius-OS/IDE-Workspace/Genesis-Model/hive-mind main branches). These are the items only the owner can do; after each, hand the browser back or add the secret so the agent continues.

## 1. Real Linux box for interactive builds — Crabbox or VPS
- **Crabbox (in-app):** Pi app → **Settings → Crabbox** → enter broker URL → Sign in. Info: https://github.com/openclaw/crabbox
- **Or a £3–5/mo VPS** (Ubuntu) for npm/CMake/kernel/QEMU/Tor work. No card details are ever shared with the agent.
- Unlocks: Monaco/CodeMirror install + lockfile (IDE-1), kernel/QEMU build (K-01…K-07), Tor tests (ONION-3), real-device builds.

## 2. Supabase project — one login + synced profile (free tier)
1. Open https://supabase.com/dashboard → **New project** (free).
2. After creation: **Project Settings → API** → copy `Project URL` and `anon` public key.
3. Add them as repository secrets:
   - https://github.com/jayprophit/Aetherius-OS/settings/secrets/actions → `SUPABASE_URL`, `SUPABASE_ANON_KEY`
   - https://github.com/jayprophit/IDE-Workspace/settings/secrets/actions → same two names.
   - Never put `service_role` key or DB password in a client or chat.

## 3. ChatGPT export + remaining chats
- Export all chats: https://chatgpt.com/#settings/DataControls → **Export data** (email/download zip) → attach the zip to our chat or drop it into the workspace.
- Or open the next chats in the browser card (Architecture Summary, Analyse Brahma Evo, Virtual Quantum Computer Design, Bare Metal Kernel MVP, 60 cognitive states, iPad project, loose Recents) and hand control back.

## 4. Hugging Face + gated datasets (Genesis training/eval)
- Token: https://huggingface.co/settings/tokens (read).
- Accept terms for gated datasets you want evaluated (e.g. HLE: https://huggingface.co/datasets/cais/hle).
- Add `HF_TOKEN` at https://github.com/jayprophit/Genesis-Model/settings/secrets/actions.
- Confirm licences for text/image/audio corpora you own or that are CC/public-domain.

## 5. GPU / training budget (owner decision)
- Confirm whether to stay **£0 local only** (GTX 1050 Ti small presets) or approve a rented GPU (e.g. https://www.runpod.io/ or https://vast.ai/) for ≥1B-scale runs / HLE-meaningful evaluations. No spend happens without your explicit approval.

## 6. Signing identities (only if native apps are wanted)
- Apple iOS/macOS: https://developer.apple.com/account (certificate + provisioning).
- Android: create a keystore yourself, add `ANDROID_KEYSTORE_BASE64`, `ANDROID_KEY_ALIAS`, `ANDROID_KEY_PASSWORD` at https://github.com/jayprophit/IDE-Workspace/settings/secrets/actions.
- PWA install works on iOS/Android without signing (https://jayprophit.github.io/Aetherius-OS/ · https://jayprophit.github.io/IDE-Workspace/).

## 7. Optional free cloud accounts (can be done later)
- Vercel: https://vercel.com/login (hosting/preview + MCP server) — sign in and hand over.
- Firebase: https://console.firebase.google.com/ (alternative auth/DB + MCP server).
- DeepSeek/Manus/Claude tabs are already signed in; open conversations and hand back.

## 8. Merge approvals (when asked)
- The agent reports green CI branches; merging protected branches is the owner's decision — say "merge it" when CI is green.
