# Independent Research Acceptance — `research-acceptance-v0.1`

## Review identity and scope

- Engagement/review: `call-audit-kb-handoff-research/review-research-assurance`
- Reviewer role/date: Assurance Aggregation Engineer / 2026-11-06
- Acceptance contract: `architecture/acceptance-contract.md`, `intake-v0.1`, SHA-256 `93f8f7fd0f8fc5a0ffc4a59b6714370fd5f35eb1751d0f921a4406906cac334b`
- Gate scope: frozen research handoff, source accounting, functional planning and bounded static SQL-parser research only.
- Explicitly excluded: J2–J6 completion, implementation/runtime/model/security/effectiveness/release readiness, all-page visual inspection and semantic SQL correctness.
- Frozen-artifact confirmation: Architecture and Workflow producers declared frozen; two bounded source-review corrections were re-frozen and delta-rechecked before this verdict.

## Preflight decision notes

- **Knowns:** the user approved all five inputs; shared search with document/report evidence separated is confirmed; AC-01–AC-17 are authoritative; source and Workflow artifacts are frozen.
- **Unknowns:** production interfaces, ACL semantics, source-currentness authority, semantic golden sets, model configuration/capacity and release authority remain deliberately deferred.
- **Approach:** review every criterion structurally and semantically; recompute approved-source hashes and bounded counts; verify internal/external references; inspect then replay only the frozen static parser probe; preserve parse-versus-semantics separation.
- **Risks:** confusing archive members with unique contents, treating extraction as visual reading, inheriting the old workbook snapshot, treating highest version as authority, or treating an AST as valid/semantically correct SQL.
- **Strongest counterexample checked:** a parser-produced query AST can still misread dialect or lineage; the artifacts keep this as future fixture work rather than success evidence (`workflow/sql-feasibility.md:39,48-60`).

## Executive verdict

- **Gate status: `PASS`**
- Failed criterion IDs: none.
- Missing prerequisites for this research gate: none.
- Operational status remains: `NOT_RUN / INELIGIBLE / DEFERRED_NO_GO`; this is a scope boundary, not a research-gate failure.
- Initial bounded findings RF-01/RF-02 were corrected by the original Architecture owner and independently rechecked; no producer file was edited by Assurance.

## Reviewer evidence identities

| Evidence ID | Independent observation | Classification / retention |
| --- | --- | --- |
| `EV-SRC-01` | Recomputed SHA-256 for all five approved inputs: compliance ZIP `cd4c646ae919a7523a45f36b20cbdaf83301ccca947d8bace352fbdfb8d617bc`; IT-audit ZIP `d65882580d7c7a91b2d7417b59ce28e52b3c44c591e33caf27f64d64ec3be06d`; current workbook `49aec21be7e774ae27ca63a432beda336c61d0604402c6ed386f733372bff7ba`; explanation TXT `1421945273a2fd78178bc1f2cc8714bb287b3411ab626941be8c8d20fcf17175`; handoff ZIP `bb168da06ef3a002e2aef8f76f0b4678c1936726acfa129c965a1f9a99ceed40`. | `USER_APPROVED_ANALYSIS_INPUT`; hash metadata retained here, no source body. |
| `EV-HANDOFF-01` | Extracted approved cache contains 132 files; `SHA256SUMS.txt` has 131 entries and `shasum -a 256 -c` passed 131/131. | Deterministic integrity observation; packaging only. |
| `EV-CORPUS-01` | Independent extracted-cache recount: compliance 82 members/81 unique hashes; IT audit 108/97; total 190 physical members/178 unique byte contents. Format totals reconcile to PDF 128, XLSX 9, DOCX 16, DOCM 1, DOC 27, TXT 9. | Deterministic accounting; not semantic-document count. |
| `EV-PDF-01` | `pdfinfo` recount across the 128 approved PDFs totals 5,149 physical pages. Visual evidence remains the explicitly bounded three-page sample. | Deterministic page accounting; no all-page visual claim. |
| `EV-PROBE-01` | Inspected `sql_probe.py` before execution; reran it with pinned `/tmp/call-audit-kb-sql-probe-20261106/venv` into `/tmp/call-audit-kb-research-acceptance-20261106/replay/`. Result: 525 unique cells, 1,562 attempts; replay ledger and summary byte-identical to frozen artifacts. | Static parsing only; no SQL/macro/source program execution; temporary outputs retained under assigned `/tmp` path. |
| `EV-PROBE-02` | Frozen/replay ledger SHA-256 `e13bbff0063826af561ff83d6dca5410eab1eae6484b59cc50c5420b536c7ac2`; summary SHA-256 `6d68e28f99e669a8ed183fb11ec55e56dedc8446bca6f54910ce77de779b1050`; script SHA-256 `0ebeeef19a7d014c90ae9ea9124df8ffa4b564391a34cded4ec3d095a6d6794a`. Fixed-key/domain validation passed for all 1,562 ledger records. | Content-free execution evidence; parser messages and SQL bodies absent. |
| `EV-LINK-01` | All relative Markdown links resolve. Official SQLite FTS5 documentation resolves and states the trigram sub-three-character limitation; SQLGlot official site/Teradata API resolve, and the official repository FAQ confirms explicit dialect selection and lenient parse-not-validator behavior. | Public technical references checked 2026-11-06. |
| `EV-SAFE-01` | Manual artifact inspection plus bounded credential-pattern scan found no source body, raw SQL/report values, credential, private key or production log in Architecture/Workflow outputs; generic syntax terms are not source payloads. | External-safe review metadata only. |

