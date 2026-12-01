# Call Audit 流程證據工作台需求

- 狀態：`PRODUCER_FROZEN_PENDING_INDEPENDENT_REVIEW`（research/design-only；不得解讀為已實作或可上線）。
- 範圍：提議的工作畫面與功能契約，不是已實作 UI、API、資料庫 schema、production adapter 或法遵判定。
- 本頁只呈現可驗證的資料、參數、來源、狀態與結構化決策；不要求或保存模型內部思考。

## 1. 使用者要先看懂什麼

第一屏必須直接回答：「這個 SQL 建議走到哪一步、憑什麼、還缺什麼？」預設以業務語言顯示來源、採用／排除理由、差距與下一位責任人；欄位、join、SQL、parser receipt 與版本 diff 僅在展開面板顯示。

畫面是日常工作台，不是展示首頁：標題用「個金 AML 文件到 SQL 建議」，上方只放案件範圍、attempt、資料新鮮度與三種狀態；不放 hero、問候語或無決策用途的 KPI 卡。

## 2. LLM 與人工釐清採混合模式

1. LLM／規則先做證據可驗工作：顯示原條件、條件效果、相符與衝突來源、可能解釋及缺口。沒有來源支持的解釋必須標 `HYPOTHESIS`，不可當業務事實。
2. 系統先查 `Use_Desc/Criteria_Desc`、報表版本、規則來源與關聯報表；只有仍無法回答、且不同解釋會改變查詢母體、grain、join、控制規則或結果含義時，才進入 `FP-S04I` 定向釐清。不是要求泛泛訪談，也不能由 LLM 自行移除條件。
3. 個金 AML 是已確認目標，不再反問使用者是否查個金。business/control owner 回答原排除理由與控制是否適用個金；data owner 回答底層資料涵蓋、欄位、代碼、key、grain 與例外；security owner 決定 ACL／遮罩。一般使用者可回答「不知道」，系統保留 gap 並路由 owner，不能把沉默當確認，也不能改寫 ACL、法令、原始證據或已核准環境邊界。
4. 回答以 `before → after`、操作者、時間、理由、來源版本與受影響 artifact 記錄；新答案產生新 attempt。原始報表與舊判斷保持 immutable，後續 review 綁定 exact SQL、parameters、source versions；任一者改變即失效。
5. owner 核實的答案可回存為「有適用範圍的業務語意紀錄」，至少綁 report、predicate、source/schema/rule version、業務範圍、answer owner/evidence、有效/待覆核狀態；只有同版本同情境可引用。版本或 scope 變動須重驗。使用者本次需求確認只屬 case scope，LLM hypothesis 不得升為長期或全域規則。

## 3. 畫面資訊架構

- **上方案件列**：案件名稱、業務範圍、日期範圍、attempt/version、資料新鮮度；日期與 scope 可編輯，但儲存即建立新 attempt 並留下 audit event。
- **左側流程軸**：`FP-S01` 至 `FP-S10`，含 `S02D/S02R` 平行分支及 `S04I` 條件式分支；顯示依賴、目前選取步驟與 stale 範圍。
- **中央步驟摘要**：固定顯示「為何需要此步／本次做了什麼」、input refs、output refs、採用／排除理由、缺口、下一條件。
- **展開面板**：`輸入`、`輸出`、`來源`、`驗證`、`差距/釐清` 五類；SQL/欄位/joins 放在技術層，預設收合。
- **右側覆核列**：待回答問題、責任角色、期限、review 狀態、before→after diff、會變 stale 的下游項目。無權查看的來源位置不得因 duplicate content 洩漏。

手機版一次只顯示流程軸、步驟內容或覆核列其中一區；鍵盤可走完步驟、展開、差距與 review，分支／狀態不可只靠顏色表達。

## 4. 三種狀態不可混用

| 維度 | 本案允許值 | 說明 |
| --- | --- | --- |
| `process_state` | `NOT_STARTED / RUNNING / COMPLETE / COMPLETE_WITH_GAPS / NEEDS_CLARIFICATION / REVIEW_REQUIRED / BLOCKED / FAILED / SKIPPED` | 流程是否進行中、完成、待釐清、失敗或因不適用而跳過；`SKIPPED` 必須有理由 |
| `artifact_readiness` | `NOT_CREATED / EVIDENCE_READY / PROPOSED_WITH_GAPS / DRAFT_PLAN / DRAFT_UNBOUND / STATIC_VALIDATED / HUMAN_REVIEW_PENDING / NOT_READY / STALE` | 產物可否被下游使用 |
| `execution_state` | `NOT_APPLICABLE / NOT_RUN / RUNNING / SUCCEEDED / FAILED` | 只描述資料庫執行；parser PASS 不得改成 `SUCCEEDED` |

