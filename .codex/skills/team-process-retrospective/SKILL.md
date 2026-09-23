---
name: team-process-retrospective
description: Review team collaboration after a completion verdict, completed major rework, or explicit request, without reopening solution-content acceptance.
---

# Team Process Retrospective

Produce an evidence-backed, read-only review of how the team coordinated. This is a post-completion process artifact, not a content or release gate.

## Inputs

- stable task paths and final statuses
- dispatch, ownership, handoff, join, follow-up, and escalation reports
- decision and evidence paths
- major-rework history when that event triggered the review
- final content/runtime verdict as context only, not for re-adjudication

## Outputs

- `engagements/{id}/retrospective/process-review.md`

Use [the retrospective template](references/retrospective-template.md) for the five required dimensions, evidence links, positive highlights, and recommendations.

## Workflow

1. Confirm that a content/runtime completion verdict exists, major rework is finished, or the user/coordinator explicitly requested review.
2. Build a compact timeline from task paths and reports; label missing events as unknown.
3. Assess handoff quality, workflow adherence, coordination efficiency, information completeness, and missed opportunities independently.
4. Cite an observable path, report, decision, or timestamp for each positive or negative finding.
5. Distinguish process causes from content defects and from host/runtime limitations.
6. Recommend bounded changes with an owner, expected benefit, evidence basis, and verification method.
7. Return the report to the coordinator without routing corrections or modifying any producer artifact.

## Verification

- Confirm that all five dimensions have a rating, evidence, finding, recommendation, and positive highlight or an explicit `none observed`.
- Confirm that ratings use the declared scale and do not imply content correctness.
- Confirm that unknown evidence remains unknown rather than becoming a negative score by assumption.
- Confirm that recommendations identify a future trigger and do not silently alter roles, rules, runtime, or ownership.
- Confirm the report explicitly states that it is not a content gate and cannot reverse the completion verdict.

## Failure/Escalation

When process evidence is incomplete, record the missing path/event and limit the affected conclusion; do not return a content `FAIL`. Return `NEEDS_CONTEXT` with `INSUFFICIENT_DATA: {missing items}` only when the absence prevents a meaningful process review altogether.

Escalate evidence of unsafe/private handling to the coordinator by path and category, without copying sensitive content. Do not directly command a producer or reopen the assurance loop.

## Boundaries

- Read solution artifacts only as evidence of handoff and workflow state, not to judge architecture, prompts, schemas, model capability, or runtime correctness.
- Write only the retrospective report; do not edit producer, Assurance, Registry, workflow, mapping, or runtime artifacts.
- Do not act as a content gate, release gate, sub-coordinator, or correction owner.
- Do not create new standing roles or structural changes; route such recommendations through the approved restructuring process.
- Apply the project review-separation and evidence rules; this skill supplies the process-review method.
