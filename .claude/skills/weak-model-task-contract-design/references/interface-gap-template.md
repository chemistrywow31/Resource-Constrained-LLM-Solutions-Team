# Interface Requirements and Adapter Gaps Template

Use supplied, approved facts to write `interface-requirements.md`. Use `adapter-gaps.md` for everything not established.

## Confirmed Interface Requirements

| Requirement ID | Boundary | Required capability | Input/output contract | Evidence source | Constraint | Consumer |
| --- | --- | --- | --- | --- | --- | --- |
| `IR-{n}` | `{Python/SQLite/LLM Task API/internal}` | `{functional requirement}` | `{schema/path/version}` | `{approved fact ref}` | `{known limit}` | `{task-id}` |

Describe behavior, not a guessed endpoint, method name, table, field, transport, authentication scheme, or implementation.

## Adapter Gap Register

| Gap ID | Unknown fact | Affected requirement/tasks | Safe design assumption | Provider/owner | Resolution evidence | Blocking level |
| --- | --- | --- | --- | --- | --- | --- |
| `AG-{n}` | `{missing schema/API/adapter fact}` | `{IR/task IDs}` | `NONE—late bound` | `{owner or UNKNOWN}` | `{required artifact}` | `{blocking/deferred}` |

## Compatibility Questions

- Does the LLM Task API accept the required typed input and return a parseable typed result?
- How are task, prompt, schema, model-configuration, and request IDs carried end to end?
- What size, timeout, retry, batching, and concurrency controls are actually exposed?
- How are rejection, timeout, malformed output, and provider failure represented?
- Which facts can be tested externally, and which require an approved internal compilation step?

## Fail-Closed Check

- [ ] Every concrete interface claim cites approved evidence.
- [ ] Unknowns are gaps, not executable pseudocode or placeholder endpoints.
- [ ] Provider internals are not called or controlled by the application contract.
- [ ] No credentials, private schemas, or raw payload examples are stored.
- [ ] Blocking gaps prevent the affected task from being declared runnable.
