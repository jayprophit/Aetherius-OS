# Universal-Bridge licensing decision (Stage 74)

- Source repository: `jayprophit/Universal-Bridge` (id 1348733671).
- Rights evidence: repository owner `jayprophit`; contributors API lists `jayprophit` (47 contributions) and automation bot only; README states AI tools are not authors/copyright holders; project owner Jonathan Powell is the human author/rights holder.
- Original `LICENSE` is proprietary/all rights reserved; legacy `v0.4.0-legacy-cc0` remains CC0 and is preserved in the source Git bundle release. `licenses/EULA.md` states no production EULA approved; no commercial distribution is made here.
- Standing owner authorisation (Stage 74) permits licensing remediation for owner-controlled original IP. The owner-controlled profile/protocol data copied here is relicensed for internal consolidation under the destination Aetherius-OS AGPL-3.0 terms, preserving the original notice and attribution in `LICENSE-UNIVERSAL-BRIDGE.txt`.
- Third-party components remain under their own licences and are not relicensed. `docs/UPSTREAM-PROVENANCE.json` records dependency/reference mode; no third-party source is copied by this package.
- Scope: only `profiles/*.json` and the registry adapter are integrated here; remaining native C++ application components require separate functional migration and review before any source-repository retirement.


## Stage 98 functional migration addendum

Owner-authorised internal consolidation relicenses the owner-authored C++ core files `bridge_core`, `protocol_capabilities`, and `sync_guard` into Aetherius-OS under AGPL-3.0 terms, preserving original notice/provenance in `core/MIGRATION_PROVENANCE.json` and `LICENSE-UNIVERSAL-BRIDGE.txt`. Third-party rights remain unaffected. Source repository is not retired by this partial migration.


## Stage 99 functional migration addendum

Additional owner-authored core components `realtime_buffer.hpp`, `session_store.hpp`, and `session_store.cpp` migrated under the same owner-authorised internal consolidation licensing scope. Original source notice remains preserved; source repository remains active.


Stage 99 dependency note: `session_store.cpp` uses the third-party MIT-licensed `nlohmann/json` header, supplied as an Ubuntu system package (`nlohmann-json3-dev`) in qualification CI and not relicensed or copied into this repository. Third-party rights remain unaffected.
