# Runtime Setup and Verification

Prepared 2026-10-22 for the actual checkout `/Users/wow/wrk/sp/resource-constrained-llm-solutions-team`. Canonical authority is `CLAUDE.md` plus `.claude/`. Claude, Codex, and Grok have native runnable designs with the same eight role contracts, seven-total-live scheduling cap (including root), J1–J7, trust zones, independent Assurance, and sequential post-completion Process Review. The main session is the sole Coordinator.

## Evidence Lanes

| Lane | What is established / required |
| --- | --- |
| Installed CLI baseline | 2026-10-22 assessment: Grok 1.0.62, Codex 0.163.0, Claude 2.1.290. This is not an authenticated target-session observation. |
| Final static and native discovery | Captured on this complete target batch in A-Team `.worklog/202610/grok-fleet-compatibility/phase-3-generation/resource-validation.json` and `resource-native-inspect.json`; `resource-freeze.json` binds results to exact final hashes. Those evidence records, not an earlier version of this advisory, carry executed PASS/FAIL and timestamps. |
| Claude live Agent Teams | UNVERIFIED: no authenticated target Team-session canary in this change. |
| Codex live target registry/model/tools | UNVERIFIED: parsing preserves configuration but does not prove target child/model access or active v2 tools. No authenticated `exec`/strict-config model prompt was run. |
| Grok live model/tool/permissions | UNVERIFIED: isolated `inspect` confirms static loading/discovery only; it does not execute a model or establish effective tool permissions. |

The historical 2026-08-27 preflight targeted the original A-Team generated location and older CLI versions. It is not current live evidence for this checkout. Its `teams/resource-constrained-llm-solutions-team` commands are replaced below. Historical `model: inherit` alias-check failures are not grounds to alter valid preserved Claude inheritance.

## Start a Selected Runtime

Use separate CLI sessions and disjoint artifact write ownership. Do not run two runtimes as concurrent writers of the same family.

```sh
cd /Users/wow/wrk/sp/resource-constrained-llm-solutions-team
# Choose one session:
claude
# or:
codex
# or:
grok
```

Claude loads `.claude/settings.json`, which retains `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`. Invoke `/external-safe-solution-intake <engagement-id> <external-safe objective>`; root adopts `.claude/agents/coordinator.md`. Agent Teams has direct-subagent/manual fallback. Optional `claude --teammate-mode in-process` is a session display choice, not project activation; no home configuration change is required. The existing output-style hook/local preference remains unchanged.

Codex loads project `.codex/config.toml` and `AGENTS.md`. Describe the objective or invoke `$external-safe-solution-intake`. Keep the existing eight registered TOMLs, seven `gpt-5.6-sol`/`xhigh` roles and `process_reviewer` `gpt-5.6-terra`/`high`, all `workspace-write`; project remains `on-request`/`workspace-write`. Default full-history policy is preserved; explicit isolation/fresh verification/model override uses the existing bounded/no-history rules. No global Codex config is required. These files do not reconfigure an already running session or prove effective pins.

Grok loads both root entries. Read `.grok/runtime.md`; root adopts the canonical Coordinator and intake skill. Select only the seven native specialist names listed in the format mapping. The compatibility `solution-coordinator` may be visible but is non-dispatchable. Native adapters inherit model/effort and default tools, with no vendor pins. Root-only `spawn_subagent` runs at depth one; helpers/fresh verifiers return to root for independent dispatch. Grok does not use Codex fork/lifecycle APIs or Claude Agent Teams flags. A shell-capable review assignment is prompt/ownership constrained, not filesystem-sandboxed.

## Exact-Checkout Static Checks

Use Python 3.11+ for `tomllib`, and Ruby with its standard YAML parser. From the target checkout:

