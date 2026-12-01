# CAIS SQL 靜態解析可行性研究

- Stable task: `call-audit-kb-handoff-research/design-evidence-workflow`
- State: `PRODUCER_FROZEN_RESEARCH_PROBE_2026-11-06`
- Scope: source-grounded parser research only; no J2 freeze, production implementation, SQL execution, database access, semantic correctness or release claim.

## 結論

本來源可進行「有界、逐格、可追溯」的靜態結構解析研究，但不能直接把 Excel 字串交給 parser，也不能把 AST 產生視為語意正確。525 個程式區均已對帳；每次結果綁定來源雜湊、格位、transform、dialect 與 parser 版本。逐格 ledger 不保存 SQL、常數、報表代碼或錯誤訊息。

目前證據支持兩個研究假設：Base 先以 Teradata fixture 驗證；Data 先以 T-SQL fixture 驗證。這不是 production dialect 選定。尤其 SQLGlot 是寬鬆 parser，即使回傳 `Select`／`Union`，仍可能對來源方言或業務語意作出錯誤解讀。

## 實測身分與範圍

| 項目 | 實測值 |
| --- | --- |
| 來源 SHA-256 | `49aec21be7e774ae27ca63a432beda336c61d0604402c6ed386f733372bff7ba` |
| 工作表 | `TS0009 輔助報表參數` |
| 工作項 | Base 269、Data 256，共 525 |
| 嘗試數 | 1,562：Base × 2 transforms × 1 dialect；Data × 2 transforms × 2 dialects |
| 執行環境 | Python 3.13.14、openpyxl 3.1.5、SQLGlot 30.29.0 |
| transform | `raw`；`diagnostic_normalized` (`cais-diagnostic-normalization-v0.1`) |
| 保存內容 | 格位、分類、AST root type、版本與聚合；不保存 SQL body／literal／error excerpt |

`diagnostic_normalized` 只把字面 `_x000D_` 換行、移除兩種 union 控制 tag，並把其他 `<@...>` token 換成中性 identifier。它不是完整 OOXML decoder；`_x005F_` 等 escaped underscore、其他 `_xHHHH_`、原字串與正規化字串的 offset mapping 都尚未解決。

## 結果矩陣

| 區域／假設方言 | Raw | Diagnostic normalized |
| --- | --- | --- |
| Base／Teradata | query AST 2；parse error 265；short exclusion 2 | query AST 240；parse error 27；short exclusion 2 |
| Data／T-SQL | query AST 93；parse error 163 | query AST 256；parse error 0 |
| Data／Teradata | query AST 87；parse error 169 | query AST 213；parse error 43 |

AST root type 只有 `Select` 與 `Union`；本輪沒有 generic `Command` fallback 被誤列為 query success。兩個 short exclusion 是 `P261`、`P262`；現有內容各不足 10 字元，沒有核准補值，因此不猜測、不解析、不繼承舊快照結論。

正規化前後的逐格轉移亦已對帳：Base 有 238 格由 parse error 變成 query AST、27 格仍失敗、2 格原先與轉換後皆為 query AST、2 格維持 short exclusion；Data/T-SQL 有 163 格由 error 變成 query AST、93 格兩版皆為 query AST；Data/Teradata 有 126 格改善、43 格仍失敗、87 格兩版皆為 query AST。

Data 在 diagnostic transform 後，T-SQL 256/256 回 query AST；同一批用 Teradata 僅 213/256。這只支持「T-SQL 是較值得先做 fixture 的 dialect 假設」。Parser 可能寬鬆接受錯誤方言，因此 256/256 不能當結構抽取正確率，更不能當 SQL 可執行率。

## 逐格分類與重播

- `sql-parse-ledger.jsonl`: 1,562 筆逐格／transform／dialect 結果。只允許固定 12 欄，沒有 source body 或 parser message。
- `sql-parse-summary.json`: 工作項、結果矩陣、normalization transitions、dialect pairs、AST/error class 聚合與版本身分。
- `sql_probe.py`: 先驗證來源 hash、工作表與 525 計數，再產出 ledger/summary；不建立連線、不呼叫 SQL engine。
- 同一 source、script 與 dependency 版本重跑後，ledger 與 summary 逐 byte 相同；ledger SHA-256 為 `e13bbff0063826af561ff83d6dca5410eab1eae6484b59cc50c5420b536c7ac2`。

## 後續實作前必驗

1. 定義真正的 source-string decoder 與可逆 offset map；用 synthetic fixture 覆蓋 CR escape、escaped underscore、其他 OOXML escape、placeholder 位於 identifier／predicate／control tag 的情況。
2. 從每個 parser 狀態與語法類別抽 version-pinned fixture，由人工標出預期 table、column、alias、join syntax、parameter 與 source span。測量 exact match、漏抽、誤抽及無法定位，不能只看 parse rate。
3. 對 Base 的 27 個失敗格、Data/Teradata 的 43 個失敗格和兩個 short exclusion 建立明確 terminal state；不可默默改用 regex 後宣稱成功。Regex 只能產生 `candidate`，仍需 source-span validator。
4. AST 只允許閉合的 query 類型；generic command、非 query、mixed statements、empty、parse/token error、parser runtime error、unsupported dialect 和 short source 必須分開。未核准的 statement 類型 fail closed。
5. 對 query AST 做語意 fixture：source code order、`SELECT *` resolution、CTE／derived table、temp/output relation、correlated subquery、UNION、alias scope/shadowing、多層 join、quoted identifier、dialect-specific function 和 parameterized identifier。Join syntax 仍是 observed syntax，不得升格為 key 或 cardinality。
6. 結構輸出必須保留 source snapshot、sheet/cell、原始與轉換後 span、transform/parser/dialect 版本、validator 結果及 content-free digest。任何版本變更要產生新 run，不能覆寫舊 evidence。
7. Full SQL、常數與 Criteria 欄位是否能進結構庫仍是 `DI-06`；本研究沒有改變「不存資料列值」或敏感資訊政策。

## 可行性界線

本輪證明的是：這 525 個程式區能被穩定切成有界 work items，並以 content-free 結果 ledger 重跑。它沒有證明 parser extraction accuracy、SQL validity、來源完整性、資料 lineage、模型可用性、runtime capacity 或 production readiness。下一個可信 gate 應是 source-locator golden fixture 的結構抽取驗證，而不是擴大 ingest 或直接建立 production schema。
