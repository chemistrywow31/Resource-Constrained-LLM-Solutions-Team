# Claude ↔ Codex Format Mapping

## Declared State

- Requested format: `dual-format`.
- Canonical authored format: Claude Code; `.claude/` and root `CLAUDE.md` are the maintenance authority.
- Runnable surfaces: Claude Code Agent Teams／direct-subagent fallback and Codex multi-agent v2／sequential fallback.
- Codex projection: root `AGENTS.md`, `.codex/**`, project-root `agents/**`, and `.agents/skills/**`.
- Mapping retention: this document and `format-mapping.manifest.yaml` are required for every regeneration and reverse-conversion decision.
- Live readiness: never infer it from file presence; read `docs/RUNTIME-SETUP.md` for host-specific probes.

Canonical means change authority, not runtime priority. Both surfaces implement the same eight roles, seven-live limit, J1–J7 lifecycle, trust zones, ownership, evidence, and acceptance semantics.

## Root and Runtime Relations

| Canonical / shared source | Codex or runtime target | Transform |
| --- | --- | --- |
| `CLAUDE.md` | `AGENTS.md` | Semantic adaptation of lifecycle, tools, paths, fallback, and project config |
| `.claude/settings.json` | `.codex/config.toml` + runtime setup notes | Lossy; hooks/permissions/env do not map to Codex fields |
| `.claude/output-styles/adhd-friendly.md` | no Codex file | Claude-only presentation component; no team-semantic effect |
| shared role topology | `agents/**/*.toml` + `.codex/config.toml` registry | Inject Codex model, effort, sandbox, registry ID, and bootstrap path |
| runtime evidence | `docs/RUNTIME-SETUP.md` | Shared document with separate Claude and Codex probe sections |

`UserPromptSubmit` is deliberately privacy-adapted from the generic hook baseline: it writes only a generated timestamp and literal event name, never stdin or prompt text. `teammateMode` is deliberately absent from project settings because it is a user/session display preference.

## Agent Relations

| Canonical Claude agent | Codex playbook | Thin TOML / registry ID |
| --- | --- | --- |
| `.claude/agents/coordinator.md` | `.codex/agents/coordinator.md` | `agents/coordinator.toml` / `solution_coordinator` |
| `.claude/agents/architecture/solution-architect.md` | `.codex/agents/architecture/solution-architect.md` | `agents/architecture/solution-architect.toml` / `solution_architect` |
| `.claude/agents/design/task-contract-engineer.md` | `.codex/agents/design/task-contract-engineer.md` | `agents/design/task-contract-engineer.toml` / `task_contract_engineer` |
| `.claude/agents/analysis/capability-routing-engineer.md` | `.codex/agents/analysis/capability-routing-engineer.md` | `agents/analysis/capability-routing-engineer.toml` / `capability_routing_engineer` |
| `.claude/agents/workflow/evidence-workflow-engineer.md` | `.codex/agents/workflow/evidence-workflow-engineer.md` | `agents/workflow/evidence-workflow-engineer.toml` / `evidence_workflow_engineer` |
| `.claude/agents/review/assurance-aggregation-engineer.md` | `.codex/agents/review/assurance-aggregation-engineer.md` | `agents/review/assurance-aggregation-engineer.toml` / `assurance_aggregation_engineer` |
| `.claude/agents/runtime/dual-runtime-engineer.md` | `.codex/agents/runtime/dual-runtime-engineer.md` | `agents/runtime/dual-runtime-engineer.toml` / `dual_runtime_engineer` |
| `.claude/agents/review/process-reviewer.md` | `.codex/agents/review/process-reviewer.md` | `agents/review/process-reviewer.toml` / `process_reviewer` |

Claude agents use product-valid `model: inherit`. Codex playbooks own Context Tier rationale; TOMLs inject versioned model／effort／sandbox values without duplicating tier prose. A legacy shell validator that accepts only Claude aliases may report `inherit` as FAIL; official product/runtime evidence governs and the false-positive must be reported separately.

## Rule Relations

Each canonical `.claude/rules/{name}.md` maps one-to-one by semantic adaptation to `.codex/rules/{name}.md` for these exact names:

- `reasoning-and-self-critique-execution-contract`
- `task-path-and-filesystem-ownership`
- `trust-zones-and-late-bound-interfaces`
- `model-capability-evidence-and-routing`
- `bounded-context-and-task-contracts`
- `evidence-provenance-and-replay`
- `assurance-and-process-review-separation`
- `worklog-and-context-economy`
- `dual-runtime-parity-and-fallback`

The Codex projection changes runtime vocabulary and paths only; it may not weaken a violation test or create a second policy authority.

## Skill Relations

Every canonical `.claude/skills/{package}/` is semantically adapted into `.codex/skills/{package}/`; the complete `.codex` package is then byte-mirrored to `.agents/skills/{package}/`. Exact package/file inventories are machine-readable in the manifest.

The Claude `external-safe-solution-intake` entry contains `disable-model-invocation`, `allowed-tools`, `argument-hint`, and main-session adoption. Its Codex adaptation removes those Claude-only fields and retains the workflow. Pattern-B attribution remains in only `weak-model-task-contract-design` and `solution-assurance-aggregation`.

## Platform-Only and Lossy Fields

Claude-only:

- `.claude/settings.json` hooks, permissions, Agent Teams env flag, and metadata-only event logging
- `.claude/output-styles/adhd-friendly.md`
- entry-point-only Claude frontmatter and Agent Teams lifecycle vocabulary

Codex-only:

- `.codex/config.toml` feature flags, approval/sandbox defaults, V2 concurrency, and role registry
- `agents/**/*.toml` model／effort／sandbox and bootstrap metadata
- `.codex/agents/**` Context Tier sections and Codex v2 lifecycle tools
- `.agents/skills/**` runtime-discovery mirror
- `.codex/docs/format-mapping.*`

No exact mapping exists for Claude hooks／permissions／output style or Codex approval／sandbox／model-effort fields. Preserve them as sidecar metadata; never round-trip them into the other platform by guesswork.

## Reverse and Regeneration Policy

1. Classify the requested change as shared semantic, Claude-only runtime, Codex-only runtime, or host-specific evidence.
2. Apply shared semantic changes to the matching `.claude/` canonical family first.
3. Use the same owner to regenerate its Codex projection sequentially; regenerate `.agents/skills` only from `.codex/skills`.
4. Rebuild TOML/config metadata from the accepted role/tier plan, not from prose inference.
5. Run scoped family validation, then a fresh-context whole-package gate and live preflight when runtime files changed.
6. Reverse conversion may propose a canonical correction, but may not overwrite `.claude/` until authority and loss handling are explicitly approved.
7. Ambiguity fails closed; a lossy transform requires this sidecar plus manual review.

## Validation Contract

- Parse JSON, YAML frontmatter, settings JSON, `.codex/config.toml`, and every role TOML.
- Resolve every skill/rule/playbook/config path and require registry ID = TOML `name`.
- Require 9 rule pairs, 8 agent pairs, 8 TOMLs, 7 skill triples, and byte identity between `.codex/skills` and `.agents/skills`.
- Verify canonical authority, matching generator stamps, max total live 7, J7 sequencing, provider/trust boundaries, and reviewer separation.
- Run `scripts/validate-team.sh` and `scripts/validate_codex_team.py`; classify only the documented `model: inherit` legacy false-positive separately.
- Probe Claude and Codex live readiness independently; static config cannot substitute for live tool evidence.

Generated by A-Team on 2026-08-26
