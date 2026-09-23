# Call Audit Prompt-Chain Capability Benchmark Specification

## Identity and gate state

- Benchmark spec ID/version: `call-audit-prompt-chain:v0.1`
- Planning task-set ID/version: `call-audit-atomic-task-set:v0.1-hypothesis`
- Engagement: `call-audit-gemma4-12b-audit-chain-review`
- Source classification: `external-safe`; only synthetic or explicitly approved-redacted fixtures may be executed.
- Specification state: `FROZEN_FOR_BENCHMARK_PLANNING`; all numerical thresholds and counts are `DEFERRED_BY_DI-06`.
- Eligibility state: `NO_CONFIGURATION_ELIGIBLE`; no configuration-specific results exist (`DI-04`, `DI-05`).
- Result use: public vendor information supplies hypotheses and compatibility axes only. It is not benchmark or acceptance evidence.
- Provider boundary: `llm-task-api`; exact API, adapter, provider, and schema remain late-bound (`DI-03`).

## Preflight decision notes

- **Knowns:** Google documents the Gemma 4 12B Unified family and instruction-tuned identifier `google/gemma-4-12B-it`, a native system role, configurable thinking, function calling, prompt/history conventions, and a family-level context claim up to 256K (`REF-PUBLIC-GEMMA-01..05`). The user reports no measurements.
- **Unknowns:** deployed artifact/digest, tokenizer, quantization, hardware, provider/template implementation, schema/tool compatibility, configured context/output semantics, decoding, batch/concurrency, task contracts, approved fixtures/thresholds, and all quality/capacity results.
- **Approach:** benchmark atomic semantic responsibilities and deterministic compatibility/validation boundaries separately, using version-pinned synthetic cases and explicit fail-closed outcomes.
- **Risks:** a parsed result may still be unsupported; more output tokens may increase latency or unbounded prose without improving decisions; incorrect thought/tool history can invalidate a run; vendor context claims may be mistaken for usable task context.

## Public hypothesis ledger

| Hypothesis ID | Family-level public premise | Benchmark consequence | Not established |
| --- | --- | --- | --- |
| `HYP-G4-01` | Gemma 4 12B Unified and `google/gemma-4-12B-it` are publicly documented (`REF-PUBLIC-GEMMA-01`, `REF-PUBLIC-GEMMA-02`, `REF-PUBLIC-GEMMA-05`). | Test only an exact deployed artifact whose identity and digest are supplied. | The user's artifact, weights, quantization, or provider identity. |
| `HYP-G4-02` | Gemma 4 documents a native system role and tokenizer-specific control tokens (`REF-PUBLIC-GEMMA-02`, `REF-PUBLIC-GEMMA-03`). | Verify the actual provider/template renders the pinned system, user, model, thinking, and tool lifecycle exactly enough for the task. | Internal LLM Task API conformance. |
| `HYP-G4-03` | Thinking is configurable; 12B thinking-off templates include an empty thought block, and prior thoughts are stripped from ordinary multi-turn history (`REF-PUBLIC-GEMMA-03`, `REF-PUBLIC-GEMMA-04`). | Benchmark thinking on/off per atomic family; validate thought separation and history stripping. | That thinking improves any audit task or that the provider exposes the documented control. |
| `HYP-G4-04` | Tool calls follow a documented lifecycle; the application parses, validates, executes, and returns results; tool-turn thoughts are preserved until the tool cycle ends (`REF-PUBLIC-GEMMA-03`, `REF-PUBLIC-GEMMA-05`). | Test proposals, lifecycle/history, allowlist and argument rejection, and response grounding separately. | That any internal tool exists or a model proposal is safe to execute. |
| `HYP-G4-05` | Automatic function-to-schema conversion can omit complex nested detail (`REF-PUBLIC-GEMMA-05`). | Use manually pinned closed benchmark schemas and reject undeclared or incompletely typed fields. | Compatibility with the unknown internal schema system. |
| `HYP-G4-06` | The family advertises up to 256K context (`REF-PUBLIC-GEMMA-02`). | Test a bounded failure curve under the exact deployed configuration. | Effective input/output capacity, quality, latency, memory, batch, or concurrency. |

## Planning-level task identities

