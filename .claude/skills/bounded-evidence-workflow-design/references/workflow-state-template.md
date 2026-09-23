# Evidence Workflow State Template

Instantiate the relevant sections into the six workflow outputs. Keep logical design separate from unapproved internal implementation detail.

## Data Reduction

- Source classes and approved schema refs: `{references}`
- Work-item boundary: `{stable identifier}`
- Retrieval windows and maximum counts/bytes: `{bounds}`
- Deterministic stages: `{filter, join, normalize, aggregate, deduplicate}`
- Stage inputs/outputs and transform versions: `{contracts}`
- Overflow behavior: `{partition, continuation, reject}`
- Evidence-packet mapping: `{field/evidence IDs}`

For each stage, record why deterministic processing is preferred over model input and how its result can be replayed.

## SQLite Logical Design

| Logical entity | Purpose | Approved source fields | Key/uniqueness | Query shapes | Candidate index | Retention/state |
| --- | --- | --- | --- | --- | --- | --- |
| `{entity}` | `{purpose}` | `{schema refs}` | `{constraint}` | `{bounded access}` | `{evidence-backed design}` | `{policy or gap}` |

Document transaction boundaries, referential constraints, pagination/partition strategy, query-plan verification needs, and write-contention assumptions. Mark unknown table/column facts as gaps; do not create a guessed physical schema.

## Lineage and Events

Each event contract contains:

- event ID/type/version and timestamp
- work-item, packet, task, and attempt IDs
- source snapshot and input evidence refs
- transform/task/model/validator versions as applicable
- prior and next state
- outcome/failure category
- immutable payload digest and parent event refs

Keep raw facts, derived facts, and model inferences distinct. A claim must never masquerade as a deterministic fact.

## Queue State Machine

```text
pending -> leased -> processing -> validated -> committed
                  \-> retryable-failure -> pending
                  \-> terminal-failure
                  \-> needs-review
```

For each transition define owner, precondition, atomic write, lease/timeout behavior, attempt limit source, checkpoint, emitted event, and recovery action. Values come from approved constraints; do not invent defaults.

## Checkpoint and Replay

- Idempotency-key derivation: `{versioned input identities}`
- Checkpoint granularity: `{stage/work item/partition}`
- Commit invariant: `{one committed result per key/version}`
- Retryable categories: `{closed list}`
- Terminal categories: `{closed list}`
- Replay start and prerequisite validation: `{contract}`
- Allowed nondeterminism and comparison method: `{model-output boundaries}`

## Deterministic Validation

| Validator ID/version | Stage | Invariant | Evidence | Failure class | Downstream action |
| --- | --- | --- | --- | --- | --- |
| `{id}` | `{stage}` | `{schema/reference/range/completeness/digest}` | `{ref}` | `{retryable/terminal}` | `{action}` |

Include schema closure, required sources, record/count bounds, duplicate keys, reference resolution, transform-version compatibility, packet digest, and replay invariants as applicable.

## Design Gate

- [ ] Retrieval is bounded before any model stage.
- [ ] Access patterns justify logical indexes/partitioning.
- [ ] Every derived fact has source and transform lineage.
- [ ] State transitions, checkpoints, and retries terminate.
- [ ] Evidence packet size fits the cited capability envelope.
- [ ] Unknown interfaces/schemas remain gaps.
- [ ] No external artifact contains raw private data or production credentials.
