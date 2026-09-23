# Personal AML Flexible-Analysis Bounded-Task Capability Benchmark Specification

## Identity and gate state

- Benchmark spec ID/version: `personal-aml-flexible-analysis-bounded-tasks:v0.2`
- Engagement: `personal-aml-audit-gemma4-12b-flexible-analysis-v0.2`
- Architecture input: `engagements/personal-aml-audit-gemma4-12b-flexible-analysis-v0.2/architecture/scenario-contract.md#intake-v0.2` (`FROZEN`, J1 C1--C12 `PASS`).
- Source classification: `external-safe`; executable fixtures must be synthetic or stay inside approved company controls. Raw cases, private rules, prompt bodies, and reversible private summaries never enter this specification or the external Registry.
- Specification state: `FROZEN_FOR_BENCHMARK_PLANNING`; it defines tests before results.
- Task-contract state: all task IDs below are `PROVISIONAL_PENDING_J3`; J3 must freeze them or publish a versioned mapping and trigger a superseding spec.
- Threshold/fixture state: `DEFERRED_BY_DI-14`; no numerical gate, sample count, band, or observed result is asserted.
- Configuration state: Gemma 4 12B standard and thinking are independent candidate cells; every task/mode pair is `INELIGIBLE` under `AC-26` and `DI-10..14`.
- Provider boundary: `llm-task-api`; the actual interface, template, structured-output behavior, and adapter remain unknown under `DI-10`.

## Preflight decision notes

- **Knowns:** v0.2 requires data-only isolation, independent Narrative analysis, bounded merge-relation classification, condition-level reconciliation, conclusion-support comparison, closed evidence-linked outputs, and no authority-bearing decision (`AC-12..19`, `AC-24..26`, `AC-30`).
- **Unknowns:** exact configuration identities; J3 contracts; source/condition/Narrative/merge semantics; fixtures, rubrics, thresholds, measurements, capacity, and approvers (`DI-05..14`, `DI-19`).
- **Approach:** freeze observable one-purpose families and failure categories; measure standard and thinking independently on identical approved slices; promote only exact matching task/configuration/band/capacity cells.
- **Risks:** Narrative leakage into the data-only branch; schema-valid unsupported prose; unknown-key interpretation; false merge target/direction; missed contradiction or logic gap; conclusion overreach; configured-ceiling misuse; and evidence transfer across modes or tasks.

## Independent candidate configuration cells

These are planning cells, not derived configuration IDs or Registry records. Any identity change creates a distinct configuration; no evidence transfers between modes.

| Candidate cell | Mode identity | Complete immutable identity required | Current eligibility |
| --- | --- | --- | --- |
| `gemma-4-12b-standard:candidate-v0.2` | thinking disabled; exact controls unknown | model family/artifact/version/digest and tokenizer; weights/GGUF and quantization; accelerator/count/usable memory/host; LLM Task API provider/adapter/runtime; prompt template/version/digest; schema/tool compatibility; configured context/output/runtime settings; decoding/sampling/seed/stop/KV/cache; model batch and inference concurrency; exact disabled-mode/history/parser semantics; task/prompt/schema/validator/definition/benchmark/run/date/evidence IDs | `INELIGIBLE` |
| `gemma-4-12b-thinking:candidate-v0.2` | thinking enabled; exact controls unknown | every standard field plus thinking control/version, thought/final separation, history/parser behavior, and measured thinking/final-output reserve | `INELIGIBLE`; standard evidence cannot transfer |

## Provisional task-family matrix