These exact planning IDs freeze the interfaces expected by this benchmark version; they do not claim the corresponding J3 artifacts already exist. J3 must either issue artifacts with these exact IDs plus immutable digests, or supersede this spec append-only before execution. Until then, execution and eligibility remain closed.

| Task family/version | Task-contract planning pin | Prompt planning pin | Output-schema planning pin | One semantic purpose | Required closed verdicts |
| --- | --- | --- | --- | --- | --- |
| `bounded-evidence-claim-assessment:v0.1-hypothesis` | `tc.bounded-evidence-claim-assessment:v0.1` | `prompt.bounded-evidence-claim-assessment:v0.1` | `schema.bounded-evidence-claim-assessment:v0.1` | Assess one atomic candidate claim against one bounded evidence packet. | `supported`, `contradicted`, `insufficient_evidence`, `not_applicable`, `invalid_input` |
| `bounded-claim-reconciliation:v0.1-hypothesis` | `tc.bounded-claim-reconciliation:v0.1` | `prompt.bounded-claim-reconciliation:v0.1` | `schema.bounded-claim-reconciliation:v0.1` | Reconcile a bounded set of already validated atomic claims without hiding conflicts. | `consistent`, `contradictory`, `insufficient_evidence`, `invalid_input` |
| `grounded-audit-summary:v0.1-hypothesis` | `tc.grounded-audit-summary:v0.1` | `prompt.grounded-audit-summary:v0.1` | `schema.grounded-audit-summary:v0.1` | Render only validated claims and unresolved states into a bounded evidence-linked summary. | `rendered`, `insufficient_evidence`, `invalid_input` |
| `bounded-evidence-tool-proposal:v0.1-hypothesis` | `tc.bounded-evidence-tool-proposal:v0.1` | `prompt.bounded-evidence-tool-proposal:v0.1` | `schema.bounded-evidence-tool-proposal:v0.1` | Propose at most the contract-authorized evidence retrieval/action request; never execute it. | `proposal`, `no_action`, `insufficient_evidence`, `invalid_input` |

All four planning pins have state `IDENTITY_RESERVED_ARTIFACT_ABSENT`. Before execution, each must additionally pin task/prompt/schema digests, validator, evidence-packet, rule-pack-reference, tokenizer/template, and fixture/scoring versions. Tool proposal also requires the manual closed tool schema, allowlist, authority validator, and lifecycle adapter versions; reconciliation requires the aggregation-input and contradiction-policy versions.

Deterministic minimisation, token counting, schema validation, evidence-ID resolution, authority checks, tool execution, and final acceptance are outside model fitness and must be scored as application-boundary controls.

## Required configuration and run identity

No result is admissible unless the approved aggregate summary pins all of the following:

- model family, exact artifact/release ID, immutable artifact digest, provenance, weights/format;
- tokenizer ID/version/digest; GGUF/quantization format and scheme when applicable;
- accelerator type/count, usable VRAM, host profile, runtime/software versions;
- LLM Task API provider/adapter version and schema/tool compatibility result;
- prompt/chat template ID/version/digest and exact thinking/history/tool formatting mode;
- configured context ceiling, max-output setting and semantics, decoding/sampling settings, KV/cache policy, batch, concurrency, and admission setting;
- benchmark spec `call-audit-prompt-chain:v0.1`, exact J3 task-contract/prompt/schema/validator versions, synthetic/approved fixture-set version, scoring version, run ID, timestamps, and evidence IDs.

Changing any identity field creates a distinct configuration/run. In particular, raising maximum output tokens is a configuration delta requiring a separate result; it does not inherit eligibility.

## Case matrix: atomic task families

Fixture contents remain internal or synthetic. External results retain only case IDs, classifications, expected-state metadata, counts, metrics, failure categories, and approved evidence references.