## Frozen artifact identities

| Artifact | SHA-256 reviewed |
| --- | --- |
| `architecture/scenario-contract.md` | `6610d04ea80ff00ee2467907b0493f020fed5c331aa5b64e90a3d2fa53ef8ac5` |
| `architecture/trust-boundaries.md` | `e041b3b89415f02531c3e4748b4974fb04881c2321ffde2229274a497bc560ab` |
| `architecture/deferred-inputs.md` | `a9842f337cac29eeb708cc39ccc83033ec174b67b8c3553cc642a40d147e2f35` |
| `architecture/continuation-research.md` | `ca5f8191a81e3e2750303f9c22c982e5249271b2b6fc0ea63f11b1d073f98f60` |
| `architecture/handoff-authority-audit.md` | `9539b303b6c2d5a63fa487acb236e933878a0595bcc8f5d0f0c23369b99727a0` |
| `architecture/source-identity-audit.md` | `96b94ceb0965b013992e8b4f802579fc017d0559bfdbe3a70fef651ab33f8f56` |
| `architecture/source-review/corpus-inventory.md` | `8b77a4faa2628ce8755248704be0144108e4fbeee969916a684662e876dde5d4` |
| `architecture/source-review/extraction-coverage.md` | `bc15ca1e7dab788be63947eb3a958a21220092feb5f907600bfe9b1cb149b084` |
| `architecture/source-review/source-role-findings.md` | `c6c2c0ac8d19f44b45668e375571394e95a6879dd1d7845e02d848c4a490416e` |
| `workflow/preflight.md` | `693639b5ddf43b470d06d4ef4b40472c5d276b927999b5d720626f0ef05d4ee8` |
| `workflow/sql_probe.py` | `0ebeeef19a7d014c90ae9ea9124df8ffa4b564391a34cded4ec3d095a6d6794a` |
| `workflow/sql-parse-ledger.jsonl` | `e13bbff0063826af561ff83d6dca5410eab1eae6484b59cc50c5420b536c7ac2` |
| `workflow/sql-parse-summary.json` | `6d68e28f99e669a8ed183fb11ec55e56dedc8446bca6f54910ce77de779b1050` |
| `workflow/sql-feasibility.md` | `f9f884578e2a19e223dd525015e14e015724e5ad8f2d89e3c928e8cc153679f1` |

## Criterion results

