---
id: "AUDF-FINDINGS-INDEX"
type: "index"
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF findings index

- Total: 41
- Status counts: `{"remediated_pending_independent_acceptance": 41}`
- Independent acceptance: pending (0 verified)

- [[AUDF-F001]] — Update threshold taken from supplied manifest rather than trusted policy (`critical`, `remediated_pending_independent_acceptance`)
- [[AUDF-F002]] — Service records can declare themselves trusted without authenticated registration (`critical`, `remediated_pending_independent_acceptance`)
- [[AUDF-F003]] — Outbox delivery does not enforce offline or local-only operating modes (`critical`, `remediated_pending_independent_acceptance`)
- [[AUDF-F004]] — Preferred adapters can bypass required capability matching (`critical`, `remediated_pending_independent_acceptance`)
- [[AUDF-F005]] — Queued events are not reauthorised before delivery (`high`, `remediated_pending_independent_acceptance`)
- [[AUDF-F006]] — Signature verification is optional by default, including remote imports (`high`, `remediated_pending_independent_acceptance`)
- [[AUDF-F007]] — Update expiry is optional (`high`, `remediated_pending_independent_acceptance`)
- [[AUDF-F008]] — Non-finite expiry values bypass expiration checks (`high`, `remediated_pending_independent_acceptance`)
- [[AUDF-F009]] — No update rollback or downgrade protection (`high`, `remediated_pending_independent_acceptance`)
- [[AUDF-F010]] — Downloaded artifact bytes are not verified against declared digest (`high`, `remediated_pending_independent_acceptance`)
- [[AUDF-F011]] — Outbox and dead-letter queues are not persisted (`high`, `remediated_pending_independent_acceptance`)
- [[AUDF-F012]] — Event payloads remain mutable despite frozen event dataclass (`high`, `remediated_pending_independent_acceptance`)
- [[AUDF-F013]] — Failed persistence can leave the in-memory event store incorrectly modified (`high`, `remediated_pending_independent_acceptance`)
- [[AUDF-F014]] — Concurrent event-store writers lack transactional locking (`high`, `remediated_pending_independent_acceptance`)
- [[AUDF-F015]] — Service endpoints are unrestricted and lack destination policy validation (`high`, `remediated_pending_independent_acceptance`)
- [[AUDF-F016]] — Service revocation has no authenticated authority boundary (`high`, `remediated_pending_independent_acceptance`)
- [[AUDF-F017]] — Capability attenuation does not verify the parent grant or delegation chain (`high`, `remediated_pending_independent_acceptance`)
- [[AUDF-F018]] — LWW CRDT lacks authenticated clock bounds and future-timestamp protection (`high`, `remediated_pending_independent_acceptance`)
- [[AUDF-F019]] — Protocol capabilities are not version-specific (`medium`, `remediated_pending_independent_acceptance`)
- [[AUDF-F020]] — Semantic version parsing permits noncanonical representations (`medium`, `remediated_pending_independent_acceptance`)
- [[AUDF-F021]] — Event storage occurs before required-capability validation (`medium`, `remediated_pending_independent_acceptance`)
- [[AUDF-F022]] — Federated routing contains an ineffective conditional ending in 'and False' (`medium`, `remediated_pending_independent_acceptance`)
- [[AUDF-F023]] — No comprehensive aggregate message-size or queue-capacity limits (`medium`, `remediated_pending_independent_acceptance`)
- [[AUDF-F024]] — Service discovery lacks expiry, heartbeat and freshness verification (`medium`, `remediated_pending_independent_acceptance`)
- [[AUDF-F025]] — CRDT lacks deletion tombstones and synchronisation semantics (`medium`, `remediated_pending_independent_acceptance`)
- [[AUDF-F026]] — Delivery receipts lack authenticated remote acknowledgement (`medium`, `remediated_pending_independent_acceptance`)
- [[AUDF-F027]] — Retry handling lacks exponential backoff and scheduling (`medium`, `remediated_pending_independent_acceptance`)
- [[AUDF-F028]] — Trust and protocol registries are not durable across restarts (`medium`, `remediated_pending_independent_acceptance`)
- [[AUDF-F029]] — Protocol version capability dictionaries remain mutable despite the frozen descriptor (`P1`, `remediated_pending_independent_acceptance`)
- [[AUDF-F030]] — Public service dictionary permits direct modification outside authenticated registration and revocation (`P0`, `remediated_pending_independent_acceptance`)
- [[AUDF-F031]] — Protocol registry persistence lacks rollback of in-memory changes when saving fails (`P1`, `remediated_pending_independent_acceptance`)
- [[AUDF-F032]] — Service directory persistence lacks equivalent transactional rollback protection (`P1`, `remediated_pending_independent_acceptance`)
- [[AUDF-F033]] — Protocol registry lacks cross-process transactional protection (`P1`, `remediated_pending_independent_acceptance`)
- [[AUDF-F034]] — Service directory lacks cross-process transactional protection (`P1`, `remediated_pending_independent_acceptance`)
- [[AUDF-F035]] — Service clock values require explicit finite-number validation (`P1`, `remediated_pending_independent_acceptance`)
- [[AUDF-F036]] — Endpoint scheme validation alone does not prevent unsafe network destinations (`P0`, `remediated_pending_independent_acceptance`)
- [[AUDF-F037]] — Lease renewal authorisation receives the existing record rather than the proposed new lease (`P1`, `remediated_pending_independent_acceptance`)
- [[AUDF-F038]] — Maximum service lease duration is not enforced (`P1`, `remediated_pending_independent_acceptance`)
- [[AUDF-F039]] — Persisted service records require stronger integrity and trust-state validation on reload (`P0`, `remediated_pending_independent_acceptance`)
- [[AUDF-F040]] — Concurrent-writer regression test uses sequential writes rather than genuinely concurrent execution (`P1`, `remediated_pending_independent_acceptance`)
- [[AUDF-F041]] — Production cryptographic callbacks and authenticated remote receipts remain unqualified (`P0`, `remediated_pending_independent_acceptance`)
