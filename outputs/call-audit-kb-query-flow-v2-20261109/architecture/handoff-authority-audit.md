# CAIS 交接權威與歷史證據稽核

- Engagement: `call-audit-kb-handoff-research`
- Status: `FROZEN_RESEARCH_ACCEPTED` (research-only; no J2–J6 or production-readiness claim)
- Package locator: `CAIS交接包-2026-11-06.zip`, SHA-256 `bb168da06ef3a002e2aef8f76f0b4678c1936726acfa129c965a1f9a99ceed40`
- Method: 讀取包內交接、worklog、決策、範圍、驗收、核稿、證據與程式文字；對主要版次族做靜態差異比較；未執行程式、SQL 或巨集。

## 結論先行

這個 ZIP 是完整的「停工歷史交接包」，不是一套已驗收或可上線的系統。包裝完整性成立：`SHA256SUMS.txt` 列出的 131 個 member 都通過雜湊比對；加上 manifest 本身，共 132 個 member。語意上應保留的是 CAIS 結構型知識庫的產品邊界與 provenance 原則；不應繼承的是舊團隊的組織閘門、無效測試結果、未核草稿，以及綁定舊工作簿快照的列級判定。

Durable source: `CAIS交接包-2026-11-06.zip::交接文件.md`, SHA-256 `69ac83861e9ea6a30b46f452738cdd396136166a208bc1e81fec165b673f657b`, L14–24、L100–116。

## 132-member 排他分類

下表以 filename family 作排他分組；總數 `132/132`。個別 member 的名稱與 SHA-256 由同一 ZIP 的 `SHA256SUMS.txt` 定址，這裡不重抄 payload。

| 分類 | 數量 | 成員規則／角色 | 研究處置 |
| --- | ---: | --- | --- |
| root manifest / handoff | 2 | `SHA256SUMS.txt`, `交接文件.md` | 完整性與接手總索引 |
| control / index | 3 | `cais-kb-rules.md`, `doc_hash_registry.tsv`, `worklog.md` | 決策／版次導航；登記不等於驗收 |
| scope history | 19 | `plan-cais-scope-v*.md` | v0.4.4 是最後指引版，但仍標未定案、未測、不能上線 |
| acceptance history | 15 | `plan-cais-acceptance-checklist-v*.md` | v0.10 是最後清單；狀態仍 NO-GO |
| validation history | 14 | `plan-cais-validation*.md` | 核稿／驗證歷史，不升格為 runtime PASS |
| check records | 15 | `check-*.md` | 對特定草稿或證據的靜態檢查 |
| decision records | 9 | `cao-decisions-*.md`, `wow-decisions-*.md` | 分辨本人決定、轉述與舊組織決定 |
| P13 plans/evidence | 14 | P13 的 decision/evidence/result/fixture/proposal（不含 8 支 Python） | 多數是舊掃描程序證據；有兩輪 0/0 明定不得引用 |
| static Python | 8 | `p13_*.py` | 只作靜態歷史證據；不可執行或直接復用 |
| evidence history | 7 | `plan-cais-evidence-v*.md` | provenance 設計演進 |
| S0 requirement drafts | 6 | `plan-cais-s0-v0.7-requirements-v*.md` | v0.6 是最後稿名，但整個 v0.7 系列未核 |
| S0D drafts | 7 | `plan-cais-s0d-fields-proposal-v*.md` | v0.7 未核草稿 |
| for-WOW history | 6 | `plan-cais-for-wow-v*.md` | 舊決策包演進，不是現行產品規格 |
| scope-guard evidence | 2 | `scope-v0.4.4-guard-lines*` | 特定預掃證據，不是產品效果證據 |
| other bounded proposals | 5 | whitelist、publish-block、P1/F1、S0R 欄位等單題提案 | 問題歷史；須由現行需求重新採納才生效 |
| **Total** | **132** |  | **accounted** |

## 現行、草稿、失效與僅供歷史

| 身分 | Durable locator | 判定 |
| --- | --- | --- |
| 接手總索引 | `CAIS交接包-2026-11-06.zip::交接文件.md` (`69ac8386…`), L10–24、L81–86、L100–116 | 對「停在哪裡」最高優先，但其對接手者的舊聯絡／停工程序不是本次需求權威 |
| 最後 scope 指引 | `...::files/plan-cais-scope-v0.4.4.md` (`0759f4f0…`), L1–4、L31–43、L105–137 | 最後版但標 `未定案`、`未測`、`不能上線`；可作結構需求來源，不能稱已接受 production schema |
| 最後 acceptance 指引 | `...::files/plan-cais-acceptance-checklist-v0.10.md` (`f822a5a0…`), L47–57 | 明寫不能上線；G2/G3 未跑，不能把舊合成結果升格 |
| 產品邊界彙整 | `...::files/cais-kb-rules.md` (`71b9c8c5…`), L3–13 | 可保留「只存結構、不存資料列值、欄位敏感標記、join 僅 observed」等原則 |
| WOW 的 P13 決定 | `...::files/wow-decisions-p13-20261106.md` (`b9262dfc…`), L3–16 | 是當時 P13 試跑／計數／版控時機決定；不是新 KB 的功能優先序 |
| P13 decision pack | `...::files/p13-decision-pack-for-wow-v0.3.md` (`c6e3a303…`) | 僅解讀上述決定的歷史上下文，不取代本人紀錄 |
| S0 v0.7 requirements | `...::files/plan-cais-s0-v0.7-requirements-v0.6.md` (`3f998ec8…`) | 文件家族中的最後稿；交接仍明定未核草稿 |
| S0D proposal | `...::files/plan-cais-s0d-fields-proposal-v0.7.md` (`f4e0dcaf…`) | 未核草稿 |
| worklog / registry | `...::files/worklog.md` (`d3ab9a5d…`), `...::files/doc_hash_registry.tsv` (`d369c88f…`) | 時序、雜湊與歷史狀態索引；同一時期多筆「現行」必須再用交接狀態裁決 |

