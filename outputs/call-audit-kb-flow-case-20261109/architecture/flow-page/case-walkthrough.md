# 個金 AML：文件到三份 SQL 建議的逐步走查

- 狀態：`PRODUCER_FROZEN_PENDING_INDEPENDENT_REVIEW`（worked design case；不是法遵、執行或 production verdict）。
- 案例：`AML-PB-WALKTHROUGH-20261109-v0.1`（提議顯示 ID，不是 production record）。
- 終點：三份 `DRAFT_UNBOUND` 交接；`execution_state=NOT_RUN`。本案不證明違規、KYC 逾期、SAR 已申報或申報及時。
- 技術細節由 Workflow owner 保存於 [step contracts](../../workflow/flow-page/step-contracts.md)、[worked trace](../../workflow/flow-page/worked-case-trace.md) 與 [SQL drafts](../../workflow/flow-page/sql-drafts.md)。

## 1. 來源證據卡

| Ref | Durable source locator / SHA-256 | 本案 bounded anchor | 版本狀態 |
| --- | --- | --- | --- |
| C006 | `知識庫-法遵.zip::知識庫/0630 AML上傳/個金/0105認識客戶(KYC)_115.06.03.pdf` / `ff32bc8a414f9da89a0c3c681b78534d8e506571b175bab0de670aa88de75791` | physical pp.14、44、69–71、73–75：個金 KYC/檢核流程 | 同題名舊版存在；檔名日期不等於 currentness |
| C014 | `知識庫-法遵.zip::知識庫/0630 AML上傳/個金/0113洗錢防制作業115.07.06.pdf` / `f8b7601cd6fd806d0f0a61766a9c83bb629a491f847e0c1c9d64ec03e56d8776` | pp.26–29 監控/查詢；pp.33–42 定期審查；pp.53–73 分行作業 | 文件宣告 115.07.06；C002/C013 亦存在，currentness 未由 owner reconcile |
| C051 | `知識庫-法遵.zip::知識庫/0630 AML上傳/洗錢防制部/中國信託商業銀行全球名單掃描辦法-總行附錄 1150327.pdf` / `f8e978cbe81845072fc4d0447eea6962653c4fac6ab74222ebfc81e79f05546f` | pp.4–9：掃描時點、覆核、追蹤與警示 | 本次 workbook 未找到足以支持時效檢核的 mapping |
| C054 | `知識庫-法遵.zip::知識庫/0630 AML上傳/洗錢防制部/中國信託商業銀行全球防制洗錢及打擊資恐客戶審查辦法 1150327.pdf` / `1b5750bcc2285e3c19cf5f3a23349b97f2fe7e8fb893e89669f2dc5b935ecf3d` | pp.17–18 §9/9.1/9.2：持續、定期及事件觸發審查 | v9.0/2026-04，仍須 owner 裁定 effective/current |
| C055 | `知識庫-法遵.zip::知識庫/0630 AML上傳/洗錢防制部/中國信託商業銀行全球防制洗錢及打擊資恐客戶審查辦法-總行附錄 1150327.pdf` / `95ea232b5b0ae4be87dc80f274d69834d1b5bf9e55a2d2cf64e6d12d0319ff60` | pp.42–47：持續、定期及事件觸發審查 | v14.0/2026-04；不得只依檔名推定 current |
| C069 | `知識庫-法遵.zip::知識庫/20260930 AML待上傳/中國信託商業銀行全球防制洗錢及打擊資恐客戶審查辦法-總行附錄 1150801.pdf` / `6448e73a0997822cd8aaaa06ef954ef6b661ab5b84dccbd1d1eef3b644725ab8` | p.4 顯示 v15.0/2026-08；本案只用於版本歧義，不作控制正文 anchor | `blocked_pending_publication_currentness`；不可自動取代 C055 |
| WB-01 | `TS0009-TS0009+輔助報表參數-BASE_20261008.xlsx` / `49aec21be7e774ae27ca63a432beda336c61d0604402c6ed386f733372bff7ba` | sheet `TS0009 輔助報表參數` rows 63、240、242、244；A/B/H/I/P/Q cells | structural evidence，不是 live schema 或實際資料 |

