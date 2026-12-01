# 個金 AML：從原始問題到三份 SQL 草稿的可見流程

案例顯示 ID `AML-PB-WALKTHROUGH-20261109-v0.1` 只是提議值，不是 production record。相關冷讀文件：[流程頁功能需求](../../architecture/flow-page/flow-page-requirements.md)、[Architecture 案例走查](../../architecture/flow-page/case-walkthrough.md)、[步驟契約](./step-contracts.md)、[SQL 草稿與來源對應](./sql-drafts.md)。

## 1. 本案實際輸入

- 原始案例問題：找出「個金／個人金融」洗錢防制相關規範，再利用既有資料庫表提出數支符合查核目的的 SQL 建議。
- 已確認目標：個金 AML；不再反問是否要查個金。
- 已核准讀取的五份原始輸入：`知識庫-法遵.zip`、`知識庫-電腦稽核.zip`、`TS0009-TS0009+輔助報表參數-BASE_20261008.xlsx`、`report_km.txt`、`CAIS交接包-2026-11-06.zip`。
- 使用者未提供：查詢日期區間、個金 segment/business-scope 值、風險／狀態碼字典、live catalog/schema、欄位型別與時區、key/grain、ACL/遮罩、data owner 決定、可執行環境或執行授權。
- 本次終點：三份 `DRAFT_UNBOUND` SELECT 草稿與一份實際 parser receipt；資料庫語意驗證、schema 驗證、人工核准、執行及結果均為 `NOT_RUN`。

## 2. 已釘選的來源

| Ref | 核准來源定位 | 完整 SHA-256 | 本案使用 anchor |
| --- | --- | --- | --- |
| `C006` | `知識庫-法遵.zip::知識庫/0630 AML上傳/個金/0105認識客戶(KYC)_115.06.03.pdf` | `ff32bc8a414f9da89a0c3c681b78534d8e506571b175bab0de670aa88de75791` | physical pp.44、73–75：個金 KYC／名單流程 |
| `C014` | `知識庫-法遵.zip::知識庫/0630 AML上傳/個金/0113洗錢防制作業115.07.06.pdf` | `f8b7601cd6fd806d0f0a61766a9c83bb629a491f847e0c1c9d64ec03e56d8776` | pp.26–29：疑似交易監控；pp.33–42：定期審查 |
| `C051` | `知識庫-法遵.zip::知識庫/0630 AML上傳/洗錢防制部/中國信託商業銀行全球名單掃描辦法-總行附錄 1150327.pdf` | `f8e978cbe81845072fc4d0447eea6962653c4fac6ab74222ebfc81e79f05546f` | pp.4–9：掃描時點／alert review；選定報表不足以做時效檢核 |
| `C054` | `知識庫-法遵.zip::知識庫/0630 AML上傳/洗錢防制部/中國信託商業銀行全球防制洗錢及打擊資恐客戶審查辦法 1150327.pdf` | `1b5750bcc2285e3c19cf5f3a23349b97f2fe7e8fb893e89669f2dc5b935ecf3d` | pp.17–19 §9/9.1/9.2：定期／事件觸發審查 |
| `WB-01` | `TS0009-TS0009+輔助報表參數-BASE_20261008.xlsx`；sheet `TS0009 輔助報表參數` | `49aec21be7e774ae27ca63a432beda336c61d0604402c6ed386f733372bff7ba` | rows 63、240、242、244 的 `A/B/H/I/P/Q` cells |

檔名日期是來源觀察值，不等於現行／生效版本。完整來源身分可由 [corpus inventory](../../architecture/source-review/corpus-inventory.md) 與 [member manifest](../team-handoff/member-manifest.jsonl) 冷讀核對。

## 3. DM2024：先查既有說明，再形成必要問題

- `B63/H63` 只寫「高風險客戶定期審查作業抽樣」；`I63` 說明高風險年度審查與久未往來戶事件觸發審查。
- P63 條件效果包含 `管理區分 <> '1_個金'`；因此原報表不可原樣套用個金，但這不等於底層表／欄位不可重用。
- P63 共 25 個 comments；唯一相關 comment 是 2026-07-23 更換「法金 RM 認養對照表」的變更註記。Q63 無 comment。現有說明沒有明示排除個金的理由，故理由=`UNSTATED`，不能由 LLM 補因果。
- 分類固定為 `AS_IS_SCOPE_MISMATCH / REUSE_UNDETERMINED / NEEDS_CLARIFICATION`。
- 去重問題 Q1：原排除個金的業務理由為何，且同一控制是否另有個金規則／報表？責任人是 business/control owner。Q2：P63 的底層表／joins 是否涵蓋個金，segment codes、keys、grain 與 exceptions 為何？責任人是 data owner。
- 回答必須記錄 `origin`（`user-intent/source-stated/owner-confirmed/model-hypothesis`）、report+predicate、業務 scope、source/schema/rule versions、responder role/identity reference、答案版本／時間、證據、允許變更範圍與下游影響；使用者回答不知道或未回覆都不算確認。只有同 report/predicate/versions/scope 的 `owner-confirmed` 答案可重用；版本或 scope 改變即失效，單次意圖／模型假設不得升成全域規則。不得自行移除 filter，也不產生 DM2024 適配 SQL。

## 4. 每一步看得到的輸入與輸出

