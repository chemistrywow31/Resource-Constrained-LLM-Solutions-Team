---
name: model-capability-registry-routing
description: Register or revise model-routing eligibility when a model, hardware, quantization, prompt template, context setting, task family, benchmark summary, or observed failure changes.
---

# Model Capability Registry and Routing

Turn approved measurements into versioned, configuration-specific capability records and fail-closed routing policies. Never infer task fitness from a model name, parameter count, or server setting.

## Inputs

- configuration identity: model artifact, hardware, quantization, prompt template, and context setting
- benchmark specification and approved external-safe result summary
- task-contract and schema versions
- configured context ceiling plus observed effective-context evidence
- quality, latency, throughput, memory, concurrency, and failure observations where measured

## Outputs

- `capabilities/records/{configuration-id}/{version}.yaml`
- `capabilities/benchmark-specs/{task-family}.md`
- `engagements/{id}/capability-snapshot/context-budget.md`
- `engagements/{id}/capability-snapshot/routing-policy.yaml`
- `engagements/{id}/capability-snapshot/capacity-envelope.yaml`

Use [the capability record schema](references/capability-record.schema.json) for record fields, [the benchmark specification template](references/benchmark-spec-template.md) before accepting results, and [the routing decision template](references/routing-decision-template.md) for the engagement snapshot.

## Workflow

1. Derive a stable configuration ID from the exact model artifact, hardware, quantization, prompt template, and context configuration; a change to any component creates a distinct configuration.
2. Define the task family and versioned task contract before benchmarking. Include representative normal, boundary, and invalid inputs without exporting private raw data.
3. Separate the configured context ceiling from effective task context. Treat `131072` only as the configured server ceiling when that value is supplied; measure or conservatively bound prompt, evidence, output reserve, and safety margin per task.
4. Ingest only approved result summaries with run IDs, dates, sample counts, metrics, failure categories, and evidence references. Never fabricate a missing measurement.
5. Mark each configuration/task pair `eligible`, `ineligible`, or `provisional` from the benchmark spec's approved gates.
6. Build routing and capacity policies from eligible records. Make admission, overflow, fallback, and rejection behavior explicit.
7. Append a new record version for new evidence or drift; do not overwrite history.

## Verification

- Validate each record against the schema and confirm all controlled objects are closed.
- Recompute that the configuration ID resolves to the recorded model, hardware, quantization, template, and context facts.
- Confirm every eligibility decision cites a benchmark run, task-contract version, date, and evidence reference.
- Confirm the effective task budget does not equal the configured ceiling by assumption and reserves output plus safety margin.
- Trace 12B and 26B routes independently. Mixed routing is allowed only when each route has task-specific benchmark eligibility and measured capacity.
- Reject routes that lack current configuration evidence or whose observed drift breaches an approved gate.

## Failure/Escalation

Set the affected configuration/task pair to `ineligible` when configuration-specific evidence is missing, incompatible, stale beyond an approved policy, or contradicted by observed failures. Return `NEEDS_CONTEXT` with `INSUFFICIENT_DATA: {missing items}` when the benchmark gate, task version, or approved result summary is unavailable.

Do not replace missing evidence with parameter-count comparisons, vendor claims, or the availability of a larger model.

## Boundaries

- Design Registry, benchmark, and route contracts; do not run or administer company hosts or production queues.
- Consume approved benchmark summaries, not private benchmark rows or prompts in the external workspace.
- Treat the LLM Task API as the provider boundary; do not directly call, configure, or control the model server.
- Do not require an external strong model or assume that a new model improves every task.
- Apply the project routing and trust-zone rules; this skill owns the measurement workflow, not hard-policy authority.
