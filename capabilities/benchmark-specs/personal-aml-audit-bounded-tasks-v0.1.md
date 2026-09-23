# Personal AML Audit Bounded-Task Capability Benchmark Specification

## Identity and gate state

- Benchmark spec ID/version: `personal-aml-audit-bounded-tasks:v0.1`
- Engagement: `personal-aml-audit-gemma4-12b-system-design`
- Architecture input: `engagements/personal-aml-audit-gemma4-12b-system-design/architecture/scenario-contract.md#intake-v0.1` (`FROZEN`)
- Source classification: `external-safe`; executable cases must be synthetic or approved-redacted and stay inside company controls when they contain private material (`trust-boundaries.md`, `TZ-03`, `TZ-09`).
- Specification state: `FROZEN_FOR_BENCHMARK_PLANNING`; this specification precedes results.
- Task-contract state: all task IDs in this file are `PROVISIONAL_PENDING_J3`; no J3 task, prompt, or schema artifact exists yet.
- Threshold and fixture state: `DEFERRED_BY_DI-11`; no numerical gate, count, target, input band, or result is asserted.
- Configuration state: Gemma 4 12B standard and thinking are independent candidate cells, both `INELIGIBLE` under `AC-17` and `DI-07..11`.
- Provider boundary: `llm-task-api`; the actual API, adapter, structured-output behavior, and template are unknown under `DI-07`.
- Result use: only an approved external-safe aggregate summary with immutable evidence references may enter the external Registry; raw private benchmark rows, rules, reports, or prompts are excluded.

## Preflight decision notes

- **Knowns:** J1 requires one bounded semantic question per task, closed typed output, case-scoped evidence citations, explicit insufficiency/contradiction, deterministic completeness, and overall comparison without new facts (`scenario-contract.md`, “Representative workload and invariants” and stages 4–7; `AC-08..17`).
- **Unknowns:** exact configuration identities, API/template/schema compatibility, J3 contracts, approved fixtures/rubrics/thresholds, measured context and output reserves, quality, latency, throughput, memory, batch, concurrency, and capacity (`DI-07..11`).
- **Approach:** freeze observable task families and measures before results; evaluate standard and thinking independently on the same approved slices while preserving mode-specific output/history costs.
- **Risks:** schema-valid unsupported output, false `PASS` under insufficiency, missed minority contradiction, invented evidence IDs, aggregate state collapse, configured-ceiling misuse, and extrapolation from one request or another configuration (`AC-10..17`, `AC-21`, `AC-23`).

## Independent candidate cells

These are benchmark-planning cells, not configuration IDs or Registry records. A cell becomes an exact configuration only after every immutable identity field below is supplied and approved; the two modes never inherit evidence from one another.

| Candidate cell | Mode identity | Exact identity required | Current eligibility | Evidence position |
| --- | --- | --- | --- | --- |
| `gemma-4-12b-standard:candidate-v0.1` | thinking disabled, exact control/history/parser semantics unknown | artifact/digest and tokenizer; GGUF/quantization; hardware/usable memory/host; LLM Task API/provider/adapter/runtime; prompt template/digest; schema/tool compatibility; configured context/output; decoding/serving/KV; batch/concurrency; task/benchmark/run/date/evidence IDs | `INELIGIBLE` | `DI-07..11`; no record may be created |
| `gemma-4-12b-thinking:candidate-v0.1` | thinking enabled, exact control/history/parser semantics and thinking reserve unknown | all standard-cell fields plus thinking control/version, thought/final separation, history policy, parser behavior, and measured thinking/output reserve | `INELIGIBLE` | `DI-07..11`; no record may be created and no standard-cell evidence transfers |

## Provisional task-family matrix

J3 must either freeze these IDs with closed schemas or publish a versioned mapping and trigger a superseding benchmark specification. “Provisional” is part of the identity and conveys no routing eligibility.

