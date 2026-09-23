---
name: Evidence Provenance and Replay
description: Require immutable evidence identities, version-pinned lineage, claim citations, checkpoints, and idempotent replay in Codex-designed workflows.
---

# Evidence Provenance and Replay

## Applicability

- Apply this rule to source facts, deterministic features, LLM inferences, validators, aggregations, queue events, checkpoints, evaluations, and assurance claims.

## Evidence Identity

- Assign every evidence item an immutable evidence ID, type, creation event, source classification, source reference, content hash or approved equivalent, and retention class.
- Separate `raw_source`, `derived_fact`, and `model_inference` records. Never present an inference as a source fact or a derived calculation as raw input.
- Store approved source references rather than private payloads in external-safe Codex artifacts.

## Versioned Lineage

- For each derived fact, record input evidence IDs, transform ID/version, parameters, code or query version, output hash, timestamp, and validation result.
- For each LLM inference, record evidence IDs, task/node contract version, prompt version, rule-pack ID/version, capability-record ID/version, exact model configuration ID, route decision ID, attempt, output hash, and validator result.
- For each aggregate claim, record constituent claim/evidence IDs, aggregator version, contradiction state, sufficiency verdict, and fallback or human-gate outcome.
- Keep history append-only. Correct by superseding and linking records; never mutate a prior event or capability decision in place.

## Claim Citation

- Cite evidence IDs beside every material claim and every PASS/FAIL criterion.
- Reject a claim whose citation is missing, unresolved, version-mismatched, or points only to unvalidated model text.
- Mark unsupported or conflicting conclusions as `insufficient_evidence` or the contract's explicit contradiction state; do not fill the gap with plausible prose.

## Workflow Events and Checkpoints

- Record queue item ID, idempotency key, node version, state transition, attempt, lease/owner, input/output evidence IDs, error class, timestamp, and checkpoint ID.
- Permit only declared state transitions and make every terminal state explicit.
- Checkpoint after deterministic reduction and every accepted semantic node so recovery does not require replaying unrelated work.

## Replay Contract

- Make deterministic transforms idempotent for the same version-pinned input and idempotency key.
- Replay with pinned source snapshot, rule pack, task/prompt, transform, capability/model configuration, validator, and aggregator versions.
- Write replay output as a new run linked to the original. Preserve both outputs and record the reason, environment delta, and comparison result.
- Fail closed when a required version, source reference, hash, or event is unavailable.

## Violation Determination

- Mutable or reused evidence IDs, mixed fact/inference types, incomplete lineage, uncited claims, citations to unvalidated prose, overwritten history, undeclared state transitions, non-idempotent same-version replay, or replay without pinned versions -> Violation

## Exceptions

- A source system may use an approved immutable composite key instead of a generated evidence ID when the evidence packet records that key scheme and its version.
