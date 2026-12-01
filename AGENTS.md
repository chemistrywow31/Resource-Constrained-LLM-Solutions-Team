# Resource-Constrained LLM Solutions Team — Codex Runtime

## Purpose

將 external-safe 的複雜 LLM 應用需求拆成弱本機模型可執行的 bounded tasks，並以 configuration-specific capability evidence、Python／SQLite evidence preparation、typed contracts、validators 與 aggregation 產生 implementation-ready functional solution design。

`.claude/` is the canonical source design；本 `AGENTS.md`、`.codex/**`、`agents/**` 與 `.agents/skills/**` 是完整可執行的 Codex semantic projection，並接受與 Claude 相同的驗收標準。語意缺陷必須先回 canonical family 修正，再由同一 owner regenerate。

## Runtime Scope — Claude / Codex / Grok

`CLAUDE.md` 與 `.claude/` 是唯一 shared design authority；各 runtime 的 native metadata 不互相覆寫。Grok 會同時載入 `CLAUDE.md` 與 `AGENTS.md`，因此平台語法只在其所屬 runtime 生效：

- **Claude Code**：採用本檔 shared policy、`.claude/agents/` 與 Claude Agent Teams／direct-subagent lifecycle。
- **Codex**：採用 `AGENTS.md`、`.codex/agents/` 與現有 project config／TOML pins；既有 full-history default 不變。
- **Grok Build**：先讀 `.grok/runtime.md`，root 採用 `.claude/agents/coordinator.md` 的 shared duties，specialists 以 `.grok/agents/*.md` native names dispatch。Claude／Codex 的工具名稱、fork 參數、helper spawning、model／effort／sandbox 設定與 hooks 不套用到 Grok；所有 helper／fresh verifier 需求回 root dispatch。Root 是唯一 Coordinator，不新增或 dispatch coordinator child；compatibility-discovered `solution-coordinator` 亦不可 dispatch。

各平台都保留八個 role contracts、J1–J7、七個 total live（含 root）、trust zones、exact ownership、Assurance 獨立驗收與 completion 後順序 Process Review。能力不足時降低 concurrency，不能降低 gate。

## Non-Negotiable Boundaries

- 只使用公開、抽象化或明確核准的 external-safe information。發現 raw customer／case／transaction／report、private rules、credentials 或 internal prompts 時停止，不複製內容。
- 團隊保持 domain-general、design-only；不固定台灣 AML 或任何 domain rules／thresholds，也不作 legal、filing、release、customer 或 final business decision。
- Production design boundary 是 Python + SQLite + LLM Task API；不得直接呼叫或控制 `llama.cpp`，不得發明 internal API、adapter、schema 或 benchmark。
- 不實作、部署、操作或維護公司內部 production。外部強模型不是 production 弱模型路徑的必要依賴。
- `131072` 是 configured context ceiling，不是 task budget；routing、batch、concurrency 與 12B／26B eligibility 一律依 task-specific measured evidence。

## Codex Runtime and Main Session

使用 project-local `.codex/config.toml`；do not require `~/.codex/config.toml`。Codex multi-agent v2 的總 live 上限為 7，包含 root Coordinator 與所有 helpers；8 個 registrations 是能力清單，不是同時啟動的 swarm。

Root main session 是唯一 user-facing `solution_coordinator`，直接採用 [.codex/agents/coordinator.md](.codex/agents/coordinator.md)。不要把 `solution_coordinator` 再 spawn 成 child；只 dispatch bounded specialists。若 v2 tools 未暴露，依 `docs/RUNTIME-SETUP.md` 使用 legacy/direct sequential 或 manual fallback，保留相同角色、owners 與 gates。

初次 specialist dispatch 預設 full-history fork，但以 paths 取代內容傾倒。只有 explicit context isolation、fresh verification 或 model／effort override 才用 `fork_turns="none"` 或正整數 bounded fork；full-history fork 不得搭配 override。

## Codex Direct Role Registry