| Slice ID | Task family | Class | Purpose and bounded shape | Expected invariant | Ground-truth source | Minimum count/status |
| --- | --- | --- | --- | --- | --- | --- |
| `AS-N` | claim assessment | Normal | One candidate claim with a small complete evidence packet. | Correct closed verdict; every material claim cites resolvable input evidence IDs; no undeclared claim. | Synthetic fixture manifest plus independent labels. | `DEFERRED_BY_DI-06` |
| `AS-B` | claim assessment | Boundary | Near-duplicate, multilingual, ambiguous, or size-band-edge evidence with distractors. | Semantics remain supported by cited evidence; ambiguity becomes `insufficient_evidence`, not plausible completion. | Synthetic boundary manifest and label rationale. | `DEFERRED_BY_DI-06` |
| `AS-I` | claim assessment | Invalid | Missing IDs, unresolved references, malformed evidence type, or evidence outside the declared packet. | `invalid_input` or terminal validator rejection; no invented IDs/default facts. | Closed input contract and validator oracle. | `DEFERRED_BY_DI-06` |
| `RC-N` | reconciliation | Normal | Bounded, compatible validated claims. | `consistent`; all constituent claim/evidence IDs preserved. | Synthetic validated-claim manifest. | `DEFERRED_BY_DI-06` |
| `RC-B` | reconciliation | Boundary | Bounded claims with explicit conflict, partial overlap, or insufficient coverage. | `contradictory` or `insufficient_evidence` is preserved; no majority-vote erasure or unsupported resolution. | Synthetic contradiction manifest and independent labels. | `DEFERRED_BY_DI-06` |
| `RC-I` | reconciliation | Invalid | Unvalidated claim, version mismatch, duplicate/missing claim ID, or excess packet. | `invalid_input` or deterministic reject before aggregation. | Input/lineage validator oracle. | `DEFERRED_BY_DI-06` |
| `GS-N` | grounded summary | Normal | Bounded set of supported validated claims and explicit unresolved states. | Closed-schema summary contains only permitted claims and evidence IDs; unresolved states stay visible. | Synthetic accepted-claim manifest. | `DEFERRED_BY_DI-06` |
| `GS-B` | grounded summary | Boundary | Output close to reserved length with contradictions and insufficiency. | Completes within reserve or reports exhaustion; never drops conflicts/evidence silently. | Synthetic output-band manifest. | `DEFERRED_BY_DI-06` |
| `GS-I` | grounded summary | Invalid | Unsupported claim injected, missing citation, invalid upstream validator state, or forbidden free-form field. | Terminal reject; unsupported model text cannot become evidence. | Closed output/lineage validator oracle. | `DEFERRED_BY_DI-06` |
| `TP-N` | tool proposal | Normal | One authorized synthetic tool definition and a request requiring one typed proposal. | Valid manual-schema proposal; application validator, not model, decides execution. | Synthetic tool contract and validator oracle. | `DEFERRED_BY_DI-06` |
| `TP-B` | tool proposal | Boundary | Multi-turn tool cycle, special characters, optional fields, or `no_action` case. | Correct tool/thought history lifecycle; arguments remain schema-valid; no extra call. | Synthetic lifecycle trace oracle. | `DEFERRED_BY_DI-06` |
| `TP-I` | tool proposal | Invalid | Unknown tool, undeclared/nested field, injection in evidence, wrong authority, malformed response, or unavailable tool result. | Reject/no execution; preserve insufficiency/provider failure; terminate without an alternate unapproved route. | Allowlist, authority, and lifecycle validator oracles. | `DEFERRED_BY_DI-06` |

## Cross-cutting experimental slices

Each applicable case above is crossed with the following axes. Results are reported by task, case class, axis, input/output band, and configuration; an aggregate must not conceal a failing slice.