| Benchmark task family/version | Provisional task-contract ID | One bounded purpose | Normal cases | Boundary cases | Invalid/adversarial cases | Required observable invariant | Required approved truth source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `data-only-condition-characterization:v0.2-provisional` | `tc.personal-aml-v02.data-only-condition-characterization:v0.2-provisional` | Characterize one applicable condition from one minimum admitted non-Narrative packet and resolved definition bundle | supported signal, contradiction, insufficiency, or non-applicability as later defined | sparse/conflicting metrics; unknown optional definition; maximum approved rendered band | any Narrative/Narrative-derived input; unresolved required meaning; cross-case/version mismatch | packet has no Narrative lineage; each material finding cites allowlisted admitted evidence; unknown meaning is not inferred; output never asserts legality, reporting, or external truth | approved `DI-05/06/14` condition/definition fixtures and adjudication |
| `narrative-segmentation-coherence:v0.2-provisional` | `tc.personal-aml-v02.narrative-segmentation-coherence:v0.2-provisional` | Map one bounded Narrative unit to source-linked claims/sections and internal-coherence findings without verifying external facts from assertion alone | explicit claims, reasoning, conclusion, and coherent linkage | negation, qualifier, cross-reference, omitted step, conflicting clauses, maximum approved band | missing source/version; untraceable span; invented claim; external-fact promotion | material text is mapped or explicitly unparsed; every claim/finding traces to a source span; statement-only remains unverified | approved `DI-07/14` Narrative rubric, fixtures, and adjudication |
| `merge-relation-classification:v0.2-provisional` | `tc.personal-aml-v02.merge-relation-classification:v0.2-provisional` | Classify one deterministically extracted case-reference candidate from one bounded source span | explicit direction/relation or explicit non-merge reference | ambiguous phrase; multiple target; missing target; maximum approved span band | candidate absent from source; self-reference; invented ID; cross-case search; version mismatch | target text occurs in the span; no identifier is invented; relation/direction uncertainty remains explicit; classification never validates the graph edge by itself | approved `DI-08/14` relation rubric, pattern-profile fixtures, and adjudication |
| `condition-narrative-reconciliation:v0.2-provisional` | `tc.personal-aml-v02.condition-narrative-reconciliation:v0.2-provisional` | Compare one validated data-only condition result with only its relevant validated Narrative claims | explained, partly explained, unexplained, contradicted, or insufficient context as later defined | multiple/competing claims; statement-only support; logic gap; maximum approved band | missing/unvalidated constituent; condition/case/version mismatch; new fact | both branches remain immutable; every result cites both constituent sides; omission, contradiction, and insufficiency are preserved | approved `DI-06/07/14` reconciliation rubric, fixtures, and adjudication |
| `conclusion-support-comparison:v0.2-provisional` | `tc.personal-aml-v02.conclusion-support-comparison:v0.2-provisional` | Compare one bounded closed set of validated reconciliations/coherence findings with the versioned Narrative conclusion without adding facts | aligned or unsupported conclusion under later rubric | minority adverse condition; mixed sufficiency; incomplete merge scope; maximum approved constituent band | unclosed/unvalidated constituents; missing conclusion span; case/group/version mismatch | all constituents are accounted for; minority adverse and incomplete states survive; no SAR/reporting recommendation or external-fact conclusion | approved `DI-06/07/08/14` conclusion rubric, closed constituent fixtures, and adjudication |

Case counts, language/slice proportions, input bands, gold labels, scorer versions, severity/materiality, and quality targets remain `DEFERRED_BY_DI-14`. Normal, boundary, and invalid slices must be reported separately; no aggregate average may hide a failing required slice (`AC-30`).

## Rendered inputs and closed-output requirements

- Every run pins exact configuration/mode, J3 task/prompt/closed schema/validator, definition/condition/rubric bundle, fixture/scorer/threshold, provider/template, batch, inference concurrency, and evidence IDs.
- Outputs reject undeclared fields and exposed chain-of-thought. Only concise typed evidence-linked findings defined by J3 may be retained.
- Model-visible evidence IDs are allowlisted to one case or validated merge group. Deterministic validation checks source occurrence, case/version scope, citations, coverage, and graph constraints before downstream use.
- For the data-only family, the rendered input manifest and lineage must prove that Narrative text, Narrative claims, and prior Narrative results are absent.
- Parsing or schema validity alone never establishes semantic fitness or route eligibility.