| Criterion | Result | Evidence |
| --- | --- | --- |
| AC-01 | PASS | `EV-HANDOFF-01`; `architecture/handoff-authority-audit.md:10,14-35,74-77` accounts 132/132 and gives an exclusive authority/history category without claiming line-by-line semantic validation. |
| AC-02 | PASS | `EV-SRC-01`, `EV-CORPUS-01`; `architecture/source-review/corpus-inventory.md:3-16,18-35,47-240`; `architecture/source-identity-audit.md:7-15,31-39`; corrected representative XLSX identities now reconcile at `extraction-coverage.md:68-74` and `source-role-findings.md:23-26`. |
| AC-03 | PASS | `architecture/handoff-authority-audit.md:37-51,61-68` separates current handoff index, unapproved latest guides, drafts, invalid reruns and history; no unlabeled authority promotion found. |
| AC-04 | PASS | `EV-SRC-01`; `architecture/source-identity-audit.md:17-29,53-59` cites current workbook `49aec21b...` versus old `f3ba2fe0...`, rejects equivalence, and retains only the confirmed-truncation exclusion principle pending current evidence. |
| AC-05 | PASS | `architecture/continuation-research.md:8-16,18-27,47-65` defines separate document/CAIS records, validators, evidence states and crossing rules while preserving the confirmed shared-search/separate-evidence direction. |
| AC-06 | PASS | `architecture/continuation-research.md:74-88` classifies and cites all 11 material feature rows; `:90-111` keeps new engineering items as phased research/observed needs rather than unsupported facts. |
| AC-07 | PASS | `architecture/source-review/extraction-coverage.md:5-25,27-46,48-90` explicitly distinguishes text, tables, images, formula/macro, native-layout and visual limitations for PDF/DOC/DOCX/DOCM/TXT/XLSX; no unsupported format is silently claimed. |
| AC-08 | PASS | `architecture/continuation-research.md:20-27,31-37,60-65` gives observable currentness, conflict, coverage and evidence-type states; thresholds remain deferred rather than invented. |
| AC-09 | PASS | `architecture/continuation-research.md:20-27,41-45,60-72,135-141` requires resolvable locators/evidence types and abstention; runtime citation/entailment and usefulness remain explicitly `NOT_RUN`. |
| AC-10 | PASS | `architecture/trust-boundaries.md:18-21`; `architecture/continuation-research.md:47-56` exclude business row values and keep join syntax as observed structure, never key/cardinality/grain. |
| AC-11 | PASS | `architecture/trust-boundaries.md:22-25`; `architecture/deferred-inputs.md:12,15-16,26-28` keep ACL, LLM Task API and current app integration late-bound with fail-closed placeholders and no invented endpoint/schema. |
| AC-12 | PASS | `architecture/scenario-contract.md:41-49`; `architecture/deferred-inputs.md:17-18,28` leave task fit, context, schema reliability, capacity and latency unmeasured/ineligible; no model-size or configured-context inference appears. |
| AC-13 | PASS | `architecture/handoff-authority-audit.md:39-51,61-72` separates retained product boundaries from old team procedure, invalid evidence, drafts and nonportable static programs. |
| AC-14 | PASS | `architecture/continuation-research.md:126-133`; `architecture/deferred-inputs.md:19,29` records shared search as resolved and limits remaining product choices to impact-bearing Criteria/retrieval decisions with safe defaults; no approval blocker is revived. |
| AC-15 | PASS | `EV-PDF-01`; corrected `architecture/source-review/extraction-coverage.md:27-46` states 62 physical/32 unique sparse pages, three sampled unique pages, and 29 uninspected unique sparse pages while treating 5,149 as the total corpus page count; `continuation-research.md:113-124,135-141` explicitly rejects complete visual/semantic reading. |
| AC-16 | PASS | `EV-SAFE-01`; `architecture/trust-boundaries.md:6-25`; Architecture outputs contain only bounded findings, locators, hashes and aggregates—not source bodies, raw SQL/report values, credentials or production logs. |
| AC-17 | PASS | The four J1 intake files use engagement ID `call-audit-kb-handoff-research` at `scenario-contract.md:3`, `trust-boundaries.md:3`, `deferred-inputs.md:3`, and `acceptance-contract.md:3`; downstream evidence is linked by path at `continuation-research.md:58,107,113-115`. |

