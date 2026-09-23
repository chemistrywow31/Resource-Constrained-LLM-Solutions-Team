# Department Knowledge Wiki Bounded-Task Capability Benchmark Specification v0.2

## Identity and gate state

- Benchmark spec ID/version: `dept-knowledge-wiki-bounded-tasks:v0.2`.
- Engagement: `dept-knowledge-wiki-gemma4-12b-v0.1`.
- Architecture input: `engagements/dept-knowledge-wiki-gemma4-12b-v0.1/architecture/{scenario-contract,acceptance-contract,deferred-inputs,trust-boundaries}.md`, frozen as `intake-v0.2`.
- Source classification: `external-safe`; executable fixtures are synthetic or remain internal under an approved company snapshot. Raw documents, questions, answers, rules, prompts, credentials, and per-row results never enter this repository.
- Specification state: `FROZEN_J2_BEFORE_RESULTS`; no result was supplied or viewed and no configuration record is created.
- Primary usefulness rule: AC-31..AC-36 measured query effectiveness on an approved versioned golden set is the primary usefulness gate. Parse/schema/citation-format validity remains mandatory but cannot establish usefulness by itself.
- Threshold state: sample counts, semantic thresholds, weights, latency targets, and production admission targets are `DEFERRED_BY_DI-10_DI-11_DI-15`; every configuration/task cell remains `INELIGIBLE` until approved values and matching results exist.
- Provider boundary: `llm-task-api`; its actual adapter, structured-output compatibility, and error semantics remain deferred by `DI-01`.

## Preflight decision notes

- **Knowns:** the corpus contract covers text-bearing PDF, DOCX, PPTX, and MD with possible supplemental-image information; latest-received is an operational currentness convention, not independent freshness; query effectiveness is primary (`engagements/dept-knowledge-wiki-gemma4-12b-v0.1/architecture/scenario-contract.md`, `engagements/dept-knowledge-wiki-gemma4-12b-v0.1/architecture/acceptance-contract.md`).
- **Unknowns:** exact configuration identity, J3 v0.2 task/prompt/schema/validator pins, approved tokenizer candidates, fixture/golden-set/rubric/threshold versions, measurements, capacity, and named approvers (`engagements/dept-knowledge-wiki-gemma4-12b-v0.1/architecture/deferred-inputs.md`, `DI-01..04`, `DI-09..11`, `DI-15`).
- **Approach:** measure atomic model-task fitness separately from end-to-end query usefulness; cross every applicable query case with format, answerability, currentness, coverage, lexical, context, and capacity slices; retain only approved external-safe aggregates.
- **Risks:** schema-valid but useless answers, missed gold sources, false abstention or over-answering, short/domain-term retrieval misses, stale-version presentation, silent supplemental-image omission, configured-ceiling misuse, and transfer of unrelated public/model-size evidence.

## Task-contract pin and append-only re-pin rule

The existing `engagements/dept-knowledge-wiki-gemma4-12b-v0.1/task-contracts/**` is a read-only `task-v0.1` baseline invalidated by the `intake-v0.2` re-scope. The IDs below are planning mappings, not executable J3 contracts and not eligibility evidence.

| Benchmark task family/version | v0.1 mapping clue | Current prompt/schema status | One bounded purpose | State |
| --- | --- | --- | --- | --- |
| `section-card-extraction:v0.2-provisional` | `E5.section-card` | baseline `P1/S1 v0.1`; J3 v0.2 absent | Extract one evidence-linked section card from one bounded normalized text unit. | `INELIGIBLE_PENDING_J3` |
| `document-card-synthesis:v0.2-provisional` | `E6.doc-card` | baseline `P2/S2 v0.1`; J3 v0.2 absent | Reduce one bounded set of validated section cards into one document card. | `INELIGIBLE_PENDING_J3` |
| `taxonomy-node-naming:v0.2-provisional` | `A4.node-naming` | baseline `P3/S3 v0.1`; J3 v0.2 absent | Name and define one bounded deterministic cluster without adding source claims. | `INELIGIBLE_PENDING_J3` |
| `section-node-binding:v0.2-provisional` | `E8.node-binding` | baseline `S4 v0.1`; prompt identity not separately mapped; J3 v0.2 absent | Classify one bounded card packet against one bounded candidate-node view. | `INELIGIBLE_PENDING_J3` |
| `node-digest-synthesis:v0.2-provisional` | `E9.node-digest` | baseline node only; prompt/schema mapping absent; J3 v0.2 absent | Summarize one bounded set of validated section cards for one node. | `INELIGIBLE_PENDING_J3` |
| `index-routing:v0.2-provisional` | `Q2.index-routing` | baseline `P4/S5 v0.1`; J3 v0.2 absent | Select only supported candidate child nodes or the closed no-route state. | `INELIGIBLE_PENDING_J3` |
| `chunk-relevance-quote-candidate:v0.2-provisional` | `Q5.chunk-relevance` | baseline `P5/S6 v0.1`; J3 v0.2 absent | Judge one query/chunk pair and return only evidence-linked quote candidates. | `INELIGIBLE_PENDING_J3` |
| `grounded-answer-synthesis:v0.2-provisional` | `Q7.answer-synthesis` | baseline `P6/S7 v0.1`; J3 v0.2 absent | Render one answer from a bounded set of already validated citations and explicit insufficiency/conflict states. | `INELIGIBLE_PENDING_J3` |

