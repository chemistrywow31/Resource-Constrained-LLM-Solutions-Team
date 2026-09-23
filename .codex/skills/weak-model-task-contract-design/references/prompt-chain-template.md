# Prompt-Chain Template

Create one `prompts/{task-id}.md` per model node. Keep task logic versioned with its input and output contracts.

## Prompt Metadata

- Task ID/version: `{task-id}` / `{version}`
- Compatible task-contract version: `{version}`
- Compatible schema version: `{version}`
- Capability task family/version: `{reference}`
- Template variables: `{closed list of names and types}`
- Maximum rendered input: `{measured bound}`

## Instruction Blocks

### Functional Role

`You perform only {single purpose}. Do not make decisions outside this contract.`

### Inputs

Describe each named variable, its type, its evidence-reference semantics, and how to treat absence. Insert bounded content only through declared variables; do not paste an unbounded corpus.

### Applicable Criteria

Provide compiled, versioned criteria only through an approved late-bound input such as `{criteria_bundle}`. Require the output to cite criterion IDs; do not embed private source rules in the reusable template.

### Required Operation

State a short observable procedure: inspect declared inputs, compare them against supplied criteria, classify supported outcomes, and cite evidence IDs. Do not request hidden reasoning, chain-of-thought, or free-form deliberation.

### Output

`Return only an instance of {schema-id/version}. Do not add prose or fields. Use the uncertainty and error states defined by the schema.`

### Failure Behavior

Define the result for missing inputs, contradictory evidence, irrelevant criteria, context overflow, and inability to support a claim. Never permit a best-guess success.

## Chain Contract

| Stage | Kind | Consumes | Produces | Validator | On failure |
| --- | --- | --- | --- | --- | --- |
| `{stage-id}` | `{deterministic/model/validation/aggregation}` | `{versioned refs}` | `{schema ref}` | `{validator ref}` | `{retry/split/reject/defer}` |

Run independent stages only when they have no data dependency. Specify deterministic join keys and ordering before aggregation.

## Regression Observations

| Prompt/schema version | Capability configuration | Approved case-set version | Parse result | Semantic result | Tokens/latency evidence | Failure category |
| --- | --- | --- | --- | --- | --- | --- |
| `{versions}` | `{configuration-id}` | `{set or DEFERRED}` | `{observed}` | `{observed/deferred}` | `{evidence ref}` | `{taxonomy value}` |

Do not invent observations or universal thresholds. Record missing evaluation material as deferred.
