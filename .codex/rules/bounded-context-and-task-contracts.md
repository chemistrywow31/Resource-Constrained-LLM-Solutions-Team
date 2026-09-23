---
name: Bounded Context and Task Contracts
description: Require Codex-designed weak-model nodes with typed closed schemas, explicit token reserves, evidence references, and terminating failure paths.
---

# Bounded Context and Task Contracts

## Applicability

- Apply this rule to architecture allocations, production task DAGs, prompt chains, node contracts, validators, and aggregation inputs.

## Atomic Node Contract

- Give each node one testable purpose and classify it as deterministic Python/SQLite, LLM semantic judgment, validator, aggregator, or human gate.
- Require these fields: stable node ID/version, task family/version, purpose, prerequisites, typed inputs, closed typed output schema, evidence fields, rule-pack reference, prompt version when applicable, capability-record reference, validator ID, timeout, retry class/limit, fallback path, and terminal states.
- Set a closed schema that rejects undeclared fields and free-form hidden state. Validate schema before downstream use.
- Require output claims to cite input evidence IDs. Keep rationale concise and evidence-linked; never request or store exposed chain-of-thought.

## Bounded Context Budget

- Record configured ceiling, measured effective ceiling, system/tool instruction tokens, schema tokens, evidence-input allowance, explicit output reserve, safety reserve, and concurrency/KV allowance for every LLM node.
- Enforce `instructions + schema + evidence input + output reserve + safety reserve <= measured effective ceiling` under the routed configuration.
- Treat `131072` as a possible configured ceiling only. Never allocate the full value as task input.
- Re-decompose, deterministically reduce, or reject a node that cannot fit its evidence and output reserve. Do not truncate evidence silently.

## Input and Output Discipline

- Let Python/SQLite filter, index, partition, aggregate, calculate, and package large data before model invocation.
- Feed only the minimum evidence packet required for the node. Never place a raw corpus, full transaction history, or unbounded rule pack in one prompt.
- Use explicit task verdict values such as `supported`, `contradicted`, `insufficient_evidence`, `not_applicable`, and `invalid_input`; define them in the node schema and keep them distinct from EC report statuses.
- Preserve unknowns. Reject invented facts, rules, interfaces, evidence IDs, or default values that change meaning.

## Terminating Failure Paths

- Retry only a declared transient or format-repair failure within the node's limit and with attempt evidence.
- Re-decompose on context overflow or demonstrated task-complexity mismatch; reject or send to a named human functional-review gate when evidence is insufficient or contradictory.
- Route only to configurations eligible for the pinned task family and contract version.
- Define an exit condition for every retry, re-decomposition, fallback, rejection, and human-gate branch.

## Cross-Artifact References

- Reference version-pinned `engagements/{id}/capability-snapshot/**`, `engagements/{id}/workflow/**`, and `engagements/{id}/assurance/**` artifacts instead of copying their decisions into task contracts.
- Keep the canonical production DAG and prompt/schema artifacts under `engagements/{id}/task-contracts/**`; Codex team artifacts may design them but do not execute the company runtime.

## Violation Determination

- A multi-purpose node, open/free-form output, missing type or evidence reference, missing output reserve, budget overflow, silent truncation, raw-corpus stuffing, exposed chain-of-thought request, unbounded retry, missing exit state, or route without eligible evidence -> Violation

## Exceptions

- A deterministic node with no model call may omit token-budget fields but must retain typed I/O, provenance, validation, failure, and replay contracts.
