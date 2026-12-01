# Claude ↔ Codex ↔ Grok Format Mapping

## Declared State

- Requested format: `claude-codex-grok`.
- Canonical authored format: Claude Code; `.claude/` and root `CLAUDE.md` are the maintenance authority.
- Runnable surfaces: Claude Code Agent Teams／direct-subagent fallback and Codex multi-agent v2／sequential fallback, plus Grok native root-only subagents／manual fallback.
- Codex projection: root `AGENTS.md`, `.codex/**`, project-root `agents/**`, and `.agents/skills/**`.
- Mapping retention: this document and `format-mapping.manifest.yaml` are required for every regeneration and reverse-conversion decision.
- Live readiness: never infer it from file presence; read `docs/RUNTIME-SETUP.md` for host-specific probes.

Canonical means change authority, not runtime priority. All three surfaces implement the same eight roles, seven-live limit, J1–J7 lifecycle, trust zones, ownership, evidence, and acceptance semantics.

## Root and Runtime Relations

| Canonical / shared source | Codex or runtime target | Transform |
| --- | --- | --- |
| `CLAUDE.md` | `AGENTS.md` | Semantic adaptation of lifecycle, tools, paths, fallback, and project config |
| `.claude/settings.json` | `.codex/config.toml` + runtime setup notes | Lossy; hooks/permissions/env do not map to Codex fields |
| `.claude/output-styles/adhd-friendly.md` | no Codex file | Claude-only presentation component; no team-semantic effect |
| shared role topology | `agents/**/*.toml` + `.codex/config.toml` registry | Inject Codex model, effort, sandbox, registry ID, and bootstrap path |
| runtime evidence | `docs/RUNTIME-SETUP.md` | Shared document with separate Claude, Codex, and Grok evidence lanes |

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

## Native Grok Relations

Root loads `.grok/runtime.md` and adopts `.claude/agents/coordinator.md`; no new coordinator adapter exists. Claude compatibility may discover `solution-coordinator`, which is explicitly non-dispatchable. Exact native names and paths below are checked by isolated native `inspect`, separately from authenticated readiness.

| Canonical role source | Native name | Grok adapter |
| --- | --- | --- |
| `.claude/agents/architecture/solution-architect.md` | `solution-architect` | `.grok/agents/solution-architect.md` |
| `.claude/agents/analysis/capability-routing-engineer.md` | `capability-routing-engineer` | `.grok/agents/capability-routing-engineer.md` |
| `.claude/agents/workflow/evidence-workflow-engineer.md` | `evidence-workflow-engineer` | `.grok/agents/evidence-workflow-engineer.md` |
| `.claude/agents/design/task-contract-engineer.md` | `task-contract-engineer` | `.grok/agents/task-contract-engineer.md` |
| `.claude/agents/review/assurance-aggregation-engineer.md` | `assurance-aggregation-engineer` | `.grok/agents/assurance-aggregation-engineer.md` |
| `.claude/agents/runtime/dual-runtime-engineer.md` | `dual-runtime-engineer` | `.grok/agents/dual-runtime-engineer.md` |
| `.claude/agents/review/process-reviewer.md` | `process-reviewer` | `.grok/agents/process-reviewer.md` |

`CLAUDE.md` maps to both `AGENTS.md` and `.grok/runtime.md`; the bridge maps native lifecycle only. Every Grok child reads one role and its necessary canonical `.claude/rules/` / `.claude/skills/` inputs on demand; no skill/rule package copy is needed. Root-facing shared policy, authority, trust zones, gates, ownership, and review separation remain canonical. Both loaded root files explicitly scope foreign runtime controls.

Grok model/effort inherits parent choices; adapters omit pins and tools fields. Root alone spawns at depth one, so a canonical helper request returns to root for an independent bounded instance. Existing Codex full-history, eight registrations, models/efforts, permissions, and total-seven policy stay unchanged. Grok corrects a completed task through a new bounded invocation with the same logical task path and delta inputs; no same-child follow-up API is claimed. Shell-capable review roles are not filesystem-sandboxed.

Grok-native platform files are `.grok/runtime.md` and the seven exact adapters above. Native facts come from installed Grok 1.0.62 and A-Team's `grok-three-runtime/phase-1-assessment/grok-native.md`; final exact-root inspection evidence is linked in `docs/RUNTIME-SETUP.md`. Native source discovery does not establish effective tool/model access, permission enforcement, or live child dispatch.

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

1. Classify the requested change as shared semantic, Claude-only runtime, Codex-only runtime, Grok-only runtime, or host-specific evidence.
2. Apply shared semantic changes to the matching `.claude/` canonical family first.
3. Use the same owner to regenerate its assigned Codex and Grok projections sequentially; regenerate `.agents/skills` only from `.codex/skills`.
4. Rebuild TOML/config metadata from the accepted role/tier plan, not from prose inference.
5. Run scoped family validation, then a fresh-context whole-package gate and live preflight when runtime files changed.
6. Reverse conversion may propose a canonical correction, but may not overwrite `.claude/` until authority and loss handling are explicitly approved.
7. Ambiguity fails closed; a lossy transform requires this sidecar plus manual review.

## Validation Contract

- Parse JSON, YAML frontmatter, settings JSON, `.codex/config.toml`, and every role TOML.
- Resolve every skill/rule/playbook/config path and require registry ID = TOML `name`.
- Require 9 rule pairs, 8 agent pairs, 8 TOMLs, 7 skill triples, and byte identity between `.codex/skills` and `.agents/skills`.
- Verify canonical authority, matching generator stamps, max total live 7, J7 sequencing, provider/trust boundaries, and reviewer separation.
- Use exact-checkout parser/reference/registry/mirror and native discovery checks from `docs/RUNTIME-SETUP.md`; historical A-Team `teams/...` commands do not target this external checkout. Finish all docs before tests and freeze. Post-freeze review/preflight is read-only on targets.
- Require seven native Grok specialist identities and exact `.grok/agents/` source paths, no added coordinator, and inherited Grok metadata.
- Probe Claude, Codex, and Grok live readiness independently; static config cannot substitute for live tool evidence.

Generated by A-Team on 2026-10-22