判讀規則：版本號最高不等於已批准；`交接文件.md` 明列的最後指引、文件自身狀態、後續決定與 source identity 必須一起判斷。歷史檔保持不可變，但新的研究 artifact 只引用其已標明身分。

## 保留的產品決定

1. CAIS 知識面向報表／SQL 的結構：報表用途、table、field、alias、SQL 中實際出現的 join／條件與來源狀態；不查詢資料列。來源：交接 L14–19；`cais-kb-rules.md` L3–13。
2. `Base_Command` 與 `Data_Command` 共同構成報表程式；報表目的須合看 `Report_Name + Use_Desc + Criteria_Desc`。來源：`report_km.txt` (`1421945273a2fd78178bc1f2cc8714bb287b3411ab626941be8c8d20fcf17175`) L1–3。
3. SQL 內出現的 join 只證明 observed syntax；不得據此宣稱主鍵、外鍵、cardinality 或 business grain。來源：`report_km.txt` L28、L38、L76–77；scope v0.4.4 L105–137。
4. 來源事實、規則衍生與推論必須分級、附來源、保留缺口；`VERIFIED` 不能由模型自行賦予。既有標籤名稱可作研究輸入，但其最終語意仍要在新資料契約凍結。
5. 版本、hash、source locator、規則／parser 版次與 immutable release history 是功能需求，不是舊團隊特有行政程序。

## 不繼承的舊阻塞與證據

- 兩次非作者重跑的 `0/0` 被交接明列「疑似、不得引用」；P13 W1/W2(a) 未完成，v4.6 未寫。Locator: `交接文件.md` L102–108。
- S0 實作停在 v0.6；v0.7 文件未核，沒有接過真來源。Locator: `交接文件.md` L110–116。
- 45 題結果只對舊合成資料與舊程式；清單 v0.10 仍記 45 過 44、G2/G3 未跑、不能上線。即使 worklog 另有補跑敘述，也不能當新快照或新設計的 acceptance。
- 「疑似是否算命中、哪些旗標擋發布、READ_PII c/d/e、抽核是否分人、舊 repo 放哪」屬 P13／舊組織程序。除非當前安全或產品 owner 重新採納，不作本輪 user decision blocker。
- scope 中「三筆 32767、排除三列」是舊工作簿快照的 row-level observation；本次來源 hash 不同，舊列級清單不得直接套用。使用者原有「已確認／明定截斷者排除」原則仍保留，但 current cells 的截斷身分與處置需重新取證、重新綁定。
- Scope v0.4.4 中的具體表格欄位與 release 細節是未定案設計素材，不是已存在的 current application API、database schema 或 production implementation。

## 8 支 Python 的靜態結論

全部只做靜態閱讀、未執行。它們固定依賴缺席的 `/workspace/ai-dept/...` 或 `/cursor/...` 檔案、受控 synthetic/guard/`pii` 元件，部分用 `O_EXCL` 寫固定輸出；因此只能證明舊證據流程的意圖，不能當可移植元件或當前測試。Durable locators: `CAIS交接包-2026-11-06.zip::files/p13_w1_piiprobe.py`, `p13_w1_sens.py`, `p13_w2a_extract{,_r2,_r3}.py`, `p13_w3_counts{,_r2,_r3}.py`；各 member hash 見同 ZIP `SHA256SUMS.txt`。

## 覆蓋聲明

- 已對 132 個 member 做 manifest accounting；current docs、所有 decision records、15 個 check files、8 支 Python、主要 evidence/validation/version families 已讀或做結構／diff 比較。
- 本聲明不等於 132 檔逐行語意驗證，也不等於程式執行、來源視覺驗證或 production acceptance。
- 歷史決定裡仍有價值的內容，已轉成上述產品原則；其餘保留為 traceable history，不會用新文件改寫舊檔。

Research-only independent acceptance: [research-acceptance.md](../assurance/research-acceptance.md) — `PASS`; operational status remains `NOT_RUN / INELIGIBLE / DEFERRED_NO_GO`.
