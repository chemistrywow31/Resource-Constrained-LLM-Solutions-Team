# Dual-Runtime Parity and Preflight Checklist

Complete the inventory before editing and the evidence sections after both surfaces freeze.

## Authority and Change Classification

- Canonical authority declaration: `{path and statement}`
- Requested change: `{bounded description}`
- Classification: `{shared semantic | Claude-only | Codex-only | mapping/runtime metadata}`
- Approved owner and exact paths: `{owner/list}`
- Forbidden paths/non-reversion acknowledgement: `{evidence}`
- Reverse-mapping strategy: `{regenerate | sidecar | manual review}`

Stop if authority or classification is ambiguous.

## Artifact Mapping

| Canonical path | Projection/runtime path | Transform mode | Lossy/platform-only fields | Reverse strategy | Validator |
| --- | --- | --- | --- | --- | --- |
| `{.claude path}` | `{Codex/runtime path}` | `{semantic/byte mirror/platform-only}` | `{none or exact fields}` | `{method}` | `{check}` |

Inventory entry docs, all agents and registrations, rules, skill packages/references, settings/config, mapping documents, output styles, and runtime advisory. Each deliberate platform-only file must be named.

## Generation Order

- [ ] Canonical family changed and frozen first.
- [ ] Same owner generated its semantic projection.
- [ ] Codex skill maintenance copy was mirrored byte-for-byte to runtime discovery.
- [ ] Mapping records the exact adaptation and reverse strategy.
- [ ] No concurrent writer modified the same family.
- [ ] Fresh verifier received only frozen paths and criteria.

## Static Readiness

### Claude Code

- [ ] Canonical entry resolves all role/rule/skill paths.
- [ ] Agent definitions and team activation settings parse.
- [ ] Agent Teams opt-in and teammate mode are represented.
- [ ] Hooks avoid capturing private prompt bodies.
- [ ] Direct-subagent and manual fallback instructions resolve.

### Codex

- [ ] `AGENTS.md`, project config, registry, and thin TOMLs parse and resolve.
- [ ] Registry IDs equal TOML names and authoritative playbook paths resolve.
- [ ] Multi-agent v2 plus compatibility settings and total concurrency are explicit.
- [ ] Every authoritative playbook exposes its required context tier.
- [ ] `.codex/skills/**` equals `.agents/skills/**` byte-for-byte.
- [ ] Legacy/direct-subagent and manual fallback instructions resolve.

Record exact commands, timestamps, exit status, and result paths. A static PASS is not live readiness.

## Live Readiness

| Surface | Probe timestamp | Version | Feature/flag state | Delegation tools observed | Concurrency observation | Protected-path observation | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Claude Code | `{facts}` | `{facts}` | `{facts}` | `{facts}` | `{facts}` | `{facts}` | `{READY/NOT_READY/UNVERIFIED}` |
| Codex | `{facts}` | `{facts}` | `{facts}` | `{facts}` | `{facts}` | `{facts}` | `{READY/NOT_READY/UNVERIFIED}` |

Use `UNVERIFIED` when a probe cannot run. Do not substitute documentation or static configuration.

## Fallback Matrix

| Surface state | Executable mode | Preserved semantics | Degradation | Activation steps | Verification | Rollback |
| --- | --- | --- | --- | --- | --- | --- |
| Team runtime ready | `{native team}` | `{roles/gates}` | `none` | `{steps}` | `{probe}` | `{steps}` |
| Team runtime unavailable, direct delegation available | `{direct subagents}` | `{same owners/paths/gates}` | `{coordination feature}` | `{steps}` | `{probe}` | `{steps}` |
| Delegation unavailable | `{manual specialist order}` | `{same playbooks/joins}` | `{manual routing}` | `{steps}` | `{artifact checks}` | `{steps}` |

Never let the coordinator absorb producer ownership merely because delegation is unavailable.

## Runtime Setup Advisory Gate

- [ ] Probe timestamp and host versions are factual.
- [ ] Static and live results are separate.
- [ ] Setup avoids mandatory user-global configuration.
- [ ] Protected metadata limitations are explicit.
- [ ] Verify, fallback, and rollback steps are executable.
- [ ] No placeholder or fabricated PASS remains.