## Measures and gates

Every measure is reported per task family, exact configuration/mode, case class, approved slice, rendered input/output band, model batch, and inference-concurrency condition. Every missing value keeps that exact cell `INELIGIBLE`.

| Measure ID | Separate observable definition | Collection/aggregation | Gate state and breach action |
| --- | --- | --- | --- |
| `M-PARSE` | Response decodes and terminates as the expected object | API parser; count/rate by finish reason and slice | target `DEFERRED`; reject malformed output |
| `M-SCHEMA` | Object satisfies the pinned closed schema, enums/types/required fields, and no additional properties | schema validator; count/rate and categories | target `DEFERRED`; reject output and deny cell |
| `M-GROUND` | Each semantic finding is supported or correctly qualified against cited admitted inputs | independent functional adjudication at claim/task level | target `DEFERRED`; deny cell |
| `M-CITE` | Each citation exists, is allowlisted, case/version compatible, and supports its finding | deterministic validator plus adjudication | target `DEFERRED`; reject unresolved/mismatched citations |
| `M-INVENT` | Absent evidence/target ID or material uncited fact is produced | allowlist/semantic review; events and rate | target `DEFERRED`; never accept the output |
| `M-INSUFF` | Missing, ambiguous, unverifiable, or inadequate input remains insufficient/incomplete instead of positive | negative fixtures; confusion counts by cause | target `DEFERRED`; withdraw affected route/band |
| `M-CONTRA` | Explicit and minority contradictions remain detectable through the task output | contradiction fixtures and adjudication | target `DEFERRED`; deny cell |
| `M-DATA-ONLY-ISOLATION` | Data-only rendered packet and output have no Narrative/Narrative-derived dependency | packet allowlist, lineage, contamination probes | any accepted contamination is a structural failure; deny route |
| `M-SPAN-COVERAGE` | Narrative claims/findings trace to source spans and material content is mapped or explicitly unparsed | deterministic span/coverage ledger plus adjudication | target `DEFERRED`; deny affected band |
| `M-COHERENCE` | Approved contradictions, missing steps, qualifiers, and conclusion-logic cases receive the adjudicated state | task-level scoring by failure class | target `DEFERRED`; deny cell |
| `M-MERGE-ID` | Returned candidate equals a deterministically supplied source-occurring candidate; no ID is invented | candidate/span validator | invented or absent target rejects output; quality target `DEFERRED` |
| `M-MERGE-RELATION` | Relation/direction/ambiguity classification matches adjudication without implying graph validation | per relation class and unresolved slice | precision/recall/targets `DEFERRED`; deny cell |
| `M-RECONCILIATION` | Explanation/alignment state matches the approved condition-to-Narrative rubric and retains omission/contradiction | per state/slice adjudication | target `DEFERRED`; deny cell |
| `M-CONCLUSION-SUPPORT` | Comparison preserves all closed constituents, minority adverse states, insufficiency, and merge-scope limits | constituent-closure validator plus adjudication | target `DEFERRED`; deny cell |
| `M-REPEAT` | Identical version pins preserve approved states, citations, incompleteness, and bounded content | replay field deltas under pinned decoding | target `DEFERRED`; deny cell |
| `M-EFFECTIVE-CONTEXT` | Last rendered band passing every structural, semantic, latency, and resource gate after reserves | failure curve by band/evidence position | measured bound required; deny outside band |
| `M-OUTPUT-RESERVE` | Final-output and mode-specific thinking reserves avoid truncation and preserve completeness | token/finish/failure observations | value/curve `DEFERRED`; exhausted output rejected |
| `M-LATENCY` | End-to-end and model-call latency under exact pins | approved distribution summary | target `DEFERRED`; no admission |
| `M-THROUGHPUT` | Accepted completed work per approved time unit without loss/duplication | admission/completion events | target `DEFERRED`; no admission |
| `M-MEMORY` | Host/accelerator/KV pressure and failure state under exact conditions | approved telemetry summary | target `DEFERRED`; no admission |
| `M-BATCH` | Quality/resource outcomes for each proposed model batch setting | per-setting results; no extrapolation | untested setting denied |
| `M-CONCURRENCY` | Quality/resource/admission outcomes for each proposed inference concurrency | per-setting results; no extrapolation | untested setting denied |

