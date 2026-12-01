# Flow-page and personal-banking AML case acceptance

## Review identity

- Stable task: `call-audit-kb-handoff-research/review-flow-case-assurance`.
- Reviewer: `assurance_aggregation_engineer`, independent of the Architecture and Workflow producers.
- Acceptance contract: `.worklog/202611/call-audit-kb-handoff-research/phase-3-case-walkthrough/brief.md:1-16`, FP01–FP10.
- Review date: 2026-11-09. Scope is frozen design/case acceptance only; not legal, compliance, execution, application, runtime, or production-readiness acceptance.
- Frozen Architecture: `flow-page-requirements.md` SHA-256 `74ce66058c7a2877996066bae88855cec5d7e842322a8f7620ba064d02ece0d2`; `case-walkthrough.md` SHA-256 `f8c31ada4b7ae330485bfc3382b006a487141651bf2196be80d3c5749c20915c`.
- Frozen Workflow: `step-contracts.md` SHA-256 `ea256eb5d2d232608d7822243c38000d5d4ce7a9f9414b9c3c454c0562f4f10c`; `worked-case-trace.md` SHA-256 `f77aa03373996d0c7771e55a713fd2b4f7db3ccc9e71e21dbf1c2140f9298df8`; `sql-drafts.md` SHA-256 `dc2b57a1f3a19bb26ab2486d20f9bde44b088214b643e4b490c21f222e947804`.

## Preflight decision notes

- **Knowns:** the five producer artifacts are frozen; source-read approval covers the five originals; the workbook and cold package resolve; no producer write is authorized.
- **Unknowns:** DM2024 business purpose and source reuse, effective internal-policy version, live schema/catalog, codes/types/time zone, keys/grain/null behavior, ACL/masking, driver binding, environment, operator, and result all remain unbound.
- **Approach:** map every FP criterion to file-and-line evidence, independently inspect bounded workbook cells, statically parse the exact three drafts, and cold-check the package without SQL execution.
- **Risks:** a report exclusion could be misread as a table blacklist; parser success could be inflated into runnable readiness; a later source or answer change could leave dependent evidence stale.

## Executive final verdict

- **Gate verdict:** `PASS` — FP01–FP10 each pass for the frozen design/case scope.
- **Finalization state:** `FINAL`; the Architect read-only consistency review passed with no defects. Assurance did not self-accept its own family.
- Failed criteria: none. Producer corrections: none.
- Missing business answers are intentional visible case outputs, not missing prerequisites for explaining the design. They continue to block DM2024 adaptation and runnable release.
- Process Review follows the content verdict sequentially and is not a circular prerequisite or content gate.

## Criterion results

`FP01 | PASS | step-contracts.md:14-173 gives every S01, S02D/R, S03, S04, S04I, S05-S10 actor/dependency, visible input, visible output, state, and next condition; flow-page-requirements.md:43-56 gives the user-facing summary.`

`FP02 | PASS | case-walkthrough.md:8-20 pins actual document member, full hash, physical page, version ambiguity, workbook hash/sheet/rows/cells; step-contracts.md:42-77 preserves report/cell evidence. Independent WB-01 probe reproduced hash 49aec21…bff7ba and A63/A240/A242/A244 = DM2024/ZZ0002/ZZ0004/ZZ0006.`

`FP03 | PASS | case-walkthrough.md:12-20,70-78 preserves currentness ambiguity and unsupported controls; sql-drafts.md:75-95 keeps mappings, types, grain, status semantics, ACL, and execution unbound.`

`FP04 | PASS | sql-drafts.md:3-19 separates physical source relations, derived joins, output relations/aliases, and limitations; lines 21-95 provide placeholders, blocker ledger, and grammar-only/NOT_RUN limits. Independent SQLGlot 30.29.0 TSQL parse found one Select AST, zero mutating nodes, and exact P/Q identifier support for each draft.`

`FP05 | PASS | flow-page-requirements.md:21-29 defines navigation/detail/review panels and accessibility; step-contracts.md:175-181 defines feedback, append-only attempts, version history, restart, and stale-dependent-output behavior.`

`FP06 | PASS | flow-page-requirements.md:39,68-73 and step-contracts.md:175-181 apply provenance, ACL, masking, fail-closed access, preview/export/feedback/receipt controls to both inputs and outputs.`

`FP07 | PASS | worked-case-trace.md:5-59 is an accessible, sequential worked trace; flow-page-requirements.md:29,31-39 requires keyboard access, non-color status, and explicit OBSERVED/PROPOSED/HYPOTHESIS/UNBOUND/UNSUPPORTED/VALIDATOR_RESULT labels.`

`FP08 | PASS | cold probe: ZIP SHA-256 7a5c7f6dbd9b0a999768ac6e195dcefaede80d04cb548495f29b78d2214d3ae5, 148256 bytes, 31 files, CRC PASS, 30/30 checksum entries, 29/29 owner-copy byte matches, 54/54 local links, and no raw originals; old ZIP remains SHA-256 899ef66c961884078c2b902eb07b0edc432091392f0cedd8e67e4a7726c74dd7.`

`FP09 | PASS | flow-page-requirements.md:75-81 requires independent Assurance and excludes broader readiness; this report is by the non-producer Assurance role. Phase-3 decisions.md:5-9 keeps Architect review read-only and Process Review sequential after content verdict.`

`FP10 | PASS | flow-page-requirements.md:13-19,58-66 and step-contracts.md:81-95 implement evidence-first hybrid clarification, Q1 business/control purpose, Q2 data coverage, owner routing, unknown-answer preservation, scoped/versioned origin, and no automatic predicate removal.`

