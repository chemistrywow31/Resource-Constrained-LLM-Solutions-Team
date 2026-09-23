# Evaluation Plan Template

Define evaluation against the versioned acceptance contract. Replace missing targets with explicit deferred dependencies.

## Evaluation Identity

- Plan ID/version: `{engagement-id}:{version}`
- Acceptance contract/version: `{reference}`
- Producer artifact versions: `{architecture/task/workflow/capability refs}`
- Evaluation-set version/classification: `{approved metadata; no private rows}`
- Baseline version: `{reference or DEFERRED}`
- Change under evaluation: `{prompt/task/schema/configuration/validator}`

## Evaluation Matrix

| Criterion ID | Test class | Observable | Validator/method | Ground truth | Target | Missing-input behavior |
| --- | --- | --- | --- | --- | --- | --- |
| `{AC-id}` | `{structural/semantic/provenance/capacity/failure}` | `{measure}` | `{versioned ref}` | `{approved source}` | `{approved value or DEFERRED}` | `NEEDS_CONTEXT` |

Include representative normal, boundary, rejection, missing-evidence, contradiction, malformed-output, and route-unavailable cases when they apply. Keep raw private examples inside the approved internal evaluation zone.

## Separation of Checks

### Deterministic

- JSON/schema parsing and closed-field enforcement
- evidence/reference resolution and version compatibility
- range, count, digest, and replay invariants
- task DAG completion and terminal-state checks

### Semantic

- claim support and criterion alignment
- evidence sufficiency and contradiction handling
- applicability and uncertainty accuracy
- aggregation consistency

### Capacity and Reliability

- effective-context success bands
- latency/throughput/memory under observed batch/concurrency settings
- failure-category rates, retry outcomes, and route availability

## Baseline and Regression

| Slice | Baseline artifact/config | Candidate artifact/config | Measures | Approved non-regression gate | Evidence ref |
| --- | --- | --- | --- | --- | --- |
| `{task/case band}` | `{version}` | `{version}` | `{measure IDs}` | `{threshold or DEFERRED}` | `{ref}` |

Compare like-for-like task, schema, prompt, case-set, and configuration versions. Do not attribute a change to model size when other configuration fields differ.

## Optional Review Channel

- Trigger: `{unresolved disposition}`
- Approved reviewer/evaluator: `{internal owner or DEFERRED}`
- Information boundary: `{permitted packet/metadata}`
- Recorded result contract: `{schema/path}`
- Independence: `{how producer self-review is avoided}`

Human or strong-model review is optional and late-bound; the production baseline must terminate safely without it.

## Completion and Re-run

- Required slices complete: `{list}`
- Deferred metrics and impact: `{list}`
- Stop conditions: `{approved rules}`
- Re-run triggers: `{artifact/config/data/threshold/drift changes}`
- Evidence retention/versioning: `{contract}`