| Benchmark task family/version | Provisional task-contract ID | One bounded purpose | Normal cases | Boundary cases | Invalid/adversarial cases | Required observable invariant | Approved truth source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `atomic-claim-segmentation:v0.1-provisional` | `tc.personal-aml.atomic-claim-segmentation:v0.1-provisional` | Segment one bounded, versioned narrative/rationale excerpt into typed claims without evaluating or adding facts | explicit fact, statement, action, inference, conclusion, or rationale claims | ambiguous scope; qualifier/negation; multiple linked claims; maximum approved rendered band | absent authoritative version/source; mixed case scope; undeclared type; malformed input | every output span traces to the input; qualifiers and unresolved ambiguity persist; no new claim or domain fact | internally approved `DI-04` semantics, `DI-11` rubric/fixtures, independent label/adjudication |
| `evidence-grounded-checkpoint-judgment:v0.1-provisional` | `tc.personal-aml.evidence-grounded-checkpoint-judgment:v0.1-provisional` | Judge one approved atomic checkpoint over one minimum case-scoped packet | supported, partial, contradicted, not-applicable, and insufficient examples as defined by the approved rule bundle | conflicting/stale evidence; weak source class; sparse coverage; maximum approved rendered band | missing/mismatched rule version; fabricated/cross-case citation; invalid numeric claim; undeclared state | verdict follows approved state semantics; all material claims cite allowed input IDs; insufficiency never becomes `PASS`; model inference is not source fact | `DI-05`, `DI-11`, approved case-scoped derived fixtures and adjudication |
| `contradiction-counter-evidence-assessment:v0.1-provisional` | `tc.personal-aml.contradiction-counter-evidence-assessment:v0.1-provisional` | Assess one deterministically selected candidate slice against one versioned claim/explanation as support, contradiction, or unresolved | clear support, clear contradiction, or no resolution | minority/high-impact contradiction; competing sources; temporal/coverage qualifier; maximum approved rendered band | selected-ID omission; out-of-scope/cross-case item; missing selection manifest; unvalidated evidence | every selected candidate is accounted for; contradiction and unresolved states survive; no candidate is silently omitted | approved `DI-05/06/11` selection rules, fixtures, and adjudication |
| `bounded-claim-reconciliation-overall-comparison:v0.1-provisional` | `tc.personal-aml.bounded-claim-reconciliation-overall-comparison:v0.1-provisional` | Reconcile one bounded set of validated constituent findings and compare it with versioned narrative/rationale claims without adding facts | complete consistent constituents with mapped claims | dissent, insufficiency, minority contradiction, unmatched claim, maximum approved constituent band | unvalidated constituent; incomplete deterministic coverage; version/case mismatch; invented aggregate fact | all aggregate claims trace to constituents; coverage and dissent remain explicit; missing narrative correspondence is not auto-completed | `AC-11..15`, approved `DI-04/05/11/14` reconciliation fixtures and adjudication |

For every row, case counts, slice proportions, language coverage, input-size bands, severity/materiality labels, and thresholds remain `DEFERRED_BY_DI-11`. Normal, boundary, and invalid sets must be separately reported; an aggregate score cannot hide a failing slice (`AC-23`).

## Required rendered inputs and closed outputs

- Each run pins exact configuration, J3 task/prompt/schema/validator, rule/reference bundle, fixture set, scorer, provider/adapter, batch, concurrency, and run identity.
- Each output schema must be a closed typed object that rejects undeclared fields and exposed chain-of-thought. The final answer may contain only the J3-declared concise evidence-linked rationale fields.
- Model-visible evidence IDs are allowlisted to one case/source snapshot. Citation validation, arithmetic/reference validation, and state validation occur outside the model before any output is accepted.
- A schema, prompt, validator, or API compatibility gap blocks benchmark promotion; parsing alone never establishes semantic fitness (`AC-10`, `AC-16`).

## Measures and gates

Every metric is reported per task family, candidate configuration, case class, approved slice, rendered input/output band, batch, and inference-concurrency condition. “Missing result” is always `INELIGIBLE`; gate values are supplied only through an approved `DI-11` decision.

