---
name: dual-runtime-projection-preflight
description: Regenerate and verify Claude Code and Codex team surfaces after approved content, role, rule, skill, runtime, mapping, or host-capability changes.
---

# Dual-Runtime Projection and Preflight

Preserve `.claude/` as canonical authority while keeping Claude Code Agent Teams and Codex independently runnable, semantically aligned, and honestly preflighted.

## Inputs

- approved canonical inventory and authority declaration
- frozen role, rule, skill, workflow, and mapping decisions
- classified change request with exact owned paths
- runtime constraints and static validation outputs
- live host probe facts, including unavailable or protected capabilities

## Outputs

- `engagements/{id}/runtime/canonical-projection-change-plan.md`
- `engagements/{id}/runtime/mapping-parity-verdict.md`
- `engagements/{id}/runtime/static-readiness.md`
- `engagements/{id}/runtime/live-readiness.md`
- `engagements/{id}/runtime/fallback-matrix.md`
- `docs/RUNTIME-SETUP.md` only after the dedicated live preflight

Use [the runtime parity checklist](references/runtime-parity-checklist.md) to inventory transformations, validate both surfaces, record live facts, and choose a fallback.

## Workflow

1. Confirm the target's canonical declaration and classify the requested change as shared semantics, platform adaptation, or platform-only runtime metadata.
2. List exact canonical, projection, mirror, registry, mapping, and validation paths before mutation.
3. Apply an approved semantic change to its canonical `.claude/` family first.
4. Regenerate the same family's `.codex/` semantic projection under one owner; record every deliberate transformation or loss.
5. When a skill changes, mirror the completed `.codex/skills/{name}/` package byte-for-byte to `.agents/skills/{name}/`.
6. Run static structure, parse, reference, registry, mapping, and mirror checks for both platforms.
7. Probe live versions, feature flags, delegation tools, concurrency behavior, protected-path behavior, and activation state separately from static checks.
8. Select and document the least-degraded executable fallback when either team runtime is unavailable.
9. Give only criteria and frozen paths to a fresh-context read-only verifier; correct failures through the canonical owner.

## Verification

- Confirm that every inventory item has a canonical/projection relation or an explicit platform-only classification.
- Confirm that `.codex/skills/**` and `.agents/skills/**` mirrors are byte-identical.
- Confirm both entry surfaces, registered roles, skills, rules, and fallback paths are runnable rather than reference-only.
- Keep static readiness and live readiness as separate verdicts with timestamps and command/tool evidence.
- Confirm total live concurrency follows the registered limit and the process reviewer runs only after content completion.
- Confirm `docs/RUNTIME-SETUP.md` contains setup, verify, fallback, and rollback instructions without claiming project config can grant its own protected-path permission.

## Failure/Escalation

Return `NEEDS_CONTEXT` with `INSUFFICIENT_DATA: {missing items}` when canonical authority, change classification, mapping intent, runtime version, or approval for a protected path is unclear. Do not patch a projection to conceal a canonical defect.

Return the affected surface as not ready when a live probe fails or cannot be performed. Provide the named fallback and the exact verification still required; never promote a static pass into a live pass.

## Boundaries

- Maintain team-definition and preflight artifacts only; do not implement, deploy, or operate the internal LLM application.
- Do not alter solution-content ownership while adapting platform syntax.
- Do not require user-global Codex configuration or claim project metadata can authorize protected writes.
- Do not silently drop roles, rules, skills, review separation, trust boundaries, or model-evidence semantics during projection.
- Apply the project parity and filesystem rules; this skill supplies the regeneration and evidence procedure.
