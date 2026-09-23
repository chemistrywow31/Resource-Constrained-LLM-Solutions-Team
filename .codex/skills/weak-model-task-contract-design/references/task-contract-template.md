# Weak-Model Task Contract Template

Use this structure for `task-dag.yaml` and each `tasks/{task-id}.md`. Values are design placeholders until supported by approved evidence.

## DAG Record

```yaml
dag_id: "{engagement-id}:{dag-version}"
version: "{version}"
scenario_contract_ref: "{path#version}"
acceptance_criteria: ["{AC-id}"]
nodes:
  - task_id: "{task-id}"
    contract_ref: "tasks/{task-id}.md#{version}"
    dependencies: ["{upstream-task-id}"]
    execution_kind: "deterministic | model | validation | aggregation"
    task_family: "{capability-task-family}"
    critical_path: false
completion:
  required_nodes: ["{task-id}"]
  terminal_outcomes: ["success", "rejected", "insufficient-evidence", "needs-review"]
```

Keep the graph acyclic. A dependency means the downstream input contract cites an upstream versioned output; it does not mean shared conversational memory.

## Task Identity

- Task ID/version: `{task-id}` / `{version}`
- Purpose: `{one observable transformation or judgment}`
- Execution kind: `{deterministic | model | validation | aggregation}`
- Acceptance criterion links: `{AC-ids}`
- Capability task family/version: `{reference}`
- Owner and downstream consumer: `{roles}`

## Input Contract

| Input | Type/schema | Source/evidence reference | Maximum size/count | Required | Missing-input outcome |
| --- | --- | --- | --- | --- | --- |
| `{name}` | `{type}` | `{path, packet field, or evidence ID}` | `{measured bound}` | `{yes/no}` | `{reject/defer/not-applicable}` |

- Effective input budget: `{tokens from capability evidence}`
- Prompt/instruction allowance: `{tokens}`
- Output reserve: `{tokens}`
- Safety margin: `{tokens or approved ratio}`
- Overflow action: `{deterministic reduce | split | reject}`

## Output Contract

- Schema path/version: `schemas/{task-id}.schema.json#{version}`
- Require a closed object (`additionalProperties: false`) at every controlled object level.
- Include `task_id`, `contract_version`, `outcome`, `claims`, `evidence_refs`, `uncertainty`, and `errors` when applicable.
- Use explicit enumerations for outcome and uncertainty; never encode unsupported claims as empty success.
- Define ordering/deduplication rules where aggregation depends on them.

## Prompt and Validation

- Prompt path/version: `prompts/{task-id}.md#{version}`
- Structural validator: `{validator ID/path}`
- Semantic validator: `{validator ID/path}`
- Retryable failures: `{closed list}`
- Maximum attempts: `{approved value}`
- Re-decomposition trigger: `{condition}`
- Terminal fallback: `{reject | insufficient-evidence | needs-review | deterministic path}`

## Evidence and Replay

- Evidence fields consumed: `{packet fields}`
- Evidence IDs emitted: `{format}`
- Rule/task/model/validator versions captured: `{fields}`
- Idempotency key: `{derivation}`
- Same-input replay expectation: `{deterministic invariants and allowed model variance}`

## Contract Gate

- [ ] One purpose and one owned output.
- [ ] All inputs are bounded and referential, not corpus dumps.
- [ ] Context budget is configuration-backed and reserves output capacity.
- [ ] Output is closed, typed, and uncertainty-aware.
- [ ] Validators and terminal fallback are named.
- [ ] Unknown interfaces appear only in the adapter-gap register.
- [ ] No node requires exposed reasoning or an unapproved strong model.