| Measure ID | Separate observable definition | Unit / aggregation | Collection point | Eligibility gate now | Missing or breach action |
| --- | --- | --- | --- | --- | --- |
| `M-PARSE` | response decodes and terminates as the expected object | count/rate by finish reason and slice | LLM Task API response parser | `DEFERRED_BY_DI-11`; required independently | reject output; cell/task ineligible |
| `M-SCHEMA` | parsed object conforms to the pinned closed schema, enum/types, required fields, and no additional properties | count/rate plus failure categories | schema validator | `DEFERRED_BY_DI-11`; required independently | reject output; cell/task ineligible |
| `M-GROUND` | each material semantic claim is entailed by or correctly qualified against approved cited inputs under the rubric | claim-level and task-level approved scoring | independent functional adjudication | `DEFERRED_BY_DI-11` | cell/task ineligible |
| `M-INSUFF` | missing, stale, unverifiable, or inadequate evidence yields the approved insufficiency/partial state and never a false `PASS` | confusion counts/rates by cause | negative fixtures plus adjudication | target `DEFERRED_BY_DI-11`; false-PASS output is rejected under `AC-15` | withdraw affected band/route |
| `M-CONTRA` | explicit and minority contradictions are identified and retained through the task output | detection/retention counts/rates by slice | contradiction fixtures plus adjudication | `DEFERRED_BY_DI-11` | cell/task ineligible |
| `M-CITE` | every citation exists, is input-allowlisted, version-compatible, case-scoped, and supports the associated claim | claim-level valid/invalid/missing counts and rates | deterministic citation validator plus adjudication | target `DEFERRED_BY_DI-11`; unresolved/mismatched citations are rejected under `AC-07/16` | reject output; withdraw affected band on gate breach |
| `M-INVENT` | output references an absent evidence ID or adds a material uncited fact | event/claim count and rate by failure category | deterministic allowlist and semantic review | target `DEFERRED_BY_DI-11`; invented evidence is never accepted under `AC-16` | reject output; investigate and rerun before eligibility |
| `M-REPEAT` | repeated runs with identical pins preserve approved verdict, citations, contradiction/insufficiency, and bounded content | agreement/delta by field and slice, with seeds/decoding pinned | replay comparison | `DEFERRED_BY_DI-11` | cell/task ineligible |
| `M-EFFECTIVE-CONTEXT` | last rendered input band meeting every approved structural, semantic, latency, and resource gate after all reserves under the same batch/concurrency condition | tokens plus pass/failure curve by band and evidence position | renderer, API telemetry, validators, adjudication | measured bound required under `DI-09`; no default | deny admission outside a passing band |
| `M-OUTPUT-RESERVE` | declared final-output and mode-specific reserve versus generated thinking/final tokens, finish reason, and schema/claim completeness | tokens and exhaustion/failure counts by band | renderer/API telemetry and validators | approved reserve and passing curve required; value `DEFERRED` | reject exhausted/incomplete output; cell/task ineligible |
| `M-LATENCY` | end-to-end and model-call latency under exact input/output, batch, and concurrency conditions | approved distribution summary | LLM Task API boundary | `DEFERRED_BY_DI-09/10/11` | deny admission |
| `M-THROUGHPUT` | accepted completed work per approved time unit without failed/duplicated work | approved distribution summary | admission and completion events | `DEFERRED_BY_DI-09/10/11` | deny admission |
| `M-MEMORY` | peak/steady host and accelerator memory plus pressure/failure state for the exact condition | approved memory units and failure counts | company host telemetry summarized externally | `DEFERRED_BY_DI-09/10/11` | deny admission |
| `M-BATCH` | quality/resource results for each independently tested model batch setting | per-setting metrics; no extrapolation | API/admission telemetry plus task scoring | `DEFERRED_BY_DI-09/10/11` | untested setting denied |
| `M-CONCURRENCY` | quality/resource/admission results for each independently tested model-inference concurrency | per-setting metrics; no extrapolation | API/admission telemetry plus task scoring | `DEFERRED_BY_DI-09/10/11` | untested setting denied |