## Supplemental Workflow research checks

- Source/work-item binding: PASS — `workflow/sql_probe.py:22-32,103-155`; `workflow/sql-parse-summary.json:24,62-79,116-128`; `EV-PROBE-01`.
- Metadata-only output and prohibited-body containment: PASS — `workflow/sql_probe.py:75-100,157-171,193-237`; all 1,562 records have exactly the approved 12 keys; `EV-PROBE-02`.
- Reproducibility: PASS — replay ledger and summary are byte-identical to frozen artifacts; hashes in `EV-PROBE-02` match `workflow/sql-feasibility.md:41-46`.
- Parse/schema versus semantics: PASS — `workflow/sql-feasibility.md:7-11,35-39,48-60` states query AST success is neither execution validity nor extraction/lineage/semantic correctness.
- Failure containment: PASS for research scope — short sources, parse errors, fallback/non-query/runtime-error classes and future terminal states are distinct (`workflow/sql_probe.py:51-72,79-84`; `workflow/sql-feasibility.md:50-56`). No production retry/routing claim is made.

## Aggregation and deferred-state checks

| Claim | Disposition | Evidence / behavior |
| --- | --- | --- |
| Research accounting and planning meet AC-01–AC-17 | `substantiated` | Criterion table above; final corrected artifact hashes pinned. |
| Initial SHA16/count wording discrepancies | `contradicted` then corrected | RF-01/RF-02 below; superseded reviewer observations remain recorded, final deltas rechecked. |
| Full visual fidelity, SQL semantic extraction accuracy, query utility, model/capacity and production readiness | `insufficient-evidence` for any operational claim | Explicitly deferred at `architecture/deferred-inputs.md:9-22,24-29` and `continuation-research.md:135-141`; not prerequisites for this research gate. |
| J2–J6/release acceptance | `not-applicable` | Acceptance scope at `architecture/acceptance-contract.md:5,27-31`. |
| Future unresolved source/semantic/ACL decisions | `needs-review` | Named owner gates and safe defaults in `architecture/deferred-inputs.md:7-22`; no indefinite automated retry. |

## Corrective history

| Finding | Initial evidence | Original owner correction | Re-review |
| --- | --- | --- | --- |
| `RF-01` / AC-02 | Two representative rows labeled `SHA16` but carried 15-character `e669f4d25b9b60c`, conflicting with `corpus-inventory.md:240`. | Architecture source-review owner corrected `extraction-coverage.md:74` and `source-role-findings.md:26` to `e669f4d25b9b60c2`. | PASS; final hashes `bc15ca...` and `c6c2c0...`; no remaining 15-character backtick hash in source-review files. |
| `RF-02` / AC-15 | Initial `extraction-coverage.md:46` said the security-standard had 29 remaining sparse pages and called 5,149 pages “other”; the correct arithmetic is 28 remaining there plus CIS p71 = 29 uninspected unique sparse pages, with 5,149 total physical pages. | Same owner corrected only the bounded coverage wording at `extraction-coverage.md:46`. | PASS; corrected arithmetic reconciles `:33-37` and `continuation-research.md:118`; stale wording absent. |

## Independent review of Assurance

- Assurance did not edit any producer family and did not self-accept producer corrections.
- Architect reviewer: original Architecture branch `/root/intake_solution_architecture`, routed by the Coordinator.
- Consistency result: **PASS** against draft report SHA-256 `3c43b175abf1bc483bc9cfccb0b4505125ab7972e1445052e924716ca37f0037`; reviewer checked scope, verdict/counts, AC-01–AC-17, deferred semantics and corrective history without editing Assurance.
- Post-review Architecture closeout: three metadata-only deltas changed status line 4 to `FROZEN_RESEARCH_ACCEPTED` and appended this Assurance link in `continuation-research.md`, `handoff-authority-audit.md`, and `source-identity-audit.md`. Assurance verified the three final hashes above and found no substantive producer change.
- Confirmation: the Architect accepted Assurance consistency; Assurance did not self-accept its own family.
