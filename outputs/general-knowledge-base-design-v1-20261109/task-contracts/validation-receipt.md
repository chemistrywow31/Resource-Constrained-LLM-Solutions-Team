# GKB Task Contract validation receipt

## Freeze state

- Contract baseline：`GKB-TASK-CONTRACTS-v1.1` / `GKB-TASK-DAG-v1.1` / `GKB-HANDOFF-v1.1`
- Producer state：`FROZEN CORRECTED PRODUCER BASELINE — AWAITING CAPABILITY TASK-FIT REISSUE AND J4 DELTA REVIEW`
- Validation time basis：2026-11-09 workspace replay；synthetic authored fixtures only。
- Boundary：design-fixture validation only；no model/provider/API/query/action/live endpoint execution，no production-readiness claim，no producer self-acceptance。
- Correction basis：`F-J4-01` in independent `assurance/content-review.md` SHA-256 `0ed3ec667420b2204229ded20afd7c5d7841d1d1a8d8146a75cfbda218e3d4c5`。

The authorized preservation copy was made before mutation and matched the initial six-file hashes: `task-contracts.md` `557ef4...251a`; `task-dag.yaml` `de26e9...0600`; `handoff.schema.json` `fa0d67...370b`; `examples.json` `f5d3a9...72c`; `verify_examples.py` `a68bc1...56b6`; `validation-receipt.md` `1127a6...2b76`.

## Frozen upstream identity

| Input | SHA-256 |
| --- | --- |
| `workflow/ingestion-and-retrieval.md` | `72bc7bd56453d989856bfa6c30d0d1409bc9fa090953565a279570b252be2a65` |
| `workflow/data-model-and-trace.md` | `751eab0493647e940e3a1924811c5936c47422477f96979e8f922d41248c2cdb` |
| `workflow/extension-contract.md` | `a97c56d886aa5be88c6b74cfa5bdf123c39df516529b96a5c25f8e6fd76ab509` |
| `capability-snapshot/execution-profile.md` | `67c428766e163dcb1939fb1031212292ed36fc9d9e195d6e60beaa301113a11c` |
| `capability-snapshot/task-routing.yaml` | `8fe255779b67a11c393c2555e171477443e6f0cad58915a2271ac44d87840bff` |

## Executed local replay

Command：`python3 engagements/general-knowledge-base-design-v1/task-contracts/verify_examples.py`

```text
VALIDATOR GKB-FIXTURE-VALIDATOR-v1.1
PARSE files=3 status=PASS
DAG stages=22 logical_records=34 semantic_routes=7 status=PASS
POSITIVE cases=2 passed=2
NEGATIVE cases=17 rejected_at_expected_layer=17
REPLAY total_fixture_cases=19 unexpected_failures=0
```

The parser loaded the JSON-compatible DAG, closed schema, and examples. The dependency-free validator checked the exact schema keywords used here, then separately checked DAG acyclicity/dependency order and semantic invariants. A structural PASS was not treated as a semantic PASS.

## Fixture and negative coverage

- Positive `SYN-CORE-GARDEN-v1`：document-only completion with extension `off`, all 16 core/maintenance/view/new-search stages visible, exact-labelled evidence plus required exception support, all candidate dispositions, final claims and fixed views.
- Positive `SYN-EXT-ACTIVITY-v1`：all 22 stages visible；one synthetic intent links the original/hydrated garden-activity request, scoped route, neutral `neutral_filter_ast` draft, precomputed structured evidence and all final claim output IDs；binding entity/field/operator allowlists plus required filters/exclusion enforcement are materialized and resolvable；execution remains prohibited。
- Expected schema rejection：missing original question.
- Expected semantic rejections：the original 12 semantic negatives, plus shape-valid extension cases for invented symbol, required-exclusion omission, attempted execution grant and request/claim output-ID mismatch。
- All seven semantic task families remained `INELIGIBLE` with configuration/context/bounds `UNBOUND`; both positives declare `model_calls_executed=false` and `live_endpoint_used=false`.
- The authored semantic review checks explicit synthetic intent/output-ID alignment only. It does not claim natural-language entailment or actual semantic adequacy；those remain adopter evaluation dependencies。

## Non-self-referential artifact hash inventory

| Artifact | SHA-256 |
| --- | --- |
| `task-contracts.md` | `091e47257166679719cb7302f6411a021af8b5bbf7d57a8db2814447e21d857c` |
| `task-dag.yaml` | `f641ca652c9b6b335bce581ef8aca8b8ad8dd7470cd0d2568e29b185d141d8c0` |
| `handoff.schema.json` | `e3d5e5ed85a973bb76c3a5390ec3dba23d426948e708823d706a23ccda2ee37e` |
| `examples.json` | `0566b84d098fff514696c3638abe0592aaacfa61e753db3195b49167c30835cb` |
| `verify_examples.py` | `73c06c9b7e9b98d08b9c0b0df0b91a48fd47cf17b94e2dfc64900dbb3fa2b5f7` |

This receipt deliberately does not embed its own impossible self-referential digest. Its SHA-256 is reported with the complete six-file inventory in the owner handoff. Any content change invalidates the applicable digest and requires replay plus a new receipt version.

## Freeze decision note

- Evidence：22/22 stage IDs、34/34 logical IDs、7/7 semantic families and both profile fixtures parsed and passed all applicable local checks；17/17 negatives failed at their declared layer；0 unexpected failures。
- Strongest counterexample：a shape-valid extension draft can invent a symbol, omit an exclusion, assert execution or attach an unrelated claim output. The dedicated ref/scope/execution/ID-alignment validators reject each case, without pretending to judge free-text entailment。
- Remaining gates：Capability reissues read-only task-fit for the changed hashes；Assurance/fresh verifier performs the bounded J4 delta review. This receipt is producer evidence, not an acceptance verdict。
