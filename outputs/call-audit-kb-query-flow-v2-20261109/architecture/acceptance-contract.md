# Acceptance Contract — `intake-v0.1`

- Engagement ID: `call-audit-kb-handoff-research`
- State: `FROZEN_J1_TRUST_PASS_2026-11-06`
- Scope of this gate: accepted research handoff and functional planning. It is not model, implementation, security, effectiveness or release acceptance.

| ID | Observable outcome | Evidence source | Evaluator | Threshold / current status | Deferred dependency |
| --- | --- | --- | --- | --- | --- |
| AC-01 | All 132 handoff members are integrity-accounted and assigned an authority/history category | handoff SHA manifest + authority ledger | independent reviewer | 132/132 accounted; interpretation review pending | none |
| AC-02 | All 190 archive members plus standalone XLSX/TXT are format- and extraction-accounted | `architecture/source-review/**` + source hashes | independent reviewer | 190/190 members、178 distinct byte contents、XLSX/TXT identities reconcile；visual limitations explicit；independent research acceptance pending | none for research accounting；DI-02 for production fidelity |
| AC-03 | Current, superseded, draft, rejected and invalid evidence are not conflated | handoff authority matrix with locators | independent reviewer | zero unlabelled authority claims | none |
| AC-04 | Current workbook identity mismatch is explicit; old snapshot row-level identities/exclusions are not directly carried forward | source identity comparison | independent reviewer | current and historical hashes both cited；zero snapshot-equivalence claim；confirmed-truncation exclusion principle retained but current evidence must be rebound | DI-01 |
| AC-05 | Document citation KB and CAIS structural KB have separate source/record/validation semantics | `continuation-research.md` | product + assurance | responsibilities and crossing rules explicit | none |
| AC-06 | Every proposed feature traces to an observed source need, retained decision, or named research hypothesis | feature/source matrix | independent reviewer | 100% material features classified and cited | none |
| AC-07 | PDF/DOC/DOCX/DOCM/TXT/XLSX text, table, image and macro limitations are visible | extraction coverage ledger | document/platform owner | no silent unsupported format or coverage claim | DI-02 |
| AC-08 | Version/currentness, supersession and contradiction have explicit user-visible states | functional roadmap | product/content owner | observable states defined; thresholds deferred | DI-03 |
| AC-09 | Answers and structural claims have resolvable citations and evidence type; unsupported claims abstain | functional roadmap + later validator evidence | Assurance | design requirement present; runtime NOT_RUN | DI-04, DI-05 |
| AC-10 | Structural KB excludes business row values and does not promote join syntax to keys/cardinality | trust boundary + feature map | independent reviewer | zero conflicting design statement | DI-06 |
| AC-11 | Actual ACL, LLM Task API and current app integration remain late-bound requirements | deferred-input register | platform/security owner | no invented interface/schema | DI-04, DI-07, DI-08 |
| AC-12 | Model fit, context, schema reliability, capacity and latency are not claimed without configuration-specific evidence | scenario + deferred inputs | Capability owner | route remains ineligible/unmeasured | DI-09, DI-10 |
| AC-13 | Research separates accepted source/product facts from old organizational workflow and draft operational controls | decision audit | independent reviewer | zero draft/history item presented as current product authority | none |
| AC-14 | User confirmation points are limited to decisions that materially change product scope, sequencing or acceptance | `continuation-research.md` | user/product owner | shared-search direction resolved；remaining questions each have impact and safe default | DI-06, DI-13 |
| AC-15 | Research deliverable states extraction/read coverage precisely and does not claim complete visual inspection without evidence | source ledger + deliverable | independent reviewer | limitations explicit | DI-02 |
| AC-16 | No source bodies, raw SQL/report values, credentials or production logs are copied into architecture artifacts | repository scan + reviewer inspection | independent trust reviewer | zero prohibited content | none |
| AC-17 | J1 files use one engagement ID and can be consumed downstream by paths rather than content dumps | four intake files | independent trust reviewer | all checklist items PASS | none |

J1 independent trust/completeness review: `PASS` on 2026-11-06 by task `call-audit-kb-handoff-research/review-intake-trust`. This freezes the research contract; AC-01–AC-16 remain deliverable or later-runtime criteria at the stages named above and are not implied operational PASSes.

## Later operational acceptance classes

The following must remain separate in any next phase: parse/schema validity; semantic extraction quality; citation/entailment; authorized-current-source selection; contradiction/abstention; query usefulness; configuration-specific context/schema reliability; capacity/latency; recovery/replay; security/ACL; and release authority. Numeric thresholds are `DEFERRED`, not inferred from the handoff.