每一 input/output ref 至少帶：evidence label (`OBSERVED/PROPOSED/HYPOTHESIS/UNBOUND/UNSUPPORTED/VALIDATOR_RESULT`)、來源 ID/hash/version/locator、建立者與時間、ACL/masking、validator、attempt 與 stale reason。

## 5. 步驟契約與本案實例

| 步驟 | 為何需要／本次做了什麼 | 可見 input → output | Actor、dependency、狀態與前進／阻擋條件 |
| --- | --- | --- | --- |
| `FP-S01` 需求與範圍 | 防止把研究例當 production 查核；本次鎖定個金 AML、核准五份來源、SELECT-only、不得執行 | 使用者問題、核准來源、日期/scope 選項 → scope record、非目標、attempt `v0.1` | requester+analyst；deps=none；`COMPLETE/EVIDENCE_READY/NOT_APPLICABLE`；來源核准與邊界未變才進 S02 |
| `FP-S02D` 文件檢索 | 取得可引用控制證據；本次命中 C006/C014/C051/C054/C055，保留 C069 待上傳歧義 | 查詢詞、library/ACL、版本 filter → 文件卡、頁碼、hash、authority/currentness gap | evidence analyst；deps=S01；`COMPLETE_WITH_GAPS/EVIDENCE_READY/NOT_APPLICABLE`；至少一個 page anchor，否則 block |
| `FP-S02R` 報表檢索 | 找到資料面候選且不只看報表名；本次以 B/H/I 搜尋後檢查 P/Q，命中 DM2024、ZZ0002/4/6 | 關鍵字、scope、workbook hash/sheet → candidate list、命中欄位、predicate effect、採用/保留理由 | workflow analyst；deps=S01；`COMPLETE_WITH_GAPS/EVIDENCE_READY/NOT_APPLICABLE`；未讀條件層不得進 S04 |
| `FP-S03` 版本與控制目標 | 防止舊檔或待上傳檔自動成現行依據；本次形成持續審查、監控/案件、名單掃描三類目標並保留效力未知 | S02D evidence cards、官方法規背景、user scope → control-objective refs、版本衝突、unsupported list | compliance reviewer+analyst；deps=S02D+S02R join；`COMPLETE_WITH_GAPS/PROPOSED_WITH_GAPS/NOT_APPLICABLE`；每一目標須有 anchor 或 `UNSUPPORTED` |
| `FP-S04` 欄位/join/範圍分析 | 驗證報表是否原樣適用及資料能否另作候選；本次 ZZ0002/4/6 可進候選，DM2024 原條件效果是排除個金 | S02R candidates、P/Q locators、S03 objectives → source/output lineage、grain/key gaps、三維適用性 | data analyst；deps=S03；`COMPLETE_WITH_GAPS/PROPOSED_WITH_GAPS/NOT_APPLICABLE`；不可把 as-is mismatch 說成底層資料不可重用 |
| `FP-S04I` 條件式業務釐清 | 先查描述/版本/規則/關聯報表，找不到且理由會改變 query 才問 owner；本次 DM2024 為 `AS_IS_SCOPE_MISMATCH / REUSE_UNDETERMINED / NEEDS_CLARIFICATION` | 原條件→效果、查證紀錄、hypotheses、逐題影響 → 去重 question records、owner/time、answer/diff 或 unresolved | business/control owner+data owner；deps=S04 when triggered；`NEEDS_CLARIFICATION/PROPOSED_WITH_GAPS/NOT_APPLICABLE`；不知道/沉默保留 gap，不能移除 filter 或產生 DM2024 適配 SQL |
| `FP-S05` 檢核計畫 | 合併文件與報表證據，先決定能查什麼；本次建立三個候選抽樣計畫，名單時效、申報時效及強制 KYC 逾期仍 unsupported | S03 objectives、S04 mappings、S04I decisions → check-plan items、support class、預期 grain、缺口/owner | audit designer；deps=S03+S04；若 S04I triggered，受影響 plan 須有 answer 或 explicit unresolved；`COMPLETE_WITH_GAPS/DRAFT_PLAN/NOT_APPLICABLE`；每項須 `SUPPORTED/UNBOUND/UNSUPPORTED` |
| `FP-S06` SQL 草稿 | 把可支持的計畫轉成可覆核 SELECT；本次產出 Q-01/02/03 三份草稿，不含 DM2024 適配稿 | check plan、observed aliases、editable date/scope、unbound ledger → exact SQL hash、parameters、lineage、`DRAFT_UNBOUND` | SQL author；deps=S05；`COMPLETE/DRAFT_UNBOUND/NOT_RUN`；不得加未觀察欄位或固定門檻 |
| `FP-S07` 靜態驗證 | 先排除語法/statement 類型錯誤；本次三稿均為單一 Select AST，僅 grammar/shape | exact draft、dialect/parser version → parse receipt、statement class、failure details | static validator；deps=S06；`COMPLETE/STATIC_VALIDATED/NOT_RUN`；PASS 仍須 S08，不能宣稱 semantic/compliance PASS |
| `FP-S08` 人工覆核與交接 | 綁定 scope/code/schema/grain/ACL 後才可能可跑；本次三稿原樣交接，所有 live bindings 未提供 | exact SQL+params+sources+receipts、review questions → before→after、review receipt、accept/reject、new version | data/compliance/security owners；deps=S07；`REVIEW_REQUIRED/HUMAN_REVIEW_PENDING/NOT_RUN`；本案終點仍是三份 `DRAFT_UNBOUND` |
| `FP-S09` 核准執行/回執 | 將執行與設計證據分開；本輪沒有 adapter、環境、權限或結果 | approved immutable draft、binds、environment、limits → protected result ref、row/error/timeout receipt | authorized operator；deps=approved S08；`BLOCKED/NOT_READY/NOT_RUN`；是 future capability/handoff boundary，不在本輪設計或實作 |
| `FP-S10` 回饋/重試/版本 | 防止修正覆蓋舊證據；本次沒有執行回饋，只定義行為 | cited step/version、feedback、reason → new attempt、diff、invalidated review、restart step | reviewer+artifact owner；deps=any cited prior artifact/receipt；`NOT_STARTED/NOT_CREATED/NOT_RUN`；從最早變更步驟重進，下游保持 `STALE` |

