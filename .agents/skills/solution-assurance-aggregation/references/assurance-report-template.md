# Assurance Report Template

Report evidence-backed gate results without editing producer artifacts.

## Review Identity

- Engagement/review ID: `{id}`
- Reviewed paths and immutable versions: `{list}`
- Acceptance contract/version: `{reference}`
- Evaluation plan/version: `{reference}`
- Review timestamp and reviewer role: `{facts}`
- Frozen-artifact confirmation: `{evidence}`

## Executive Verdict

- Gate status: `{PASS | FAIL | NEEDS_CONTEXT | BLOCKED}`
- Release/design readiness scope: `{what this verdict covers}`
- Failed criterion IDs: `{list or none}`
- Missing prerequisites: `{list or none}`
- Residual risks/deferred metrics: `{list}`

## Criterion Results

| Criterion ID | Result (`PASS`/`FAIL`) | Structural evidence | Semantic evidence | Provenance/version evidence | Finding/owner |
| --- | --- | --- | --- | --- | --- |
| `{AC-id}` | `{result}` | `{refs}` | `{refs}` | `{refs}` | `{finding and original owner}` |

Do not add a row for an unevaluable criterion. Put its missing prerequisite in the next section and set the gate to `NEEDS_CONTEXT`.

## Missing Prerequisites

| Missing item | Affected criteria | Provider | Impact | Resume trigger |
| --- | --- | --- | --- | --- |
| `{item}` | `{AC-ids}` | `{owner}` | `{why evaluation cannot complete}` | `{approved artifact arrives}` |

## Aggregation Checks

| Conclusion/claim | Disposition | Evidence IDs | Criterion/rule versions | Task/model/validator versions | Contradiction or insufficiency |
| --- | --- | --- | --- | --- | --- |
| `{claim-id}` | `{taxonomy}` | `{refs}` | `{versions}` | `{versions}` | `{details}` |

## Evaluation and Failure Evidence

- Baseline/regression summary: `{path and result}`
- Parse/schema versus semantic summary: `{separate results}`
- Capacity/route summary: `{evidence}`
- Failure categories and terminal outcomes: `{evidence}`
- Retry/fallback termination check: `{result}`
- External-safe scan: `{result/finding path}`

## Corrections

| Finding ID | Severity | Criterion | Evidence | Original owner | Required bounded correction | Re-review scope |
| --- | --- | --- | --- | --- | --- | --- |
| `{finding}` | `{level}` | `{AC-id}` | `{refs}` | `{owner}` | `{delta}` | `{paths/dependencies}` |

Assurance sends this table to the coordinator. It does not modify producer files.

## Independent Review of Assurance

- Architect reviewer: `{identity}`
- Consistency result: `{PASS/FAIL/NEEDS_CONTEXT}`
- Evidence/finding path: `{reference}`
- Confirmation that Assurance did not self-accept: `{evidence}`
