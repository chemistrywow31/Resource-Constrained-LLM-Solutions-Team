# 來源身分與快照稽核

- Engagement: `call-audit-kb-handoff-research`
- Status: `FROZEN_RESEARCH_ACCEPTED` (research-only; no J2–J6 or production-readiness claim)
- Safety: 只記雜湊、結構計數與 cell/line locator；不複製 SQL 或資料列值。

## 五個核准輸入

| 原始檔 | SHA-256 | 角色 | 身分結論 |
| --- | --- | --- | --- |
| `CAIS交接包-2026-11-06.zip` | `bb168da06ef3a002e2aef8f76f0b4678c1936726acfa129c965a1f9a99ceed40` | 停工歷史、決策與設計證據 | 131/131 listed members integrity match；semantic readiness 不成立 |
| `知識庫-法遵.zip` | `cd4c646ae919a7523a45f36b20cbdaf83301ccca947d8bace352fbdfb8d617bc` | 文件引用 KB corpus | 82 archive members、81 distinct byte hashes；格式與逐檔 locator 見 `source-review/**` |
| `知識庫-電腦稽核.zip` | `d65882580d7c7a91b2d7417b59ce28e52b3c44c591e33caf27f64d64ec3be06d` | 文件引用 KB corpus | 108 archive members、97 distinct byte hashes；格式與逐檔 locator 見 `source-review/**` |
| `report_km.txt` | `1421945273a2fd78178bc1f2cc8714bb287b3411ab626941be8c8d20fcf17175` | CAIS 說明／規則來源 | 與舊 scope 指認的說明檔完整 hash 相同，可延續 line locator |
| `TS0009-TS0009+輔助報表參數-BASE_20261008.xlsx` | `49aec21be7e774ae27ca63a432beda336c61d0604402c6ed386f733372bff7ba` | 本次 CAIS 結構來源候選 | 與舊 scope 的去識別工作簿不同，是新快照；舊 row-level 結論全部重驗 |

## CAIS 新舊來源比較

舊設計明確綁定：`CAIS交接包-2026-11-06.zip::files/plan-cais-evidence-v0.md` (`3d3ef27badc7b7f989815c604cf1f1390ad156ce8e55c128f25b17b5f684f24a`), L6–7，工作簿 SHA-256 `f3ba2fe0daaa94f1de2056ee2d03d31da013aba2190b0d20ba91298a8a349f96`，說明檔 SHA-256 `1421945273a2fd78178bc1f2cc8714bb287b3411ab626941be8c8d20fcf17175`。最後 scope 仍引用相同兩個身分：`...::files/plan-cais-scope-v0.4.4.md` (`0759f4f0…`), L31–33。

| 比較面 | 舊 scope snapshot | 本次供應檔 | 可否繼承 |
| --- | --- | --- | --- |
| 說明文字 | `142194...`、77 行 | 同完整 hash、77 行 | 可繼承逐行語意，但新 artifact 仍帶完整 hash |
| 工作簿 | `f3ba2...` | `49aec2...` | 不可宣稱同快照 |
| worksheet shape | 舊文件稱約 269 rows / 23 columns | `TS0009 輔助報表參數`, 270 physical rows including header / 23 columns；269 report rows | shape 相近只支持 schema lineage 假說，不支持 content identity |
| report code | 舊稱 269 unique | 本次 269 unique | 僅本次結構 observation |
| command presence | 舊稱 Base 269、Data 256、Criteria 224 | 本次同計數 | 僅本次計數；不能用來證明 byte/content equivalence |
| 疑截斷 | 舊稱 3 cells exactly 32767 並排除 | 本次相應 `P160/P220/P250` stored lengths 34941/33366/37349 | 舊快照的列級排除清單不得直接套用；「已確認／明定截斷者排除」原則仍保留，但須以本次證據重新綁定；也不能反向宣稱本次 cells 完整 |
| 過短 | 舊稱 2 筆不到 10 | 本次 `P261/P262` 各 2 stored characters | 要由本次規則重驗，不以舊 row exclusion 直接處理 |

## 本次工作簿的安全結構觀察

Durable locator: `TS0009-TS0009+輔助報表參數-BASE_20261008.xlsx` (`49aec21b…`) → sheet `TS0009 輔助報表參數`。