## 6. 三維適用性與釐清卡

每個報表候選必須分開顯示：

- `original_report_as_is`：原報表原樣是否符合本次 scope。
- `source_table_eligibility`：底層表/欄位是否可能在經 data owner 驗證後重用。
- `adaptation_candidate`：是否有足夠證據另建新計畫；不得因關鍵字命中自動成立。

DM2024 本案顯示原條件「排除個金」的效果，但不得猜測其業務原因。釐清卡要展示：原條件 → effect → 已查來源與 evidence-backed reason（目前無）→ hypotheses → 精準問題及每題對 scope/grain/rules 的影響 → owner/time/answer → 新 query-plan diff。問題以 `report ID + predicate identity + semantic dimension` 去重；相同 gap 共用一題但保留各 artifact 關聯。未回答或回答不知道時仍留在 S04I，不遮蔽其他三支草稿。

## 7. 權限、版本與失效規則

- ACL 與 masking 同時套用 inputs、outputs、預覽、匯出、feedback 與 execution receipt；缺 ACL context 時 fail closed。
- source hash/page/version 變更：相關 S02D/S02R evidence artifact 立即失效，須由該分支重取，兩分支 join 後的 S03+ 保持 stale；control objective 變更：S03+ stale；mapping/clarification 變更：S05+ stale；SQL/parameter 變更：S07+ stale；review 綁定項目任一變更：review receipt 失效。
- retry 只能 append 新 attempt；舊 evidence、SQL、review、receipt 仍可追溯但不得推進流程。
- duplicate content 可共用內容 identity，但不得合併 member/library provenance 或 ACL。

## 8. 可驗收行為

FP01–FP07 由本文件的步驟表、狀態、面板、ACL、accessibility 與 [實例走查](case-walkthrough.md) 具體化；新增 FP10 驗收 hybrid clarification：先找證據、hypothesis 明示、問題去重、可答不知道、依 owner 路由、未答不默認、逐題顯示下游影響。FP08 需由新 portable package 保留相對連結與 checksum，舊 package 不變；FP09 必須由獨立 Assurance 逐項驗收，producer 不自我接受。本設計不擴張為完整 J2–J6 或 production readiness。

## 9. 仍待 call-audit 團隊綁定

實際 app route、component library、身份/角色映射、ACL service、資料字典、live catalog/schema、driver parameter contract、執行 adapter、結果 retention 與 review SLA 均未知；它們是 implementation gaps，不得從本提案推定。
