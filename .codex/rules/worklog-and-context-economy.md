---
name: Worklog and Context Economy
description: Keep Codex multi-phase work traceable, path-driven, resumable, concise, and free of private prompt bodies.
---

# Worklog and Context Economy

## Applicability

- Apply this rule to every Codex multi-agent or multi-phase engagement, dispatch, correction, compaction recovery, and runtime probe.

## Worklog Layout

- Create one task BRIEF at `.worklog/{yyyymm}/{task-name}/brief.md` before the first dispatch unless the task is truly single-dispatch.
- Create `.worklog/{yyyymm}/{task-name}/phase-{n}-{label}/` for each phase with:
  - `references.md`: approved user statements, files, sources, and tool/probe outputs consulted;
  - `findings.md`: analysis traceable to references;
  - `decisions.md`: decision, rationale, alternatives, evidence, owner, and downstream impact;
  - `audit.md` when an independent verdict is required.
- Keep the BRIEF current with objective, scope, trust-zone classification, current phase, frozen decisions, owned artifact paths, live task paths, completed gates, pending joins, risks, and next action.
- Link runtime validator/probe evidence and setup/rollback guidance; do not convert static results into live-readiness claims.

## Evidence Chain

- Cite a reference for every finding and cite findings/evidence for every decision.
- Write `No established reference found for {topic}` before documenting a first-principles decision with its falsification condition.
- Record changed assumptions and invalidated evidence instead of silently rewriting history.
- Check that BRIEF, `references.md`, `findings.md`, and `decisions.md` are sufficient for the next owner before crossing a phase boundary.

## Private-Content Exclusion

- Never store raw customer/case/transaction/report/rule data, credentials, production logs, private internal artifacts, or a user prompt body in worklogs, hooks, dispatches, returns, fixtures, or external model calls.
- Log prompt events as metadata-only timestamp and event type. Do not append stdin, prompt text, excerpts, reversible encodings, or sensitive-derived summaries.
- On suspected private content, stop under `.codex/rules/trust-zones-and-late-bound-interfaces.md`; record only the task path, data classification, detection event, and required company-owner action.
- Use synthetic, abstracted, public, or explicitly approved references only.

## Context Economy

- Pass artifact and worklog paths, not document dumps. Let the receiving role read only the inputs named by its playbook and dispatch.
- Keep same-task `followup_task` messages delta-only. Reuse the stable task path instead of spawning a replacement branch.
- Store long findings, command output, and reviewer evidence in the writer/reviewer-owned worklog file; return only the six-field execution report.
- Apply the report and message limits in `.codex/rules/reasoning-and-self-critique-execution-contract.md` EC-5.
- Before rereading a previously read file longer than 200 lines, use the BRIEF/current decisions summary unless exact source lines are required.

## Compaction Recovery

- Resume from the BRIEF, current-phase decisions, latest relevant findings, frozen artifact paths, pending verifier findings, and `list_agents` state.
- Continue the current phase and stable task paths. Do not restart completed discovery, overwrite frozen decisions, or replay full dispatch context.
- Mark any state that cannot be reconstructed `NEEDS_CONTEXT` and name all missing items without guessing.

## Violation Determination

- Missing phase core files, an untraceable decision, stale BRIEF at dispatch/join, phase advancement without evidence, context dumps, non-delta correction, duplicated task path, private prompt/body capture, or compaction restart that discards frozen state -> Violation

## Exceptions

- A single-turn maintenance task with no design decision may record its evidence in the final six-field report instead of creating a worklog.
