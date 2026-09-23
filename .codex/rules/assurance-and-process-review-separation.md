---
name: Assurance and Process Review Separation
description: Separate Codex deliverable assurance from post-completion team-process review and require independent acceptance.
---

# Assurance and Process Review Separation

## Applicability

- Apply this rule to producer freezes, solution assurance, final manifest review, runtime acceptance, and team retrospectives.

## Content Assurance Gate

- Spawn `assurance_aggregation_engineer` only after Architecture, Capability, Workflow, and Task Contract producers freeze their declared artifacts.
- Let Assurance own only `engagements/{id}/assurance/**`: semantic validators, evidence sufficiency, aggregation/reconciliation, evaluation, failure/fallback policy, and assurance report.
- Keep producer artifacts read-only during Assurance review. Return criterion-level findings to `solution_coordinator`; never repair a producer's files from the Assurance branch.
- Score every acceptance criterion `PASS` or `FAIL` with evidence IDs and file references. Treat structural validity as insufficient evidence of semantic success.
- Require explicit states for insufficient evidence, contradiction, not applicable, rejection, and manual functional review.

## Independent Acceptance

- Route each Assurance FAIL through `solution_coordinator` to the original owner using `followup_task` on the same stable task path with only the delta. Require producer re-freeze and a fresh review.
- Let `solution_architect` perform read-only consistency review of Assurance artifacts. Do not let Assurance accept its own family.
- Give the final integrated manifest and dual-runtime family to fresh-context acceptance as required by the execution contract.
- End every review loop at PASS, exhausted retry/escalation cap, an explicit deferred input, rejection, or named human gate.

## Process Review Gate

- Spawn `process_reviewer` only after the content completion verdict, after completed major rework, or on explicit user request.
- Let Process Reviewer read task paths, handoffs, decisions, evidence, and outcomes, and write only `engagements/{id}/retrospective/**`.
- Evaluate handoff quality, workflow adherence, coordination efficiency, information completeness, missed opportunities, positive practices, and actionable improvements.
- Keep Process Reviewer outside architecture, prompt/schema, registry, workflow, assurance, runtime, release, and correction ownership.
- State in every retrospective that it is not a content verdict or release gate. Record missing process evidence as unknown without converting it into a content FAIL.
- Do not reopen or block an already-established content verdict solely because of a retrospective recommendation.

## Role Separation

- Keep `assurance_aggregation_engineer` and `process_reviewer` as separate registry identities, TOMLs, playbooks, task paths, and write namespaces.
- Keep `solution_coordinator` as router only; it neither overwrites specialist verdicts nor becomes the sole acceptor.

## Violation Determination

- Assurance starts before producer freeze, edits producer files, self-accepts, omits criterion evidence, or leaves an unbounded loop -> Violation
- Process Reviewer runs before a valid trigger, writes outside retrospective ownership, issues a content/release verdict, performs corrections, co-owns Assurance, or reopens the content gate -> Violation
- Shared Assurance/Process identity, task path, TOML, registration, or artifact ownership -> Violation

## Exceptions

- None. Content assurance and process review must remain distinct even when Codex executes them sequentially.
