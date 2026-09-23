# Candidate capability pre-profile: public intelligence and task-fit hypotheses

## Snapshot identity and verdict

| Field | Value |
| --- | --- |
| Candidate pre-profile version | `0.3.0` |
| Observed/refined at | `2026-08-27T02:50:06Z` |
| Parent candidate | [`pre-profile-v0.2.0.md`](pre-profile-v0.2.0.md), SHA-256 `c25a5113c9c845b0061b5a0a4f1c9ba611130fa98bfe7a4400ac09be411386ad` |
| Public GGUF repository revision | `unsloth/gemma-4-12b-it-GGUF@fc034cfff751157913579611efad8462ac1be606` |
| Primary upstream repository revision | `google/gemma-4-12B-it@707f0a3b8a3c7ad586ed01e27eafbad8a27dd0f7` |
| Selected candidate carried forward | `gemma-4-12b-it-UD-Q4_K_XL.gguf` + `mmproj-F16.gguf`; desktop RTX 4080 reported by user; launcher observed with reasoning off |
| Evidence class added by this version | Public model-family and public conversion/repository intelligence only |
| Record state | **FAIL CLOSED — candidate pre-profile only** |
| Routing state | No formal record, configuration ID, eligibility, route, capacity, effective-context envelope, or production-readiness claim |

This file is an append-only intelligence layer. It does not modify or supersede `v0.2.0`, whose configuration identity, launcher observations, formal-record readiness mapping, and unknowns remain in force. The parent hash was recalculated before this file was created. This version adds task-fit hypotheses for later evaluation; hypotheses are not routing decisions.

## Evidence-scope boundary

Evidence is kept in four non-interchangeable scopes:

1. `public_model_family`: the Google instruction-tuned 12B model and results published for it.
2. `public_conversion_or_repository`: Unsloth repository identity and method/provider claims.
3. `selected_configuration`: the selected GGUF/projector, current prompt/runtime flags, hardware, and application contract.
4. `company_task`: a versioned task contract, fixtures, metrics, thresholds, results, and approval.

Evidence may narrow a later test plan across these scopes, but it does not transfer by inference. In particular, every score below belongs to the upstream instruction-tuned 12B evaluated by Google under the disclosed source setup. None is a score for `UD-Q4_K_XL`, `mmproj-F16`, `llama.cpp`, an RTX 4080, the current template, reasoning-off behavior, or a company task.

## Public-source provenance

