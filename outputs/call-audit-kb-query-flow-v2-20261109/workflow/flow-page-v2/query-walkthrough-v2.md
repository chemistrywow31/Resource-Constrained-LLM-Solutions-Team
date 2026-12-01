# 個金 AML：從文件、既有表到三份 SQL 建議的實際查詢走查

本頁直接回答原始案例：「找出個金／個人金融的洗錢防制規範，再利用既有資料庫表提出數支 SQL 建議。」這是 2026-11-09 已核准來源上的研究示範，不是已上線知識庫、live schema、SQL 執行或法遵認證。

## 先分清兩條生命週期

| 生命週期 | 共用步驟 | 誰需要回答 | 本案狀態 |
| --- | --- | --- | --- |
| 知識匯入／維護 | `I01` 登記 → `I02` 抽取 → `I03` 語意草稿／gaps → `I04` owner 訪談驗證 → `I05` 權限／版本審核 → `I06` 發布 | business/data/content/security owners | 未執行；DM2024 排除個金原因留在維護待辦 |
| 知識查詢 | `Q01` 本次需求 → `Q02` published policy → `Q03` published report/data → `Q04` version/control-data match → `Q05` plan → `Q06` draft → `Q07` static validation → `Q08` answer | 只在必要時向本次使用者確認意圖、日期、輸出格式 | 本頁完成研究示範；不做 owner 訪談、不等待維護完成 |

正常運作時，查詢流程讀取已發布且有版本、ACL、語意與 owner 驗證的知識。**本案尚無可證明已發布的 semantic records**，因此以下每一步都明標「來源觀察」與 `UNBOUND` 缺口，不假裝已完成匯入。

知識缺口只建立邏輯上的維護／curation item，回到匯入生命週期；它只阻擋依賴該缺口的 SQL adaptation。查詢不在畫面內訪談 owner，也不因 DM2024 缺口而擋住其餘三個可預覽候選。

## Q01 — 本次需求

**實際輸入**

- 已確認意圖：查個金 AML，不再詢問是否要查個金。
- 已核准來源：`知識庫-法遵.zip`、`知識庫-電腦稽核.zip`、工作簿、`report_km.txt`、CAIS 交接包。
- 要求輸出：相關規範、可對應的既有表／欄位、數支 SELECT-only SQL 建議。
- 未提供：日期區間、個金 segment/business-scope 值、risk/status codes、live schema、ACL 與執行環境。

**實際輸出**

- Query intent：`個金 AML 文件 → 資料對應 → 3 份 SQL 建議`。
- 日期維持 `UNBOUND`，以 `@*_from/@*_to` 顯示；若真正執行前仍需要日期，才向本次使用者詢問。
- 邊界：不執行 SQL、不固定政策門檻、不把候選結果當違規判定。

## Q02 — 讀取 published policy

**實際輸入**：個金、AML、KYC、持續／定期審查、疑似交易監控等查詢概念，以及已核准法遵 library。正常模式讀 published policy；本 research demo 因無已發布 semantic record，直接使用下列 pinned source evidence 並標 gap。

**實際輸出**

| Ref | 來源與版本定位 | 本案取用 anchor | 可支持的查核方向 |
| --- | --- | --- | --- |
| `C014` | `知識庫-法遵.zip::知識庫/0630 AML上傳/個金/0113洗錢防制作業115.07.06.pdf`；SHA-256 `f8b7601cd6fd806d0f0a61766a9c83bb629a491f847e0c1c9d64ec03e56d8776` | physical pp.26–29、33–42 | 疑似交易監控、定期審查的高階控制目的 |
| `C054` | `知識庫-法遵.zip::知識庫/0630 AML上傳/洗錢防制部/中國信託商業銀行全球防制洗錢及打擊資恐客戶審查辦法 1150327.pdf`；SHA-256 `1b5750bcc2285e3c19cf5f3a23349b97f2fe7e8fb893e89669f2dc5b935ecf3d` | physical pp.17–19 §9/9.1/9.2 | 持續、定期及事件觸發的客戶審查方向 |

這些 anchor 支持「應有審查／監控」的方向，不證明某支報表已完整實作規範。檔名日期也不等於已確認現行版本；currentness 是可見 gap。

## Q03 — 讀取 published report/data semantics

**實際輸入**：正常模式讀 published report/data semantics；本 demo 沒有這類已發布紀錄，改用工作簿 `TS0009-TS0009+輔助報表參數-BASE_20261008.xlsx`，sheet `TS0009 輔助報表參數`，SHA-256 `49aec21be7e774ae27ca63a432beda336c61d0604402c6ed386f733372bff7ba` 作來源觀察。