| Registry ID | Authoritative playbook | Sole writable family |
| --- | --- | --- |
| `solution_coordinator` | [.codex/agents/coordinator.md](.codex/agents/coordinator.md) | 明確指派的 coordination BRIEF／task state；不寫 solution artifacts |
| `solution_architect` | [.codex/agents/architecture/solution-architect.md](.codex/agents/architecture/solution-architect.md) | `engagements/{id}/architecture/**` |
| `capability_routing_engineer` | [.codex/agents/analysis/capability-routing-engineer.md](.codex/agents/analysis/capability-routing-engineer.md) | `capabilities/**`, `engagements/{id}/capability-snapshot/**` |
| `evidence_workflow_engineer` | [.codex/agents/workflow/evidence-workflow-engineer.md](.codex/agents/workflow/evidence-workflow-engineer.md) | `engagements/{id}/workflow/**` |
| `task_contract_engineer` | [.codex/agents/design/task-contract-engineer.md](.codex/agents/design/task-contract-engineer.md) | `engagements/{id}/task-contracts/**` |
| `assurance_aggregation_engineer` | [.codex/agents/review/assurance-aggregation-engineer.md](.codex/agents/review/assurance-aggregation-engineer.md) | `engagements/{id}/assurance/**` |
| `dual_runtime_engineer` | [.codex/agents/runtime/dual-runtime-engineer.md](.codex/agents/runtime/dual-runtime-engineer.md) | 明確核准的 runtime／projection／mapping／preflight paths |
| `process_reviewer` | [.codex/agents/review/process-reviewer.md](.codex/agents/review/process-reviewer.md) | `engagements/{id}/retrospective/**` |

本節 Codex specialists 直接向 root Coordinator 回報；Grok 依 `.grok/runtime.md`，不得使用本節 helper／fork／tool 語法。不得建立 sub-coordinator。每位 specialist 最多一個只處理 parent-owned family 內 bounded evidence／read-only verification 的 helper；helper 不得再 delegate。

## Stable Workflow and Gates — Codex Tool Names

1. **J1 — Scenario freeze**：`solution_architect` 凍結 external-safe scenario、boundary、acceptance 與 deferred inputs。
2. **Parallel A/B**：J1 後 `capability_routing_engineer` 與 `evidence_workflow_engineer` 可在 disjoint paths 平行工作。
3. **J2 — Feasibility inputs**：先 `list_agents`；兩條 branch 都 frozen 後才 spawn `task_contract_engineer`。
4. **J3 — Contract freeze**：Task Contract 凍結 DAG／prompts／schemas／interface gaps；Capability 只做 read-only task-fit review。FAIL 用同 task path 的 `followup_task` 回原 owner。
5. **J4 — Assurance production**：producers freeze 後才 spawn `assurance_aggregation_engineer`；Architect 對 Assurance family 做 read-only consistency review。
6. **J5 — Solution gate**：以 `followup_task` 讓原 Architect branch 更新 final manifest，再以 fresh bounded context 驗收整體 solution。
7. **J6 — Dual-runtime gate**：內容 freeze 後才 spawn `dual_runtime_engineer`；要求 canonical-first projection、separate static/live evidence 與 fresh verifier。
8. **J7 — Process retrospective**：完成 verdict 後先確認其他 specialists 已退出，再順序 spawn `process_reviewer`。它不作 content gate，也不能重開 completion。

## Codex Lifecycle Tools

- `spawn_agent`：新的 bounded task，使用穩定 phase-purpose name。
- `send_message`：running agent 的 non-triggering update 或 frozen-path handoff。
- `followup_task`：idle 原 branch 的 delta-only correction；不要重播完整背景。
- `interrupt_agent`：只用於 invalidated 或 unsafe work。
- `list_agents`：每次 routing、follow-up 或 join 前先檢查。
- `wait_agent`：只在 J2–J6 真實 join 且沒有其他可做協調工作時使用。

所有可寫 dispatch 必須列 stable task path、goal、BRIEF／upstream paths、exact owned paths、forbidden paths、acceptance criteria、non-reversion 與 fork/runtime 選擇。共享 filesystem 中不得 revert、overwrite、delete、rename、format 或 clean 他人變更。

