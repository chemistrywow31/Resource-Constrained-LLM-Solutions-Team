# Candidate capability pre-profile: selected RTX 4080 runtime

## Snapshot identity and verdict

| Field | Value |
| --- | --- |
| Candidate pre-profile version | `0.2.0` |
| Observed/refined at | `2026-08-27T02:19:56Z` |
| Parent candidate | `pre-profile-v0.1.0.md`, SHA-256 `aeb21279d895572de924bdce15175b8646fa4cf988c34196d41e343362f254f4` |
| Public GGUF repository revision | `unsloth/gemma-4-12b-it-GGUF@fc034cfff751157913579611efad8462ac1be606` |
| Primary upstream revision | `google/gemma-4-12B-it@707f0a3b8a3c7ad586ed01e27eafbad8a27dd0f7` |
| Evidence classes | Public external-safe metadata plus approved, abstract user/application observations |
| Record state | **FAIL CLOSED — candidate pre-profile only** |
| Routing state | No formal configuration ID, active record, task eligibility, measured capacity, effective-context envelope, or route |

This is an append-only refinement of `v0.1.0`, which remains unchanged. It records a user-selected candidate and user-observed launcher metadata; it does not assert that the local files, hardware, process, endpoints, or flags were independently/live verified. Local paths, secrets, credentials, and private implementation details are excluded. No executable launcher command is provided, and no model server was operated.

## Evidence provenance