## Independent bounded evidence

### Workbook metadata

- Direct read with openpyxl 3.1.5 confirmed WB-01 full hash, sheet `TS0009 輔助報表參數`, and rows 63/240/242/244 at A/B/H/I/P/Q; probe: `/tmp/call-audit-flow-case-acceptance-20261109/workbook_probe.py`.
- Row 63 is `DM2024`; B63/H63 both state the periodic-review sampling purpose. P63 contains the escaped predicate effect excluding `1_個金` plus observed M/L exclusions; P63/Q63 hashes are `dcc4f91c…e5e5e` / `74cdc28a…de2`.
- B/H/I and the relevant change comment establish no business reason for the exclusion. The supported state is therefore `AS_IS_SCOPE_MISMATCH / REUSE_UNDETERMINED / NEEDS_CLARIFICATION`, never a physical-table blacklist.
- Rows 240/242/244 are `ZZ0002/ZZ0004/ZZ0006`. Their P cells expose source lineage/derived output fields; their Q cells reference the corresponding logical output relations. This does not prove live schema, keys, value meanings, grain, or access.

### SQL static checks

- Repeatable probe: `/tmp/call-audit-flow-case-acceptance-20261109/sql_static_probe.py`; parser SQLGlot 30.29.0, dialect `tsql`.
- Q-01 SHA-256 `219873a4…587`: one `Select`, no mutating node, relation `ZZ0002` observed in Q240, 17/17 bracket-identifier occurrences found in P240/Q240.
- Q-02 SHA-256 `2cf32fc2…66b`: one `Select`, no mutating node, relation `ZZ0004` observed in Q242, 19/19 bracket-identifier occurrences found in P242/Q242.
- Q-03 SHA-256 `f7630a16…543`: one `Select`, no mutating node, relation `ZZ0006` observed in Q244, 20/20 bracket-identifier occurrences found in P244/Q244.
- These are grammar/shape and source-occurrence checks only. Unknown schema/codes/types/grain/ACL and parameter binding block runnable release; no database query was executed.

### Package integrity

- Repeatable cold probe: `/tmp/call-audit-flow-case-acceptance-20261109/package_probe.py`.
- Expanded directory and ZIP contain the same 31 files; all CRC, checksum, copy, and link checks pass. New ZIP SHA-256 is `7a5c7f6dbd9b0a999768ac6e195dcefaede80d04cb548495f29b78d2214d3ae5`. `README.md:13-17` keeps originals separate, labels the handoff design-only, and places this report outside the ZIP to avoid a checksum cycle.
- The accepted 20261106 baseline remains SHA-256 `899ef66c961884078c2b902eb07b0edc432091392f0cedd8e67e4a7726c74dd7`. No raw original was copied into the new package.

## Aggregation and containment

- The three alternative SQL drafts are `substantiated` only as source-bounded `DRAFT_UNBOUND` previews. They cannot aggregate to semantic approval, compliance coverage, or execution readiness.
- DM2024 adaptation is `insufficient-evidence` and ends at the named S04I owner gates. Q1/Q2 unknown or silence remains unresolved; it does not trigger retries or invalidate the independent alternative set.
- Filing timeliness, mandatory KYC lateness, and name-screening timeliness remain `UNSUPPORTED`; absence is not converted to `not-applicable` or a SQL draft.
- Source hash/page/version change invalidates the relevant S02 branch and makes S03+ stale; mapping/clarification changes make S05+ stale; SQL/parameter changes make S07+ stale; changed review bindings invalidate the review receipt (`flow-page-requirements.md:68-73`).
- S08 must bind exact SQL, parameters, sources, schema/codes/types/grain/ACL, and reviewer decisions. S09 is future, blocked, and `NOT_RUN`; S10 is future append-only retry/version behavior (`step-contracts.md:136-173`).

## Self-critique and residual risks

- Strongest counterexample checked: P63's exclusion could be mistaken for proof that its physical relations are unusable. The artifacts explicitly separate original-report applicability, source-table eligibility, and adaptation candidacy, then require Q1/Q2 owner evidence.
- Completeness check: all FP01–FP10 have criterion lines; document, workbook, SQL, package, ACL, stale, retry, review-separation, and NOT_RUN boundaries were independently checked.
- Failure-mode check: unknown answers terminate at a named owner gate; stale evidence cannot advance; parser PASS cannot enable execution; missing ACL fails closed; old evidence remains immutable.
- Residuals remain the listed live bindings and owner answers. They require a new versioned attempt and affected-scope re-review, not a change to this design verdict.

## Corrections and independent review of Assurance

- Producer correction table: none.
- Architect reviewer: `solution_architect` on stable branch `/root/intake_solution_architecture`.
- Consistency result: `PASS`, no defects, for Assurance draft SHA-256 `3b9d0e750cd5bb9705708cd6a470861a8bd3016c8d158006a6a8ca788ccd29eb`.
- Review evidence: read-only check covered scope/independence/frozen hashes, every FP criterion, DM2024 as-is versus reuse-undetermined handling, unanswered Q1/Q2, SQL/NOT_RUN/stale/ACL boundaries, package identity, and phase-3 sequencing. The Coordinator relayed the Architect result on 2026-11-09; no producer or package write occurred.
- Assurance self-acceptance: no. This metadata-only closeout records the independent review and expands the two package hashes; it does not change criterion evidence or the reviewed producer/package bytes.
