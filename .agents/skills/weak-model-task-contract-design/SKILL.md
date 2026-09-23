---
name: weak-model-task-contract-design
description: Decompose a frozen solution scenario into bounded, typed weak-model task contracts when capability and evidence-workflow inputs are available or a validator requires re-decomposition.
---

# Weak-Model Task Contract Design

Design a production LLM task DAG whose individual nodes are small enough for measured local-model capability and whose outputs can be validated and aggregated without hidden state.

## Inputs

- frozen `engagements/{id}/architecture/scenario-contract.md`
- version-pinned capability snapshot and effective context budget
- frozen evidence-packet and workflow contracts
- approved late-bound interface facts and acceptance criteria
- corrective findings that identify a specific contract, schema, or context defect

## Outputs

Create the task-contract family:

- `engagements/{id}/task-contracts/task-dag.yaml`
- `engagements/{id}/task-contracts/tasks/{task-id}.md`
- `engagements/{id}/task-contracts/schemas/{task-id}.schema.json`
- `engagements/{id}/task-contracts/prompts/{task-id}.md`
- `engagements/{id}/task-contracts/interface-requirements.md`
- `engagements/{id}/task-contracts/adapter-gaps.md`

Read [the task contract template](references/task-contract-template.md) for node and DAG fields, [the prompt-chain template](references/prompt-chain-template.md) when writing prompt stages, and [the interface-gap template](references/interface-gap-template.md) whenever an internal boundary is unresolved.

## Workflow

1. Map each acceptance criterion to one or more observable task outputs; reject nodes that exist only to produce vague analysis.
2. Split work until every model node has one purpose, bounded evidence references, declared dependencies, and a configuration-backed context budget.
3. Put retrieval, filtering, arithmetic, joins, deduplication, and schema checks in deterministic stages where practical.
4. Define a closed output schema with explicit uncertainty and evidence-reference fields before writing the prompt.
5. Write the prompt as modular instructions that bind named inputs to the schema; request conclusions and citations, never private reasoning traces.
6. Attach validators, retry limits, re-decomposition triggers, rejection states, and a terminating fallback to every node.
7. Record only interface requirements proven by supplied facts. Put every unknown adapter or schema field in `adapter-gaps.md`.
8. Version the DAG, task, schema, prompt, capability reference, and validator reference together; identify independent and critical-path nodes.

## Verification

- Check each node for a single purpose, bounded input size, output reserve, closed schema, evidence IDs, uncertainty state, validator, and fallback.
- Confirm that dependency edges are acyclic and aggregation never relies on unstated conversation memory.
- Confirm that malformed or semantically unsupported output cannot silently become success.
- Obtain a capability task-fit review and an Assurance semantic-verifiability review without allowing either reviewer to edit this family.
- Regression-check prompt and schema versions against approved representative cases when such a set exists; otherwise record the evaluation gap.

## Failure/Escalation

Fail closed and re-decompose when a node exceeds measured effective context, combines unrelated judgments, or cannot produce a closed schema. Return `NEEDS_CONTEXT` with `INSUFFICIENT_DATA: {missing items}` when required evidence fields, interface facts, or acceptance targets are unavailable.

Mark the design ineligible when success requires an unapproved strong model. Do not hide this dependency in a fallback.

## Boundaries

- Produce contracts, templates, and gap records, not internal production code or deployment instructions.
- Do not embed private rules, raw records, credentials, or a domain-specific rule pack.
- Do not invent an LLM Task API, adapter, JSON mode, retrieval service, or internal schema.
- Do not directly call or control the model server; contracts end at the LLM Task API boundary.
- Apply the project rules for trust zones, context, evidence, and ownership; this skill does not restate their authority.

## Source Attribution

### `prompt-engineering-patterns`

- Origin repository: `https://github.com/wshobson/agents`
- Observed source revision: `38e19c20d2b154510b0e624a2e3e186b19b5c527` (retrieved `2026-08-26`)
- Source path: `plugins/llm-application-dev/skills/prompt-engineering-patterns/SKILL.md`
- License: MIT, root `LICENSE` blob `326f0a55c96e672fedf9d807ca043c00df05ba0e`
- Use mode: semantic adaptation only; no copied source wording, code, assets, references, package install, or runtime dependency
- Adaptation: uses versioned modular prompts, bounded examples/context, typed outputs, parse handling, and regression observations within this team's trust zones and weak-model evidence contracts.
- Exclusions: cloud SDKs, framework assumptions, exposed reasoning traces, strong-model sampling assumptions, and invented structured-output or retrieval interfaces.

### `task-coordination-strategies`

- Origin repository: `https://github.com/wshobson/agents`
- Observed source revision: `38e19c20d2b154510b0e624a2e3e186b19b5c527` (retrieved `2026-08-26`)
- Source path: `plugins/agent-teams/skills/task-coordination-strategies/SKILL.md`
- License: MIT, root `LICENSE` blob `326f0a55c96e672fedf9d807ca043c00df05ba0e`
- Use mode: semantic adaptation only; no copied source wording, code, assets, references, package install, or runtime dependency
- Adaptation: uses atomic work, dependency edges, acceptance criteria, scope boundaries, declared interfaces, and critical-path awareness for a production LLM task DAG.
- Exclusions: source wording/diagrams/tools, software-delivery task management, expert-team coordination semantics, invented interfaces, and unevidenced capacity balancing.
