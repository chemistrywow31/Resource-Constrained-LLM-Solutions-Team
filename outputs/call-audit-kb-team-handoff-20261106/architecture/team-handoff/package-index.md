# 可攜交接包索引

- 狀態：`PRODUCER_FROZEN_TEAM_HANDOFF_2026-11-06`
- 原則：保留相對目錄與原檔 bytes；不依賴 `/tmp`、原 workspace 絕對路徑或聊天內容。

## 建議 layout

```text
outputs/call-audit-kb-team-handoff-20261106.zip   # 只含以下 docs/manifests
  architecture/**                 # 完整 byte-copy 已凍結 Architecture 佐證與 team handoff
  workflow/**                     # 完整 byte-copy 已凍結 Workflow 佐證與 team handoff
    preflight.md
    sql_probe.py
    sql-parse-ledger.jsonl
    sql-parse-summary.json
    sql-feasibility.md
    team-handoff/{first-import-runbook.md,import-receipt-requirements.md,source-manifest.json,member-manifest.jsonl}
  assurance/research-acceptance.md
  PACKAGE-SHA256SUMS.txt

# 下列五個 unchanged originals 由使用者另附，不在上述 ZIP：
receiver-staging/inputs/knowledge/{知識庫-法遵.zip,知識庫-電腦稽核.zip,TS0009-TS0009+輔助報表參數-BASE_20261008.xlsx,report_km.txt}
receiver-staging/inputs/reference/CAIS交接包-2026-11-06.zip
```

## 打包與收件條件

1. 從 `architecture/team-handoff/START-HERE.md` 開始；所有 Markdown links 在保留上述目錄後必須可解析。
2. Workflow manifests 是機器對帳 authority；`PACKAGE-SHA256SUMS.txt` 只證明封包 bytes，不能取代 source role、ACL 或 currentness。
3. 交接 ZIP 不含 raw inputs；使用者另附的 `inputs/knowledge/` 四檔可送 staging，`inputs/reference/` 永遠 `indexable=false`。不得把 raw inputs 複製進 Markdown/JSONL 設計文字。
4. 收件 receipt 至少回報 package hash、五個 source hash、member/count reconciliation、缺檔／多檔、操作者與時間、quarantine 狀態。
5. 若檔名、hash、member count 或 manifests 不一致，停止 affected source；不得自行改 manifest 或用舊 baseline 補齊。
6. `workflow/sql_probe.py`、parse ledger/summary 與 preflight 是既有靜態研究佐證，**不是 production importer**；收件團隊不需也不應為了收件而執行它們。