| Step | 本次 input → output | 證據／驗證結果 | process · readiness · execution | 下一條件 |
| --- | --- | --- | --- | --- |
| `FP-S01` | 上述原始問題、五份核准來源、已確認個金目標、未提供日期等 → scope/非目標/attempt `v0.1` | SELECT-only、不得連 production、不得執行 | `COMPLETE · EVIDENCE_READY · NOT_APPLICABLE` | 核准來源與邊界未變才進 S02 |
| `FP-S02D` | 文件查詢、library/ACL、版本 filter → C006/C014/C051/C054 evidence cards | page/hash 可追溯；currentness 尚未裁定 | `COMPLETE_WITH_GAPS · EVIDENCE_READY · NOT_APPLICABLE` | 與 S02R 於 S03 合流 |
| `FP-S02R` | B/H/I 檢索結果 + P/Q 條件層 → DM2024、ZZ0002/4/6 來源候選 | 只把關鍵字當召回；逐一保留 row/cell/predicate effect | `COMPLETE_WITH_GAPS · EVIDENCE_READY · NOT_APPLICABLE` | 與 S02D 於 S03 合流 |
| `FP-S03` | 文件 cards、報表候選、個金 scope → 持續審查、監控／案件、名單掃描 objectives | 版本效力有 gap；不固定門檻／狀態碼 | `COMPLETE_WITH_GAPS · PROPOSED_WITH_GAPS · NOT_APPLICABLE` | 每一目標要有 anchor 或標 `UNSUPPORTED` |
| `FP-S04` | rows 63/240/242/244 → lineage、join、scope、grain/key gaps | ZZ0002/4/6 僅為「來源對應候選／可預覽」；DM2024 三維適用性分開 | `COMPLETE_WITH_GAPS · PROPOSED_WITH_GAPS · NOT_APPLICABLE` | DM 分支進 S04I；其他候選可獨立續行 |
| `FP-S04I` | DM2024 條件效果 + B/H/I/P/Q 說明與 comment scan → Q1/Q2 精準問題 | 原因 `UNSTATED`；coverage/reuse 未驗證 | `NEEDS_CLARIFICATION · PROPOSED_WITH_GAPS · NOT_APPLICABLE` | 取得 owner 答覆與 data-owner evidence；否則 DM 分支停留 |
| `FP-S05` | objectives + mappings + unresolved record → 三個獨立候選計畫、DM gap、unsupported list | ZZ 候選是 `DRAFT_UNBOUND_ALTERNATIVE_SET`，不代表放棄 DM2024 | `COMPLETE_WITH_GAPS · DRAFT_PLAN · NOT_APPLICABLE` | 只讓有來源欄位的候選進 SQL；缺口持續可見 |
| `FP-S06` | 三個候選計畫 + observed aliases + unbound scope/date → Q-01/02/03 | 三稿皆 SELECT-only；[實際草稿](./sql-drafts.md)；無固定政策門檻 | `COMPLETE · DRAFT_UNBOUND · NOT_RUN` | exact draft/version 交 S07 |
| `FP-S07` | exact drafts + `tsql` + SQLGlot `30.29.0` → 各一個 `Select` AST/query-only receipt | parser grammar/shape PASS；schema/semantic/ACL/performance/result 皆 `NOT_RUN` | `COMPLETE · STATIC_VALIDATED · NOT_RUN` | 必須交 S08 人工綁定 |
| `FP-S08` | SQL、parameters、sources、parser receipts → 預期 future review/handoff | live schema、codes、grain、ACL、approver receipt 均未提供 | `REVIEW_REQUIRED · HUMAN_REVIEW_PENDING · NOT_RUN` | owners 完成 before→after 綁定才可考慮執行 |
| `FP-S09` | 需 approved SQL/binds/environment/limits → 本案無 receipt/result | 未連線、未執行 | `BLOCKED · NOT_READY · NOT_RUN` | S08 未通過即不可啟用 |
| `FP-S10` | 需 feedback/receipt → 本案無 retry event | 只定義 append-only attempt、diff、stale propagation | `NOT_STARTED · NOT_CREATED · NOT_RUN` | 從最早變更步驟重進 |

## 5. 三份可預覽候選與明確界線

| Draft | 來源對應候選／用途 | 可編輯但未綁定 | 不足以證明 |
| --- | --- | --- | --- |
| `Q-01 / ZZ0002` | AML 客戶層關閉但仍有 active deposit 關係的設定／資料品質例外候選 | 關戶日期、個金 segment、live relation/status/grain/ACL | KYC 逾期、違規或客戶唯一列 |
| `Q-02 / ZZ0004` | 高風險／SAR 脈絡抽樣候選 | case 日期、個金 segment、risk code、keys/status/grain/ACL | SAR 已申報、申報及時或交易可疑 |
| `Q-03 / ZZ0006` | 警示設定前既有案件脈絡抽樣候選 | case 日期、個金 business scope、chronology/codes/grain/ACL | 處置正確、因果、時效違規 |

名單掃描時效、SAR 申報時效、強制 KYC 逾期維持 `UNSUPPORTED`，不產生 SQL。任何 source hash/page、mapping、S04I 答覆、SQL 或 parameter 改變，都必須建立新 attempt、顯示 before→after，並把受影響下游標成 `STALE` 後重驗。
