# AGENTS.md — oh-my-trip repo

自由行規劃技能包。技能以 Markdown 檔案形式分發，agent 依 `.agents/invocation.md` 的規範呼叫。

## 結構

- `skills/trip/`：旅遊領域技能（`plan-trip`、`research-trip`、`budget-trip`）
- `skills/productivity/`：基礎設施技能（`install-oh-my-trip`）
- `.agents/`：本 repo 的共治文件——`invocation.md`（呼叫與互動規範）、`dependencies.md`（Matt 外部依賴）、`install-block.md`（README 安裝區塊唯一來源）、`adr/`（決策記錄）
- `scripts/install.sh`：安裝器（全域 `~/.agents/skills/` 或專案 `.agents/skills/`）

## 硬規則

- 新增/修改任何技能前，先讀 `.agents/invocation.md`：雙軌呼叫、三道關卡、命名（動詞-trip）、Skill tool 呼叫寫法、每技能附測試情境。
- `plan-trip` 是唯一進入點（見 ADR 0001）。新增能力先評估併入其 `references/`；只有模型需自行觸發的獨立能力才另立 model-invoked 技能。
- 本包不複製上游 Matt 技能原文（見 ADR 0002）。依賴變更時同步更新 `.agents/dependencies.md`。
- README 的安裝段落一律引用 `.agents/install-block.md`，不得另外維護一份。
- 技能目錄名必須與 frontmatter `name` 一致；每個技能附 `agents/openai.yaml` 並保持同步。
- 行程狀態的單一事實來源是專案內的 `TRIP.md`，格式以 `plan-trip` 的 SKILL.md 為準。

## 驗證

- `./scripts/install.sh --help` 可用；安裝/卸載以沙箱 HOME 與暫存專案測試（見 PR 說明）。
- 改動技能後，用至少一個 agent（OpenCode 或 Codex）實際呼叫一次 `/plan-trip` 確認可發現、可續行。
