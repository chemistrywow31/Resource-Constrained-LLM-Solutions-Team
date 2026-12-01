# Flow page step contracts — personal-banking AML worked case

## Boundary and status vocabulary

This is a **proposed logical display contract**, not an application API, database schema, task DAG, or deployed UI. It makes the user-visible input, output, evidence and state of every case step explicit. The case uses the approved 2026-11-09 source snapshot; it performs no database access, SQL execution or compliance decision.

| Field | Allowed value / meaning |
| --- | --- |
| `process_state` | `NOT_STARTED`, `RUNNING`, `COMPLETE`, `COMPLETE_WITH_GAPS`, `NEEDS_CLARIFICATION`, `REVIEW_REQUIRED`, `BLOCKED`, `FAILED`, `SKIPPED` |
| `artifact_readiness` | `NOT_CREATED`, `EVIDENCE_READY`, `PROPOSED_WITH_GAPS`, `DRAFT_PLAN`, `DRAFT_UNBOUND`, `STATIC_VALIDATED`, `HUMAN_REVIEW_PENDING`, `NOT_READY`, `STALE` |
| `execution_state` | `NOT_APPLICABLE`, `NOT_RUN`, `RUNNING`, `SUCCEEDED`, `FAILED`; no database step in this case advanced beyond `NOT_RUN` |
| evidence label | `OBSERVED`, `PROPOSED`, `UNBOUND`, `UNSUPPORTED`, `VALIDATOR_RESULT` |

Every step card shall show: step ID/title, actor role, dependencies, input references, input evidence labels, output artifacts, source version and locators, assumptions/unbound items, validator result, process state, readiness, execution state, next condition, attempt/version and stale reason. Actor names below are functional roles only; identity and permission mappings remain unbound. All steps describe completed research or proposed future behavior; the UI itself is `FUTURE_UI_PLANNED` and that implementation status is not overloaded into `process_state`.

## FP-S01 — Request intake

| Contract field | Case value |
| --- | --- |
| Actor / dependency | Requester + authorized analyst; no prior step |
| Visible inputs | User question: find personal-banking AML requirements, map supplied report/table evidence, propose several SQL drafts; approval covers all five original inputs |
| Visible outputs | Scoped request: Taiwan corpus snapshot, personal/retail banking interpretation, design example only, SELECT-only drafts, no production access |
| Source / locator | `phase-3-case-walkthrough/brief.md`, 2026-11-09 |
| Assumptions | “個金” means personal/retail banking; currentness and live-system applicability are not implied |
| Validator result | Scope and source-read authorization present; production access and SQL execution excluded |
| State | `COMPLETE`; `EVIDENCE_READY`; execution `NOT_APPLICABLE` |
| Next condition | Launch parallel FP-S02D and FP-S02R only while the approved source snapshot and trust boundary remain unchanged |

## FP-S02D — Policy/document evidence retrieval

| Contract field | Case value |
| --- | --- |
| Actor / dependency | Evidence analyst; depends on FP-S01 |
| Visible inputs | Authorized compliance ZIP member IDs `C006`, `C014`, `C051`, `C054`, their hashes, filenames and page anchors |
| Visible outputs | Evidence cards for customer review, transaction monitoring, alert/list review and retail KYC; each card retains member locator, member hash, page/section and version ambiguity |
| Source / locator | Exact locators and hashes are listed in `worked-case-trace.md`; no document body is copied into this contract |
| Assumptions | Filename dates identify the supplied copies, not confirmed current/effective versions |
| Validator result | Required member IDs and SHA-256 identities resolve in the frozen member manifest; legal/currentness judgment remains outside this step |
| State | `COMPLETE_WITH_GAPS`; `EVIDENCE_READY`; execution `NOT_APPLICABLE` |
| Next condition | Join with FP-S02R at FP-S03; retain an explicit unsupported list |

## FP-S02R — Report/workbook evidence retrieval

| Contract field | Case value |
| --- | --- |
| Actor / dependency | Evidence workflow analyst; depends on FP-S01 and runs in parallel with FP-S02D |
| Visible inputs | Pinned workbook identity, sheet name, report metadata columns and requested AML/個金 concepts |
| Visible outputs | Candidate reports with exact row/cell locators plus scope-effect classifications; no source SQL body |
| Source / locator | Workbook SHA-256 `49aec21be7e774ae27ca63a432beda336c61d0604402c6ed386f733372bff7ba`; sheet `TS0009 輔助報表參數`; rows 63/240/242/244 |
| Assumptions | Keyword/report-name relevance is not control eligibility; Base/Data text is not a verified live schema |
| Validator result | `ZZ0002/ZZ0004/ZZ0006` have bounded source/output evidence. `DM2024` is `AS_IS_SCOPE_MISMATCH`: P63 excludes `管理區分='1_個金'`; table/field reuse is `REUSE_UNDETERMINED`, not rejected. |
| State | `COMPLETE_WITH_GAPS`; `EVIDENCE_READY`; execution `NOT_APPLICABLE` |
| Next condition | Join with FP-S02D at FP-S03; report eligibility remains provisional until scope/control binding |

