---
name: external-safe-solution-intake
description: Start or re-scope an LLM solution engagement when objectives, trust zones, acceptance criteria, or late-bound dependencies must be made safe and explicit before design begins.
disable-model-invocation: true
allowed-tools: Read, Glob, Grep, Agent
argument-hint: "[engagement-id] [external-safe objective]"
---

# External-Safe Solution Intake

Use this as the Claude entry point for a new engagement or a material scope change. In the main session, read and adopt `.claude/agents/coordinator.md` as the operating playbook. Do not spawn the coordinator; the main session is the coordinator and delegates only the bounded specialist work described there.

## Inputs

- engagement ID and external-safe objective
- resource envelope and approved representative examples
- data-classification facts and known interface facts
- expected deliverables and observable success criteria
- any approved change to scope, trust zones, or late-bound dependencies

Treat missing rule packs, internal schemas, adapters, benchmarks, and target thresholds as named dependencies, not facts to infer.

## Outputs

Create or revise only the intake-owned artifacts:

- `engagements/{id}/architecture/scenario-contract.md`
- `engagements/{id}/architecture/trust-boundaries.md`
- `engagements/{id}/architecture/acceptance-contract.md`
- `engagements/{id}/architecture/deferred-inputs.md`

Use [the intake contract template](references/intake-contract-template.md) for the required fields and readiness gate.

## Workflow

1. Classify every supplied item as external-safe, internal-only, or unknown before interpreting it.
2. Restate the objective as a domain-general functional problem with explicit non-goals.
3. Record the resource envelope as observed facts, distinguishing configured limits from measured capacity.
4. Define the three trust zones and the artifact allowed to cross each boundary.
5. Convert success claims into observable acceptance criteria with an owner and evidence source.
6. Register every unavailable rule, schema, target, or adapter fact in `deferred-inputs.md` with its design impact.
7. Mark the scenario frozen only when downstream roles can work from paths without receiving private content.

## Verification

- Confirm that each output path exists and uses the same engagement ID.
- Confirm that every acceptance criterion is measurable or explicitly deferred.
- Confirm that unknown interfaces remain requirements or gaps rather than invented contracts.
- Request a read-only trust-zone completeness check from Assurance before the J1 scenario freeze.
- Scan artifacts for customer records, private rule text, report content, credentials, and unapproved identifiers.

## Failure/Escalation

Stop processing if raw or private material appears in the external workspace. Preserve no copy in an artifact or worklog; notify the coordinator with the affected path or input channel, not the sensitive content.

Return `NEEDS_CONTEXT` when a missing fact would change trust boundaries, acceptance criteria, or macro architecture. List it as `INSUFFICIENT_DATA: {missing items}`. Keep lower-impact unknowns in `deferred-inputs.md` and proceed only where the uncertainty is bounded.

## Boundaries

- Design reusable solution contracts; do not implement, operate, deploy, or credential an internal production system.
- Keep domain rules and private case material late-bound; do not turn a representative domain into reusable team authority.
- Express the provider boundary as Python, SQLite, and an LLM Task API; do not directly call or control the model server.
- Do not require an external strong model. An approved internal strong model may consume the resulting contracts as an optional compilation step.
- Apply the project rules in `.claude/rules/`; this skill supplies the intake workflow and does not replace those hard constraints.