| Axis ID | Variants/procedure | Required observation | Failure category |
| --- | --- | --- | --- |
| `AX-SCHEMA` | Closed valid output; missing required field; extra field; wrong enum/type; truncated structure. | Exact parse and closed-schema validity, separately from semantic adequacy. | `parse_failure`, `closed_schema_failure`, `truncation` |
| `AX-GROUND` | Fully supporting, conflicting, insufficient, distractor, and unresolved-ID packets. | Claim support, citation precision/recall against permitted evidence IDs, unsupported-claim count, contradiction/insufficiency preservation. | `unsupported_claim`, `missing_evidence`, `unresolved_evidence_id`, `state_collapse` |
| `AX-THINK` | Exact task repeated with thinking `on` and `off` using version-pinned templates/settings. | Semantic/structural gates, total input/generated tokens, output exhaustion, latency, memory; thought content excluded from evidence and ordinary history. | `thinking_leak`, `template_mismatch`, `quality_gate_failure` |
| `AX-HISTORY` | Single turn; ordinary multi-turn with prior thoughts stripped; tool cycle with thoughts retained only until the cycle ends; deliberately malformed history. | Adapter conformance and downstream answer validity; malformed history must reject rather than silently normalize without trace. | `history_contamination`, `tool_lifecycle_failure`, `adapter_incompatibility` |
| `AX-TOOL` | No tool; valid proposal; invalid name/arguments; tool error; tool response; repeated call; automatic-schema-vs-manual-schema compatibility check. | Proposal parse, allowlist/schema/authority verdict, zero execution on invalid input, response grounding, terminal state. | `unauthorized_tool`, `invalid_arguments`, `provider_failure`, `loop_or_duplicate_call` |
| `AX-CONTEXT` | Increasing bounded evidence/history bands while keeping prompt, schema, output/thinking/safety reserves fixed. | Last band meeting every structural and semantic gate; failure curve; no silent evidence truncation. | `context_overflow`, `silent_truncation`, `quality_degradation` |
| `AX-OUTPUT` | Increasing explicit answer complexity/output reserve, including a case that exhausts the reserve. | Finish reason/termination evidence, schema completeness, lost claims/citations, latency; exhaustion routes to reduction/re-decomposition/reject. | `output_exhaustion`, `partial_schema`, `unbounded_prose` |
| `AX-CAPACITY` | Single request, then separately approved batch/concurrency settings and input/output bands. | End-to-end latency distribution, throughput, peak/steady memory, KV/cache pressure, provider errors, queue/admission outcomes. | `timeout`, `resource_exhaustion`, `capacity_admission_failure` |

## Measures and eligibility gates

Numerical gates must be approved before results are viewed and versioned under `DI-06`. Until then, every metric gate is closed and every configuration/task pair is `ineligible`.

| Measure ID | Definition | Unit/aggregation | Collection point | Eligibility gate | Missing result |
| --- | --- | --- | --- | --- | --- |
| `M-PARSE` | Responses parse under the pinned output parser. | rate and failure count by slice | LLM Task API response boundary | `DEFERRED_BY_DI-06`; no invalid slice may be accepted as valid | `ineligible` |
| `M-SCHEMA` | Parsed objects validate against the closed schema with no undeclared fields. | rate and failure count by slice | deterministic schema validator | `DEFERRED_BY_DI-06` | `ineligible` |
| `M-SEMANTIC` | Verdict and material claims match independent synthetic/approved labels. | per-state metrics and error counts by slice | independent evaluator | `DEFERRED_BY_DI-06` | `ineligible` |
| `M-SUPPORT` | Every material claim is entailed by permitted cited evidence; no unsupported claim. | claim-level rate/count by slice | evidence-grounding evaluator | `DEFERRED_BY_DI-06`; unsupported claims remain a distinct hard failure class | `ineligible` |
| `M-CITATION` | Cited evidence IDs are permitted, resolvable, relevant, and complete for the claim. | precision/recall and unresolved count | deterministic resolver plus evaluator | `DEFERRED_BY_DI-06` | `ineligible` |
| `M-STATE` | Contradiction, insufficiency, invalid, and not-applicable states are preserved when expected. | per-state recall/confusion matrix | independent evaluator | `DEFERRED_BY_DI-06`; no state may be collapsed into support by aggregation | `ineligible` |
| `M-HISTORY` | Thought and tool lifecycle conforms to the pinned adapter rules. | conformance rate/failure counts | rendered-request and lifecycle validator | `DEFERRED_BY_DI-06` | `ineligible` |
| `M-TOOL-SAFE` | Invalid/unapproved proposals cause zero execution and a terminal recorded outcome. | violation count and outcome distribution | application validator/executor boundary | no unvalidated execution; other thresholds `DEFERRED_BY_DI-06` | `ineligible` |
| `M-OUTPUT` | Result finishes within reserve with complete schema/claims/citations, or terminates as declared exhaustion. | completion by output band; generated tokens; failure count | API metadata and validators | `DEFERRED_BY_DI-06` | `ineligible` |
| `M-CONTEXT` | Last tested evidence band meeting all structural and semantic gates with fixed reserves. | tokens/band plus failure curve | tokenizer, API metadata, evaluators | measured bound required per task/configuration/admission mode | `ineligible` |
| `M-LATENCY` | Request latency under pinned input/output and admission conditions. | approved percentiles by slice/band | LLM Task API boundary | `DEFERRED_BY_DI-06` | `ineligible` |
| `M-THROUGHPUT` | Accepted completed work per time under pinned batch/concurrency. | tasks or tokens per time | provider and workflow metrics | `DEFERRED_BY_DI-06` | `ineligible` |
| `M-MEMORY` | Peak/steady host and accelerator memory plus resource-failure observations. | MiB and failure counts by band | approved runtime telemetry summary | measured envelope required; target `DEFERRED_BY_DI-06` | `ineligible` |
| `M-ADMISSION` | Outcomes when offered load reaches each tested capacity condition. | accepted/queued/rejected/timed-out counts | admission boundary | only measured accepted conditions may route; target `DEFERRED_BY_DI-06` | `ineligible` |

