# Intake Contract Template

Instantiate these sections across the four intake outputs. Replace braces with external-safe facts; use `UNKNOWN` instead of guessing.

## Scenario Contract

- Engagement ID: `{id}`
- Objective: `{functional outcome}`
- Users/consumers: `{roles, not personal identities}`
- In scope: `{capabilities to design}`
- Out of scope: `{operations, decisions, or domains excluded}`
- Representative workload: `{approved abstract example}`
- Resource envelope:
  - Python constraints: `{known facts}`
  - SQLite constraints: `{known facts}`
  - LLM Task API facts: `{known facts}`
  - configured context ceiling: `{value or UNKNOWN}`
  - measured capacity evidence: `{reference or NOT_YET_MEASURED}`
- Expected solution artifacts: `{paths or artifact types}`

## Trust Boundaries

| Zone | Permitted inputs | Permitted outputs | Prohibited content | Handoff owner |
| --- | --- | --- | --- | --- |
| External expert design | `{abstracted facts}` | `{contracts/prompts/specs}` | `{private/raw items}` | `{owner}` |
| Internal compilation | `{approved private inputs}` | `{versioned internal artifacts}` | `{unapproved export}` | `{internal owner or UNKNOWN}` |
| Local production runtime | `{bounded packets/contracts}` | `{typed evidence/results}` | `{unbounded corpus}` | `{internal owner or UNKNOWN}` |

Record minimisation, redaction, approval, and version checks for every boundary crossing.

## Acceptance Contract

| Criterion ID | Observable outcome | Evidence source | Evaluator | Threshold/status | Deferred dependency |
| --- | --- | --- | --- | --- | --- |
| `AC-{n}` | `{outcome}` | `{path or evidence class}` | `{owner}` | `{approved value or DEFERRED}` | `{dependency ID or none}` |

Separate schema/parse success, semantic adequacy, evidence traceability, capacity, latency, and failure containment when they apply. Never invent a numerical target.

## Deferred Inputs

| Dependency ID | Missing fact | Why it matters | Affected artifact/decision | Required provider | Safe placeholder | Trigger to resume |
| --- | --- | --- | --- | --- | --- | --- |
| `DI-{n}` | `{fact}` | `{impact}` | `{path/decision}` | `{owner or UNKNOWN}` | `{gap/requirement only}` | `{approved arrival condition}` |

## J1 Readiness Gate

- [ ] All supplied content is classified.
- [ ] Objective, scope, non-goals, and outputs are explicit.
- [ ] Trust-zone crossings name permitted artifacts and owners.
- [ ] Acceptance criteria are observable or formally deferred.
- [ ] Resource facts distinguish configuration from measurement.
- [ ] No private/raw content or invented internal interface is present.
- [ ] Downstream roles can consume frozen paths without a content dump.
