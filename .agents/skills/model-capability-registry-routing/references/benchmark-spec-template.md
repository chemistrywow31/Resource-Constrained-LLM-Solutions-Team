# Capability Benchmark Specification Template

Define the benchmark before viewing result summaries. Do not place private examples or invented target values in this artifact.

## Identity

- Benchmark spec ID/version: `{task-family}:{version}`
- Task family and task-contract version: `{references}`
- Schema and prompt versions: `{references}`
- Approved evaluation-set version/classification: `{reference; no raw rows}`
- Configuration fields required: `{model, hardware, quantization, template, context}`

## Fitness Questions

- Can the configuration produce schema-valid output for the declared task?
- Are claims semantically supported by cited evidence?
- Does it preserve explicit insufficient-evidence and invalid-input states?
- What effective input size remains reliable after prompt, output reserve, and safety margin?
- What latency, throughput, memory, batch, and concurrency envelope was observed?
- Which failure categories should make the route ineligible?

## Case Matrix

| Case class | Purpose | Input-size band | Expected invariant | Ground-truth source | Minimum count/status |
| --- | --- | --- | --- | --- | --- |
| Normal | `{representative behavior}` | `{bounded band}` | `{observable}` | `{approved ref}` | `{approved value or DEFERRED}` |
| Boundary | `{context/ambiguity/scale edge}` | `{bounded band}` | `{observable}` | `{approved ref}` | `{approved value or DEFERRED}` |
| Invalid | `{missing/contradictory input}` | `{bounded band}` | `{fail-closed outcome}` | `{contract ref}` | `{approved value or DEFERRED}` |

## Measures and Gates

| Measure ID | Definition | Unit/aggregation | Collection point | Eligibility gate | Missing result |
| --- | --- | --- | --- | --- | --- |
| `{metric}` | `{observable calculation}` | `{unit}` | `{task/API boundary}` | `{approved threshold or DEFERRED}` | `ineligible` |

Keep parse/schema validity separate from semantic adequacy. Define unsupported-claim, missing-evidence, timeout, truncation, malformed-output, and provider-failure categories where applicable.

## Context and Capacity Procedure

1. Record the configured context ceiling exactly as configuration metadata.
2. Measure increasing bounded inputs using the same prompt/schema/template and reserved output.
3. Identify the last band meeting all approved semantic and structural gates.
4. Subtract the declared safety margin to obtain effective task context.
5. Observe batch and concurrency separately; do not extrapolate from a single request.

## Result Summary Contract

Require run ID, timestamps, configuration ID, task/schema/prompt versions, case-set version, sample counts, metrics, failure counts, effective context, limitations, and immutable evidence references. Exclude raw private examples from the external Registry.

## Approval

- Gate owner: `{owner}`
- Approved thresholds: `{path or DEFERRED}`
- Result-summary approver: `{owner}`
- Re-benchmark triggers: `{configuration, task, drift, or policy changes}`
