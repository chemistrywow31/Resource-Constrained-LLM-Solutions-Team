# Trust Boundaries — `intake-v0.1`

- Engagement ID: `call-audit-kb-handoff-research`
- State: `FROZEN_J1_TRUST_PASS_2026-11-06`

The user explicitly approved all five supplied inputs for this analysis and stated that they have no personal-data concern. That approval permits reading in this task. It does not turn raw documents, SQL text or internal rules into reusable public artifacts.

| Zone | Permitted inputs | Permitted outputs | Prohibited content / action | Handoff owner |
| --- | --- | --- | --- | --- |
| Z1 External expert design | Approved source paths; abstracted counts, formats, locators, hashes, source roles, approved decisions | Functional contracts, source coverage, feature roadmap, late-bound requirements, synthetic examples | Raw rule bodies, report rows, SQL bodies, credentials, production logs; legal/business conclusions; executing supplied code/SQL/macros | Solution design owner |
| Z2 Internal compilation | Company-approved raw documents, CAIS workbook/text, actual rules/taxonomy, source and lifecycle oracles; optional approved private strong model | Versioned document cards, taxonomy/alias candidates, structure records, citations, source coverage ledger, curator decisions | Unapproved export; treating model inference as verified fact; silently omitting unsupported pages/tables/images; writing row values into the structural KB | Internal document/data/security owner (`UNKNOWN`) |
| Z3 Local production | Bounded evidence packets, typed task contracts, authorized source snapshots, eligible local model configuration via LLM Task API | Cited answer candidates, abstentions, evidence/lineage records, typed failures, human-review packets | Direct model-server control; unbounded corpus stuffing; bypassing ACL/currentness/citation validation; querying business data for CAIS structure lookup | Internal platform/product owner (`UNKNOWN`) |

## Boundary controls

1. Original inputs remain immutable. Every derived run must pin source hash, extractor/transform version, page/sheet/member locator and validation state.
2. Z1 artifacts store concise findings and source locators, not source payloads or reversible excerpts. Approval for analysis is not permission to publish.
3. CAIS records distinguish `source_fact`, deterministic `derived_fact`, and `inference`. Historical labels such as VERIFIED/OBSERVED/INFERRED are source proposals until the current acceptance owner rebinds their semantics.
4. SQL-derived join conditions remain `observed syntax`; keys, cardinality and business meaning require an authoritative source or explicit inference state.
5. Document answers return citations from an authorized current source snapshot. The response must surface missing extraction, image/table coverage, version ambiguity and contradiction.
6. The structural KB stores table/field/SQL-logic metadata and sensitivity labels, not business row values. Any constants or literal-bearing SQL representation needs a separately approved containment/redaction policy.
7. ACL filtering occurs before source text or structural detail is fetched into a model task. Unknown ACL semantics fail closed.
8. DOCM macro parts and packaged Python are static evidence only in this task. No macro, SQL or packaged program is executed.
9. Unknown adapters are documented as requirements/gaps. No endpoint, payload, table or credential is invented.
10. An external strong model is not required for production. Any approved internal compilation accelerator remains optional and cannot bypass deterministic validators or human curation.

## J1 trust scan result

- Supplied content classification: complete for this task (`USER_APPROVED_ANALYSIS_INPUT`).
- Raw customer/case/transaction values requested for persistence: none.
- External-safe artifact strategy: abstract summaries + locators + hashes; no raw source bodies.
- Remaining unknowns affect implementation and release, and are bounded in `deferred-inputs.md`.
- Independent trust-zone completeness verdict: `PASS` from task `call-audit-kb-handoff-research/review-intake-trust` on 2026-11-06. The reviewer reported a nonblocking stale coordination-note concern; no trust-boundary defect was found.