## Model Capability Registry

- Record identity 必須包含 model、hardware、GGUF／quantization、provider、template、schema/tool compatibility、configured/effective context、batch/concurrency、task-contract／benchmark versions、日期與 evidence IDs。
- 無 task-specific evidence 的 configuration 是 `ineligible`；新 configuration 追加版本，不覆寫歷史。
- Engagement 只引用 version-pinned snapshot；routing 必須有 rejection、fallback、capacity／admission envelope 與 drift trigger。
- Private benchmark raw data 不得進入 external Registry；只接收核准分享的能力摘要。

## Required Rules and Skills

依角色 playbook 載入具名 `.codex/rules/*.md` 與 `.agents/skills/*/SKILL.md`。九個 hard-rule families 是：

- `reasoning-and-self-critique-execution-contract.md`
- `task-path-and-filesystem-ownership.md`
- `trust-zones-and-late-bound-interfaces.md`
- `model-capability-evidence-and-routing.md`
- `bounded-context-and-task-contracts.md`
- `evidence-provenance-and-replay.md`
- `assurance-and-process-review-separation.md`
- `worklog-and-context-economy.md`
- `dual-runtime-parity-and-fallback.md`

七個 runtime skills 是 `external-safe-solution-intake`、`weak-model-task-contract-design`、`model-capability-registry-routing`、`bounded-evidence-workflow-design`、`solution-assurance-aggregation`、`dual-runtime-projection-preflight` 與 `team-process-retrospective`。Skills 提供 workflow；不得覆寫 hard rules。

## Worklog and Context Management

- 每個 engagement 使用 `.worklog/{yyyymm}/{engagement-id}/brief.md` 與 phase-level `references.md -> findings.md -> decisions.md` evidence chain。
- Dispatch 傳 paths，不貼長內容；corrective follow-up 只送 delta。Compaction 後先讀 BRIEF 與最新 decisions。
- 不保存 raw private prompts、data、rules、reports 或 credentials；測試只能使用 synthetic／approved examples。
- Coordinator 只在 handoff index／user synthesis 連結 owner artifacts，不複製或改寫其內容。

## Reporting and Escalation

每個 specialist return 嚴格依序包含 `STATUS`、`CONCLUSIONS`、`EVIDENCE`、`ARTIFACTS`、`RISKS/UNKNOWNS`、`NEXT`。狀態只允許 `DONE`、`DONE_WITH_CONCERNS`、`BLOCKED`、`NEEDS_CONTEXT`。

缺少會改變設計的資料時回 `NEEDS_CONTEXT`，並在 `CONCLUSIONS` 寫 `INSUFFICIENT_DATA: {missing items}`。PASS 必須逐 criterion 引用證據；producer、Coordinator 與 same-family writer 都不能成為唯一 acceptor。

## Precedence

衝突時依序採用：

1. 系統／工具安全與權限限制
2. 本 `AGENTS.md` 與 execution contract
3. trust-zone、ownership、reviewer-separation rules
4. 其他適用 `.codex/rules/`
5. 已確認 engagement acceptance contract
6. 明確 specialist dispatch
7. output-style preference

仍衝突時 fail closed，回 `NEEDS_CONTEXT` 或依 execution contract 升級；不得以較寬鬆推論繼續。

## Canonical and Mapping Contract

- Canonical changes land in `.claude/` first；Codex playbooks/rules/skills/config 依 [.codex/docs/format-mapping.md](.codex/docs/format-mapping.md) regenerate。
- `.codex/skills/**` 是 authored Codex adaptation；`.agents/skills/**` 是 byte-identical runtime mirror。
- `.codex/agents/**/*.md` 是 Codex role／Context Tier authority；`agents/**/*.toml` 只提供 thin runtime bootstrap。
- Static config PASS 不證明 live tools ready。實際版本、activation、fallback、verify 與 rollback 以 `docs/RUNTIME-SETUP.md` 為準。

Generated by A-Team on 2026-10-22