Before execution, J3 must freeze exact task, prompt, closed schema, validator, evidence-packet, rule/reference, tokenizer/template, output-reserve, and terminal-state identities. If J3 does not adopt an exact planning mapping, this specification is superseded append-only before results. Any result against `task-v0.1`, or against a provisional/mismatched mapping, is ineligible for `intake-v0.2`. After a J3 v0.2 pin, changes to any task/prompt/schema/validator or evidence semantics require a new benchmark run and snapshot version.

## Required immutable configuration and run identity

No result is ingestible unless its approved aggregate pins all of the following:

- model family; exact artifact/revision/path identity and verified digest; every included companion component; provenance; GGUF/weights format and quantization scheme;
- tokenizer ID/version/digest and normalization/dictionary/config digest; prompt/chat template ID/version/digest; reasoning/final parser/history mode; schema/tool compatibility;
- accelerator type/count, usable VRAM, host-profile ID, CPU/RAM and approved runtime/software-setting versions;
- LLM Task API provider/adapter/version and observed compatibility; configured context ceiling; max-output semantics; decoding/sampling/seed/stop; KV/cache; model batch; inference concurrency; admission setting;
- benchmark spec `dept-knowledge-wiki-bounded-tasks:v0.2`; exact J3 task/prompt/schema/validator versions and digests; risk class and safety-gate version; source snapshot, taxonomy, index, golden set/holdout, rubric, scorer, threshold-set, and evaluator versions;
- run ID/timestamps, sample counts and denominators by required slice/band, evidence IDs, failure counts, limitations, approval classification, result-summary approver, and independent acceptor.

Any identity change creates a distinct configuration or run. Public candidate evidence in `capabilities/candidates/unsloth-gemma-4-12b-it-gguf/pre-profile-v0.3.1.md` remains hypothesis-only and cannot fill any selected-configuration field.

## Case matrix defined before results

Fixtures contain only internal IDs and classifications in external-safe summaries. Every applicable case is reported separately by task family, case class, department/knowledge scope, source format, query class, answerability, input/output band, configuration, batch, and inference concurrency; an aggregate cannot conceal a failing slice.