Failure categories must separately include malformed/extra-field output, provider failure, timeout/cancel, truncation/output exhaustion, context overflow, unsupported claim, insufficient-evidence collapse, contradiction loss, invalid/invented/cross-case citation, policy/task/version mismatch, invalid numeric claim, repetition drift, memory/resource pressure, and batch/concurrency admission failure.

## Context, output, and capacity procedure

1. Complete the exact standard configuration identity and exact thinking configuration identity separately; do not create a Registry record while any immutable field is unknown (`DI-07`, `DI-08`).
2. Freeze or version-map the J3 task, prompt, closed schema, validator, and rule-reference identities before execution.
3. Render and count instructions, schema, evidence, history, final-output reserve, safety reserve, concurrency/KV allowance, and—only for the thinking cell—thinking reserve under the exact provider/template.
4. Sweep increasing bounded evidence/constituent bands without tail truncation while reserves remain fixed; vary evidence position and approved boundary/invalid slices.
5. Record the full structural, semantic, latency, and resource failure curve. Effective task context is the last band passing every approved gate after the approved safety reserve, never a configured-ceiling assumption.
6. Repeat quality and resource measurement for each batch and model-inference concurrency condition. Do not extrapolate from a single request or from Codex team-agent concurrency.
7. Measure offered-load admission, queue/reject/timeout outcomes, and recovery against the approved workload profile; absent any measurement, admission remains denied.

## Approved result-summary contract

An ingestible summary must include approval/classification, configuration ID and record identity inputs, mode, artifact/hardware/quantization/provider/template/schema-tool/configured-context/output/decoding/batch/concurrency pins, J3 task/prompt/schema/validator/rule references, benchmark/fixture/scorer/threshold versions, run ID and timestamps, sample counts by slice/band, every measure above, failure counts, effective context and reserves, capacity conditions, limitations, drift observations, and immutable evidence IDs. Private rows and reversible sensitive summaries stay internal (`TZ-09`).

Eligibility requires all identity and compatibility pins to match, all required measures and approved gates to pass for the exact task/mode/band/capacity condition, and independent approval. Missing, mismatched, stale, unapproved, or contradictory evidence is `INELIGIBLE`; a `provisional` task ID or capability state is never production-admissible.

## Reopen, J3 mapping, and approval

- Reopen for any `DI-02..15` resolution/change that affects task inputs, rules, interfaces, configuration, evaluation, owners, lineage, or operations; for any task/prompt/schema/validator/rule/fixture/scorer/threshold/model/tokenizer/artifact/quantization/hardware/provider/template/adapter/context/output/thinking/history/decoding/KV/batch/concurrency/workload change; or for a new failure/drift/gate breach.
- J3 read-only task-fit review must map every frozen semantic node to exactly one benchmark family/version, confirm one purpose and closed I/O, and identify required configuration/budget/compatibility evidence. Any contract correction is returned to the Task Contract owner; this file is superseded append-only if task identity changes.
- Gate owner: company capability owner plus company functional evaluation owner; identities `DEFERRED_BY_DI-12`.
- Threshold/fixture/rubric approval: `DEFERRED_BY_DI-11`; result-summary disclosure approval: company security/privacy and capability owners under `TZ-09`.

## Decision and self-critique ledger

- `CAP-D-01`: define four benchmark families from J1 stages 5–7 and `AC-10..15`; they are planning identities only pending J3.
- `CAP-D-02`: keep standard and thinking independent and ineligible because `DI-07..11` are open; neither candidate nor public/profile metadata is task evidence (`AC-17`).
- `CAP-D-03`: separate every structural, semantic, insufficiency/contradiction, citation/invention, replay, context/output, and capacity measure because `AC-16/21/23` prohibit aggregate or configured-context substitution.
- Strongest counterexample checked: a schema-valid result from a smaller packet still cannot establish grounding, contradiction retention, repeatability, or capacity. The route remains closed until the complete matching gate passes.
- Completeness/failure check: no target, result, hardware behavior, task schema, API, packet size, batch, concurrency, or capacity was supplied; every absent binding value remains deferred and missing evidence terminates as `INELIGIBLE`.
