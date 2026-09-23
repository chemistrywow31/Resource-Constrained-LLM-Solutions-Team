---
name: Model Capability Evidence and Routing
description: Gate Codex-designed model eligibility and mixed routing on immutable configuration-specific benchmark evidence.
---

# Model Capability Evidence and Routing

## Applicability

- Apply this rule to Model Capability Registry records, capability snapshots, task eligibility, context budgets, admission envelopes, and routing decisions.
- Let `capability_routing_engineer` own records and eligibility; let Task, Workflow, and Assurance roles consume version-pinned decisions without rewriting them.

## Configuration-Specific Records

- Assign every capability record an immutable ID and version.
- Bind the record to model artifact/version, hardware, quantization, provider/API, prompt or chat template, schema/tool compatibility, configured context, measured effective context, serving parameters, batch/concurrency, benchmark suite/version, task-contract version, date, evidence provenance, latency, throughput, resource pressure, quality, and observed failure modes.
- Treat any change to those fields as a new configuration and record version. Never overwrite historical evidence.
- Mark unmeasured, mismatched, expired, or unapproved fields as unknown; do not infer them from a related configuration.

## Context Evidence

- Record `--ctx-size 131072` only as a representative configured server ceiling, never as a guaranteed task input budget.
- Measure effective context after system/tool instructions, schema, output reserve, safety margin, KV/cache pressure, and concurrency effects.
- Publish the tested task-envelope boundary and failure curve rather than a single maximum-token claim.

## Benchmark Identity

- Pin benchmark dataset/fixture version, task family, task-contract version, output schema, scoring method, sample size, execution environment, and acceptance threshold.
- Require company-side execution for private data or inaccessible hardware. Accept only an approved external-safe capability summary into this team's registry.
- Separate measured results from hypotheses and proposed tests. Do not fabricate scores, throughput, or hardware behavior.

## Eligibility and Routing

- Mark a configuration eligible only when evidence matches the task family, contract, schema/tool requirements, risk class, context envelope, latency/throughput target, and resource constraints.
- Route among 12B, 26B, or other configurations by measured task fit and availability; never use parameter count or model size as capability evidence.
- Define ordered primary route, alternate route, retry/re-decomposition condition, rejection/manual-review path, capacity limit, and evidence version for every routing decision.
- Fail closed when no eligible configuration remains. Do not silently send work to an unapproved or external stronger model.
- Apply single-GPU admission control from measured capacity; do not translate Codex agent concurrency into inference concurrency.

## Change Control

- Create a new registry version for a new model, GPU, quantization, template, context, batch, concurrency, provider, or observed capability drift.
- Identify every affected task contract and routing snapshot, rerun the relevant benchmark, and retain the prior decision for replay.

## Violation Determination

- A capability claim lacks complete configuration/benchmark identity, rewrites history, treats `131072` as usable input, infers ability from size, routes without matching evidence, exceeds measured capacity, or silently depends on a stronger model -> Violation

## Exceptions

- A proposed configuration may remain in `unverified` state for benchmark planning; it must never be eligible for production routing.