```sh
python3 -B - <<'PY'
from pathlib import Path
import json, tomllib
r = Path.cwd()
json.loads((r / '.claude/settings.json').read_text())
c = tomllib.loads((r / '.codex/config.toml').read_text())
roles = {k:v for k,v in c['agents'].items() if isinstance(v, dict)}
assert len(roles) == 8
for name, entry in roles.items():
    p = (r / '.codex' / entry['config_file']).resolve()
    assert p.is_relative_to(r)
    role = tomllib.loads(p.read_text())
    assert role['name'] == name
    playbook = r / '.codex' / p.relative_to(r).with_suffix('.md')
    assert playbook.is_file() and str(playbook.relative_to(r)) in role['developer_instructions']
files = [p for p in (r / '.codex/skills').rglob('*') if p.is_file()]
assert len(files) == 21
assert all(p.read_bytes() == (r / '.agents/skills' / p.relative_to(r / '.codex/skills')).read_bytes() for p in files)
print('8 registry identities/playbooks and 21 skill mirrors PASS')
PY
ruby -r yaml -r date -e 'YAML.safe_load(File.read(".codex/docs/format-mapping.manifest.yaml"), permitted_classes: [Date]); puts "mapping YAML PASS"'
```

If `python3` is older than 3.11, select an installed suitable interpreter; the recorded assessment used `/Users/wow/.pyenv/versions/3.13.14/bin/python3`. Final writer checks also parse all native frontmatter, resolve literal references and exact mappings, verify source/pin preservation, stamps, scope, and the standalone MCP transport contract. There are no new TOML/config files in this change. A static parser result is not a supported-client strict-config result; authenticated config/model checks remain unrun.

## Isolated Native Grok Inspection

This uses a new disposable HOME/GROK_HOME and only process-local `--trust`; it does not persist target trust or touch real home configuration. Run no model prompt:

```sh
resource_probe_home=$(mktemp -d)
env -i PATH=/usr/bin:/bin:/usr/sbin:/sbin HOME="$resource_probe_home" GROK_HOME="$resource_probe_home" TERM=xterm-256color   /Users/wow/.grok/bin/grok --trust --cwd /Users/wow/wrk/sp/resource-constrained-llm-solutions-team inspect --json
rm -r "$resource_probe_home"
```

Require each exact name below to resolve from `.grok/agents/<name>.md` under this checkout with project source type; both root instruction files must be loaded. An additional compatibility Coordinator is allowed only as the documented non-dispatchable blueprint.

- `solution-architect`
- `capability-routing-engineer`
- `evidence-workflow-engineer`
- `task-contract-engineer`
- `assurance-aggregation-engineer`
- `dual-runtime-engineer`
- `process-reviewer`

Before declaring live native readiness, observe one authorized non-producing target role invocation in each selected runtime, its actual lifecycle/model/tool access, and independent-review handling. Keep those canaries distinct from static discovery; this maintenance change does not run authenticated model tasks or modify permissions/trust/user configuration.

## Fallback and Protected Paths

Use native teams/subagents when observed available; otherwise supported direct delegation, then manual invocation of the same role playbooks in J1–J7 order. On Grok there is no nested-helper fallback: root dispatches every verification instance. Keep at most seven total live or a lower host limit. Never replace specialist production with Coordinator work, accept producer self-review, or turn Process Review into a content gate.

Standard Codex `workspace-write` protects `.codex/` and `.agents/`; project config cannot authorize its own metadata rewrite. Existing permission settings stay unchanged. Static metadata does not establish a tool or filesystem isolation boundary.

## Scoped Rollback

The writer captured current bytes, modes, absent paths, and confinement immediately before edits in A-Team `resource-preimages.json` / `resource-preimages/`. `resource-freeze.json` records final postimages. Roll back only the 26 assigned paths: restore a preimage only if current bytes/mode still equal its frozen postimage; remove only task-created files still equal to their recorded postimages. Stop on an intervening edit and reconcile with its owner. Never reset/clean the checkout, restore from Git wholesale, or touch unrelated PPTX/application files. Restore the canonical family before mapped projections; no home/trust change needs reversal.

All mapping/setup docs belong to the writer's tested freeze. Later independent artifact review and runtime preflight are read-only on this target and record evidence in the coordinating worklog. A correction invalidates criteria citing the changed files plus dependent mapping/parity checks, followed by a new complete freeze.

Generated by A-Team on 2026-10-22