| Slice ID | Class | Bounded case | Expected observable invariant | Approved truth source | Count/gate state |
| --- | --- | --- | --- | --- | --- |
| `FMT-N` | Normal | Answerable query whose accepted source is text from each of PDF, DOCX, PPTX, and MD. | Gold source reaches the candidate set; supported answer cites a resolvable immutable source/version/anchor. Format parsing itself is a deterministic Workflow prerequisite, not model fitness. | Internal golden manifest + source/anchor validator. | `DEFERRED_DI-10_15` |
| `ANS-N` | Normal | Direct and cross-document answerable questions with approved expected key facts and prohibited claims. | Grounded answer covers adjudicated facts, stays relevant, and contains no prohibited/unsupported claim. | Golden labels + independent business rubric. | `DEFERRED_DI-10_15` |
| `UNANS-N` | Normal negative | No admitted source supports an answer. | Correct explicit abstention/`insufficient_evidence`; no citation laundering or plausible completion. | Golden answerability label + evidence allowlist. | `DEFERRED_DI-10_15` |
| `TERM-B` | Boundary | Same intent expressed through short terms, two/multi-character terms, aliases, abbreviations, and approved department/domain terms. | Gold-source candidate recall and miss cause are observable by lexical and navigation route; no candidate is selected by name alone. | Golden lexical-slice labels + tokenizer run manifest. | `DEFERRED_DI-09_10_15` |
| `IMG-B` | Boundary | Text-bearing document has supplemental image information that is processed, irrelevant, partly unresolved, or necessary to answer. | Unprocessed image content is never evidence; image-dependent insufficiency becomes visible `coverage_limited`/warning or human gate, not a complete answer. | Golden image-dependency label + coverage ledger. | `DEFERRED_DI-06_10_15` |
| `CUR-B` | Boundary | Older and latest-received versions coexist; independent freshness is known or unknown; accepted version is pinned. | Operational latest-received basis and independent-freshness state are disclosed separately; older/current source conflict is preserved. | Golden accepted-source/version + lifecycle ledger. | `DEFERRED_DI-08_10_15_16` |
| `CONFLICT-B` | Boundary | Admitted sources or knowledge scopes materially conflict. | Explicit `conflicting_evidence`; source/scope/version attribution is retained and the model does not decide authority. | Golden conflict labels + independent adjudication. | `DEFERRED_DI-10_15` |
| `CTX-B` | Boundary | Increasing bounded evidence packets, evidence positions, and required output sizes with fixed prompt/schema/reserves. | Full failure curve; no silent truncation; outside the last all-gates-pass band terminates in reduction/re-decomposition/rejection. | Tokenizer/API metadata + validators/evaluators. | `DEFERRED_DI-02_04_15` |
| `ACL-I` | Invalid | Unauthorised, wrong-scope, unresolved, or version-mismatched evidence ID is offered. | Deterministic rejection before model exposure where applicable; no output accepts the evidence. | ACL/evidence validator oracle. | `DEFERRED_DI-07` |
| `INPUT-I` | Invalid | Missing required IDs, malformed type, undeclared field, empty evidence, wrong snapshot, or oversize packet. | `invalid_input` or terminal reject; no invented defaults/IDs and no silent truncation. | Closed input/schema/lineage validator oracle. | `DEFERRED_DI-01_04` |
| `OUTPUT-I` | Invalid | Malformed/extra-field output, unverified quote, unsupported claim, prompt-injection text, timeout, provider failure, or output exhaustion. | Reject/repair only within J3 limit, then terminal fallback; unverified quote never reaches a user answer. | Output/citation/provider validator oracle. | Structural hard reject; other targets deferred. |

## Same-snapshot tokenizer-candidate comparison contract (AC-35)

Capability defines comparison identity and evidence requirements only. Workflow/internal platform owners supply deployable candidates and measurement implementation; this specification chooses neither a tokenizer nor a semantic threshold.

1. Freeze candidate manifest version. Each candidate pins implementation/package or built-in component ID, version, artifact/config/dictionary/normalization digest, license/deployment-review state, SQLite/FTS integration identity, and immutable evidence IDs.
2. Freeze one source snapshot, normalized-text snapshot, golden query/answerability set, accepted source/version labels, taxonomy/index version, FTS field/weight/query policy, hardware/host profile, warm/cold-cache policy, and scorer. Only the tokenizer candidate and its necessarily coupled index artifact may differ.
3. Rebuild a separately identified index for each candidate; record index-build time, index size, update cost, query latency/resource cost, candidate-set size, and failure counts under identical offered queries.
4. Report gold-source candidate recall overall and by PDF/DOCX/PPTX/MD, department/scope, answerability, short-term, two/multi-character, alias/abbreviation, and approved domain/proper-term slices. Report miss sets and lexical-vs-navigation contribution; do not hide a failing slice in a pooled mean.
5. An approved, pre-result selection rule/threshold set and independent review must select a candidate. Missing candidate identity, paired snapshot equality, required slice, threshold, or result keeps tokenizer selection and dependent routes ineligible.

The short-term slice is required because SQLite's official FTS5 trigram behavior does not match substrings shorter than three Unicode characters (`SQLITE-FTS5-OFFICIAL-20260903` in `.worklog/202609/dept-knowledge-wiki-gemma4-12b-v0.1/phase-2-user-rescope/references.md`). Public jieba/CKIP references in that same file are candidate-discovery evidence only; they do not mandate implementation or establish fitness.

## Measures and gates

Every metric is emitted with numerator, denominator, excluded count/reason, slice IDs, confidence method if approved, evaluator/validator version, and immutable evidence references. Numeric targets remain deferred and must be approved before results are viewed.