| ID | Publisher; revision/date | Evaluated identity / use | Disclosed setup and caveats |
| --- | --- | --- | --- |
| `PUB-GOOGLE-HF-CARD-707f0a3b` | Google; [`gemma-4-12B-it` card at `707f0a3b…`](https://huggingface.co/google/gemma-4-12B-it/blob/707f0a3b8a3c7ad586ed01e27eafbad8a27dd0f7/README.md); observed 2026-08-27 | Revision-pinned upstream instruction-tuned model card | Repository revision is exact; card-to-report evaluation-run identity, decoding, sample count, and prompts are UNKNOWN unless separately stated. |
| `PUB-GOOGLE-HF-CONFIG-707f0a3b` | Google; [`config.json` at `707f0a3b…`](https://huggingface.co/google/gemma-4-12B-it/blob/707f0a3b8a3c7ad586ed01e27eafbad8a27dd0f7/config.json); Git blob `324c841b79e36f42e27f08c572c327533469c859` | Upstream architecture/configuration | Describes source configuration, not conversion fidelity or runtime behavior. |
| `PUB-GOOGLE-CARD-20260730` | Google; [Gemma 4 model card](https://ai.google.dev/gemma/docs/core/model_card_4); updated 2026-07-30; observed 2026-08-27 | Official family scope, limitations, thinking controls, and compact 12B results | Some metrics/setup details are absent; audio aggregates do not expose the same language table as the report. |
| `PUB-GEMMA4-REPORT-v2` | Gemma Team / Google; [Gemma 4 Technical Report, arXiv `2607.02770v2`](https://arxiv.org/abs/2607.02770); revised 2026-07-24; observed 2026-08-27 | Final instruction-tuned models; Tables 5, 6, 8, 9, 11, and 12 | Table 5 and vision Tables 6/12 use thinking; Table 9 is without thinking. Exact prompt, sampling/decoding, run seeds, sample counts, and many metric scales are UNKNOWN in the report. The paper version is not cryptographically bound to the pinned HF revision. |
| `PUB-UNSLOTH-TREE-fc034cff` | Unsloth; [repository tree at `fc034cff…`](https://huggingface.co/api/models/unsloth/gemma-4-12b-it-GGUF/tree/fc034cfff751157913579611efad8462ac1be606?recursive=true&expand=true); observed 2026-08-27 | Exact public filename, size, Git OID, and LFS OID metadata | Repository SHA and LFS OID do not verify local bytes or semantic fidelity. |
| `PUB-UNSLOTH-GEMMA4-20260827` | Unsloth; [Gemma 4 documentation](https://unsloth.ai/docs/models/gemma-4.md); mutable page observed 2026-08-27 | Provider usage/method claims and copied official benchmark table | Not revision-pinned; its explicit GGUF KLD figure is for 26B-A4B, not the selected 12B file. It supplies no exact task result for the selected 12B `UD-Q4_K_XL`. |
| `PUB-UNSLOTH-DYNAMIC-20260827` | Unsloth; [Dynamic 3.0 page containing the old Dynamic 2.0 section](https://unsloth.ai/docs/basics/dynamic-3.0-ggufs.md); mutable page observed 2026-08-27 | Method-level dynamic-quantization claims | The former v2 URL redirects here. Results span methods or other model/configuration pairs; they are excluded from selected-file task evidence. |

At the pinned Unsloth revision, the main GGUF is 7,366,423,360 bytes, Git OID `998a3fc6639154edc4b12e48a7a177338259049a`, and API-reported LFS OID `90fd944d227e9d9b68e7e2c7d5b57b79d4c66ed521b0919fbbd932cf834f6f8e`. The projector is 175,115,840 bytes, Git OID `f9b5d2adf5d00cfcaed5e2a4a265905b606fd6d2`, and API-reported LFS OID `91f086971e56d7a7d8d39e271873fccdb49541bd259d6e02c401a4f1cb7a219e`. These are public file identities, not verified local digests or task evidence. [`PUB-UNSLOTH-TREE-fc034cff`]

The upstream config declares a dense `Gemma4UnifiedForConditionalGeneration` with 48 text layers, hidden size 3840, 16 attention heads, 8 KV heads, 1024-token sliding attention, source dtype BF16, and `max_position_embeddings: 262144`. The official model card describes an approximately 11.95B instruction-tuned, encoder-free multimodal model supporting text, image, and audio; training scope includes more than 140 languages. The card also warns of ambiguity/nuance limits, factual or outdated outputs, and common-sense limitations. These are upstream family/configuration facts and cautions, not verified selected-GGUF features. [`PUB-GOOGLE-HF-CONFIG-707f0a3b`, `PUB-GOOGLE-CARD-20260730`]

## Exact published 12B text, reasoning, coding, and agent evidence

The following transcribes the 12B column of Technical Report Table 5. The table states that **all models are in thinking mode unless explicitly stated**. Results are reproduced exactly as printed; where the row name does not define the metric or scale, that detail is `UNKNOWN`. `AIME 2026 no tools` explicitly discloses no tools. [`PUB-GEMMA4-REPORT-v2`, [PDF p. 5, Table 5](https://arxiv.org/pdf/2607.02770v2#page=5)]

| Benchmark / task | Published 12B result | Metric/setup disclosed by source | Modality/language scope and caveat |
| --- | ---: | --- | --- |
| MMLU Pro | 77.2 | Score/scale otherwise UNKNOWN; thinking | Text; multilingual scope not stated for this row |
| AIME 2026 no tools | 77.5 | No tools; score/scale otherwise UNKNOWN; thinking | Mathematical reasoning; language scope UNKNOWN |
| LiveCodeBench v6 | 72.0 | Score/scale otherwise UNKNOWN; thinking | Code; language mix UNKNOWN |
| Codeforces | 1659 | Elo; thinking | Competitive programming; language mix UNKNOWN |
| SciCode | 38.0 | Score/scale otherwise UNKNOWN; thinking | Scientific coding; language mix UNKNOWN |
| GPQA Diamond | 78.8 | Score/scale otherwise UNKNOWN; thinking | Graduate-level QA; language scope UNKNOWN |
| Big Bench Extra Hard | 53.0 | Micro average; thinking | Diverse hard tasks; component mix governs scope |
| HLE | 5.2 | Score/scale otherwise UNKNOWN; thinking | Hard expert QA; no 12B result is printed for `HLE with search` |
| IFBench | 74.0 | Score/scale otherwise UNKNOWN; thinking | Instruction following; language scope UNKNOWN |
| IFEval | 97.2 | Score/scale otherwise UNKNOWN; thinking | Verifiable instruction following; language scope UNKNOWN |
| MMMLU | 83.4 | Score/scale otherwise UNKNOWN; thinking | Multilingual knowledge; per-language, including Chinese, result UNKNOWN |
| MRCR v2, 8-needle, 128k | 43.4 | 128k average; thinking | Long-input multi-needle retrieval; not a full-context reliability measure |
| Terminal Bench Hard | 18.0 | Score/scale otherwise UNKNOWN; thinking | Terminal/agent task; tool/runtime details UNKNOWN |
| Tau2 — airline | 75.0 | Score/scale otherwise UNKNOWN; thinking | Conversational agent simulation; domain-specific |
| Tau2 — retail | 77.6 | Score/scale otherwise UNKNOWN; thinking | Conversational agent simulation; domain-specific |
| Tau2 — telecom | 54.4 | Score/scale otherwise UNKNOWN; thinking | Conversational agent simulation; domain-specific |

The official model card additionally publishes `Tau2` average `69.0`; it is an official aggregate, not a fourth task. The card lists the same values for MMLU Pro, AIME, LiveCodeBench, Codeforces, GPQA, HLE, BigBench Extra Hard, MMMLU, and MRCR. This agreement is a transcription cross-check, not independent replication. [`PUB-GOOGLE-CARD-20260730`]

## Exact published 12B vision/document evidence

Technical Report Table 6 evaluates the upstream 12B in **thinking mode at the maximum supported 1120 vision tokens**; Table 12 evaluates it in **thinking mode at 280 vision tokens**. `OmniDocBench 1.5` is edit distance/lower-is-better in the official card; metric details for the other rows are not fully defined in these tables. [`PUB-GEMMA4-REPORT-v2`, [PDF p. 6, Table 6](https://arxiv.org/pdf/2607.02770v2#page=6), [PDF p. 17, Table 12](https://arxiv.org/pdf/2607.02770v2#page=17)]

| Benchmark / task | 12B at 1120 vision tokens | 12B at 280 vision tokens | Scope / caveat |
| --- | ---: | ---: | --- |
| MMMU Pro | 69.1 | 67.7 | Multimodal reasoning; exact prompt/decoding UNKNOWN |
| MATH-Vision | 79.7 | 76.7 | Visual mathematics; exact prompt/decoding UNKNOWN |
| MedXPertQA MM | 48.7 | 47.4 | Medical multimodal QA; not a clinical-use authorization |
| InfographicVQA | 88.4 | 58.7 | Infographic/document QA; large resolution sensitivity is visible in the published pair |
| OmniDocBench 1.5 ↓ | 0.164 | 0.408 | Document parsing/OCR; lower is better; large resolution sensitivity is visible |

These results do not validate `mmproj-F16`, media preprocessing, vision token accounting, template ordering, or reasoning-off parsing in the selected configuration.

## Exact published 12B audio evidence and source discrepancy

Technical Report Table 8 reports the upstream 12B by supported language, without an explicit thinking-mode statement in that table. FLEURS uses WER except Korean/Japanese CER (lower is better); CoVoST uses CorpusBLEU (higher is better). [`PUB-GEMMA4-REPORT-v2`, [PDF p. 7, Table 8](https://arxiv.org/pdf/2607.02770v2#page=7)]

| Task / metric | Published languages and 12B results | Missing scope |
| --- | --- | --- |
| FLEURS ASR, WER ↓; ko/ja CER ↓ | en `0.063`; ko `0.057`; ja `0.080`; de `0.053`; fr `0.081`; es `0.038`; it `0.030`; pt-br `0.047`; ru `0.068`; ar `0.070` | Chinese and a Table-8 aggregate are not printed; prompt/decoding/thinking UNKNOWN |
| CoVoST XX→EN, CorpusBLEU ↑ | ja `26.4`; de `41.9`; fr `42.5`; es `44.6`; it `43.3`; ru `50.5` | Chinese and a Table-8 aggregate are not printed; prompt/decoding/thinking UNKNOWN |

The official model card separately publishes CoVoST `38.5*` and FLEURS `0.069*`, with `*` meaning Chinese excluded. Their exact aggregation populations and relationship to Report Table 8 are not disclosed, so the two source presentations are preserved separately rather than silently merged. Neither source establishes that the selected GGUF/projector/runtime accepts audio.

## Published long-context evidence without thinking

Technical Report Table 9 explicitly evaluates upstream models **without thinking**. This is the closest public mode match to the current reasoning-off observation, but conversion, template, runtime, fixture, and task scopes still do not match. [`PUB-GEMMA4-REPORT-v2`, [PDF p. 8, Table 9](https://arxiv.org/pdf/2607.02770v2#page=8)]

| Benchmark / metric | Context | Published 12B result | Conservative interpretation |
| --- | ---: | ---: | --- |
| RULER / accuracy | 32k | 96.4 | Synthetic long-context signal for that benchmark only |
| RULER / accuracy | 128k | 91.2 | Does not prove arbitrary retrieval/synthesis reliability |
| LOFT Text Retrieval / Recall@k | 128k | 66.4 | Material miss rate remains in the published result |
| GraphWalks / F1 | <128k | 71.0 | Structured graph traversal signal; exact length distribution UNKNOWN |
| MTOB eng→kgv / chrF | ~128k half book | 45.1 | Book translation, not generic synthesis |
| MTOB eng→kgv / chrF | ~256k full book | 41.9 | Upstream ceiling region only; selected configuration is configured lower |
| MTOB kgv→eng / chrF | ~128k half book | 37.3 | Language pair is not Chinese evidence |
| MTOB kgv→eng / chrF | ~256k full book | 32.9 | Quality falls relative to the half-book point |

Three context quantities remain distinct: upstream `max_position_embeddings: 262144`; user-observed configured launcher ceiling `131072`; and **unmeasured effective task context** for the selected configuration. The Table-5 MRCR result `43.4` at 128k is a single thinking-mode benchmark average and argues against treating the ceiling as reliable full-context capacity. Table 9 supplies several no-thinking signals, not an entitlement to use every token or every task at 128k/256k.

## Reasoning-off transfer decision

The current launcher observation includes reasoning off. Official Table 5 text/reasoning/coding/agent scores and Tables 6/12 vision scores use thinking and are therefore **not transferable to the current mode** unless a source proves an otherwise matching setting; no reviewed source does. The exact prompt-template digest, current flag semantics, empty-thought behavior, response parser, and selected-file quality remain unknown.

If a later study proposes thinking on, it must create a **separate append-only configuration and task-contract version**. The contract must define thought/final-answer channel parsing, prohibit treating hidden traces as evidence, exclude prior thought blocks from multi-turn history as the official card instructs, reserve output tokens, and retest schema/tool validity and every task gate. It would not upgrade the present reasoning-off candidate in place. [`PUB-GOOGLE-CARD-20260730`; `PUB-GEMMA4-REPORT-v2`, Table 11]

## Generic task-family hypotheses

Signal tiers (`strong`, `moderate`, `weak`, `insufficient`) are research judgments about public upstream evidence only. They are deliberately **non-routing vocabulary**. Every selected-GGUF transfer state is `UNVERIFIED`.

| Task family | Public signal tier and scope | Likely processing effect | Risks / failure modes | Evidence limitation | Selected-GGUF transfer state | Later task-achievement evidence needed |
| --- | --- | --- | --- | --- | --- | --- |
| Instruction/dialogue | **Strong upstream-thinking** (IFBench, IFEval, Tau2); **moderate mode-matched prior** from IT design only | Bounded dialogue and explicit instructions are sensible early candidates | Missed constraints, role/template drift, empty thought block, unsafe over-answering | Scores are thinking-mode and not company dialogue | UNVERIFIED | Versioned dialogues; constraint adherence; final-answer parse; multi-turn state; invalid/ambiguous prompts; human semantic review |
| Extraction, classification, structured transformation | **Moderate indirect** public signal from instruction following and document tasks | Closed labels/schemas can bound weak-model work and enable deterministic validation | Hallucinated fields, wrong label, schema-valid but semantically wrong output, omission | No exact upstream extraction/classification/schema benchmark reviewed | UNVERIFIED | Closed-schema fixtures; field/label metrics; missing/contradictory/invalid inputs; parser and semantic validator results |
| Summarization/synthesis | **Moderate indirect** signal from long-context and instruction following | Bounded evidence packets may support concise synthesis | Unsupported compression, contradiction loss, dropped qualifiers, position bias | No reviewed summarization benchmark for 12B/current mode | UNVERIFIED | Fact/claim coverage; contradiction retention; citation alignment; length bands; human adequacy and completion review |
| Evidence-grounded QA | **Moderate** upstream signal (GPQA/HLE plus retrieval), but HLE is low | Retrieval-first, small evidence sets and mandatory evidence IDs can contain risk | Unsupported answer, source mixing, failure to abstain, retrieval miss | Knowledge scores are thinking-mode; no company corpus or grounding metric | UNVERIFIED | Answer correctness; claim-evidence entailment; citation precision/recall; abstention; contradictory/no-evidence cases |
| Reasoning/planning | **Strong upstream-thinking**, **weak matched-mode** (AIME/GPQA/BBEH vs reasoning off) | Decomposition into typed substeps may recover auditability | Plausible but invalid plan, compounding errors, hidden assumptions, nontermination | Official reasoning scores use thinking; no selected reasoning-off result | UNVERIFIED | Versioned decomposition; step validators; end-state checks; adversarial cases; human approval for consequential plans |
| Coding/tool use | **Strong upstream-thinking** but mixed (LiveCodeBench/Codeforces high signal; Terminal Bench Hard `18.0`) | Small code transforms or tool argument drafting may be testable behind validators | Invalid code/tool syntax, unsafe action, repeated/wrong calls, fabricated tool result | Thinking/parser/runtime/tool schemas do not match; no selected quant result | UNVERIFIED | Compile/tests or dry-run validators; exact tool schema; denied-action fixtures; call/result grounding; bounded retries; human gate |
| Multilingual, including Chinese | **Moderate aggregate** (MMMLU `83.4`; >140-language training claim); **weak Chinese-specific** | Language-aware task partitioning may work after per-language calibration | Cross-language leakage, mistranslation, named-entity corruption, uneven quality | No 12B per-language MMMLU; Table-8 12B audio omits Chinese; card audio aggregates exclude Chinese | UNVERIFIED | Separate language-tagged fixtures and thresholds; Chinese source/answer tests; mixed-language robustness; reviewer fluency metadata |
| Long-input retrieval/synthesis | **Moderate mode-matched upstream** (Table 9); MRCR `43.4` tempers confidence | Retrieval can work at some bands; chunking and staged synthesis are preferred | Needle misses, lost-locality, truncation, latency/timeout, false full-context confidence | Benchmarks do not match selected 131072 ceiling, template, cache, or task | UNVERIFIED | Monotonic context sweep; retrieval and synthesis metrics by band/position; output reserve; failure curve; measured effective context |
| Image/document/OCR | **Strong upstream-thinking at 1120 vision tokens**, resolution-sensitive | High visual-token budget can materially improve dense-document tasks | OCR errors, layout loss, wrong media ordering, malformed image, schema drift | Projector/conversion/runtime/reasoning-off untested; 280-token results degrade sharply | UNVERIFIED | Exact projector/media pipeline; 280/560/1120-token sweep; OCR/layout/QA metrics; corrupt/oversized media; schema/grounding review |
| Audio/video | **Moderate upstream audio**, **insufficient video task evidence** | Short ASR/translation may be research candidates; video is frame-sequence processing only | Unsupported input path, transcription errors, language gaps, temporal loss, token explosion | No selected runtime audio proof; no reviewed 12B video benchmark; source audio aggregation discrepancy | UNVERIFIED | End-to-end modality acceptance; supported codecs/durations; per-language ASR/translation; temporal/video fixtures; failure containment |

## Best-effort research priorities under reasoning off

1. **First candidates:** bounded instruction/dialogue, closed-set classification, extraction/structured transformation, short evidence-grounded QA, and bounded summarization. Their controls—small evidence packets, closed schemas, explicit abstention, deterministic parsers, and human semantic review—make them the most sensible task-achievement studies despite only moderate-to-strong upstream signals.
2. **Require decomposition, validators, and human review:** long synthesis, reasoning/planning, coding, tool-call drafting, and image/document extraction. Terminal Bench Hard `18.0`, MRCR `43.4`, and the strong vision resolution effect are concrete reasons to narrow rather than generalize.
3. **Evidence presently insufficient:** Chinese-specific fitness, selected-runtime audio, video understanding, unconstrained agent autonomy, full-context reliability, and any consequential decision. These require direct task/configuration evidence before even a provisional task-pair judgment.

These priorities choose what to evaluate first, not what may be routed.

## Company-side semantic evaluation contract

Use only synthetic or explicitly approved external-safe fixtures. Freeze the following independently scored dimensions; do not collapse them into a single average:

| Dimension | Required evidence |
| --- | --- |
| Parse/schema validity | Parse success, exact schema version, required/forbidden fields, type/range constraints, and stable invalid-output category |
| Semantic adequacy | Task-specific correctness/completeness rubric, atomic-field or claim judgments, ambiguity handling, and qualified human review |
| Evidence grounding | Claim-to-evidence links, support/contradiction status, citation precision/recall where applicable, and abstention when support is absent |
| Robustness and invalid inputs | Normal, boundary, contradictory, missing, malformed, multilingual, and oversized cases; results by case class, not only aggregate |
| Failure containment | Explicit `invalid_input`, `insufficient_evidence`, `contradiction`, `rejected`, `human_review`, timeout/resource, and parser-failure outcomes; no silent truncation or unbounded retry |
| Task completion | Contract end-state achieved, all required deliverables present, downstream validator acceptance, unresolved issue count, and human accept/reject where required |

Every run must pin task-contract version, exact configuration manifest (including reasoning mode and template digest), fixture-set version, metric implementation/version, threshold-set version, evaluator/approver identity or approved role, run ID/date, sample counts, denominators, failure counts, and immutable evidence references. Threshold **values remain UNKNOWN until the task owner and assurance gate approve them**; this profile invents none. A syntactically valid result cannot substitute for semantic adequacy or completion.

## Explicit phase deferrals and later gates

Security hardening and performance/resource optimization are **deferred and non-blocking for this public-intelligence phase only**. They remain mandatory later promotion/production gates, including the unresolved items carried by `v0.2.0`: local artifact hashes, protected endpoint/authentication and listener policy, live API/alias/template behavior, exact build/driver/hardware identity, peak VRAM/RAM, timeouts/recovery, throughput/latency, and measured admission/effective-context envelopes. This phase neither requests host access nor probes, runs, downloads weights, or supplies an executable server command.

## Promotion state and self-critique

Promotion remains fail closed. A formal record/configuration ID requires all `v0.2.0` identity/interface/runtime fields plus versioned task contracts, fixtures, metrics, thresholds, exact selected-configuration results, effective-context and capacity measurements, external-safe evidence references, and independent acceptance. Each reasoning mode, template, artifact/projector pair, runtime build, context setting, and task-contract/benchmark version is a separate append-only configuration/evidence identity.

Strongest counterevidence to broad use is not absence alone: HLE is `5.2`, Terminal Bench Hard is `18.0`, MRCR 128k is `43.4`, LOFT recall at 128k is `66.4`, vision/document results degrade materially at 280 versus 1120 visual tokens, and the official high reasoning/coding scores were obtained in thinking mode. These make narrow, validator-backed achievement tests more defensible than family-level capability claims.

No private paths, code, credentials, prompts, customer data, or internal configuration appear here. Source links and the parent hash were checked on 2026-08-27; mutable publisher documentation is labeled as such. The supporting evidence chain is [`references.md`](../../../.worklog/202608/gemma-4-12b-it-gguf-profile/phase-3-public-intelligence/references.md) → [`findings.md`](../../../.worklog/202608/gemma-4-12b-it-gguf-profile/phase-3-public-intelligence/findings.md) → [`decisions.md`](../../../.worklog/202608/gemma-4-12b-it-gguf-profile/phase-3-public-intelligence/decisions.md).