- Physical rows `270`（含 header）、columns `23`、unique `Report_Code` `269`。
- `Base_Command` 269 non-empty、`Data_Command` 256、`Criteria_Command` 224；Base+Data 合計 525 個程式區。Stored text total 1,833,740 characters。
- 957 cells 含 literal `_x000D_` escape。若只做一次 escape-to-CR 轉換，`P160/P220/P250` 長度變為 29793/27546/32753；這只證明 character representation 影響長度，不證明 Excel 儲存是否截斷或語意完整。
- 只做 token-presence profiling：Base 中 `QUALIFY` 3 rows、`SELECT UNIQUE` 9、`UNION` 135；Data 中 square-bracket identifier 58、`TOP` 1。來源 metadata 是 268 `TeraData` + 1 `TeraDataUTF8`。這支持「需要 per-unit dialect routing 與 parser failure state」，不證明 SQL 一定有效、也不證明實際執行引擎。
- 不執行任何 SQL；不把 SQL body、literal 或 report row 寫入 architecture artifacts。

## 說明檔的可繼承語意

Durable locator: `report_km.txt` (`1421945273a2fd78178bc1f2cc8714bb287b3411ab626941be8c8d20fcf17175`)。

- L1：Base + Data 共同構成一支報表的完整程式；`Criteria_Command` 描述主要時間篩選欄位。
- L2：`Report_Name + Use_Desc + Criteria_Desc` 共同表達真正名稱與用途。
- L23–35：七項 OUTPUT 與 table 整理構想。
- L38、L76–77：key、join key、grain 尚未定義，屬下一階段。
- L41–74：分類／正規化／rule-engine 候選；來源本身已說部分分類僅供參考，因此必須以 rule version + evidence state 表示，不可冒充資料字典真值。

重要區分：`Criteria_Desc` 是目的／條件描述；`Criteria_Command` 是來源欄位並可能含 executable syntax。前者應進報表用途與查詢索引；後者是否進 SQL 解析範圍是待產品決策，不能因舊 CAIS-B 暫不解析就永久排除。在它仍 deferred 時，不得從 `Criteria_Command` 或 placeholder 推導主要時間欄位；只有獨立、已核准的描述型 metadata 明寫時才可呈現，否則是 unknown。

## 對後續研究的約束

1. 以 `49aec21b…` 建立新 snapshot identity；任何 parse/coverage/evaluation 結果不得沿用 `f3ba2fe0…` 的 row ID、列級排除清單或 truncation 狀態。「排除已確認／指定截斷輸入」仍是保留原則，current cells 要重新取得證據與 owner 判定。
2. source ledger 同時記 physical member、content hash、logical document/version；檔名或 shape 相同都不等於同內容。相同 content hash 只允許去重處理，不合併 member/library provenance 或 ACL；搜尋結果不得洩漏使用者無權看到的 duplicate location。
3. parser 先保留原 cell locator、raw hash、dialect hint、extractor/parser version、parse status；parse success 只表示工具接受，不表示 SQL 正確。
4. 超長、escape-heavy、短內容、empty program section、mixed-dialect token 與 parse disagreement 都進 review strata；不要盲目排除。
5. `report_km.txt` 可作說明規則來源，但其分類通則中的 uncertainty 也必須保留。

## 文件 corpus 身分摘要

[來源清冊](source-review/corpus-inventory.md) 已逐一對帳 190 個 archive members，得到 178 個 distinct byte hashes 與 12 組 exact duplicate pairs。這只支援 content-level 抽取去重，不代表 178 份 semantic documents，也不決定 currentness。每個 duplicate occurrence 的 ZIP/member provenance、library role 與 ACL 都保留；任何共同 index 不得把可見性聯集化。

[抽取覆蓋](source-review/extraction-coverage.md) 顯示所有 128 PDF、17 OOXML Word、27 DOC、9 TXT、9 XLSX 都有靜態 extraction/structure result，沒有 whole-file empty；但 sparse/image-dense PDF pages、legacy DOC layout、Word media/table layout 與 XLSX rendering 尚未完整視覺驗證。[來源角色](source-review/source-role-findings.md) 依代表性標題、目錄與正文把內規、外規／框架、查核重點／缺失、計畫／草稿、表單／調閱、control/curation sources 分開；role suggestion 不是效力或 currentness 裁定。

Research-only independent acceptance: [research-acceptance.md](../assurance/research-acceptance.md) — `PASS`; operational status remains `NOT_RUN / INELIGIBLE / DEFERRED_NO_GO`.
