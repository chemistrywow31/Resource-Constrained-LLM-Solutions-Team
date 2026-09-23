# Runtime Setup and Live Preflight

**Probed: 2026-08-27T01:15:52+08:00 (Asia/Taipei, CST), after the canonical-first MIT notice remediation**
**Scope / host:** frozen dual-surface team at `teams/resource-constrained-llm-solutions-team/`, probed from the A-Team Codex host on Darwin. This advisory is host-specific; rerun it after a Claude/Codex upgrade, a runtime-config change, or a new host.

## Readiness: Static Evidence Is Not Live Evidence

| Surface / claim | Evidence lane | Status | Evidence and remaining condition |
| --- | --- | --- | --- |
| Claude canonical package | Static | READY | Canonical entry, 8 agents, 9 rules, 7 skills, settings JSON, mapping, and hooks were inspected. Once this advisory exists, D1–D3 pass; the shell validator's only failure is its documented legacy F2 allowlist false-positive for product-valid `model: inherit`. |
| Claude CLI / version / flag / parser prerequisites | Installed host | READY | `claude` 2.1.246 exceeds the independently evidenced Agent Teams minimum (2.1.32); the target project declares `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`; and `claude --teammate-mode in-process --help` exited 0 without starting a session. These are prerequisites only. |
| Claude Agent Teams session / delegation tools | Active host | UNVERIFIED | This Codex-hosted probe did not observe a live Claude Team session, teammates, mailbox, or delegation tools. Do not promote installed prerequisites into active-session readiness. |
| Codex package and registry | Static | READY | Project config parses under strict config; 8 registry/TOML/playbook relations, V2 settings, Context Tiers, mapping/authority, and the 21-file runtime skill mirror pass. |
| Codex CLI / feature prerequisites | Installed host | READY | `codex-cli 0.149.1` is installed; `codex features list` reports `multi_agent` and `multi_agent_v2` as stable and enabled; target strict config returns `CONFIG_OK`. These facts do not prove tools in any active session. |
| Codex V2 collaboration tools | Active host | READY | The current active session exposes `spawn_agent`, `send_message`, `followup_task`, `interrupt_agent`, `list_agents`, and `wait_agent`; a non-mutating `list_agents` observation succeeded. This is current-host, not target-session, evidence. |
| Codex target-session registered-role canary | Target session | UNVERIFIED | `codex -C <team> exec --strict-config` returned `CONFIG_OK`, but no fresh target session has launched a registered role. Do not infer that canary from installed prerequisites or active-host tools. |
| Dual native team operation | Combined live result | NOT_READY | Native operation needs the still-unverified Claude Team-session canary and the still-unverified fresh Codex target-role canary. Static validity alone cannot promote this row to READY. |

The configured seven slots are a **total-session** maximum including the root coordinator. Eight roles are registered because the Process Reviewer runs only after content completion; it never consumes a concurrent production slot. Content Assurance remains owned by the Assurance and Aggregation Engineer, not the Process Reviewer.

## Observed Facts

### Claude Code

- Installed CLI: `2.1.246 (Claude Code)`.
- The design's recorded product minimum is Claude Code `2.1.32+`; the installed CLI meets it.
- `.claude/settings.json` contains `env.CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS = "1"` and intentionally has no project `teammateMode` key.
- `claude --teammate-mode in-process --help` exited 0, so the installed parser accepts the session flag. The general help display did not list it as a normal top-level option. Neither command created a session or spent API usage.
- `teammateMode` is an optional user/session **display** preference, not an activation prerequisite. Installed CLI/static settings do not prove that the current host exposes Agent Teams tools.

### Codex

- Installed CLI: `codex-cli 0.149.1`.
- `codex features list` reports `multi_agent` and `multi_agent_v2` as `stable true`.
- The target's `.codex/config.toml` sets V2 enabled, `max_concurrent_threads_per_session = 7`, model overrides exposure, and `wait_agent_enabled = true`; it also retains legacy `multi_agent = true` for compatibility.
- The target strict-config command ran read-only and ephemeral and returned `CONFIG_OK` (exit 0). Its runtime banner showed the target worktree, model `gpt-5.6-sol`, `xhigh` effort, and the command's explicit `read-only` sandbox. Host policy in that command displayed `approval: never`; that is an observed host policy, not a change to the target's statically parsed `approval_policy = "on-request"`.
- The host's `codex doctor` reports a user-scoped base config location. This team does not require it: the target strict-config result is the project-local configuration check.

## Static Validation Record

| Check | Result | Notes |
| --- | --- | --- |
| `LC_ALL=C bash scripts/validate-team.sh teams/resource-constrained-llm-solutions-team` before this advisory | Expected preflight gap | Exit 1: D1 failed and D2/D3 skipped because this Phase 3.5 file did not yet exist; F2 also reported the known `model: inherit` false-positive. All other checks passed. |
| `python3 -B scripts/validate_codex_team.py teams/resource-constrained-llm-solutions-team` | PASS | Exit 0. Initially G7 was a host-tool skip; supplying the observed tool list to the dedicated preflight script made G7 pass. |
| JSON/TOML/YAML and mirror inspection | PASS | Settings JSON, target TOML, all 8 agent TOMLs, and the mapping manifest parse; the runtime skill mirror has 21 byte-identical files. PyYAML was unavailable, so YAML was verified with Ruby's built-in YAML parser. |
| Authority / mapping / corrected frozen inventory | PASS | Mapping declares `.claude/` and `CLAUDE.md` canonical, lists the deliberate platform-only fields, and maps 8 roles / 9 rules / 7 skill triples. The corrected frozen 114-file aggregate is `18ef067aeda0032d215cb87658b92e61b386bf0fdf909d76a221135cb04fc3b0`. |
| Corrected Claude-only output style provenance | PASS | Root canonical and target styles are byte-identical at `f3c54c4a1cb7311b5df843e4206a2c36ff7535b6bda8f5240b78c1afe5f480d2`; the immutable source revision and the complete pinned MIT notice remain present. |