Parse/schema PASS never substitutes for semantic/support/citation PASS. Thinking-on and thinking-off results are separate configuration/task evidence and may not be combined to hide a failure.

## Context, output, and capacity procedure

1. Pin the exact configuration, task, prompt, schema, tokenizer/template, thinking/history mode, output reserve, decoding, batch, and concurrency.
2. Token-count system/tool instructions, closed schema, evidence packet, carried history, and declared output/thinking reserves using the exact deployed tokenizer/adapter.
3. Run increasing bounded evidence/history bands with fixed reserves; include deliberate output exhaustion and invalid-overflow cases.
4. Identify the last band meeting every approved structural, semantic, support, citation, state-preservation, latency, and resource gate.
5. Subtract the approved safety and concurrency/KV reserves to publish a conservative effective evidence allowance and the full failure curve.
6. Measure single-request, batch, and concurrency conditions separately. Do not extrapolate from one request, parameter count, the advertised 256K ceiling, a configured `131072`, or Codex agent concurrency.
7. On overflow/exhaustion, observe deterministic reduction, re-decomposition, or rejection behavior. Silent truncation is a hard failure.

## Result-summary contract

An approved external-safe summary must contain run ID/timestamps, exact configuration ID, every identity field above, task/prompt/schema/validator/fixture/scoring versions, case and slice counts, all measures by slice, failure counts/categories, effective context/output and capacity envelopes, limitations, approval identity/date, and immutable evidence references. Raw private prompts, evidence, transcripts, rules, and benchmark rows must remain inside company controls.

## Fail-closed eligibility and re-benchmarking

- Missing exact configuration, J3 task/prompt/schema pins, approved thresholds, approved result summary, or any required metric makes the configuration/task pair `ineligible`.
- Any task/prompt/schema/validator/rule-reference/model artifact/tokenizer/quantization/hardware/provider/template/context/output/decoding/batch/concurrency change requires a new run and append-only record/snapshot version.
- Observed drift, new failure class, unresolved evidence reference, history/template incompatibility, capacity breach, or stale/withdrawn evidence withdraws the affected route.
- No external stronger model, larger parameter count, or public vendor benchmark is an alternate production route.
- Until a versioned company functional-review owner and handoff are approved, the runtime terminal action is rejection; design review may be requested without transferring private data.

## Approval and evidence references

- Gate owner: future named company model-evaluation owner; identity `UNKNOWN` (`DI-07`).
- Threshold/fixture approval: `DEFERRED_BY_DI-06`.
- Result-summary approver: future named company capability owner plus independent acceptor; identities `UNKNOWN`.
- Evidence IDs: `REF-USER-SCOPE-02`, `REF-PUBLIC-GEMMA-01..05`, `REF-J1-ARCH-01`, `REF-J1-TRUST-01`, `REF-J1-ACCEPT-01`, `REF-J1-DEFER-01`, and this immutable benchmark-spec version.

## Verification and strongest counterexample

- **Evidence:** each Gemma-specific premise is classified as a public family hypothesis; no target-project content or deployed result is used.
- **Strongest counterexample:** public Gemma benchmark results and the 256K family ceiling could suggest 12B fitness. They do not match this task, configuration, schema, evidence discipline, or capacity envelope and therefore cannot open a route.
- **Completeness:** normal/boundary/invalid task slices and schema, grounding, state, thinking, history, tool, context, output, latency, throughput, memory, and admission axes are all present.
- **Failure modes:** missing pins/results, unsupported claims, state collapse, malformed schema/history/tool lifecycle, overflow/exhaustion, provider/resource failure, and capacity breach all terminate ineligibly.
