---
name: Reasoning and Self-Critique Execution Contract
description: Enforce six-field Codex reports, bounded escalation, independent verification, precedence, and context economy.
---

# Reasoning and Self-Critique Execution Contract

## Applicability

- Apply EC-1 through EC-5 to the Codex Coordinator, every specialist, every helper, and every verification turn.
- Cite the clause number when resolving a dispatch, report, retry, or acceptance dispute.

## EC-1 — Reporting, Dispatch, and Self-Critique

- **EC-1.1** Return exactly these six fields in this order: `STATUS`, `CONCLUSIONS`, `EVIDENCE`, `ARTIFACTS`, `RISKS/UNKNOWNS`, `NEXT`.
- **EC-1.2** Set `STATUS` to exactly one of `DONE | DONE_WITH_CONCERNS | BLOCKED | NEEDS_CONTEXT`.
- **EC-1.3** Start `CONCLUSIONS` with the stable task path and `acceptance criteria met`, `partially met`, or `not met`. For an informational gap, add `INSUFFICIENT_DATA: {all missing items}`; never use that marker as a status.
- **EC-1.4** Cite evidence for each acceptance criterion. Reject `DONE` when `EVIDENCE` is empty.
- **EC-1.5** List every created or changed file in `ARTIFACTS`, mark new files `(new)`, and state which owned paths were touched.
- **EC-1.6** Put any product longer than 30 lines in an owned file. Summarize it in at most three lines; never paste file bodies, diffs, transcripts, private prompts, or raw tool output into a dispatch or return.
- **EC-1.7** Include stable task path, goal, BRIEF/worklog paths, owned paths, forbidden paths, acceptance criteria, non-reversion instruction, and any non-default `fork_turns` or runtime override in every dispatch.
- **EC-1.8** Send only changed assumptions, invalidated evidence, changed criteria, or new paths in a same-task `followup_task`.
- **EC-1.9** Bounce a malformed report once with this schema. Count a second schema violation on the same task as a failed attempt.
- **EC-1.10** Name every known missing item in one `NEEDS_CONTEXT` return. Convert more than three informational rounds on the same subtask to `BLOCKED`, except a user-question relay.
- **EC-1.11** Before judged work, record concise `Knowns`, `Unknowns`, `Approach`, and `Risks`; before return, check evidence, the strongest counterexample, completeness, and failure modes. Store these decision notes in an owned artifact, worklog, or `EVIDENCE`; never expose hidden chain-of-thought.

## EC-2 — Retry and Escalation

- **EC-2.1** Give a utility tier below `gpt-5.6-terra/high` zero retries after a failed check; escalate immediately.
- **EC-2.2** Give MID tier `gpt-5.6-terra/high` one retry using a materially changed approach; escalate after its second failure.
- **EC-2.3** Treat `gpt-5.6-sol/xhigh` or a stronger approved project pin as STRONG tier.
- **EC-2.4** Carry goal, attempts, exact error or diff path, eliminated hypotheses, and current file state in every escalation.
- **EC-2.5** Cap one subtask at one initial attempt plus two retries across all tiers when acceptance criteria are unchanged.
- **EC-2.6** Record a reusable worklog recipe after a STRONG-tier recovery.
- **EC-2.7** Return `BLOCKED` when the cap is exhausted and no higher approved tier remains.

## EC-3 — Independent Acceptance

- **EC-3.1** Never let a producer accept its own work or the dispatching Coordinator act as sole acceptor.
- **EC-3.2** Spawn a fresh-context verifier with only acceptance criteria and artifact paths.
- **EC-3.3** Cite `file:line` evidence for every file criterion.
- **EC-3.4** Parse or execute executable artifacts; treat a pass claim without captured execution evidence as FAIL.
- **EC-3.5** Require a second independent opinion for runtime configuration, canonical-authority changes, non-created-file deletion/overwrite, or external writes.
- **EC-3.6** Return one verifier line per criterion as `{criterion} | PASS or FAIL | {evidence}`, then an overall verdict. Require every criterion to PASS for overall PASS.

## EC-4 — Precedence

Apply the first controlling source: safety and protected-path restrictions; root `AGENTS.md` and this contract; EC-3; EC-1; EC-2; other rules; task-specific instructions; style preferences. Prefer narrower applicability on a tie; return `BLOCKED` if the tie remains.

## EC-5 — Context Economy

- **EC-5.1** Create `.worklog/{yyyymm}/{task-name}/brief.md` before the first dispatch unless the task is truly single-dispatch.
- **EC-5.2** Pass paths in and paths out instead of copying upstream documents.
- **EC-5.3** Limit reports to 40 lines and other messages to 60 lines unless the dispatch explicitly changes the cap.
- **EC-5.4** Use the worklog summary before rereading an already-read file longer than 200 lines.

## Violation Determination

- Missing, reordered, or invalid report fields/statuses; uncited `DONE`; self-acceptance; retry-cap overflow; unchanged retry approach; missing escalation trace; or acceptance without fresh-context evidence -> Violation
- Missing preflight/verification decision notes, exposed hidden reasoning, pasted raw content, omitted dispatch fields, or whole-context corrective replay -> Violation

## Exceptions

- User conversation is not a specialist report. A micro-dispatch under 200 words may carry inline context when no useful local path exists.
