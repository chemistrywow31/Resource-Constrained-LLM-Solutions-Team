# Deferred Inputs — `intake-v0.1`

- Engagement ID: `call-audit-kb-handoff-research`
- State: `FROZEN_J1_TRUST_PASS_2026-11-06`
- Principle: unknown facts remain requirements or gaps. They do not block the current source-grounded research where a safe placeholder is listed.

| ID | Missing fact | Why it matters / affected decision | Required provider | Safe placeholder | Trigger to resume |
| --- | --- | --- | --- | --- | --- |
| DI-01 | Relationship between supplied TS0009 workbook and the older deidentified snapshot cited by scope | Old row-level exclusions/truncation and validation claims may be stale | source/document owner | treat current workbook as a new snapshot; remeasure all row-level facts | authoritative mapping or current-snapshot declaration |
| DI-02 | Required fidelity and deployable parsers/OCR/vision/manual process for legacy DOC, DOCM, tables, scanned pages and images | Determines supported corpus, warnings and review queue | platform/document/security owner | profile extraction; do not claim full visual coverage; never execute macros | approved provider/process plus representative fixtures |
| DI-03 | Authoritative document identity, effective dates, supersession/withdrawal events and freshness owner | Determines which source is current and what may be claimed | content/document/legal owner | preserve all versions; expose `currentness_unverified` / conflict | approved lifecycle contract and owner |
| DI-04 | Authorization principals, scopes, cross-library rules and deny semantics | Determines pre-retrieval filtering | security/data owner | deny affected query/source | approved ACL contract and negative fixtures |
| DI-05 | Golden query set, answerability classes, citation rubric, reviewers and thresholds | Needed to prove utility and false-answer containment | business/content/risk/product owner | research hypotheses only; effectiveness NOT_RUN | frozen internal golden manifest/rubric before results |
| DI-06 | Approved CAIS structural representation of constants/full SQL, Criteria fields, key/cardinality claims and sensitivity policy | Determines structural record boundary and leakage risk | product/data/security/content owner | store observed non-value structure only; defer constants/Criteria/key claims | explicit product decision plus safe fixtures |
| DI-07 | Actual LLM Task API signature, structured-output compatibility, timeouts/errors and adapter owner | Determines typed invocation and retry behavior | platform/model owner | `LLM Task API adapter gap`; no endpoint/payload | versioned interface + conformance fixtures |
| DI-08 | Current call audit application/query interfaces, knowledge handoff points and user workflow | Determines integration boundaries and UX | call audit product/engineering owner | capability map independent of app API | approved interface/workflow facts |
| DI-09 | Exact local model configuration identity and per-task semantic/schema/context evidence | Determines model task eligibility | Capability + internal model owner | all model tasks ineligible | version-pinned benchmark summary |
| DI-10 | Hardware, VRAM/RAM, effective context, batch/concurrency, latency and queue targets | Determines admission/capacity, not architecture prose | Capability/platform/operations owner | capacity UNKNOWN; no SLA | version-pinned measurements + approved service targets |
| DI-11 | Product direction: shared search versus separate releases | Changes query/result contract and roadmap | user/product owner | **RESOLVED 2026-11-06:** 共用搜尋，文件與報表證據分開呈現；詳細 UX/API 與 rollout 節奏仍由 DI-08/DI-12 晚綁 | reopen only if product direction changes |
| DI-12 | Corpus refresh frequency, retention/deletion, source-of-truth location, curator/reviewer staffing | Determines update workflow and operability | document/data/security/business owner | append-only evidence design; human gates `UNSTAFFED` | named owners, policies and capacity |
| DI-13 | Whether prior constraint “no vector DB” remains binding for this implementation | Affects retrieval alternatives and benchmark plan | user/product/platform owner | compare SQLite-first baseline; do not make selection claim | explicit constraint/selection plus measured comparison if changed |
| DI-14 | Which outstanding historical CAIS/P13 controls remain required in a new implementation (publish-block flags, READ_PII procedure, scan-rule lifecycle) | Old team stopped with drafts and invalid evidence; not all are product features | current product/security/assurance owners | preserve as risk/dependency ledger; do not block research or inherit PASS | current owner revalidates each control against present scope |

## Readiness impact

- J1 research scope can freeze after an independent trust/completeness PASS because the unknowns are named and bounded.
- DI-01/02/03/04/06/07/08 must be resolved before corresponding production interfaces or source claims are frozen.
- DI-05/09/10 keep effectiveness, model routing, capacity and release at `NOT_RUN / INELIGIBLE / NO_GO`.
- DI-11 已由使用者確認，不再是待決問題；後續研究以共用搜尋、分開證據為固定方向。
