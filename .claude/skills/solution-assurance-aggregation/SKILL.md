---
name: solution-assurance-aggregation
description: Validate and aggregate a frozen solution when producer artifacts, acceptance criteria, evaluation evidence, or corrective follow-ups are ready for an independent content gate.
---

# Solution Assurance and Aggregation

Operationalize the acceptance contract as structural and semantic validators, evidence-aware aggregation, repeatable evaluation, and terminating failure/fallback decisions. Review producer artifacts without editing them.

## Inputs

- frozen Architecture, Task Contract, Capability, and Evidence Workflow paths
- versioned acceptance contract
- approved representative or golden-set metadata and target thresholds, when available
- corrective follow-up paths and observed failure evidence

## Outputs

- `engagements/{id}/assurance/validator-spec.md`
- `engagements/{id}/assurance/aggregation-policy.md`
- `engagements/{id}/assurance/evaluation-plan.md`
- `engagements/{id}/assurance/failure-and-fallback.md`
- `engagements/{id}/assurance/assurance-report.md`

Use [the verdict taxonomy](references/verdict-taxonomy.md) for non-lossy outcomes, [the evaluation plan template](references/evaluation-plan-template.md) for baselines and regression, and [the assurance report template](references/assurance-report-template.md) for the final gate.

## Workflow

1. Freeze and identify each producer artifact by path and version; do not review moving targets.
2. Map every acceptance criterion to structural, semantic, provenance, capacity, or failure-containment evidence.
3. Specify deterministic schema and reference checks separately from semantic adequacy and unsupported-claim checks.
4. Define node-to-claim aggregation with evidence sufficiency, contradiction, not-applicable, and unresolved-review behavior.
5. Design baseline and regression comparisons across prompt, task, schema, and model-configuration versions using only approved evidence.
6. Define retry, re-decomposition, route rejection, deterministic fallback, and optional functional review with explicit termination conditions.
7. Evaluate each available criterion as `PASS` or `FAIL`. If a prerequisite such as ground truth or an approved threshold is absent, return `NEEDS_CONTEXT` for the gate and name the deferred metric; do not fabricate a result.
8. Send failures to the coordinator for routing to the original owner. After corrections freeze, review only the delta and affected dependencies.

## Verification

- Confirm that schema-valid output cannot satisfy a semantic criterion by itself.
- Trace each accepted claim to evidence IDs and rule, task, prompt, model-configuration, and validator versions where applicable.
- Exercise aggregation for supported, contradicted, insufficient-evidence, not-applicable, and needs-review results.
- Confirm that every retry/fallback path terminates and that unavailable eligible routes fail closed.
- Confirm that external-safe scans cover all assurance artifacts and evaluation metadata.
- Request an Architect read-only consistency review of this Assurance family; Assurance cannot self-accept it.

## Failure/Escalation

Return `FAIL` with criterion IDs, evidence paths, affected owners, and required corrections when supplied evidence contradicts an acceptance criterion. Do not patch producer files.

Return `NEEDS_CONTEXT` with `INSUFFICIENT_DATA: {missing items}` when a required target, ground-truth source, producer version, or evidence reference is absent. Record optional evaluation channels as deferred rather than making them runtime dependencies.

## Boundaries

- Do not make legal, reporting, or domain-authority decisions; assess only the solution's functional contracts and evidence.
- Do not own source rules, prompts, Registry records, SQLite workflow, runtime config, or producer corrections.
- Do not require an external strong model or an LLM-as-judge. An approved internal evaluator may be an optional, late-bound channel.
- Do not invent universal metrics or thresholds, deploy experiments, or operate production systems.
- Apply the project review-separation, evidence, and trust-zone rules; this skill defines the assurance workflow.

## Source Attribution

### `llm-evaluation`

- Origin repository: `https://github.com/wshobson/agents`
- Observed source revision: `38e19c20d2b154510b0e624a2e3e186b19b5c527` (retrieved `2026-08-26`)
- Source path: `plugins/llm-application-dev/skills/llm-evaluation/SKILL.md`
- License: MIT, root `LICENSE` blob `326f0a55c96e672fedf9d807ca043c00df05ba0e`
- Use mode: semantic adaptation only; no copied source wording, code, assets, references, package install, or runtime dependency
- Adaptation: uses repeatable baselines/regression, automated checks, optional human review, explicit failure categories, parse-versus-semantic separation, and evidence-backed quality/capacity comparisons within this team's trust zones.
- Exclusions: source wording/code/dependencies, metric implementations, A/B deployment, cloud assumptions, universal thresholds, and mandatory strong-model or LLM-as-judge evaluation.
