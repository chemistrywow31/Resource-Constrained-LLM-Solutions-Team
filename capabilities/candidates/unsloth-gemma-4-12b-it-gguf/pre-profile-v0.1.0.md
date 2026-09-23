# Candidate capability pre-profile: unsloth/gemma-4-12b-it-GGUF

## Snapshot identity and status

| Field | Value |
| --- | --- |
| Candidate pre-profile version | `0.1.0` |
| Observed at | `2026-08-27T01:59:12Z` |
| Source classification | `external-safe` public metadata |
| Repository | `unsloth/gemma-4-12b-it-GGUF` |
| Pinned repository revision | `fc034cfff751157913579611efad8462ac1be606` |
| Repository `lastModified` at observation | `2026-07-17T12:52:56.000Z` |
| Record state | **FAIL CLOSED — candidate pre-profile only** |
| Routing state | No formal configuration ID, active capability record, task-pair eligibility, capacity envelope, or production route |

This Markdown document is descriptive and is not an instance of the formal capability-record schema. No weights were downloaded or executed, no target artifact or quantization was selected, and no model server was called or controlled. The pinned repository commit identifies a repository snapshot; it is **not** the digest of a selected GGUF file.

Future observations or evidence must create a new versioned candidate or formal record; this snapshot is append-only.

## Source provenance

