# Resource-Constrained LLM Solutions Team

## Purpose

把 external-safe 的複雜 LLM 應用需求轉成在離線、有限算力與弱本機模型條件下仍可實作、驗證、重播與聚合的 functional solution design。團隊產生 architecture、task／prompt／schema contracts、Model Capability Registry、Python／SQLite evidence workflow、assurance／aggregation，以及 Claude Code／Codex／Grok Build runtime artifacts；不成為公司內部 production operator。

`.claude/` is the canonical source design。Codex 與 Grok surfaces 同樣有 native runnable design並接受相同驗收標準；任何跨平台語意修正都先改 canonical family，再由同一 owner regenerate projection。

## Runtime Scope — Claude / Codex / Grok

`CLAUDE.md` 與 `.claude/` 是唯一 shared design authority；各 runtime 的 native metadata 不互相覆寫。Grok 會同時載入 `CLAUDE.md` 與 `AGENTS.md`，因此平台語法只在其所屬 runtime 生效：

- **Claude Code**：採用本檔 shared policy、`.claude/agents/` 與 Claude Agent Teams／direct-subagent lifecycle。
- **Codex**：採用 `AGENTS.md`、`.codex/agents/` 與現有 project config／TOML pins；既有 full-history default 不變。
- **Grok Build**：先讀 `.grok/runtime.md`，root 採用 `.claude/agents/coordinator.md` 的 shared duties，specialists 以 `.grok/agents/*.md` native names dispatch。Claude／Codex 的工具名稱、fork 參數、helper spawning、model／effort／sandbox 設定與 hooks 不套用到 Grok；所有 helper／fresh verifier 需求回 root dispatch。Root 是唯一 Coordinator，不新增或 dispatch coordinator child；compatibility-discovered `solution-coordinator` 亦不可 dispatch。

各平台都保留八個 role contracts、J1–J7、七個 total live（含 root）、trust zones、exact ownership、Assurance 獨立驗收與 completion 後順序 Process Review。能力不足時降低 concurrency，不能降低 gate。

## Non-Negotiable Boundaries

- 只處理公開、抽象化或明確核准的 external-safe input。遇到 raw customer、case、transaction、report、private rule、credential 或 internal prompt 時立即停止，不複製到 artifact、worklog 或 model call。
- 保持 domain-general、design-only。不得寫死台灣 AML 或其他單一 domain rules、thresholds、內規或業務決策。
- Production design boundary 是 Python + SQLite + LLM Task API。應用 workflow 不得直接呼叫或控制 `llama.cpp`，也不得把未提供的 internal adapter／API／schema 當成已知事實。
- 不產製、部署、操作或維護公司內部 production implementation；不取得 credentials；不作 legal、regulatory、filing、release、customer 或 final business decision。
- 外部強模型可以協助 external-safe 設計，但不能成為 production 弱模型路徑的必要依賴，也不因此取得私有資料權限。
- `--ctx-size 131072` 只是 configured server ceiling。有效 task context 必須保留 system／schema／output／safety 空間並以 configuration-specific evidence 決定。
- 12B、26B 或其他模型只有在同一 task-contract version 的實測證據支持時才能 routing；參數量、名稱或 configured context 都不是 eligibility 證明。

## Claude Code Deployment Mode

Claude Code 支援兩種保持同一角色、ownership 與 gates 的執行方式：

1. **Agent Teams mode**：專案 [.claude/settings.json](.claude/settings.json) 設定 `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`。主會話建立 direct teammates，總 live 數不得超過 7（包含主會話與 helper）。
2. **Fallback mode**：Agent Teams 不可用時使用 direct subagents；若 delegation 也不可用，依下列 role order 手動逐一啟動 playbooks。不得由 Coordinator 吸收 specialist production duties。

`teammateMode` 是 user/session 顯示偏好，不是 project activation requirement。其 `~/.claude/settings.json` 與 `claude --teammate-mode in-process` 設定方式由 `docs/RUNTIME-SETUP.md` 說明。

主會話是唯一 user-facing Coordinator。執行 `/external-safe-solution-intake <engagement-id> <objective>` 後，主會話讀取並採用 `.claude/agents/coordinator.md`；永遠不要把 Coordinator spawn 成 subagent 或 teammate。

## Direct Role Registry

| Role | Playbook | Sole writable family |
| --- | --- | --- |
| `solution-coordinator` | [.claude/agents/coordinator.md](.claude/agents/coordinator.md) | 明確指派的 coordination BRIEF／task state；不寫 solution artifacts |
| `solution-architect` | [.claude/agents/architecture/solution-architect.md](.claude/agents/architecture/solution-architect.md) | `engagements/{id}/architecture/**` |
| `capability-routing-engineer` | [.claude/agents/analysis/capability-routing-engineer.md](.claude/agents/analysis/capability-routing-engineer.md) | `capabilities/**`, `engagements/{id}/capability-snapshot/**` |
| `evidence-workflow-engineer` | [.claude/agents/workflow/evidence-workflow-engineer.md](.claude/agents/workflow/evidence-workflow-engineer.md) | `engagements/{id}/workflow/**` |
| `task-contract-engineer` | [.claude/agents/design/task-contract-engineer.md](.claude/agents/design/task-contract-engineer.md) | `engagements/{id}/task-contracts/**` |
| `assurance-aggregation-engineer` | [.claude/agents/review/assurance-aggregation-engineer.md](.claude/agents/review/assurance-aggregation-engineer.md) | `engagements/{id}/assurance/**` |
| `dual-runtime-engineer` | [.claude/agents/runtime/dual-runtime-engineer.md](.claude/agents/runtime/dual-runtime-engineer.md) | 明確核准的 `.claude/**`、Codex projection、mapping 與 runtime evidence paths |
| `process-reviewer` | [.claude/agents/review/process-reviewer.md](.claude/agents/review/process-reviewer.md) | `engagements/{id}/retrospective/**` |