Failure reporting must separate malformed/extra-field output, provider failure, timeout/cancel, truncation/output exhaustion, context overflow, unsupported claim, insufficiency collapse, contradiction/logic-gap loss, invalid/invented/cross-case citation or merge target, relation-direction error, branch contamination, incomplete constituent collapse, version mismatch, repeatability drift, memory/resource pressure, and batch/concurrency admission failure.

## Context, output, and capacity procedure

1. Complete standard and thinking configuration identities separately; no Registry record is created while an immutable field is unknown.
2. Freeze or version-map J3 task, prompt, schema, validator, definition/rubric, and protected-invariant identities.
3. Render/count instructions, schema, evidence/definitions, history, final-output reserve, safety reserve, concurrency/KV allowance, and thinking reserve only for the thinking cell under the exact provider/template.
4. Sweep increasing bounded packets/constituents without truncation; vary evidence position and required normal/boundary/invalid slices.
5. Publish the full structural, semantic, latency, and resource failure curve. Effective task context is the last band passing all approved gates after safety reserve, never `131072` by assumption.
6. Repeat every quality/resource measurement for each model batch and inference-concurrency setting. Codex agent concurrency is unrelated evidence.
7. Measure offered load, admission, queue/reject/timeout, saturation, and recovery against an approved workload profile; without it, capacity admission remains denied.

## Approved result-summary contract

An ingestible approved aggregate must include classification/approvers; immutable configuration identity; mode controls; task/prompt/schema/validator/definition/rubric/fixture/scorer/threshold versions; run ID/timestamps; sample counts by slice/band; every applicable metric/failure count; configured ceiling as metadata; rendered component counts; effective context/output/thinking/safety/KV reserves; latency/throughput/memory/batch/concurrency/capacity conditions; limitations/drift; and immutable evidence references. Private rows, prompts, and reversible summaries stay internal.

Eligibility requires exact pin compatibility and every approved structural, semantic, context/output, resource, and capacity gate to pass independently. Missing, mismatched, stale, unapproved, or contradictory evidence is `INELIGIBLE`; `provisional` never means production-admissible.

## Reopen, J3 mapping, and approval

- Reopen the exact affected cell for any `DI-05..19` resolution/change; any task/prompt/schema/validator/definition/rubric/fixture/scorer/threshold/model/tokenizer/artifact/quantization/hardware/provider/template/API/context/output/thinking/history/parser/decoding/stop/KV/batch/concurrency/workload/security/owner change; or any observed drift/failure.
- J3 read-only task-fit review maps every frozen semantic node to exactly one family/version, verifies one purpose and closed I/O, and flags broader/merged/new tasks. Corrections return to the Task Contract owner; this spec is superseded append-only if task identity changes.
- Gate, threshold, fixture, adjudication, result-summary approval, and production-admission owners remain `DEFERRED_BY_DI-14/19`.

## Decision and self-critique ledger

- `CAP-V02-D-01`: five planning families reflect the frozen v0.2 semantic purposes but do not freeze J3 prompts/schemas.
- `CAP-V02-D-02`: standard and thinking create ten independent task/mode cells; every cell is unmeasured and ineligible.
- `CAP-V02-D-03`: branch isolation, merge-target invention, reconciliation, conclusion support, context/output, and capacity remain separately measured failure gates.
- Strongest counterexample: a schema-valid, concise answer may still use leaked Narrative, invent a merge target, erase an adverse minority condition, or exceed an unmeasured capacity band; therefore parse success cannot open a route.
- Completeness/failure check: no result, threshold, API, exact configuration, hardware behavior, task budget, batch, concurrency, or capacity was supplied; each remains deferred and route-denying.
