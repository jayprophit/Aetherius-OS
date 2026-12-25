# Merged headless Second Brain export (Stage 23)

Reconciles the 32772 export (53 notes / 52 nodes / 48 edges) and the 38543 round-3 export
(46 notes / 92 nodes / 92 edges) by permanent entity ID.

- Merged notes: 58 (46 AUDF round-3 authoritative + 7 retirement records + 2 work packages + 2 indexes + register)
- Superseded prior AUDF notes archived: 42 (under `notes-archive/32772/`)
- Merged graph: 103 nodes, 140 deduplicated typed edges (sources recorded per node/edge)
- TODO records: 5 from round-3 export
- `sync-queue.json`: SHA-256 content digests; all items **pending_obsidian_graphify_sync**
- `reconciliation-report.json`: rules, conflicts resolved, what is not claimed

Full bundle also stored as `docs/second-brain-merged.tar.gz`. Nothing was synchronised to
Obsidian or Graphify; both applications remain inaccessible in this workspace.