| Evidence ID | Source | Identity and use |
| --- | --- | --- |
| `PUB-HF-TREE-fc034cff` | [Unsloth repository tree at pinned revision](https://huggingface.co/api/models/unsloth/gemma-4-12b-it-GGUF/tree/fc034cfff751157913579611efad8462ac1be606?recursive=true&expand=true) | Revision-pinned public size, Git OID, and LFS OID metadata for selected filenames |
| `PUB-GOOGLE-MODEL-707f0a3b` | [Google model API at pinned revision](https://huggingface.co/api/models/google/gemma-4-12B-it/revision/707f0a3b8a3c7ad586ed01e27eafbad8a27dd0f7) | Primary upstream repository identity |
| `PUB-GOOGLE-CONFIG-324c841b` | [Google `config.json` at pinned revision](https://huggingface.co/google/gemma-4-12B-it/blob/707f0a3b8a3c7ad586ed01e27eafbad8a27dd0f7/config.json) | Git blob `324c841b79e36f42e27f08c572c327533469c859`; primary architecture/config facts |
| `PUB-GOOGLE-CARD-707f0a3b` | [Google model card at pinned revision](https://huggingface.co/google/gemma-4-12B-it/blob/707f0a3b8a3c7ad586ed01e27eafbad8a27dd0f7/README.md) | Primary model-family description; card claims are not runtime measurements |
| `PUB-NVIDIA-RTX4080` | [NVIDIA RTX 4080 family specifications](https://www.nvidia.com/en-us/geforce/graphics-cards/40-series/rtx-4080-family/) | Public reference specification observed `2026-08-27`; board vendors may vary |
| `PUB-LLAMA-ARGS-192067b7` | [Official public argument definitions at commit](https://github.com/ggml-org/llama.cpp/blob/192067b72d1b7a3653b3f0c59190303b18596637/common/arg.cpp) | Public flag semantics only; not evidence of the unreported local build |
| `OBS-USER-LAUNCHER-20260827` | User-approved screenshot inventory supplied to the Coordinator | Metadata-only, local paths redacted; user-observed and not live-verified |
| `APP-BOUNDARY-APPROVED-20260827` | Approved abstract application inspection summary in the BRIEF | `approved-aggregate`; no private paths, code, configuration, credentials, or payloads copied |
| `LOCAL-CAP-SCHEMA-c765d96d` | [Formal capability-record schema](../../../.agents/skills/model-capability-registry-routing/references/capability-record.schema.json) | Project-controlled target schema, SHA-256 `c765d96d3ce6f7dc7bc479b403cedd532ea369b85af89e7cf5bcc9d4501a2b93` |

## Selected candidate identity

| Component | User selection / report | Pinned public metadata | Evidence state |
| --- | --- | --- | --- |
| Primary GGUF | `gemma-4-12b-it-UD-Q4_K_XL.gguf` | 7,366,423,360 bytes; Git OID `998a3fc6639154edc4b12e48a7a177338259049a`; API-reported LFS OID `90fd944d227e9d9b68e7e2c7d5b57b79d4c66ed521b0919fbbd932cf834f6f8e` | Filename selected; local bytes and SHA-256 not verified |
| Multimodal projector | `mmproj-F16.gguf` | 175,115,840 bytes; Git OID `f9b5d2adf5d00cfcaed5e2a4a265905b606fd6d2`; API-reported LFS OID `91f086971e56d7a7d8d39e271873fccdb49541bd259d6e02c401a4f1cb7a219e` | Filename selected; local bytes and SHA-256 not verified |
| Quantization | Filename label `UD-Q4_K_XL` | Repository label only | Selected label, not a verified runtime load or task-fitness claim |
| Hardware | Desktop NVIDIA GeForce RTX 4080 | NVIDIA reference RTX 4080: 16 GB GDDR6X | User-reported class only; board variant, device count, and usable VRAM unknown |

**Derived estimate — disk payload only:** `7,366,423,360 + 175,115,840 = 7,541,539,200 bytes` (about 7.54 GB decimal). Inputs are the pinned repository file sizes. This is not GPU residency: it excludes runtime tensors, KV cache, compute buffers, CUDA/driver allocations, projector working memory, prompt cache, display/OS reservation, and fragmentation, so it is not an observed fit or capacity claim.

The public LFS OIDs establish repository file identities, not the identity of the user's local bytes. Promotion requires company-side SHA-256 verification. The existing formal schema has one model `artifact_id`/`artifact_digest` and no projector field; if the projector remains part of the configuration, an approved canonical identity/schema convention is required rather than inventing a composite field here.

## Primary architecture/config facts

The primary Google configuration at `707f0a3b...` declares `Gemma4UnifiedForConditionalGeneration`, `gemma4_unified`, source dtype BF16, and separate text/vision/audio configuration blocks. Its text configuration declares a dense path (`enable_moe_block: false`), 48 layers, hidden size 3840, 16 attention heads, 8 KV heads, 1024-token sliding attention, and `max_position_embeddings: 262144`. [`PUB-GOOGLE-CONFIG-324c841b`]

Those are upstream configuration facts. They do not prove that the chosen GGUF conversion, F16 projector, local build, or target API preserves every feature. In particular, upstream `max_position_embeddings: 262144`, the user-observed launcher ceiling `131072`, and a measured effective task context are three different values.

The primary repository also publishes a chat-template artifact, but its identity cannot be substituted for the template embedded/selected by the GGUF runtime. The exact local prompt-template ID, version, bytes, digest, Jinja behavior, tool/schema behavior, and reasoning-off behavior remain unverified.

## User-observed launcher and evidence-bounded recommendation matrix

Every observation below comes from `OBS-USER-LAUNCHER-20260827`; none is a live probe. `REQUIRE` is an interface/security condition for the inspected same-PC topology, `KEEP-CANDIDATE` preserves an aligned starting point, `TEST` requires controlled measurement, and `CHANGE` rejects the observed value for this topology.

| User-observed item | Disposition | Evidence-bounded rationale / required check |
| --- | --- | --- |
| Model label `gemma-4-12b-it-UD-Q4_K_XL.gguf` | REQUIRE identity, then TEST | Keep the selected label only after local SHA-256 matches the pinned file identity and the exact build loads it. |
| Projector label `mmproj-F16.gguf` | REQUIRE identity, then TEST | Verify local SHA-256, build compatibility, modality behavior, and peak memory; do not infer multimodal readiness from presence. |
| `--host 0.0.0.0` | CHANGE | An all-interface bind exceeds the inspected same-PC topology. Require loopback-only binding and verify the listener is not externally reachable. |
| `--port 8080` | REQUIRE exact agreement, then TEST | The fixed worker-local upstream URL and launcher port must agree; the port alone proves neither reachability nor isolation. |
| `--alias gemma-4-12b-it` | REQUIRE | Preserve this exact API identity across the fixed upstream, `/v1/models`, requests, results, and task contract; reject alias drift. |
| `--ctx-size 131072` | TEST | Record only as user-observed configured ceiling. Sweep bounded inputs with output/safety reserves; never allocate 131072 as task input by assumption. |
| `--parallel 1` | KEEP-CANDIDATE, then TEST | It aligns structurally with one active GPU task per worker. It is not evidence of fit, throughput, or capacity; confirm one live slot and measure serial admission. |
| `--n-gpu-layers all` | TEST | Full offload is an intent, not proof that the selected files, KV/cache, and buffers fit usable VRAM. Capture actual offload and peak VRAM. |
| `--mmproj-offload` | TEST | Measure projector device placement, peak VRAM, prompt speed, and multimodal correctness on the exact build. |
| `--flash-attn on` | TEST | Keep as an A/B candidate only if the exact build/device reports support and passes correctness, latency, and memory checks. |
| `--cache-type-k q8_0` | TEST | Measure quality/failure curve, KV memory, long-context behavior, and build support; filename/model size does not validate cache precision. |
| `--cache-type-v q8_0` | TEST | Test independently with the same checks; do not infer equivalence from the K-cache setting. |
| `--batch-size 512` | TEST | Measure prompt-processing throughput, TTFT, peak VRAM/RAM, and failure behavior over bounded input bands. |
| `--ubatch-size 256` | TEST | Vary one factor at a time against the 512 logical batch baseline; retain only with measured structural and performance gates. |
| `--mtmd-batch-max-tokens 1024` | TEST | Measure multimodal prompt processing, VRAM, latency, malformed/oversized media behavior, and contract-valid output. |
| `--cont-batching` | TEST | One server slot bounds concurrent decode, but continuous batching remains a runtime behavior to verify; it does not widen application admission. |
| `--cache-prompt` | TEST | A/B cache on/off for TTFT, RAM/VRAM, correctness, stale-state/task-isolation risk, and recovery. Do not assume a hit rate or safe cross-task reuse. |
| `--jinja` | REQUIRE, then TEST | Required for the intended template path. Pin the actual template digest and validate system/user, multimodal, schema/tool, escaping, and invalid-input cases. |
| `--reasoning off` | REQUIRE, then TEST | Required for the inspected response contract. Verify no reasoning-only/empty-content response and validate the exact returned schema. |

No `--api-key` or `--api-key-file` is visible. For this topology, require a protected API-key file, least-privilege file permissions, secret exclusion from logs/artifacts, matching worker-side authentication, and negative unauthorized-request tests. No launcher timeout, cache-RAM, checkpoint, metrics, slot-exposure, web-UI, or CORS flag is visible; their state is **not visible**, not assumed disabled or default. Pin timeout behavior explicitly and align it with the application timeout/retry contract.

`PUB-LLAMA-ARGS-192067b7` documents these public flag names and meanings at one upstream commit. Because the local build is unknown, it cannot establish local support, defaults, or behavior.

## Abstract application alignment

| Aspect | Approved abstract fact | Capability implication |
| --- | --- | --- |
| Admission | Durable asynchronous task API; one active GPU task per worker | `parallel 1` is structurally aligned, but measured single-task capacity is still required. |
| Upstream boundary | Fixed worker-local chat-completions-compatible upstream | Require loopback bind, protected API-key file, exact URL/port and alias; validate through the approved task boundary. |
| Application-visible controls | Alias, upstream URL, timeouts, vision enablement, and task contract | These must be pinned with the launcher configuration and tested end to end. |
| Launcher-only controls | Context, batch/ubatch, KV types, offload, Flash Attention, projector batch/offload, continuous/prompt cache, Jinja, reasoning | The application neither configures nor proves them; collect separate runtime evidence and reject drift. |
| Legacy direct fallback | An abstract legacy direct integration path exists | Treat as an interface risk that may bypass durable admission/evidence; require an explicit disable/containment decision and test that the approved path is used. |

This alignment is architectural only. It does not prove LLM Task API compatibility, endpoint health, timeout safety, retries, or semantic correctness.

## Staged company-side measurement plan

Use only synthetic or explicitly approved fixtures. Freeze a run manifest containing local file SHA-256 values, board/device identity, usable VRAM baseline, system RAM/CPU, driver/CUDA, exact `llama.cpp` build, all launcher settings, prompt-template digest, endpoint alias/auth profile, task/schema/tool versions, and timestamps.

1. **Identity, security, and live preflight:** verify both local SHA-256 values; record build/driver/device/host facts; confirm loopback-only listener and protected key-file permissions; require unauthorized requests to fail; capture `/health`, `/v1/models`, and `/props` results, exact alias, active slot count, actual offload, and supported flags.
2. **Bounded smoke and contract checks:** send small synthetic text and approved image fixtures through the durable task API. Validate chat-completions mapping, reasoning-off content, Jinja roles/escaping, closed output schema, tool-call form when required, evidence IDs, invalid input, and projector behavior.
3. **One-factor runtime trials:** hold `parallel 1` and the fixture constant; A/B Flash Attention, full offload, projector offload, Q8 K/V, 512/256 batching, multimodal batch 1024, continuous batching, and prompt cache. Record load/baseline/prefill/decode/peak GPU VRAM and system RAM, prompt tokens/s, generation tokens/s, TTFT, end-to-end latency, errors, and output equality/validity.
4. **Effective-context sweep:** use monotonically increasing, predeclared synthetic evidence bands up to—but never above—the 131072 configured ceiling. Keep instructions, template, schema, media-token accounting, output reserve, and safety margin explicit. At each band record prompt speed, TTFT, decode speed, VRAM/RAM, truncation/context errors, schema/tool/semantic gates, and failure curve. Effective task context is the last band meeting all approved gates minus the declared safety margin, not 131072.
5. **Multimodal and prompt-cache sweep:** cover text-only, image-only plus instruction, interleaved text/image, missing/corrupt/oversized media, repeated-prefix cache hit/miss, and task-isolation cases. Record projector placement, media-token count, peak resources, latency, output validity, stale-state evidence, and recovery.
6. **Timeout, failure, and recovery trials:** distinguish queue wait, prefill, generation, application deadline, and upstream read/write timeout. Exercise alias/auth mismatch, unavailable endpoint, malformed response, cancellation, context overflow, OOM/resource exhaustion, restart, and retry; record stable failure categories and terminal outcomes.
7. **Task-specific benchmark gate:** only after the task contract, schema/tool requirements, case-set version, thresholds, and approver freeze, run normal/boundary/invalid cases and publish an approved external-safe summary with sample counts, metrics, failures, limitations, and immutable evidence references.

Do not convert a successful smoke test or static memory estimate into capacity. Capacity/admission requires repeated measurements on the exact configuration, including peak resource pressure and failure behavior.

## Formal-record readiness delta and unknowns

- `configuration.model.artifact_id` is narrowed to the selected filename/revision, but formal identity remains blocked until local SHA-256 matches and the projector identity gap is resolved.
- `configuration.hardware.accelerator` has a user-reported class and public reference specification; accelerator count, exact board, usable VRAM, and `host_profile_id` remain unknown.
- `configuration.quantization` has a selected filename label; runtime format/scheme compatibility is not live-verified.
- `configuration.context.configured_ceiling_tokens` has a user-observed value of 131072; runtime-setting/build version and live confirmation are missing, and effective task context is unknown.
- `configuration.prompt_template.*`, live `llm-task-api` compatibility, `task_evidence`, benchmark identity/results, eligibility, capacity, and provenance for an exact run remain incomplete.

Current required unknowns are: exact desktop board and usable VRAM; accelerator count; system RAM and CPU; driver/CUDA; `llama.cpp` build and runtime-setting version; local SHA-256 values; actual prompt-template ID/version/digest; protected endpoint key/configuration; live `/health`, `/v1/models`, and `/props`; actual alias/slot/offload/flag support; aligned timeouts; peak VRAM/RAM; task contract; benchmark gates/run/results; measured multimodal/schema/tool behavior; failure modes; and measured effective task context.

## Fail-closed decision

The selection and observed flags improve benchmark planning but do not establish an exact verified configuration. Do not create a formal configuration ID or active record, mark any task pair eligible/provisional, publish capacity/effective-context claims, or route production work until all identity, security/interface, measurement, task-contract, benchmark, and independent-acceptance gates pass.