**實際輸出：來源實體與報表輸出關係分層顯示**

| 報表／定位 | P 欄觀察到的 physical sources / joins | Q 欄觀察到的 output relation | 本案可用輸出語意 |
| --- | --- | --- | --- |
| `ZZ0002`, row 240；`A/B/H/I/P/Q240` | `vp_aml_mcif.NV_AML_TW_CUSTOMER b` INNER JOIN `vp_bns_mcif.bns_deposit a` on `customer_id`；另有卡片、客戶、關係、分行來源 | `ZZ0002` | 個金 segment 衍生 alias、AML 客戶、存款帳號、開／關戶日、風險、久未 KYC alias、下次審查日、兩系統更新日 |
| `ZZ0004`, row 242；`A/B/H/I/P/Q242` | AML customer 與 `AML_TW_SAR_Case` 的衍生集合，以 `customer_id + country_code` LEFT JOIN；另有分行快照 | `ZZ0004` | 客戶群、風險等級、SAR 次數／編號／狀態 label／建立日、可疑期間、最近／下次審查日 |
| `ZZ0006`, row 244；`A/B/H/I/P/Q244` | `AML_TW_SAR_Case`、scenario info、deposit、stop transaction、illegal report；包含 case/reference/customer/account/date-window joins | `ZZ0006` | 事業區分、SAR 日期／狀態、表徵預測日、最早事故設定日、事故前表徵次數、警示代碼與帳戶數 |

**`ZZ0002/ZZ0004/ZZ0006` 只是來源 Q 欄出現的 logical output relations，不是已確認存在的 live physical tables。** P 欄的 `NV_AML_TW_CUSTOMER`、deposit、SAR 等名稱只保留為「現有資料表」lineage 證據，也未經 live catalog 驗證。physical table、derived set、output relation 不可在畫面上混成同一層。

另找到 `DM2024` row 63：名稱／用途是高風險定期審查，但 P63 原條件排除個金。排除理由未在 B/H/I/P/Q 說明中明示；這是匯入維護缺口，不在本次 query 內訪談。它只阻擋 DM2024 適配稿，不阻擋以下三個獨立候選。

## Q04 — Version/control-data match（無訪談）

**實際輸入**：Q02 的 policy anchors/版本 gaps + Q03 的 report/table/field evidence。

**實際輸出**

| Mapping | 控制／查核方向 | 報表證據 | 對應欄位 | 證據界線 |
| --- | --- | --- | --- | --- |
| `M-01` | 持續審查中的設定／關係例外候選 | `ZZ0002` | AML status、deposit account/status、close/open dates、next review、dormant alias | 不是 KYC 逾期或違規證明 |
| `M-02` | 高風險／SAR 脈絡抽樣 | `ZZ0004` | risk、SAR count/reference/status/create/start/end、review dates | SAR case 不等於已申報或及時 |
| `M-03` | 警示設定前已有案件／表徵的抽樣 | `ZZ0006` | indicator date、SAR date/status、earliest stop date、counts | 不證明因果、處置正確或違規 |

`DM2024` adaptation 記為 curation maintenance gap；Q04 不訪談 owner、不等待答案。`name-screening timeliness`、`SAR filing timeliness`、`mandatory KYC overdue` 因缺必要 semantics／日期／申報資料而標 `UNSUPPORTED`。

## Q05 — Check plan

**實際輸入**：M-01～M-03、目前未綁定參數、unsupported list。

**實際輸出**

| Plan | 母體／預期結果 | 參數 | grain／null 注意事項 |
| --- | --- | --- | --- |
| `QP-01` | 個金範圍內，AML 客戶層關閉但仍有 active deposit 關係的候選清單 | segment、關戶日起訖 | 一客戶可多帳戶／卡片／關係；日期 null 另作資料品質檢查 |
| `QP-02` | 個金範圍內，高風險且落在指定 SAR 建立期間的候選 | segment、risk code、case 起訖 | customer-to-case 可能一對多；status label 不作申報結論 |
| `QP-03` | 個金事業範圍內，警示設定前案件脈絡候選 | business scope、SAR 起訖 | case/scenario/account/event joins 可能展開；不先用 `DISTINCT` 隱藏 grain 問題 |

## Q06 — DRAFT SQL

**實際輸入**：三個 check plans、工作簿 observed aliases、命名但未綁定的參數。

