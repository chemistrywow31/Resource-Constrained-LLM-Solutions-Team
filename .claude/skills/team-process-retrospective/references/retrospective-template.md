# Team Process Retrospective Template

Write a concise, evidence-backed review. Do not repeat solution content or expose private inputs.

## Review Identity and Non-Gate Statement

- Engagement/review ID: `{id}`
- Trigger: `{completion | completed-major-rework | explicit-request}`
- Final verdict reference: `{path/status}`
- Task/evidence period: `{bounds}`
- Reviewer: `process-reviewer`
- Statement: `This retrospective evaluates collaboration only. It does not determine content correctness, release readiness, or reverse the completion verdict.`

## Rating Scale

| Rating | Meaning |
| --- | --- |
| `EFFECTIVE` | Evidence shows the process achieved its intended control with no material friction. |
| `MIXED` | The control worked, but evidence shows avoidable delay, ambiguity, or rework. |
| `INEFFECTIVE` | Evidence shows the control failed or materially impaired delivery. |
| `UNKNOWN` | Available evidence cannot support a rating. |

## Process Timeline

| Event | Task path/role | Evidence/time | Expected handoff/join | Observed result | Unknowns |
| --- | --- | --- | --- | --- | --- |
| `{event}` | `{path/role}` | `{ref}` | `{expected}` | `{observed}` | `{unknown}` |

## Required Dimensions

| Dimension | Rating | Evidence | Finding | Recommendation | Positive highlight |
| --- | --- | --- | --- | --- | --- |
| Handoff quality | `{scale}` | `{refs}` | `{observation}` | `{action or none}` | `{evidence-backed positive or none observed}` |
| Workflow adherence | `{scale}` | `{refs}` | `{observation}` | `{action or none}` | `{positive}` |
| Coordination efficiency | `{scale}` | `{refs}` | `{observation}` | `{action or none}` | `{positive}` |
| Information completeness | `{scale}` | `{refs}` | `{observation}` | `{action or none}` | `{positive}` |
| Missed opportunities | `{scale}` | `{refs}` | `{observation}` | `{action or none}` | `{positive}` |

Assess process evidence only:

- Handoff quality: stable paths, frozen inputs, acceptance criteria, and actionable deltas.
- Workflow adherence: role ownership, join order, reviewer separation, and bounded corrective loops.
- Coordination efficiency: useful parallelism, idle waits, duplicate work, and shared-file contention.
- Information completeness: decisions, unknowns, evidence, and final reports available at the right time.
- Missed opportunities: an evidenced better sequencing, tool use, or reusable artifact—not speculative role growth.

## Actionable Recommendations

| Recommendation ID | Process issue/evidence | Bounded action | Proposed owner | Trigger | Expected benefit | Verification | Structural approval needed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `PR-{n}` | `{finding/ref}` | `{future change}` | `{role}` | `{condition}` | `{observable}` | `{method}` | `{yes/no}` |

Recommendations do not authorize changes. Structural, runtime, parity, ownership, or rule changes require the designated approval lane.

## Unknowns and Limits

| Missing evidence | Affected dimension | Effect on conclusion | Future capture improvement |
| --- | --- | --- | --- |
| `{item}` | `{dimension}` | `{limit}` | `{safe metadata/path}` |

Do not recommend capturing raw prompts or private content merely to improve retrospective detail.

## Closing Summary

- Most effective process behavior: `{evidence-backed}`
- Highest-value improvement: `{recommendation ID}`
- Repeat/avoid next time: `{bounded statements}`
- Content-gate disclaimer confirmed: `{yes}`