| Evidence ID | Public or approved source | Immutable identity / retention |
| --- | --- | --- |
| `PUB-HF-MODEL-fc034cff` | [Hugging Face model API at pinned revision](https://huggingface.co/api/models/unsloth/gemma-4-12b-it-GGUF/revision/fc034cfff751157913579611efad8462ac1be606) | Repository revision `fc034cfff751157913579611efad8462ac1be606`; reference-only |
| `PUB-HF-TREE-fc034cff` | [Recursive repository tree at pinned revision](https://huggingface.co/api/models/unsloth/gemma-4-12b-it-GGUF/tree/fc034cfff751157913579611efad8462ac1be606?recursive=true&expand=true) | Repository revision plus revision-pinned Git/LFS object metadata; reference-only |
| `PUB-HF-CARD-3b275b7a` | [Model card at pinned revision](https://huggingface.co/unsloth/gemma-4-12b-it-GGUF/blob/fc034cfff751157913579611efad8462ac1be606/README.md) | Git blob OID `3b275b7a6957ac97aa4f5146652ab850ed212e5f`; reference-only |
| `PUB-HF-MTP-d04eeb5e` | [MTP README at pinned revision](https://huggingface.co/unsloth/gemma-4-12b-it-GGUF/blob/fc034cfff751157913579611efad8462ac1be606/MTP/README.md) | Git blob OID `d04eeb5e31b9996f979a1faa5156fbdd1f8625bc`; reference-only |
| `LOCAL-CAP-SCHEMA-c765d96d` | [Formal capability-record schema](../../../.agents/skills/model-capability-registry-routing/references/capability-record.schema.json) | SHA-256 `c765d96d3ce6f7dc7bc479b403cedd532ea369b85af89e7cf5bcc9d4501a2b93`; project-controlled |

All public facts below were observed from the pinned sources at the snapshot timestamp. No vendor benchmark table or model-card performance number is accepted as configuration-specific task evidence.

## Repository and model-family facts

These are repository- or model-card-level claims, not measured facts for an exact deployed configuration:

- The public, ungated repository labels itself as GGUF, `image-text-to-text`, instruction-tuned from `google/gemma-4-12B-it`, and Apache-2.0 licensed. [`PUB-HF-MODEL-fc034cff`]
- The pinned model card describes Gemma 4 12B Unified as a dense, 11.95B-parameter, 48-layer model and advertises text, image, and audio inputs with text output. [`PUB-HF-CARD-3b275b7a`]
- The card advertises a 256K model-family context length for 12B, configurable thinking, native `system` role, function calling, coding, and multimodal capabilities. These are claims to test, not task fitness or LLM Task API compatibility. [`PUB-HF-CARD-3b275b7a`]
- The card calls these artifacts "omni GGUF" and describes companion projector use. This does not verify every quantization, projector choice, modality, template, or provider path in the intended configuration. [`PUB-HF-CARD-3b275b7a`]
- The MTP README describes separate speculative-draft artifacts and says the root Q8_0 drafter mirrors the Q8_0 file under `MTP/`. Its performance claim is excluded from task evidence because its configuration and benchmark do not match any defined task contract here. [`PUB-HF-MTP-d04eeb5e`, `PUB-HF-TREE-fc034cff`]

## Advertised GGUF artifacts at the pinned revision

No item in these tables is selected. Filename suffixes are repository labels, not independently verified runtime behavior.

### Primary model artifacts (21)

| Class | Exact filenames |
| --- | --- |
| Conventional / full-precision labels (13) | `gemma-4-12b-it-BF16.gguf`; `gemma-4-12b-it-IQ4_NL.gguf`; `gemma-4-12b-it-IQ4_XS.gguf`; `gemma-4-12b-it-Q3_K_M.gguf`; `gemma-4-12b-it-Q3_K_S.gguf`; `gemma-4-12b-it-Q4_0.gguf`; `gemma-4-12b-it-Q4_1.gguf`; `gemma-4-12b-it-Q4_K_M.gguf`; `gemma-4-12b-it-Q4_K_S.gguf`; `gemma-4-12b-it-Q5_K_M.gguf`; `gemma-4-12b-it-Q5_K_S.gguf`; `gemma-4-12b-it-Q6_K.gguf`; `gemma-4-12b-it-Q8_0.gguf` |
| `UD`-labelled variants (8) | `gemma-4-12b-it-UD-IQ2_M.gguf`; `gemma-4-12b-it-UD-IQ3_XXS.gguf`; `gemma-4-12b-it-UD-Q2_K_XL.gguf`; `gemma-4-12b-it-UD-Q3_K_XL.gguf`; `gemma-4-12b-it-UD-Q4_K_XL.gguf`; `gemma-4-12b-it-UD-Q5_K_XL.gguf`; `gemma-4-12b-it-UD-Q6_K_XL.gguf`; `gemma-4-12b-it-UD-Q8_K_XL.gguf` |

### Companion multimodal projector artifacts (3)

`mmproj-BF16.gguf`; `mmproj-F16.gguf`; `mmproj-F32.gguf`.

Projector identity and precision affect the exact multimodal configuration and must be pinned separately if used.

### MTP speculative-drafter artifacts (four paths, three advertised precisions)

| Distinction | Exact filenames |
| --- | --- |
| Root auto-discovery mirror | `mtp-gemma-4-12b-it.gguf` — documented as the Q8_0 mirror |
| `MTP/` precision choices | `MTP/mtp-gemma-4-12b-it-Q8_0.gguf`; `MTP/mtp-gemma-4-12b-it-BF16.gguf`; `MTP/mtp-gemma-4-12b-it-F16.gguf` |

The pinned tree reports the root mirror and `MTP/mtp-gemma-4-12b-it-Q8_0.gguf` with the same LFS object identity. MTP remains an optional, separately versioned serving component; none is selected or benchmarked here.

### Other repository artifact

`imatrix_unsloth.gguf_file` is advertised in the tree but is not a `.gguf` model/projector/drafter variant. It is not selected or assigned runtime semantics by this pre-profile.

## Exact-configuration boundary

The following are known only at repository/model-family level: repository ID and revision, available paths, card-declared base model/license/pipeline, filename-labelled quantization choices, and advertised model-family features.

An exact configuration remains undefined because there is no selected primary file, verified selected-file digest, optional projector/MTP component choice, hardware profile, serving/runtime-setting version, prompt-template identity, configured context setting, provider compatibility result, task contract, benchmark gate, approved result summary, or measured capacity. Repository revision `fc034cff...` cannot substitute for any selected file digest.

## Formal capability-record readiness map

The target is `LOCAL-CAP-SCHEMA-c765d96d`. `Known` means public candidate metadata exists; `deferred` means a formal value requires exact configuration or measurement evidence. Container fields are included so every required schema path is covered.

| Required schema field(s) | Readiness | Evidence or promotion requirement |
| --- | --- | --- |
| `schema_version` | Deferred | The target schema content is pinned above, but the schema does not prescribe a version string; approve the formal value when creating a record. |
| `configuration_id` | Blocked | Cannot derive a stable ID without exact artifact, hardware, quantization, template, and context configuration. |
| `record_version` | Blocked | No configuration identity or formal record exists; start append-only versioning only after identity is complete. |
| `observed_at` | Candidate known / formal deferred | This public snapshot has an observation time; a formal record needs the configuration/measurement observation time. |
| `configuration` | Blocked container | Required children below are incomplete. |
| `configuration.model.family` | Repository-level known | Card identifies Gemma 4 12B Unified / base `google/gemma-4-12B-it`; approve a normalized formal family value. |
| `configuration.model.artifact_id` | Blocked | Select one revision-pinned primary path and any required companion identities. Repository ID alone is ambiguous across 21 primary files. |
| `configuration.model.artifact_digest` | Blocked | Tree exposes per-file LFS OIDs, but no file is selected or locally/independently verified. Pin the digest convention and verify the selected bytes against the revision metadata. |
| `configuration.hardware.accelerator`, `.accelerator_count`, `.usable_vram_mib`, `.host_profile_id` | Unknown | Provide an approved versioned host profile and usable-resource measurement. |
| `configuration.quantization.format` | Candidate known / formal deferred | Repository advertises GGUF; confirm selected artifact format. |
| `configuration.quantization.scheme` | Blocked | Select and verify exactly one filename-labelled scheme; do not infer task fit from it. |
| `configuration.prompt_template.template_id`, `.version`, `.digest` | Unknown | Card advertises chat-template/system-role behavior, and the repository revision mentions a template update; capture the exact approved template bytes, ID, version, and digest used by the provider. |
| `configuration.context.configured_ceiling_tokens`, `.runtime_setting_version` | Unknown | The advertised 256K model-family context is neither a configured runtime ceiling nor effective task context. Supply the exact approved setting/version. |
| `configuration.provider_interface` | Required constant / compatibility deferred | Formal value must be `llm-task-api`; demonstrate compatibility through the approved provider boundary. A model-card OpenAI-compatible example is not LLM Task API evidence. |
| `status` | Blocked | `active`, `superseded`, and `withdrawn` are formal-record states; this candidate is none of them. Do not create an active record yet. |
| `task_evidence` | Blocked container | No task family, contract, benchmark specification, or approved run exists. An empty array would not establish eligibility under project rules. |
| `task_evidence[].task_family`, `.task_contract_version`, `.benchmark_spec_version` | Unknown | Freeze a task family, typed contract/schema/tool requirements, and pre-declared benchmark gate. |
| `task_evidence[].benchmark_run_id`, `.observed_at`, `.sample_count` | Unknown | Run the approved benchmark on the exact configuration and publish an approved external-safe summary. |
| `task_evidence[].effective_task_context_tokens` | Unknown | Measure after instructions, schema, evidence, output reserve, safety margin, KV/cache pressure, and concurrency; never copy 256K here. |
| `task_evidence[].eligibility` | Not assignable | No configuration/task pair or matching evidence exists. Current routing disposition is fail-closed/no route, not a formal `eligible`, `provisional`, or `ineligible` task-evidence row. |
| `task_evidence[].metrics[].name`, `.value`, `.unit`, `.aggregation` | Unknown | Define metrics/gates first, then ingest measured approved summary values only. Include quality, latency, throughput, memory/resource pressure, batch, and concurrency where applicable. |
| `task_evidence[].failure_modes[].category`, `.count`, `.evidence_ref` | Unknown | Define failure taxonomy and report observed counts with immutable evidence references. |
| `task_evidence[].evidence_refs` | Unknown | Require immutable approved run/result references; public vendor claims do not qualify. |
| `provenance` | Candidate known / formal deferred | This pre-profile is external-safe; a future record requires complete formal children below. |
| `provenance.source_classification`, `.created_by`, `.evidence_refs` | Partly known / deferred | Use approved `external-safe` or `approved-aggregate`, identify the record creator, and cite selected-artifact plus benchmark evidence when the record is created. |

Optional `task_evidence[].limitations` should carry approved run limitations when promoted. The broader Registry rule also requires schema/tool compatibility, serving parameters, batch/concurrency, capacity, latency, throughput, resource pressure, quality, and observed failures; these must be supplied in task evidence/evidence references even where the current schema has no dedicated configuration field.

## Promotion requirements

1. Select one primary GGUF path at a pinned revision; explicitly choose or exclude projector and MTP components, treating included components as versioned configuration identity.
2. Verify the selected bytes with an approved digest procedure against the revision-pinned file identity; do not use the repository SHA as `artifact_digest`.
3. Approve the exact quantization scheme and a versioned hardware/host profile, accelerator count, usable VRAM, serving settings, batch, and concurrency.
4. Pin the exact prompt/chat template ID, version, bytes digest, thinking/tool behavior, and closed schema/tool compatibility.
5. Demonstrate the exact configuration through the `llm-task-api` boundary; do not substitute direct model-server compatibility.
6. Pin configured context and runtime-setting version, then measure effective task context with prompt/schema/output/safety/KV/concurrency reserves.
7. Freeze task family, task-contract/schema version, evaluation-set classification, benchmark spec, gates, metrics, and failure categories before viewing results.
8. Execute on approved infrastructure and ingest only an approved external-safe result summary with run ID, timestamps, sample count, metrics, failures, capacity observations, limitations, and immutable evidence references.
9. Derive the configuration ID, create a new schema-valid append-only record, and obtain independent acceptance before any active status or routing snapshot.

## Fail-closed decision

No formal active record or configuration ID can be created from repository metadata because the configuration identity and task-specific evidence are incomplete. No artifact, quantization, modality, prompt template, context budget, MTP setting, capacity, task fitness, or LLM Task API readiness is approved. Any downstream route must reject or defer this candidate until promotion requirements are satisfied.