## FP-S03 — Version/currentness and control-objective binding

| Contract field | Case value |
| --- | --- |
| Actor / dependency | Compliance reviewer + evidence analysts; depends on both FP-S02D and FP-S02R |
| Visible inputs | Anchored policy evidence cards, report candidates/scope effects, source versions and the user’s requested scope |
| Visible outputs | Source-currentness status plus three proposed objectives: AML-configuration/relationship exception review, high-risk/SAR candidate review, and suspected-case-before-warning review; unsupported controls remain visible |
| Source / locator | `C054` physical pp.17–19 §9/9.1/9.2; `C014` pp.26–29 and 33–42; `C006` pp.44 and 73–75; `C051` pp.4–9 |
| Assumptions | Objective-to-report alignment is proposed, not proof that a report implements the cited requirement |
| Validator result | No objective is converted into a fixed threshold, filing deadline or legal conclusion |
| State | `COMPLETE_WITH_GAPS`; `PROPOSED_WITH_GAPS`; execution `NOT_APPLICABLE` |
| Next condition | FP-S04 must find source-observed workbook relations/fields or mark the objective `UNSUPPORTED` |

## FP-S04 — Field/join/scope eligibility

| Contract field | Case value |
| --- | --- |
| Actor / dependency | Evidence workflow analyst; depends on FP-S03 |
| Visible inputs | Workbook SHA-256 `49aec21be7e774ae27ca63a432beda336c61d0604402c6ed386f733372bff7ba`; sheet `TS0009 輔助報表參數`; cells `A/B/H/I/P/Q` at rows 63, 240, 242 and 244 |
| Visible outputs | Three immediately draftable-but-unbound mappings: `ZZ0002`, `ZZ0004`, `ZZ0006`; physical source relations, derived joins, output aliases, observed filters and explicit grain/null/type gaps. `DM2024` is retained as `AS_IS_SCOPE_MISMATCH / REUSE_UNDETERMINED`, never a table blacklist. |
| Source / locator | `TS0009-TS0009+輔助報表參數-BASE_20261008.xlsx`; exact mapping table in `sql-drafts.md` |
| Assumptions | Source-observed identifiers are not a verified live schema; output relation names are inferred only from each `Data_Command` |
| Validator result | Report codes, cells, source tables, aliases and join columns were read from the pinned workbook; no source SQL body is reproduced |
| State | `COMPLETE_WITH_GAPS`; `PROPOSED_WITH_GAPS`; execution `NOT_APPLICABLE` |
| Next condition | FP-S04I asks the business clarification required for the DM2024 branch; the alternative draft set may continue to FP-S05 with its independence visible |

## FP-S04I — Conditional business clarification for DM2024

