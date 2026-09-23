---
name: bounded-evidence-workflow-design
description: Design or revise a bounded Python/SQLite evidence workflow when data scale, approved schemas, update mode, lineage, replay, queueing, or capacity constraints change.
---

# Bounded Evidence Workflow Design

Design the deterministic data plane that reduces large source collections into traceable evidence packets before any model task runs.

## Inputs

- frozen scenario, trust-boundary, and acceptance contracts
- approved data-scale, shape, update-mode, and retention facts
- approved interface facts and late-bound gaps
- capability capacity envelope and task input requirements
- observed lineage, replay, queue, or recovery defects

## Outputs

- `engagements/{id}/workflow/data-reduction.md`
- `engagements/{id}/workflow/sqlite-design.md`
- `engagements/{id}/workflow/evidence-packet.schema.json`
- `engagements/{id}/workflow/lineage-and-events.md`
- `engagements/{id}/workflow/queue-checkpoint-recovery.md`
- `engagements/{id}/workflow/deterministic-validation.md`

Adapt [the evidence-packet schema](references/evidence-packet.schema.json) only from approved fields. Use [the workflow state template](references/workflow-state-template.md) to cover reduction, SQLite, lineage, checkpoints, replay, and deterministic validation.

## Workflow

1. Classify source, derived, and inferred data; keep model inference out of deterministic fact fields.
2. Define bounded retrieval by work item, time/range window, feature group, and maximum counts or bytes. Reject full-corpus prompt ingestion.
3. Specify deterministic filtering, joining, aggregation, normalization, and deduplication before model invocation.
4. Design SQLite logical tables, indexes, constraints, query shapes, and retention from approved access patterns; label unknown physical facts instead of inventing them.
5. Assign immutable source-snapshot, transform, evidence, packet, task, and event identifiers with versioned lineage.
6. Define an idempotency key, queue state machine, transaction boundary, checkpoint, retry class, and replay invariant for each stage.
7. Bind evidence packet fields to downstream task contracts and capacity limits.
8. Define structural, referential, range, completeness, and replay validators independent of model judgment.

## Verification

- Demonstrate that representative large workloads are partitioned, indexed, reduced, queued, and checkpointed rather than loaded into a model context.
- Trace every derived fact to source snapshot IDs, input evidence IDs, and a transform ID/version.
- Confirm that the same idempotency key cannot create two committed results and that interrupted work resumes from a named checkpoint.
- Check that retryable and terminal failures are distinct and have bounded attempt policies supplied by the acceptance contract.
- Confirm that SQLite design claims cite approved schema/access facts or remain explicit gaps.
- Validate an adapted evidence-packet schema as JSON and exercise normal, missing-source, and contradictory-source packets conceptually.

## Failure/Escalation

Stop the affected design when retrieval cannot be bounded, source/version identity is unavailable, replay is not idempotent, or a required schema would have to be guessed. Return the gap to the Architect or coordinator and use `NEEDS_CONTEXT` with `INSUFFICIENT_DATA: {missing items}` when it blocks a safe workflow.

Route task-size or throughput infeasibility to Capability and task-contract owners using evidence paths; do not silently relax limits.

## Boundaries

- Produce design specifications and schemas, not production Python, database deployment, credentials, or operational access.
- Keep external artifacts free of raw private rows, reports, and rule text; use classifications, aggregates, and approved field contracts.
- Treat Python, SQLite, and the LLM Task API as design boundaries. Do not directly call or control the model server.
- Do not decide domain outcomes or write model prompts, routing eligibility, or semantic thresholds.
- Apply the project evidence and trust-zone rules; this skill supplies the data-plane method, not duplicate policy.