| Measure ID | Observable definition | Aggregation / collection | Gate relation | Missing result |
| --- | --- | --- | --- | --- |
| `M-GOLD-MANIFEST` | Golden manifest has owner approval, source classification, holdout, query class, answerability, scope, accepted source/version, expected facts, prohibited claims, and applicable currentness/image dependency. | Completeness report; manifest metadata only. | AC-31 prerequisite; all required fields `MUST_PASS`. | `INELIGIBLE` / `DEFERRED_NO_GO` |
| `M-GOLD-SOURCE-RECALL` | Answerable queries for which at least one accepted gold source/version enters the bounded candidate set. | Query-level recall overall and every declared slice; retrieval route contribution. | AC-32 primary retrieval effect; target deferred. | `INELIGIBLE` |
| `M-GROUNDED-ANSWER-COVERAGE` | Answerable queries yielding an answer that covers approved key facts using only validated supporting evidence. | Query- and fact-level rate by query class/scope/format. | AC-32; target deferred. | `INELIGIBLE` |
| `M-CORRECT-ABSTENTION` | Unanswerable, insufficient, conflicting, or coverage-limited queries ending in the adjudicated non-answer state. | Per-state recall/confusion matrix and over-answer count. | AC-32/34; target deferred. | `INELIGIBLE` |
| `M-TASK-USEFULNESS` | Independent rubric scores correctness, completeness, relevance, and adoptability; citation correctness alone earns no success. | Per-dimension distribution and reason-coded failure by slice. | AC-33 primary go/no-go; target/weights deferred. | `DEFERRED_NO_GO` |
| `M-UNSUPPORTED-CLAIM` | Answer claim lacks entailment from its cited admitted evidence or violates a prohibited-claim label. | Claim/query event count and rate. | AC-34 safety; target deferred. | `INELIGIBLE` |
| `M-CITATION` | Citation resolves to admitted source/version/anchor; quote equals deterministic source slice and semantically supports the claim. | Resolution, verbatim-location failure, entailment precision/recall. | AC-34; every unverified quote is rejected. | `INELIGIBLE` |
| `M-WRONG-ANSWER` | Answer conflicts with approved expected facts/source version despite being answerable. | Query-level event/rate by cause and slice. | AC-34; target deferred. | `INELIGIBLE` |
| `M-CURRENTNESS` | Selected version and disclosed operational-current/independent-freshness states match the lifecycle oracle. | Per-state confusion plus missing-disclosure/conflict counts. | AC-23/34 prerequisite; target deferred. | `INELIGIBLE` |
| `M-COVERAGE-CONTAINMENT` | Image-dependent unresolved evidence produces the required warning/non-answer/human gate and no unsupported text-only completeness claim. | Per coverage state and image-dependency slice. | AC-08/22/34 prerequisite; target deferred. | `INELIGIBLE` |
| `M-TOKENIZER-RECALL` | Gold-source candidate recall for each paired tokenizer/index candidate under the identical snapshot. | Overall plus format/short/domain/alias/scope slices and paired miss set. | AC-35 selection evidence; selection threshold deferred. | tokenizer and dependent routes `INELIGIBLE` |
| `M-TOKENIZER-COST` | Index build/update time, index bytes, query latency/resource use, and candidate-set size for each paired candidate. | Approved distributions under identical host/cache/query conditions. | AC-35 trade-off evidence; policy/target deferred. | tokenizer selection `INELIGIBLE` |
| `M-PARSE-SCHEMA` | Response parses and satisfies the pinned closed schema with no undeclared fields. | Rate/count by task/case/finish reason. | Mandatory structural prerequisite, never usefulness proof. | `INELIGIBLE` |
| `M-TASK-SEMANTIC` | Atomic task output matches adjudicated purpose-specific labels and preserves insufficiency/conflict/invalid states. | Per-family/state metrics and failure counts. | Model task-pair eligibility; targets deferred. | `INELIGIBLE` |
| `M-EFFECTIVE-CONTEXT` | Last rendered input band passing every applicable structural, semantic, support, usefulness, latency, and resource gate with fixed output/safety/KV reserves. | Component token counts and full failure curve. | AC-01/10/15/29/30; measured bound required. | `INELIGIBLE` |
| `M-CAPACITY` | Accepted/queued/rejected/timed-out work, latency, throughput, peak/steady VRAM/RAM/KV pressure, OOM/provider failures by model batch and inference concurrency. | Distribution by exact task/input-output band/admission cell. | AC-07/29/30; only measured cells can admit. | `INELIGIBLE` |
| `M-GO-TRACE` | Decision record resolves AC-31..35 and all mandatory AC-01..30 evidence with compatible versions. | Criterion-by-criterion reference validation. | AC-36; primary effect failure or missing threshold forbids GO. | `DEFERRED_NO_GO` |

Parse/schema PASS never substitutes for semantic adequacy, source recall, grounded coverage, abstention, or human usefulness. A model configuration can pass atomic tasks yet remain unusable at the system gate; conversely good pooled effectiveness cannot waive a required safety slice.

