---
name: Task Path and Filesystem Ownership
description: Enforce stable Codex task identities, disjoint write ownership, bounded delegation, lifecycle discipline, and seven-slot execution.
---

# Task Path and Filesystem Ownership

## Applicability

- Apply this rule to the Codex Coordinator, every direct specialist, and every bounded helper.

## Stable Task Paths

- Name each engagement branch `{engagement-id}/{phase}-{purpose}` and keep that identity for every correction of the same purpose.
- Start these approved branches when their gate opens: `coordination-solution-delivery`, `intake-solution-architecture`, `analysis-capability-routing`, `design-evidence-workflow`, `design-weak-model-task-contracts`, `review-solution-assurance`, `delivery-dual-runtime-parity`, `review-live-runtime-preflight`, and `review-team-process`.
- Use `spawn_agent` only for new bounded work, `send_message` for non-triggering updates, `followup_task` for a corrective turn on an idle existing branch, `interrupt_agent` only for invalidated or unsafe work, `list_agents` before routing or joining, and `wait_agent` only at a real join.

## Dispatch Contract

- Include the stable task path, goal, BRIEF/worklog paths, exact owned write paths, all forbidden families, acceptance criteria, required inputs, non-reversion rule, and any `fork_turns`/runtime override.
- Give each mutable artifact family one primary owner. Give reviewers read-only access to producer artifacts.
- Pass frozen artifact paths between roles. Do not transfer ownership by copying content into another role's file.

## Shared Filesystem Contract

- Assume every agent sees the same workspace.
- Write only to exact owned paths. Do not revert, overwrite, delete, rename, format, or clean up edits outside those paths.
- Stop at a safe point and escalate an unexpected foreign edit inside an owned path; preserve it until ownership is resolved.
- Keep parallel writers on disjoint paths. Route every cross-family correction through the Coordinator to the original primary owner.
- Let only `solution-architect` write `engagements/{id}/architecture/**`, `task-contract-engineer` write `engagements/{id}/task-contracts/**`, `capability-routing-engineer` write `capabilities/**` and `engagements/{id}/capability-snapshot/**`, `evidence-workflow-engineer` write `engagements/{id}/workflow/**`, `assurance-aggregation-engineer` write `engagements/{id}/assurance/**`, and `process-reviewer` write `engagements/{id}/retrospective/**`.
- Keep `solution-coordinator` non-producing: it may maintain task state and user synthesis but must not write solution artifacts.

## Delegation and Concurrency

- Dispatch specialists directly from `solution-coordinator`; never create a relay coordinator.
- Permit each specialist at most one helper hop for bounded independent evidence collection or read-only verification inside its owned family. Forbid that helper from delegating or changing ownership.
- Keep total live agents at seven or fewer, including the root Coordinator and all helpers.
- Run Capability and Evidence Workflow in parallel only after the scenario contract freezes; start Task Contract only after both inputs freeze; start Assurance only after all producers freeze.
- Run Process Reviewer only after the completion verdict or completed major rework and after enough specialists exit to remain within seven live slots.

## Join Discipline

- Call `list_agents` before every follow-up or join decision.
- Call `wait_agent` only when all required branches reached a declared join and no independent Coordinator work remains.
- On review failure, call `followup_task` with a delta-only correction on the same task path and original owner, then require a new freeze and fresh review.

## Violation Determination

- Unstable or duplicated task identity, missing dispatch fields, a non-owner write, overwritten foreign work, overlapping parallel writes, relay coordination, a second helper hop, more than seven live agents, premature Process Review, or waiting outside a real join -> Violation

## Exceptions

- A documented Codex v2 fallback may run roles sequentially or by manual invocation, but it must preserve task paths, ownership, gates, and acceptance criteria.