**實際輸出**：三份 `DRAFT_UNBOUND`、SELECT-only 草稿。以下完整顯示 Q-01；內容與前版草稿完全相同。

```sql
SELECT
  [AML客戶ID], [存款帳號], [帳號開戶日], [AML關戶日期],
  [AML客戶層狀態], [AML客戶風險等級], [久未KYC], [下次審查日],
  [AML RMS資料更新日], [BANCS RMS資料更新日]
FROM [ZZ0002]
WHERE [RB-個金 CB-法金 CCR-卡戶] = @personal_banking_segment
  AND [AML關戶日期] >= @closed_from
  AND [AML關戶日期] < @closed_to
ORDER BY [AML關戶日期], [AML客戶ID], [存款帳號];
```

- Q-02 完整且未變更的 SQL：見 [前版 SQL drafts](../flow-page/sql-drafts.md) 的「Q-02 — High-risk/SAR case review candidates」。
- Q-03 完整且未變更的 SQL：見 [前版 SQL drafts](../flow-page/sql-drafts.md) 的「Q-03 — Suspected-case evidence before warning/derived-control setting」。
- 三稿的完整 parameter/release-blocker ledger：亦見 [前版 SQL drafts](../flow-page/sql-drafts.md)。

## Q07 — Static validation

**實際輸入**：Q-01／02／03 exact drafts、dialect `tsql`、SQLGlot `30.29.0`。

**實際輸出**

| Draft | 已完成 validator result | 未完成 |
| --- | --- | --- |
| Q-01 | 一個 `Select` AST；query-only | schema、types、binds、semantics、ACL、performance、execution |
| Q-02 | 一個 `Select` AST；query-only | 同上 |
| Q-03 | 一個 `Select` AST；query-only | 同上 |

Parser PASS 只代表 grammar/shape；不是 SQL 有效性、資料正確性、法遵符合或執行成功。資料庫執行維持 `NOT_RUN`。

## Q08 — Answer + curation gap 回送（不等待）

### 建議 1：AML 關閉但存款關係仍 active 的例外候選

- 為什麼建議：能把持續審查方向轉成可人工覆核的設定／資料品質候選。
- 來源：C054 pp.17–19；工作簿 `ZZ0002` row 240；physical AML customer + deposit join；output relation `ZZ0002`。
- 結果代表：在指定關戶日期與個金 segment 下，列出報表既有例外候選。
- SQL 來源：本頁 Q06 完整 Q-01。
- 限制：不等於 KYC 逾期、違規或應關戶；segment、status、schema、grain、ACL 均未綁定。

### 建議 2：高風險／SAR 脈絡抽樣候選

- 為什麼建議：對應交易監控與高風險客戶審查的人工抽樣入口。
- 來源：C014 pp.26–29、33–42；`ZZ0004` row 242；AML customer + SAR case 衍生 join；output relation `ZZ0004`。
- 結果代表：在指定 case 建立期間、個金 segment 與 risk code 下的報表候選。
- SQL 來源：[前版 SQL drafts](../flow-page/sql-drafts.md) 的 Q-02 段落。
- 限制：SAR status/case 不證明申報、及時或交易可疑；keys、one-to-many、codes 與 ACL 未驗證。

### 建議 3：警示設定前既有案件／表徵候選

- 為什麼建議：提供「案件／表徵日期」與「後續警示設定」的人工時間序列覆核入口。
- 來源：C014 監控方向；`ZZ0006` row 244；SAR/scenario/deposit/stop transaction/illegal-report sources；output relation `ZZ0006`。
- 結果代表：指定個金事業範圍與 SAR 日期內，報表已建立的前後事件脈絡候選。
- SQL 來源：[前版 SQL drafts](../flow-page/sql-drafts.md) 的 Q-03 段落。
- 限制：不證明因果、處置正確或違規；chronology、codes、grain/dedup、schema 與 ACL 未驗證。

## 最終可交付狀態

- 查詢輸出：三張建議卡 + 三份原樣 `DRAFT_UNBOUND` SQL + 工作簿／文件來源定位 + gap list。
- 維護輸出：DM2024 排除個金原因與 source-table reuse 語意進 curation queue；查詢不等待訪談。
- 可預覽：`YES`。可直接執行：`NO`。Schema/semantic/human review：`NOT_RUN`。Database execution：`NOT_RUN`。
- 未來發布知識若補齊 owner-confirmed semantics，需以新版本 supersede；本 research demo 與前版文件保持 immutable history，不靜默改寫。