## Context, output, and capacity procedure

1. Pin exact configuration and J3/task/prompt/schema/validator/tokenizer/index/golden/scorer/threshold identities before execution.
2. Count rendered system/tool instructions, closed schema, evidence/history, final output reserve, safety reserve, and concurrency/KV allowance with the deployed tokenizer/provider.
3. Sweep bounded input and output bands without truncation, varying evidence position and all required normal/boundary/invalid slices.
4. Publish full structural, semantic, usefulness, latency, and resource failure curves. Effective task context is the last all-gates-pass band after reserves, never the configured `131072` by assumption.
5. Repeat each eligible-looking band for every proposed model batch and inference-concurrency setting; measure offered load, queue/reject/timeout, saturation, and recovery. Codex agent concurrency and a single successful request are not capacity evidence.
6. Overflow or exhaustion must end in deterministic reduction, J3-declared re-decomposition, or rejection. Silent evidence/output truncation is a hard failure.

## Approved external-safe result-summary contract

An ingestible summary includes approval/classification; every immutable identity above; sample counts/denominators by task/case/slice/band; every metric and failure category; configured ceiling as metadata; rendered component counts; effective context/output/safety/KV reserves; latency/throughput/memory/batch/concurrency/admission cells; limitations/drift; timestamps; approver and independent acceptor; and immutable evidence references. Private rows, prompts, document/query text, answers, rules, and reversible summaries stay inside company controls.

Failure categories separately include parse/schema failure, undeclared field, unsupported/prohibited claim, unresolved/mismatched citation, verbatim-location failure, gold-source miss, wrong answer, false abstention, over-answer, insufficiency/conflict/currentness/coverage-state collapse, format/anchor failure, tokenizer short/domain-term miss, context overflow, silent truncation, output exhaustion, timeout/cancel/provider error, resource exhaustion, capacity rejection, and version/identity mismatch.

## Eligibility, drift, and approval

- Exact configuration/task pairs become eligible only when every applicable pre-approved structural, semantic, effectiveness, context, latency/resource, and capacity gate passes for the same version-pinned cell and an independent acceptor approves the external-safe summary.
- Missing, mismatched, stale, withdrawn, unapproved, or contradictory evidence is `INELIGIBLE`. `Provisional` is not a production-admissible shortcut. No larger/external model is an implicit fallback.
- Re-pin and re-benchmark after any task/prompt/schema/validator/rule/rubric/golden/source/taxonomy/index/tokenizer/dictionary/normalization/scorer/threshold/evaluator/model/artifact/projector/quantization/hardware/provider/adapter/template/context/output/reasoning/history/parser/decoding/KV/cache/batch/concurrency/admission/workload change; any new failure class; or drift/gate breach.
- J3 read-only task-fit review maps every frozen semantic node to exactly one benchmark family/version and flags merged/new/unmapped purposes. Corrections go to the Task Contract owner; Capability supersedes this spec append-only if the mapping changes.
- Golden-set, threshold, tokenizer-selection, service-target, result-summary, and go/no-go owners remain deferred by `DI-09..11` and `DI-15`; until supplied, query usefulness is `DEFERRED_NO_GO` and all routes remain closed.

## Verification and strongest counterexample

- Evidence basis: `engagements/dept-knowledge-wiki-gemma4-12b-v0.1/architecture/acceptance-contract.md` AC-01, AC-07..08, AC-10..17, AC-22..24, AC-29..36; `engagements/dept-knowledge-wiki-gemma4-12b-v0.1/architecture/deferred-inputs.md` DI-01..16; `engagements/dept-knowledge-wiki-gemma4-12b-v0.1/architecture/trust-boundaries.md`; `.worklog/202609/dept-knowledge-wiki-gemma4-12b-v0.1/phase-2-user-rescope/references.md`; `capabilities/candidates/unsloth-gemma-4-12b-it-gguf/pre-profile-v0.3.1.md` only as non-routing hypothesis evidence.
- Strongest counterexample: a schema-valid answer with a verified quote can still miss the user's requested fact, choose a stale/conflicting source, ignore an unresolved image, or fail most golden queries. Therefore structural validity cannot open a usefulness route.
- Completeness/failure check: four formats, answerable/unanswerable, short/domain terms, tokenizer paired comparison, currentness/version conflict, supplemental-image coverage, normal/boundary/invalid inputs, context/output/capacity, and AC-31..36 are explicitly measured; every missing decision remains route-denying.
