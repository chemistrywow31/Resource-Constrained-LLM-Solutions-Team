# Assurance Verdict Taxonomy

Use separate vocabularies for gate status, criterion result, claim disposition, and execution failure. Do not collapse missing evidence into success or contradiction.

## Gate Status

| Status | Meaning | Required evidence/action |
| --- | --- | --- |
| `PASS` | Every applicable acceptance criterion evaluated and passed. | Criterion evidence map plus completed checks. |
| `FAIL` | At least one evaluated criterion failed. | Failed IDs, evidence paths, original owner, and bounded correction. |
| `NEEDS_CONTEXT` | A required prerequisite prevents evaluation. | `INSUFFICIENT_DATA` list, provider, and resume trigger. |
| `BLOCKED` | Required artifacts are inaccessible or a hard boundary prevents safe review. | Blocker evidence and coordinator escalation. |

Each criterion that is actually evaluated receives only `PASS` or `FAIL`. Missing prerequisites are listed separately and make the overall gate `NEEDS_CONTEXT`; they are not pseudo-passed criteria.

## Claim Disposition

| Disposition | Use when | Aggregation behavior |
| --- | --- | --- |
| `substantiated` | Required evidence supports the claim under the cited criterion/version. | May contribute to a supported conclusion. |
| `contradicted` | Approved evidence conflicts with the claim. | Preserve both refs and prevent positive aggregation. |
| `insufficient-evidence` | Required evidence is absent, incomplete, or below an approved sufficiency rule. | Do not infer; propagate insufficiency. |
| `not-applicable` | A versioned applicability condition is false. | Exclude from applicable denominator and cite the condition. |
| `needs-review` | Evidence cannot be reconciled by the approved deterministic/weak-model path. | Route to the named functional review channel if available. |

## Execution Failure Categories

- `input-contract-violation`
- `context-overflow`
- `malformed-output`
- `schema-invalid`
- `evidence-reference-invalid`
- `unsupported-claim`
- `contradictory-evidence`
- `route-ineligible`
- `capacity-unavailable`
- `provider-timeout-or-error`
- `validator-version-mismatch`
- `retry-exhausted`

Map each category to retryability, owner, maximum attempts, terminal disposition, and evidence fields in `failure-and-fallback.md`. Do not classify semantic inadequacy as a parse error.

## Aggregation Invariants

- A parent conclusion cannot be more certain than its required child claims.
- Any contradicted mandatory claim prevents a supported parent conclusion.
- Missing mandatory evidence propagates `insufficient-evidence` unless an approved alternative-evidence rule applies.
- `not-applicable` requires a cited applicability condition; absence is not non-applicability.
- `needs-review` is terminal for the automated path, not permission for indefinite retries.
- Preserve evidence and version references through every aggregation level.
