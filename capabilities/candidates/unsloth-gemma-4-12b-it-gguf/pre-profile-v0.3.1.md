# Candidate capability pre-profile correction: comparison scope and reasoning mode

## Correction identity and verdict

| Field | Value |
| --- | --- |
| Candidate pre-profile version | `0.3.1` |
| Corrected parent | [`pre-profile-v0.3.0.md`](pre-profile-v0.3.0.md), SHA-256 `8ca5b8cdd59648e8a9d40b56d65e9fcde68a30280e5beba4ea2c866faedf886c` |
| Correction trigger | Independent audit found `v0.3.0` failed `C2`, `C4`, and `C5` |
| Public GGUF repository revision | `unsloth/gemma-4-12b-it-GGUF@fc034cfff751157913579611efad8462ac1be606` |
| Primary upstream repository revision | `google/gemma-4-12B-it@707f0a3b8a3c7ad586ed01e27eafbad8a27dd0f7` |
| Record state | **FAIL CLOSED — candidate pre-profile only** |
| Routing state | No formal record, configuration ID, eligibility, route, capacity, effective-context envelope, or production-readiness claim |

This is the append-only correction to frozen `v0.3.0`; it does not alter that file. It corrects only comparison populations/mode asymmetries, the thought-history rule, and affected task-matrix signal wording. All scores, task priorities, semantic-evaluation requirements, context distinctions, security/performance deferrals, promotion inputs, and unknowns remain unchanged and are inherited by exact parent identity. Where this file restates a section, this corrected wording governs the `v0.3.1` candidate.

Every score remains `public_model_family` evidence for Google's upstream 12B instruction-tuned evaluation. No score transfers to `UD-Q4_K_XL`, `mmproj-F16`, `llama.cpp`, RTX 4080, the current prompt template or reasoning-off configuration, a company task, or a route.

## Corrected Table 5 scope: text, reasoning, coding, and agents