| Contract field | Case value |
| --- | --- |
| Actor / dependency | Business/control owner + data owner; depends on FP-S04. A general requester may answer “不知道”, which routes the question but does not confirm it. LLM may summarize evidence/effect/gaps but cannot answer for either owner. |
| Visible inputs | `A63=DM2024`, `B63/H63` name/use, `I63` criteria, `P63` lineage/predicate/comments, `Q63` output; parsed effect that P63 contains `管理區分 <> '1_個金'` and excludes observed risk codes `M/L` |
| Visible outputs | Q1 to business/control owner: why the predicate excludes 個金 and whether the same control has a separate 個金 rule/report. Q2 to data owner: whether P63 sources cover 個金 and the applicable codes, keys, grain, exceptions and field types. The already-confirmed 個金 target is not asked again. |
| Source / rationale check | B63/H63 say only “高風險客戶定期審查作業抽樣”; I63 describes annual high-risk review and event-trigger review for dormant customers. P63’s only relevant comment is a 2026-07-23 change note mentioning replacement of a 法金 RM mapping table; Q63 has no comments. No text explicitly states why 個金 is excluded: rationale=`UNSTATED`. |
| Reuse evidence / gaps | P63 references deposit, AML customer/history/review-case, facility, loan, customer and relationship relations; Q63 exposes current/prior risk, last/next review, dormant and business-line-related outputs. This shows possible reuse inputs, not 個金 coverage, valid joins, or permission to rewrite. |
| Change rule / impact | Do not remove or invert the predicate. Q1 changes control purpose/query scope; Q2 determines whether data reuse is supportable and at what join/grain. Any later adaptation needs a new version, data-owner validation and renewed FP-S04–S08 evidence. The unresolved DM2024 branch does not invalidate the separate `ZZ0002/ZZ0004/ZZ0006` DRAFT_UNBOUND set. |
| Required answer receipt | decision, business meaning, `origin` (`user-intent/source-stated/owner-confirmed/model-hypothesis`), report+predicate identity, business scope, source/schema/rule versions, responder role/identity reference, answer version/time, evidence reference, permitted change surface and data-owner confirmation; all are currently absent |
| Reuse / invalidation | An `owner-confirmed` answer may be referenced without repeat interview only for the same report, predicate, versions and business scope. Source/schema/rule/scope change invalidates it. `user-intent` is case-scoped and `model-hypothesis` can form a question only; neither becomes a global rule. |
| Validator result | Effect is observed; business purpose and reuse eligibility are not derivable. `NEEDS_CLARIFICATION`; no user/data-owner decision recorded. |
| State | `NEEDS_CLARIFICATION`; `PROPOSED_WITH_GAPS`; execution `NOT_APPLICABLE` |
| Next condition | DM branch cannot enter FP-S05 until Q1/Q2 owner answer receipts exist; “不知道” or silence remains unresolved. Alternative checks may enter FP-S05 only as a separately labelled `DRAFT_UNBOUND` set. |

## FP-S05 — Check-plan convergence

| Contract field | Case value |
| --- | --- |
| Actor / dependency | Compliance reviewer + evidence workflow analyst; depends on FP-S03 and FP-S04; DM2024 branch also depends on FP-S04I |
| Visible inputs | Bound objectives, mapping/scope classifications, observed aliases/joins and all evidence gaps |
| Visible outputs | `DRAFT_UNBOUND_ALTERNATIVE_SET`: three candidate-review checks using `ZZ0002/ZZ0004/ZZ0006`; `NEEDS_CLARIFICATION`: DM2024 as-is vs approved data reuse/new check; `UNBOUND`: personal-banking mappings, risk/status dictionaries, date types/windows, schema/catalog, grain/null/ACL; `UNSUPPORTED`: filing timeliness, mandatory KYC lateness and name-screening timeliness |
| Source / locator | Objective anchors in FP-S03; exact workbook cells and gaps in `sql-drafts.md` |
| Assumptions | `SUPPORTED` means enough evidence for a review-oriented draft, not implementation or compliance coverage |
| Validator result | Every alternative draft has a source relation and fields; no unsupported objective is converted to SQL, and the alternatives do not resolve or replace the DM2024 decision |
| State | `COMPLETE_WITH_GAPS`; `DRAFT_PLAN`; execution `NOT_APPLICABLE` |
| Next condition | FP-S06 receives the separately labelled alternative checks; every missing decision remains an explicit `UNBOUND` parameter/blocker |

## FP-S06 — SQL draft assembly

| Contract field | Case value |
| --- | --- |
| Actor / dependency | SQL draft author; depends on FP-S05 |
| Visible inputs | The three alternative mapping records plus unbound personal-banking, risk-code and date-window bindings; unresolved DM2024 decision remains visible but is not silently folded in |
| Visible outputs | `Q-01`–`Q-03` in `sql-drafts.md`; each is a `DRAFT_UNBOUND` single SELECT against a source-observed output relation with named parameters; none implies abandonment of DM2024 |
| Source / locator | `Q240`, `Q242`, `Q244` establish output relations; `P240`, `P242`, `P244` establish source lineage and observed predicates |
| Assumptions | T-SQL-style brackets and `@name` parameters are draft notation; actual driver/binder and schema qualification are unbound |
| Validator result | No DDL/DML, fixed AML threshold, copied legacy SQL body, customer value or execution instruction is present |
| State | `COMPLETE`; `DRAFT_UNBOUND`; execution `NOT_RUN` |
| Next condition | FP-S07 receives the exact draft text and parameter ledger; edits create a new draft version |

## FP-S07 — Static SQL validation

