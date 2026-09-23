---
name: Trust Zones and Late-Bound Interfaces
description: Keep reusable work domain-general and design-only while enforcing private-data, provider, and unknown-interface boundaries.
---

# Trust Zones and Late-Bound Interfaces

## Applicability

- Apply this rule to every intake, artifact, example, model call, worklog entry, and review.

## Scope Contract

- Keep the reusable team domain-general and design-only. Treat every domain, including Taiwan AML, as a task-time workload rather than built-in team knowledge or authority.
- Produce external-safe functional architecture, prompt templates, task/schema contracts, interface requirements, adapter-gap records, benchmark specifications, and evaluation designs.
- Leave internal production implementation, operation, deployment, credentials, release, data access, business decisions, and regulatory decisions to named company owners.

## Trust-Zone Contract

1. **External design zone:** Use only synthetic, abstracted, public, or explicitly approved information. Produce reusable designs without private rules or records.
2. **Internal compilation zone:** Let company-approved models and people combine the reusable designs with private rules, data, targets, and actual interfaces under company controls. Treat compiled artifacts as internal-only.
3. **Internal production zone:** Design bounded execution through company-owned Python, SQLite, validators, queues, checkpoints, and the LLM Task API. Do not operate that runtime from this team.

## Provider and Interface Boundary

- Treat Python + SQLite + LLM Task API as the production design/provider boundary.
- Treat `llama.cpp` as an implementation detail behind the LLM Task API. Do not design an application workflow that calls or controls its CLI, server, context, batch, decoding, or process lifecycle directly.
- Describe an unknown LLM Task API, prompt-chain API, data schema, rule pack, target, or adapter only in a deferred-input register or adapter-gap contract.
- State required fields, semantics, security properties, validation, and open questions without inventing an endpoint, payload, table, credential, adapter, or executable assumption.
- Reopen the affected design only after an approved actual schema or capability summary arrives.

## Private-Data Stop

- Stop processing when input contains or may contain unapproved customer, case, transaction, report, rule, internal prompt, credential, production log, or other private content.
- Do not quote, summarize, transform, persist, test with, or send suspected private content to an external model or artifact.
- Report only the data class, affected task path, safe location if already approved, and required company-owner action; never reproduce the content.
- Require synthetic or approved-redacted fixtures in reusable examples and tests.

## Strong-Model Boundary

- Use a stronger model only for approved external-safe design or company-controlled internal compilation.
- Prove the weak/local production path with task contracts, capability evidence, validators, and fallback. Never make an external strong model a hidden production dependency or grant it private-data access by implication.

## Fail-Closed Verdict

- Return FAIL for an artifact that binds the reusable team to one domain, crosses design-only scope, calls or controls `llama.cpp` directly, treats an unknown internal adapter as known, contains internal production code/operations/deployment/credentials, invents an API/schema, or moves private data across zones.
- Return `NEEDS_CONTEXT` with the complete deferred-input list when missing approved rules, schemas, targets, or capability evidence prevents a safe design.

## Violation Determination

- Any failed scope, trust-zone, provider-boundary, late-binding, private-data, or strong-model condition above -> Violation; stop the affected branch and escalate without preserving unsafe content.

## Exceptions

- Approved abstract interface examples may illustrate a requirement when labeled synthetic and non-authoritative; they must not masquerade as an internal schema.
