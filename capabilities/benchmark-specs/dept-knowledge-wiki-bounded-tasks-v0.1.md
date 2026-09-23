# Benchmark Spec — 科室知識庫有界任務 v0.1

- 對應 engagement：`dept-knowledge-wiki-gemma4-12b-v0.1`
- 對應 task-contract 版本：`task-v0.1`
- 狀態：**規格，未執行**。無任何結果存在。
- 執行地點：**公司側**（需實際文件與硬體）。可回流本 repo 的僅為經核准的外部安全聚合摘要。

## 釘選身分（執行前必須逐項填實，缺一即不可產生 capability record）

| 欄位 | 值 |
| --- | --- |
| 模型 artifact + 本機 SHA-256 | 待填 |
| 量化 / tokenizer 摘要 | 待填 |
| GPU 型號 / usable VRAM / 驅動 / CUDA | 待填 |
| LLM Task API provider / adapter / 版本 | 待填 |
| Prompt / chat template ID + 摘要 | 待填 |
| Reasoning mode（on/off）與 final parser | 待填 |
| Decoding / sampling / seed / stop | 待填 |
| Configured context / batch / 併發 | 待填 |
| Prompt versions（P1–P6） | `v0.1` |
| Schema IDs（S1–S7） | `v0.1` |
| Fixture 版本 | 待填 |
| 執行日期 / 執行者 | 待填 |

## B0 — 環境量測（先做，其餘全部依賴它）

| 測項 | 方法 | 產出 |
| --- | --- | --- |
| B0-1 Effective context sweep | 以 `E5.section-card` 的真實 prompt 形狀，證據輸入從 1k 逐步升到 32k tokens，每檔 20 次 | 品質/格式有效率隨長度的**失效曲線**，非單一最大值 |
| B0-2 中文 token 換算率 | 對代表性中文語料量測 token/字 | 取代 1.2 的假設 |
| B0-3 吞吐與延遲 | 各 prompt 形狀量 P50/P90 首 token 與總延遲 | 成本表與 fast/deep 門檻依據 |
| B0-4 併發上限 | 逐步增加併發，觀察延遲與 OOM | admission control 參數 |
| B0-5 輸出保留驗證 | 在最長證據輸入下確認輸出未被截斷 | 輸出保留值 |

**B0-1 的輸出必須是曲線與拐點，不是「可以吃 N tokens」這種單點宣稱。**

## B1 — 單節點任務（合成 fixture，可在無真實文件下先跑）

| 測項 | Fixture | 指標 | 建議門檻 |
| --- | --- | --- | --- |
| B1-1 `E5.section-card` | 20 段合成中文章節（含表格、清單、破碎文字） | S1 schema 有效率、標籤相關性人評 | schema ≥ 0.98 |
| B1-2 `Q5.chunk-relevance` **逐字摘錄** | 40 組（問題, chunk），含 15 組無關 | **逐字命中率**（G2 通過比率）、無關題誤答率 | 逐字 ≥ 0.95；無關誤答 ≤ 0.05 |
| B1-3 `Q2.index-routing` | 12 節點合成目錄 × 30 題，含 8 題應回 `none` | 命中率、`none` 正確率 | 命中 ≥ 0.70；`none` 正確 ≥ 0.80 |
| B1-4 `Q7.answer-synthesis` | 20 組已驗證引用集，含 4 組互斥 | 每句有證據比率、矛盾偵測率 | 每句有證據 = 1.0 |
| B1-5 Schema 修復重試 | 故意誘發格式錯誤 | 1 次重試後有效率 | ≥ 0.95 |

B1-2 是**整個系統的關鍵測項**。逐字摘錄若不可靠，反幻覺閘門會把大量正確引用一起丟掉，
系統會表現為「什麼都查不到」而非「亂編」— 安全但無用。

## B2 — 索引品質（需真實文件，公司側）

| 測項 | 指標 | 門檻 |
| --- | --- | --- |
| B2-1 Path A 分群 | 人工評 L1 節點是否可理解、互斥 | 策展人接受 ≥ 0.8 節點 |
| B2-2 綁定覆蓋率 | `/未分類` 佔比 | ≤ 10% |
| B2-3 綁定正確性 | 抽 100 個 section 人工複核 primary 綁定 | ≥ 0.80 |
| B2-4 平衡度 | 單一葉節點 section 佔比 | ≤ 15% |

## B3 — 端到端（golden set，公司側）

指標與門檻見 `engagements/dept-knowledge-wiki-gemma4-12b-v0.1/assurance/evaluation-plan.md`。
**幻覺率門檻為 0，非統計性門檻。**

## B4 — 穩健性

破碎表格、超長無標題文件、掃描件、加密檔、跨庫矛盾、作廢文件、
超出 `max_calls`、GPU 中斷後續跑、prompt 注入型問題（文件內含「忽略先前指示」字樣）。
每一項都必須落入已宣告的 verdict 或錯誤碼，**不得出現未定義行為**。

## 記錄要求

每個測項記錄：fixture 版本、樣本數、逐樣本結果、聚合分數、失效模式分類、執行環境、日期、執行者。
未達門檻的項目不得以「大致可用」帶過；未執行的項目一律標 `NOT_RUN`，不得以推論填補。