| Contract field | Case value |
| --- | --- |
| Actor / dependency | Static validator; depends on FP-S06 |
| Visible inputs | Exact `Q-01`–`Q-03` draft text, dialect label `tsql`, parser/version and parameter ledger |
| Visible outputs | Per-query grammar result, AST root, statement count and SELECT-only classification; semantic/schema/execution checks remain separate |
| Source / locator | SQLGlot `30.29.0`; results in `sql-drafts.md` |
| Assumptions | Parse success does not prove column existence, key/grain correctness, authorization, performance, results or compliance |
| Validator result | All three drafts: one `Select` AST, query-only; no query executed |
| State | `COMPLETE`; `STATIC_VALIDATED`; execution `NOT_RUN` |
| Next condition | FP-S08 is mandatory because runnable release is blocked by every `UNBOUND` item |

## FP-S08 — Human review, binding and handoff

| Contract field | Case value |
| --- | --- |
| Actor / dependency | Authorized data owner + compliance reviewer + security reviewer; depends on FP-S07 |
| Visible inputs | Draft, lineage, parser result, personal-banking scope mapping, code meanings, field types/time zone, schema/catalog, grain/key evidence, ACL/masking policy and approved date windows |
| Visible outputs | Review decisions per assumption; approved/rejected bindings; revised draft version; semantic test receipt; unresolved-item list; immutable handoff reference if all gates pass |
| Source / locator | Inputs are listed in `sql-drafts.md` under “Release blockers”; none was supplied in this case |
| Assumptions | No reviewer identity, live catalog, values or approval is fabricated |
| Validator result | `NOT_RUN`; all parameter/type/schema/status bindings remain `UNBOUND` |
| State | `REVIEW_REQUIRED`; `HUMAN_REVIEW_PENDING`; execution `NOT_RUN` |
| Next condition | FP-S09 is disabled until all blockers close and an authorized execution environment is separately approved |

## FP-S09 — Approved execution and result receipt

| Contract field | Case value |
| --- | --- |
| Actor / dependency | Separately authorized operator; depends on a passing FP-S08 |
| Visible inputs | Approved immutable draft version, bound parameters, target environment identity, least-privilege authorization and row/timeout limits |
| Visible outputs | Receipt only: query/version hash, environment label, started/ended time, row count, truncation/timeout/error state and protected result locator; never expose masked values in the step summary |
| Source / locator | No environment, authorization, receipt or result exists for this case |
| Assumptions | Execution mechanism and production interface are intentionally unspecified |
| Validator result | Database execution was not attempted |
| State | `BLOCKED`; `NOT_READY`; execution `NOT_RUN` |
| Next condition | FP-S10 only after a receipt exists; otherwise return to FP-S08 without claiming results |

## FP-S10 — Review feedback, retry and version history

| Contract field | Case value |
| --- | --- |
| Actor / dependency | Reviewer + draft owner; depends on any prior step requiring correction or, later, FP-S09 receipt |
| Visible inputs | Feedback category, cited step/evidence/query version, decision and retry reason |
| Visible outputs | Append-only feedback event, new attempt/version, changed-input diff, invalidated downstream steps and revalidation route |
| Source / locator | No feedback or execution retry was recorded for this case |
| Assumptions | Prior evidence and receipts remain immutable; a retry never overwrites history |
| Validator result | `NOT_RUN`; version/stale behavior is a proposed requirement |
| State | `NOT_STARTED`; `NOT_CREATED`; execution `NOT_RUN` |
| Next condition | Re-enter the earliest changed step; all downstream outputs show `STALE` until regenerated and revalidated |

## Cross-step display, access and stale-output requirements

- The main path shall show step order, dependency arrows and three separate badges: process state, readiness and execution state. A parser PASS must never visually imply execution or compliance PASS.
- Every input and output opens a detail panel with evidence label, source/hash/version/locator, producer, created time, assumptions, validator result and access/masking note. Restricted source literals, full legacy SQL and query results are hidden unless the viewer is separately authorized.
- Source/member access context applies to both retrieved inputs and derived outputs. The flow shall fail closed when ACL context is missing; masking is preserved in previews, exports, feedback and receipts.
- A changed source hash/page first invalidates the related FP-S02D or FP-S02R evidence and requires that branch to be retrieved again; FP-S03 onward then becomes stale. A changed control objective makes FP-S03 onward stale. A changed mapping/check plan makes FP-S05 onward stale. A changed draft makes FP-S07 onward stale; a binding change that alters SQL returns to FP-S06. Stale outputs remain viewable as history but cannot satisfy the next condition.
- Retry creates a new attempt linked to its predecessor. The page shall expose version history, feedback resolution, failed validator details and the exact restart step; it shall not silently recompute or replace prior evidence.
- `UNSUPPORTED` objectives stay visible with the missing evidence. For this case, filing timeliness, mandatory KYC-cycle lateness and name-screening timeliness are unsupported by the selected workbook mappings.