完整 source/member 身分見 [corpus inventory](../source-review/corpus-inventory.md) 與 frozen [member manifest](../../workflow/team-handoff/member-manifest.jsonl)。官方背景只採 [全國法規資料庫](https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=G0380252)／[金管會](https://law.fsc.gov.tw/LawContent.aspx?id=GL002155)同一《金融機構防制洗錢辦法》（2026-11-09 查得修正日 110-12-14）第 5、9 條作持續審查與監控背景；第 15 條涉及申報，但本案沒有 submission/approval/business-calendar 證據，不能做時效檢核。

## 2. 實際檢索與採用理由

### 文件分支 `FP-S02D`

- 條件：已核准法遵 library、個金與洗錢防制部路徑；主題 `個金 + (KYC/洗錢防制/客戶審查/名單掃描)`；保留 source role、hash、physical page 與 currentness。
- 採用 C006/C014 作個金作業 anchor，C054/C055 作持續審查 anchor，C051 作名單掃描 anchor。
- C069 只列版本候選：來源路徑是「待上傳」，所以 `blocked_pending_publication_currentness`；不得因日期較新就成 effective。

### 報表分支 `FP-S02R`

- 條件：先查 `Report_Name + Use_Desc + Criteria_Desc`（B/H/I），再檢查 `Base_Command/Data_Command`（P/Q）的 scope、source lineage、output aliases；未用檔名或關鍵字直接宣告適用。
- `DM2024` row 63：名稱/用途命中高風險定期審查，但 P63 條件效果排除個金；分類為 `AS_IS_SCOPE_MISMATCH / REUSE_UNDETERMINED / NEEDS_CLARIFICATION`，不是「資料不可用」或永久 rejected。
- `ZZ0002` row 240：採為「AML 客戶層關閉但仍有 active deposit 關係」設定／資料品質例外候選；不能改稱 KYC 逾期或違規。
- `ZZ0004` row 242：採為高風險／SAR 脈絡抽樣候選；不能證明 SAR 已申報、申報及時或交易可疑。
- `ZZ0006` row 244：採為警示／衍生註記前既有疑似案件脈絡的抽樣候選；不能證明處置正確、因果或違規。

## 3. DM2024 的條件式釐清

| 顯示欄 | 本案內容 |
| --- | --- |
| 原條件 → effect | P63 的 scope predicate 使個金不進入原報表結果；原 SQL 不可原樣套用本案 |
| evidence-backed reason | `UNKNOWN`；目前沒有 owner 說明為何排除 |
| hypotheses | 可能是母體/權責分流或另有個金流程；僅供形成問題，不可當事實 |
| 先查再問 | 先查 row 63 `Use_Desc/Criteria_Desc`、報表版本、規則來源與關聯報表；目前只足以證明排除效果，未找到理由證據 |
| 去重精準問題 | Q1 原排除個金的業務理由是什麼，且同一控制是否另有個金規則/報表？Q2 P63 的 source tables/joins 是否涵蓋個金，代碼、key、grain 與例外為何？同一 predicate/semantic gap 不重複發問 |
| 每題影響 | Q1 決定控制目的與 query scope；Q2 決定資料能否重用及 join/grain。兩者未解前只能保留 lineage 候選，不可產生適配 SQL |
| owner / answer | Q1 → business/control owner；Q2 → data owner；`UNRESOLVED`。一般使用者可答不知道，系統路由 owner，不把未回覆當確認 |
| 下游行為 | 不產生 DM2024 適配 SQL；不阻擋 ZZ0002/4/6 三個獨立計畫；未來答案建立新 attempt 並使相關 S05+ artifacts stale |

本案沒有 owner-verified answer，因此不建立可重用業務語意紀錄；「使用者要查個金 AML」只確認本次 case scope，不能反推 DM2024 的長期業務規則。

## 4. 逐步可見 trace

| Step | 本次 input → output | 採用／阻擋理由 | process · readiness · execution |
| --- | --- | --- | --- |
| S01 | 使用者問題、五份來源核准 → 個金 AML worked scope | 排除 production access、執行與法遵認證 | `COMPLETE · EVIDENCE_READY · NOT_APPLICABLE` |
| S02D | 查詢條件、ACL、版本 filter → 5 組文件 evidence cards + C069 歧義 | page anchors 可引用；currentness 尚未裁定 | `COMPLETE_WITH_GAPS · EVIDENCE_READY · NOT_APPLICABLE` |
| S02R | B/H/I keyword hits + P/Q scope check → DM2024/ZZ0002/4/6 candidates | 關鍵字只召回；條件層決定 as-is scope | `COMPLETE_WITH_GAPS · EVIDENCE_READY · NOT_APPLICABLE` |
| S03 | 文件 cards、官方背景、個金 scope → 持續審查、監控/案件、名單掃描 objectives | 僅建立 proposed control binding，不把內規版本當 current | `COMPLETE_WITH_GAPS · PROPOSED_WITH_GAPS · NOT_APPLICABLE` |
| S04 | workbook rows/cells → lineage/mapping/gap records | ZZ0002/4/6 可作候選；DM2024 三維適用性分開 | `COMPLETE_WITH_GAPS · PROPOSED_WITH_GAPS · NOT_APPLICABLE` |
| S04I | DM2024 condition effect + 描述/版本/規則查證紀錄 → 兩個去重 targeted questions | 目前無理由/涵蓋證據；不知道或未回覆保留 gap，LLM 不移除 filter | `NEEDS_CLARIFICATION · PROPOSED_WITH_GAPS · NOT_APPLICABLE` |
| S05 | objectives + mappings + unresolved record → QP-01/02/03；名單/申報/KYC 時效列 unsupported | 每項均標 support class、grain gap 與 owner | `COMPLETE_WITH_GAPS · DRAFT_PLAN · NOT_APPLICABLE` |
| S06 | QP-01/02/03 + observed aliases + unbound scope/date → Q-01/02/03 | exact SQL 在 Workflow；三稿皆 SELECT-only、沒有固定政策門檻 | `COMPLETE · DRAFT_UNBOUND · NOT_RUN` |
| S07 | exact drafts + `tsql` + SQLGlot 30.29.0 → 各一個 Select AST/query-only receipt | grammar PASS 不等於 schema/semantic/ACL/performance PASS | `COMPLETE · STATIC_VALIDATED · NOT_RUN` |
| S08 | SQL+parameters+source versions+receipts → human handoff package | live schema、code、grain、ACL、approver receipt 全未綁定 | `REVIEW_REQUIRED · HUMAN_REVIEW_PENDING · NOT_RUN` |
| S09 | 需 approved binds/environment/limits → 本案無 receipt/result | execution adapter 與權限不在本輪 | `BLOCKED · NOT_READY · NOT_RUN` |
| S10 | 需 feedback/receipt → 本案無 retry event | 只定義新 attempt、diff 與 stale propagation | `NOT_STARTED · NOT_CREATED · NOT_RUN` |

## 5. 三份交接與不支援項

| Draft | 查核用途 | 可編輯選項 | 必須由人綁定 |
| --- | --- | --- | --- |
| Q-01 / ZZ0002 | 設定／資料品質例外候選 | 關戶日期範圍、個金 segment | live relation、segment/status semantics、grain/null、ACL；不得解讀為 KYC 逾期 |
| Q-02 / ZZ0004 | 高風險/SAR 脈絡抽樣 | case 日期範圍、個金 segment、risk code | case/customer key、SAR/status semantics、是否一對多、ACL；不得解讀為申報證明 |
| Q-03 / ZZ0006 | 警示設定前案件脈絡抽樣 | case 日期範圍、個金 business scope | event chronology、codes、grain/dedup、ACL；不得解讀為因果/違規 |

`name-screening timeliness`、`SAR filing timeliness`、`mandatory KYC overdue` 在本案維持 `UNSUPPORTED`；因缺少對應 report mapping、submission/approval/business calendar 或具權威的 lateness semantics，不產生 SQL。若任一日期/scope、source version、mapping、SQL 或 parameter 改變，頁面需以 before→after 新增 attempt，撤銷既有 review，並從最早受影響步驟重驗。
