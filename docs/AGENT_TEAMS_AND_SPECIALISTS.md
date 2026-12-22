# Aetherius OS — Organisation-style AI teams & specialist agents

**Recorded:** 2026-12-22 · **Status:** REQUIREMENT + DESIGN (building blocks exist in Pi-Agent/Agent-Bridge; the team runtime is not built)
Owner direction: provide a **team of AI agents that works like a team in a business, organisation, government, or other institution**, so every agent is a **specialist**, covering every industry and category.

## 1. Model

Every unit is an **agent team** with a real organisation chart, not a flat chat:

```
Owner (final authority)
└── Team Lead / Coordinator            (plans, delegates, owns the outcome)
    ├── Department Head                 (business | government | engineering | health | law | finance | research | education | defence | …)
    │   ├── Specialist Agent A          (one profession, one capability set, own Model Cell)
    │   ├── Specialist Agent B
    │   └── …
    ├── Independent Reviewer / Auditor   (cannot be the author; re-checks evidence)
    └── Safety/Compliance Officer        (policy, privacy, law, risk — can veto)
```

Each **specialist** = one agent with: role definition (`agents/<role>.md`), allowed tools/capabilities, knowledge scope, permissions, budget, Model Cell (own VM + vQuantum/vTimeCrystal — see kernel spec §5), and its own memory namespace. Shared team memory is via the Genesis memory bus with provenance; agents never blindly overwrite global memory.

## 2. Team protocol (matches Pi-Agent + Agent-Bridge)

1. **Lead** decomposes the objective → task tree (Pi-Agent task board + checkpoints).
2. **Dispatch**: specialists run in parallel in their cells; communication via structured messages only; every tool call is executed by **Agent-Bridge** (policy + approvals + audit).
3. **Critique**: critics/red-team/fact-checkers review outputs; **independent reviewer** (separate context/model) must verify; agents never approve their own work.
4. **Synthesis**: lead assembles the result, records dissent and minority options.
5. **Human approval** for irreversible action / spend / publication; compliance officer can stop the team; emergency stop honoured by all.
6. **Evidence**: every claim links to evidence; disagreements and failed attempts are recorded (Pi-Agent evidence ledger / KAI reports).

## 3. Departments & industry coverage (templates)

Team templates are configurable data, not code rewrites:

- **Corporate / business**: executive, strategy, finance, legal, HR, sales, marketing, operations, supply chain, customer support, IT/security.
- **Government / public sector**: policy, civil service, legal drafting, procurement, treasury/tax, public health, emergency management, auditing, citizen services, ethics.
- **Engineering / industry**: mechanical, electrical, civil, chemical, software, systems, safety, quality, manufacturing, energy, robotics.
- **Healthcare / life sciences**: clinical research, diagnostics support, pharmacology, bioethics, regulatory, public health (advisory only; not a licensed practitioner).
- **Legal / compliance**: contracts, regulatory mapping, disputes research, privacy, IP (assistive; not legal advice).
- **Finance / trading**: risk, quantitative analysis, audit, compliance, treasury (paper/practice by default; no live money without owner policy).
- **Research / science**: physics, chemistry, materials (MAT), biology, climate, mathematics, statistics, peer-review auditor, replication.
- **Education / media / creative**: curriculum, tutoring, editorial, design, music, film/game production (Poietek, aetherion-engine).
- **Security / defence (authorised)**: threat modelling, red team, incident response, forensics, firewall/policy (no offensive action against third parties without owner authorisation and law).
- **Space / energy / agriculture / logistics / manufacturing / retail / hospitality / sports / nonprofit / …**: same pattern — each template declares roles, capabilities, tools, knowledge sources, compliance rules.

Coverage is **completeness of roles and categories**, not a claim that any role is a licensed professional: high-risk advice always carries "assistive output, human sign-off required" and an independent reviewer.

## 4. Governance rules

- Owner is final authority; team lead cannot raise permissions or budgets; specialists are least-privilege.
- Separation of duties: author ≠ reviewer ≠ approver; compliance/security can veto; every decision audited.
- Each agent is isolated in its own cell (no shared memory/RNG/quantum state; egress deny-by-default).
- Budgets: token/cost/time per task, per team, per day; over-budget = explicit stop.
- Regulatory: jurisdiction-aware compliance rules per team template; privacy by design; no medical/legal/financial advice presented as licensed.

## 5. Current state (honest) & work packages

Exists: Pi-Agent `departments/departments.yaml` + `agents/*.md` role definitions, subagent extension, independent reviewer/evidence/verify, Agent-Bridge tool policy/audit, team-mode UI seam in IDE (`Team` mode) and Aetherius-OS descriptors; Model Cell spec (§5 kernel doc).
Not built: team runtime/orchestrator with organisation charts, role template library per industry, shared team memory bus, parallel cell scheduling, escalation/veto protocol, team dashboards.

| ID | Package | Gate |
|---|---|---|
| TEAM-1 | Team template schema (roles, reportsTo, tools, capabilities, memory scope, budget, compliance) + 10 starter industry templates | schema validation + tests |
| TEAM-2 | Team runtime on Pi-Agent: task tree, dispatch to cells, structured messaging, review/veto/escalation | e2e: 3-specialist team solves a task; reviewer separate; audit complete |
| TEAM-3 | Per-specialist Model Cells + budgets + quotas | cells isolated; over-budget refuses |
| TEAM-4 | Shared team memory bus with provenance + conflict/locking | concurrent write test; no overwrite |
| TEAM-5 | Industry template library (coverage matrix: every category has a template or is flagged missing) | coverage report by category |
| TEAM-6 | Governance/compliance layer: author≠reviewer≠approver, veto, jurisdiction rules, human sign-off for high-risk/irreversible | negative tests (self-approval blocked, veto stops team) |
| TEAM-7 | IDE/Aetherius-OS team dashboard: org chart, live status, evidence, costs | UI shows real state only |