**Published comparison population and mode asymmetry:** Technical Report Table 5 contains five Gemma 4 sizes—31B, 26B-A4B, 12B, E4B, and E2B—plus a Gemma 3 27B comparator explicitly labeled non-thinking. The caption states all models are in thinking mode unless explicitly stated; therefore the five Gemma 4 columns are thinking-mode results, while the Gemma 3 27B comparator is non-thinking. This asymmetry is source scope, not a basis for cross-mode comparative inference. [`PUB-GEMMA4-REPORT-v2`, [PDF p. 5, Table 5](https://arxiv.org/pdf/2607.02770v2#page=5)]

The 12B values are repeated unchanged so the source population and mode sit adjacent to the evidence. Exact prompts, chat template, decoding/sampling, seeds, sample counts, and any metric/scale not named below remain `UNKNOWN`. `AIME 2026 no tools` explicitly discloses no tools.

| Benchmark / task | Published 12B result | Metric/setup disclosed by source |
| --- | ---: | --- |
| MMLU Pro | 77.2 | Score/scale otherwise UNKNOWN; thinking |
| AIME 2026 no tools | 77.5 | No tools; score/scale otherwise UNKNOWN; thinking |
| LiveCodeBench v6 | 72.0 | Score/scale otherwise UNKNOWN; thinking |
| Codeforces | 1659 | Elo; thinking |
| SciCode | 38.0 | Score/scale otherwise UNKNOWN; thinking |
| GPQA Diamond | 78.8 | Score/scale otherwise UNKNOWN; thinking |
| Big Bench Extra Hard | 53.0 | Micro average; thinking |
| HLE | 5.2 | Score/scale otherwise UNKNOWN; thinking; no 12B `HLE with search` result printed |
| IFBench | 74.0 | Score/scale otherwise UNKNOWN; thinking |
| IFEval | 97.2 | Score/scale otherwise UNKNOWN; thinking |
| MMMLU | 83.4 | Score/scale otherwise UNKNOWN; thinking; per-language results UNKNOWN |
| MRCR v2, 8-needle, 128k | 43.4 | 128k average; thinking; not full-context reliability |
| Terminal Bench Hard | 18.0 | Score/scale otherwise UNKNOWN; thinking |
| Tau2 — airline | 75.0 | Score/scale otherwise UNKNOWN; thinking |
| Tau2 — retail | 77.6 | Score/scale otherwise UNKNOWN; thinking |
| Tau2 — telecom | 54.4 | Score/scale otherwise UNKNOWN; thinking |

## Corrected Table 6 scope: vision/document at 1120 tokens

**Published comparison population and mode asymmetry:** Technical Report Table 6 contains the five Gemma 4 sizes plus Gemma 3 27B. The five Gemma 4 columns are thinking-mode results at the maximal supported 1120 vision tokens. The source explicitly states the Gemma 3 27B comparator is non-thinking and uses Pan & Scan. These conditions are not equivalent and support no unstated cross-mode or cross-processing inference. [`PUB-GEMMA4-REPORT-v2`, [PDF p. 6, Table 6](https://arxiv.org/pdf/2607.02770v2#page=6)]

| Benchmark / task | Published 12B result at 1120 vision tokens | Setup caveat |
| --- | ---: | --- |
| MMMU Pro | 69.1 | Thinking; exact prompt/decoding UNKNOWN |
| MATH-Vision | 79.7 | Thinking; exact prompt/decoding UNKNOWN |
| MedXPertQA MM | 48.7 | Thinking; not a clinical-use authorization |
| InfographicVQA | 88.4 | Thinking; exact prompt/decoding UNKNOWN |
| OmniDocBench 1.5 ↓ | 0.164 | Thinking; edit distance/lower is better |

## Corrected Table 9 scope: long context without thinking

**Published comparison population and mode:** Technical Report Table 9 contains the five Gemma 4 sizes plus Gemma 3 27B, and the caption states the Gemma 3 and Gemma 4 results are without thinking. This source-wide mode match is closer to the current reasoning-off observation only for research planning; artifact, conversion, template, runtime, fixture, and company-task identity still do not match. [`PUB-GEMMA4-REPORT-v2`, [PDF p. 8, Table 9](https://arxiv.org/pdf/2607.02770v2#page=8)]

| Benchmark / metric | Context | Published 12B result | Scope caveat |
| --- | ---: | ---: | --- |
| RULER / accuracy | 32k | 96.4 | Benchmark-specific synthetic signal |
| RULER / accuracy | 128k | 91.2 | Not arbitrary retrieval/synthesis reliability |
| LOFT Text Retrieval / Recall@k | 128k | 66.4 | Material miss rate remains |
| GraphWalks / F1 | <128k | 71.0 | Exact length distribution UNKNOWN |
| MTOB eng→kgv / chrF | ~128k half book | 45.1 | Book translation, not generic synthesis |
| MTOB eng→kgv / chrF | ~256k full book | 41.9 | Upstream ceiling region only |
| MTOB kgv→eng / chrF | ~128k half book | 37.3 | Not Chinese evidence |
| MTOB kgv→eng / chrF | ~256k full book | 32.9 | Upstream ceiling region only |

Upstream `max_position_embeddings: 262144`, user-observed configured ceiling `131072`, and unmeasured effective task context remain distinct. No Table 9 result establishes a selected-configuration capacity or usable task budget.

## Corrected Table 12 scope: vision/document at 280 tokens

**Published comparison population and mode:** Technical Report Table 12 contains only the five Gemma 4 sizes—31B, 26B-A4B, 12B, E4B, and E2B—at `Nmax = 280` vision tokens in thinking mode. It does not contain the Gemma 3 comparator. Exact prompts, decoding, seeds, and sample counts remain `UNKNOWN`; no unstated population comparison is made. [`PUB-GEMMA4-REPORT-v2`, [PDF p. 17, Table 12](https://arxiv.org/pdf/2607.02770v2#page=17)]

| Benchmark / task | Published 12B result at 280 vision tokens | Setup caveat |
| --- | ---: | --- |
| MMMU Pro | 67.7 | Thinking; exact prompt/decoding UNKNOWN |
| MATH-Vision | 76.7 | Thinking; exact prompt/decoding UNKNOWN |
| MedXPertQA MM | 47.4 | Thinking; not a clinical-use authorization |
| InfographicVQA | 58.7 | Thinking; exact prompt/decoding UNKNOWN |
| OmniDocBench 1.5 ↓ | 0.408 | Thinking; edit distance/lower is better |

Tables 6 and 12 remain upstream evidence only. They do not validate the selected projector, media preprocessing, visual-token accounting, template order, or reasoning-off parsing.

## Corrected thought-history and configuration rule

Current reasoning off remains a material evidence mismatch for thinking-mode Tables 5, 6, and 12. If thinking on is studied later, it remains a separate append-only configuration and task-contract version with a pinned response parser, history policy, output reserve, template digest, schema/tool behavior, and benchmark evidence.

The official bounded history rule is: normally only the final response from each prior model turn enters subsequent conversation history, **except for tool-call turns, where thinking content is preserved**. Parser and history behavior must be explicitly versioned and tested; hidden reasoning is not task evidence. [`PUB-GOOGLE-HF-CARD-707f0a3b`, [pinned model card, “Multi-Turn Conversations”](https://huggingface.co/google/gemma-4-12B-it/blob/707f0a3b8a3c7ad586ed01e27eafbad8a27dd0f7/README.md#3-multi-turn-conversations)]

## Corrected generic task-family hypotheses

Signal tiers are non-routing research judgments about public upstream evidence. Each retained `strong` label below names its published absolute-value and comparison-population basis; it never describes the selected configuration or a company task. Every selected-GGUF transfer state remains `UNVERIFIED`.

| Task family | Public signal tier and explicit basis | Likely processing effect | Risks / failure modes | Evidence limitation | Selected-GGUF transfer | Later task-achievement evidence needed |
| --- | --- | --- | --- | --- | --- | --- |
| Instruction/dialogue | **Strong upstream-thinking basis:** 12B IFBench `74.0`, IFEval `97.2`, Tau2 `75.0/77.6/54.4` within Table 5's five-Gemma-4-plus-non-thinking-Gemma-3 population; **moderate indirect reasoning-off prior**, not a matched result | Bounded dialogue and explicit instructions are sensible early candidates | Missed constraints, role/template drift, empty thought block, unsafe over-answering | Published values are thinking-mode and not company dialogue | UNVERIFIED | Versioned dialogues; constraint adherence; final-answer parse; multi-turn/tool-call history; invalid prompts; human semantic review |
| Extraction, classification, structured transformation | **Moderate indirect** from instruction following and document tasks | Closed labels/schemas can bound work and enable deterministic validation | Hallucinated fields, wrong label, schema-valid but semantically wrong output, omission | No reviewed exact extraction/classification/schema benchmark | UNVERIFIED | Closed-schema fixtures; field/label metrics; missing/contradictory/invalid inputs; parser and semantic validators |
| Summarization/synthesis | **Moderate indirect** from long-context and instruction-following evidence | Bounded evidence packets may support concise synthesis | Unsupported compression, contradiction loss, dropped qualifiers, position bias | No reviewed 12B/current-mode summarization benchmark | UNVERIFIED | Claim coverage; contradiction retention; citation alignment; length bands; human adequacy/completion review |
| Evidence-grounded QA | **Moderate upstream** from GPQA/HLE and retrieval; HLE is low | Retrieval-first, small evidence sets, and evidence IDs may contain risk | Unsupported answer, source mixing, missed abstention, retrieval miss | Knowledge values are thinking-mode; no company corpus/grounding metric | UNVERIFIED | Correctness; claim-evidence entailment; citation precision/recall; abstention; contradictory/no-evidence cases |
| Reasoning/planning | **Strong upstream-thinking basis:** 12B AIME no-tools `77.5`, GPQA `78.8`, and BBEH `53.0` within Table 5's disclosed population; **current reasoning-off matched-mode signal: insufficient — no reviewed matched-mode reasoning result** | Typed decomposition may recover auditability | Plausible but invalid plans, compounding errors, hidden assumptions, nontermination | Thinking-mode absolute values do not establish reasoning-off or selected-config fitness | UNVERIFIED | Versioned decomposition; step/end-state validators; adversarial cases; human approval for consequential plans |
| Coding/tool use | **Strong upstream-thinking but mixed basis:** 12B LiveCodeBench `72.0`, Codeforces Elo `1659`, and Terminal Bench Hard `18.0` within Table 5's disclosed population | Small code transforms or tool argument drafting may be testable behind validators | Invalid code/tool syntax, unsafe action, repeated/wrong calls, fabricated results | Thinking/parser/runtime/tool schemas do not match; no selected-quant result | UNVERIFIED | Compile/tests or dry-run validators; exact tool schema; denied actions; call/result grounding; bounded retries; human gate |
| Multilingual, including Chinese | **Moderate aggregate** from MMMLU `83.4` and >140-language training claim; **weak Chinese-specific** | Language-aware task partitioning may work after calibration | Cross-language leakage, mistranslation, entity corruption, uneven quality | No per-language 12B MMMLU; 12B audio omits Chinese; card audio aggregates exclude Chinese | UNVERIFIED | Language-tagged fixtures/thresholds; Chinese tests; mixed-language robustness; reviewer fluency metadata |
| Long-input retrieval/synthesis | **Moderate mode-matched upstream** from Table 9; MRCR `43.4` tempers confidence | Retrieval can work at some bands; chunking/staged synthesis preferred | Needle misses, lost locality, truncation, timeout, false full-context confidence | No selected 131072/template/cache/task match | UNVERIFIED | Context sweep; metrics by band/position; output reserve; failure curve; measured effective context |
| Image/document/OCR | **Strong upstream-thinking-at-1120 basis:** 12B Table 6 values `69.1/79.7/48.7/88.4/0.164` within its five-Gemma-4-plus-non-thinking-Gemma-3/Pan-&-Scan population; resolution-sensitive against the published 280-token 12B values | High visual-token budget can materially affect dense-document processing | OCR error, layout loss, media ordering, malformed image, schema drift | Projector/runtime/reasoning-off untested; processing conditions differ | UNVERIFIED | Exact media pipeline; 280/560/1120 sweep; OCR/layout/QA metrics; corrupt media; schema/grounding review |
| Audio/video | **Moderate upstream audio**; **insufficient video task evidence** | Short ASR/translation may be research candidates; video uses frame sequences | Unsupported path, transcription error, language gaps, temporal loss, token explosion | No selected-runtime audio proof or reviewed 12B video benchmark | UNVERIFIED | Modality acceptance; codecs/durations; per-language audio; temporal/video fixtures; failure containment |

The `v0.3.0` task-research priorities remain unchanged: start with bounded instruction/dialogue, classification, extraction/structured transformation, short grounded QA, and bounded summarization; require decomposition, validators, and human review for reasoning/planning, coding/tool use, long synthesis, and image/document tasks; evidence remains insufficient for Chinese-specific fitness, selected-runtime audio, video understanding, unconstrained agents, full-context reliability, and consequential decisions. These are test priorities, not routes.

## Unchanged fail-closed boundary

Security and performance/resource work remain deferred only for the public-intelligence phase and mandatory at later promotion/production gates. Semantic evaluation still requires separately versioned parse/schema validity, semantic adequacy, grounding, robustness/invalid inputs, failure containment, and task completion, with approved task/configuration/fixture/metric/threshold/run identities.

Promotion remains fail closed. No score, task priority, configuration evidence, task eligibility, route, capacity, effective-context, or production-readiness decision changes in `v0.3.1`. The correction evidence chain is [`references.md`](../../../.worklog/202608/gemma-4-12b-it-gguf-profile/phase-3-public-intelligence-correction/references.md) → [`findings.md`](../../../.worklog/202608/gemma-4-12b-it-gguf-profile/phase-3-public-intelligence-correction/findings.md) → [`decisions.md`](../../../.worklog/202608/gemma-4-12b-it-gguf-profile/phase-3-public-intelligence-correction/decisions.md).