The final validation commands and exact results after writing this advisory are recorded in the companion preflight evidence file.

## Protected-Path Posture

- This host treats `.codex/` and `.agents/` as protected metadata under ordinary workspace-write behavior. A project `.codex/config.toml` cannot self-authorize rewriting those protected paths.
- No protected-write probe was performed. No target runtime configuration, global configuration, or user-scope file was changed in this preflight.
- The observed `codex doctor` base-config line is informational only; this advisory neither reads its contents nor makes it a dependency. Normal engagement outputs belong in the team's ordinary work/output locations, not in definition metadata.

## Setup

### Claude Code

1. Start from the team root so its project settings and canonical `CLAUDE.md` load:

   ```sh
   cd teams/resource-constrained-llm-solutions-team
   claude --version
   claude
   ```

2. The project setting requests `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`. If a host does not load trusted project settings, use a one-launch explicit equivalent:

   ```sh
   CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1 claude
   ```

3. Optional display preference only—choose one, if desired; neither is needed for Agent Teams activation:

   ```json
   // ~/.claude/settings.json
   { "teammateMode": "in-process" }
   ```

   ```sh
   claude --teammate-mode in-process
   ```

4. On the first project run, the configured output-style hook asks one language-matched choice: keep default output or adopt ADHD Friendly. The resulting `.claude/settings.local.json` is a local preference, is ignored by Git, and is unrelated to Team activation.

### Codex

1. Start from the team root. No global `~/.codex/config.toml` setup is required:

   ```sh
   cd teams/resource-constrained-llm-solutions-team
   codex --version
   codex features list | rg '^multi_agent'
   codex exec --strict-config --sandbox read-only --skip-git-repo-check --ephemeral 'Reply with CONFIG_OK only.'
   ```

2. Use the project-local role registry and same-relative playbooks. Keep at most seven live threads including the coordinator. Schedule J1–J6 with their stated owners; invoke J7 Process Review only after completion.

## Verify Before Native Team Work

Run static checks after every definition change:

```sh
cd /path/to/A-Team
LC_ALL=C bash scripts/validate-team.sh teams/resource-constrained-llm-solutions-team
python3 -B scripts/validate_codex_team.py teams/resource-constrained-llm-solutions-team
scripts/preflight-codex-runtime.sh --team-dir teams/resource-constrained-llm-solutions-team \
  --live-tools spawn_agent,send_message,followup_task,interrupt_agent,list_agents,wait_agent
```

Interpret the Claude shell validator correctly: D1–D3 must pass. Its F2 `model: inherit` failure is a legacy validator allowlist defect, already independently evidenced as product-valid; do not replace canonical inheritance merely to silence it.

Perform these host-local canaries before claiming native dual readiness:

1. In a Claude Team session, verify the experimental flag is effective and observe one non-producing, read-only teammate/delegation interaction. Record only metadata and result, not sensitive prompts or data.
2. In a fresh Codex session rooted at this target, verify the project registry exposes a registered role and complete one non-producing role canary. Observe the six V2 collaboration tools in that session.
3. Confirm the execution plan retains J1–J7, exact file ownership, the seven-live cap, independent content Assurance, and sequential Process Review.

## Executable Fallback Matrix

| Runtime state | Mode | Preserved | Degradation / guardrail |
| --- | --- | --- | --- |
| Native team ready | Claude Agent Teams or Codex V2 | Eight roles, J1–J7, ownership, evidence contracts, seven-live cap | None; Coordinator routes but never produces specialist artifacts. |
| Team tools unavailable, direct delegation available | Direct subagents / direct teammates | Same named specialist playbooks, owners, J1–J7, content Assurance, and final sequential Process Review | Mailbox/shared-task ergonomics may be absent. Coordinator records explicit ordered handoffs; it does not absorb producer ownership. |
| No delegation available | Manual ordered playbooks | Same role contracts, join gates, evidence, routing, and reviewer separation | A human starts each specialist in order and supplies the predecessor's frozen artifact paths. Do not merge producer work into the Coordinator. |

## Safe Rollback / Exit

- This preflight made no user-scope or runtime-config change, so it has no configuration rollback action.
- To end a one-session Claude display choice, exit that session; remove or change only the optional `teammateMode` key if the user deliberately set it in their own `~/.claude/settings.json`.
- To leave a one-launch Agent Teams flag, end that shell/session. Do not treat its environment scope as a generated-team file change.
- If a future approved definition change fails validation, restore the canonical `.claude/` family and regenerate its projection through the owning workflow; never patch `.codex/` or `.agents/` directly to conceal a canonical defect.
- If native delegation is unavailable, switch to the fallback row above without changing team definitions. Re-run the relevant live canary after host capabilities return.

## Open Canaries and Known Defect

- **UNVERIFIED:** live Claude Agent Teams delegation/tool exposure in a Claude-hosted session.
- **UNVERIFIED:** fresh target-root Codex registered-role canary, despite current-host V2 tool exposure.
- **Known validator defect:** `scripts/validate-team.sh` F2 accepts only `opus|sonnet|haiku` and therefore rejects valid Claude `model: inherit`. It is not a target defect and must remain separately documented.

No private data, internal interface, production system, global configuration, or protected-path write was used or changed during this preflight.