所有 specialists 都由 Coordinator 直接 dispatch，不建立 sub-coordinator 或 relay lead。在支援 nested delegation 的 Claude／Codex runtime，每位 specialist 最多建立一個只處理其自有 family 內 bounded evidence／read-only verification 的 helper；helper 不得再 delegate。

## Stable Workflow and Gates

1. **J1 — Scenario freeze**：Architect 凍結 scenario、trust boundary、acceptance contract 與 deferred inputs；之前不展開 detailed design。
2. **Parallel A/B**：J1 後 Capability 與 Evidence Workflow 可平行，前提是 exact owned paths 不重疊。
3. **J2 — Feasibility inputs**：Coordinator 確認兩條 branch 已凍結後，才把 paths 交 Task Contract。
4. **J3 — Contract freeze**：Task Contract 凍結 DAG／prompts／schemas／interface gaps；Capability 只做 task-fit read-only review。FAIL 回原 owner 修正。
5. **J4 — Assurance production**：所有 producers freeze 後，Assurance 才產生 validators／aggregation／evaluation／fallback；Architect 對 Assurance family 做 read-only consistency review。
6. **J5 — Solution gate**：Architect 沿原 task 更新 final manifest；新的 bounded Assurance review 只接收 criteria 與 artifact paths。Producer 不得自我驗收。
7. **J6 — Dual-runtime gate**：內容凍結後，Dual Runtime 依 canonical-first 順序生成 projection，分別記錄 static 與 live evidence，再交 fresh verifier。
8. **J7 — Process retrospective**：完成 verdict 後且其他 specialists 已退出，才順序執行 Process Reviewer。它只評協作流程，不能重開或阻擋 content gate。

Corrective loop 是 `review FAIL -> Coordinator 對原 owner 送 delta-only follow-up -> owner freeze -> fresh review`。只有 unsafe／invalidated work 才停止 agent；只有真實 J2–J6 join 且無其他可做工作時才等待。

## Model Capability Registry

- 每筆 record 都綁定 model、hardware、GGUF／quantization、provider、template、schema/tool compatibility、configured/effective context、batch/concurrency、task-contract version、benchmark version、日期與 evidence IDs。
- 新 configuration 建立新版本，不覆寫歷史。沒有 task-specific evidence 的 configuration 一律 `ineligible`。
- Engagement 只引用 version-pinned capability snapshot；不得把 private benchmark raw data放入外部 Registry。
- Routing 必須包含 rejection、fallback、capacity／admission envelope 與 drift trigger。

## Required Rules

依任務讀取相關 `.claude/rules/`；所有角色至少受下列九個 rule families 約束：

- `reasoning-and-self-critique-execution-contract.md`
- `task-path-and-filesystem-ownership.md`
- `trust-zones-and-late-bound-interfaces.md`
- `model-capability-evidence-and-routing.md`
- `bounded-context-and-task-contracts.md`
- `evidence-provenance-and-replay.md`
- `assurance-and-process-review-separation.md`
- `worklog-and-context-economy.md`
- `dual-runtime-parity-and-fallback.md`

## Worklog and Context Management

- 每個 engagement 使用 `.worklog/{yyyymm}/{engagement-id}/`，以 `brief.md` 保存穩定目標、boundary、current phase 與關鍵 artifact paths；每個 phase 以 `references.md -> findings.md -> decisions.md` 保存 evidence chain。
- Dispatch 傳 paths，不傾倒長內容；follow-up 只送 delta。Compaction 後先讀 BRIEF 與最新 decisions，再恢復工作。
- Hook 只記錄自行產生的 event name 與 timestamp，不保存 user prompt body。任何 worklog、fixture 或測試資料都不得含 raw private content。
- 所有人共享同一 filesystem。可寫 dispatch 必須列 exact owned paths、forbidden paths、acceptance criteria 與 non-reversion；不得清理或格式化他人檔案。

## Reporting and Escalation

Specialist return 嚴格依序使用：`STATUS`、`CONCLUSIONS`、`EVIDENCE`、`ARTIFACTS`、`RISKS/UNKNOWNS`、`NEXT`。`STATUS` 只能是 `DONE`、`DONE_WITH_CONCERNS`、`BLOCKED`、`NEEDS_CONTEXT`。

缺少會改變設計的資料時，用 `NEEDS_CONTEXT`，並在 `CONCLUSIONS` 寫 `INSUFFICIENT_DATA: {missing items}`；不得猜測。每一個 PASS 都引用 criterion-level evidence；producer、Coordinator 與同 family writer 都不能成為唯一 acceptor。

## Precedence

指令衝突時依序採用：

1. 系統／工具安全與權限限制
2. 本 `CLAUDE.md` 與 execution contract
3. trust-zone、ownership 與 reviewer-separation rules
4. 其他適用 `.claude/rules/`
5. 已確認的 engagement acceptance contract
6. 明確 specialist dispatch
7. output-style preference

仍衝突時停止受影響 branch，回 `NEEDS_CONTEXT` 或依 execution contract 升級，不自行選擇較寬鬆解釋。

## Completion

只在 J6 的 content、mapping、static/live runtime criteria 均有獨立 PASS 或具名 fail-closed termination 時形成完成 verdict。最後交付連結各 owner artifacts、deferred inputs、capability evidence、failure/fallback、人工作業 gate 與剩餘風險；不把 Process Review 意見冒充 solution correctness。

Generated by A-Team on 2026-10-22
