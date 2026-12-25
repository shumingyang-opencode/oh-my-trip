---
name: install-oh-my-trip
description: 安裝 oh-my-trip 技能包的引導流程。
disable-model-invocation: true
---

# install-oh-my-trip：安裝引導

這個技能在技能包尚未安裝時就要能被讀到，所以執行位置有兩種：本 repo checkout 內的 `skills/productivity/install-oh-my-trip/`，或安裝完成後在 `.agents/skills/install-oh-my-trip/`。兩者流程相同。

## 流程

1. **確認作用域**：問使用者要全域（`~/.agents/skills/`，所有專案共用）還是專案作用域（`<project>/.agents/skills/`），以及複製模式（copy，之後可在專案內改）或連結模式（link，指向本 repo，`git pull` 即更新）。選項以編號呈現並附推薦（一般使用者全域 copy；本 repo 維護者 link）。
2. **確認前置依賴**：本包的技能會呼叫 Matt Pocock 技能包的 `grilling` 與 `research`，缺了不能用。安裝腳本會在本機偵測（`.agents/skills`、`~/.claude/skills`、`~/.config/opencode/skills` 等位置）。若使用者還沒裝，先說明並取得同意，才引導執行：
   ```bash
   npx skills add mattpocock/skills -g    # 全域
   npx skills add mattpocock/skills       # 專案
   ```
   或 Claude Code：`claude plugin install mattpocock-skills@claude-plugins-official`。
   需要網路與 Node（skills.sh 路徑）時，在執行前明確告知並等使用者同意。
3. **預覽再執行**：先跑腳本的 `--dry-run` 模式，把將安裝的清單、位置與模式摘要給使用者確認，才實際執行：
   ```bash
   ./scripts/install.sh --global --dry-run
   ./scripts/install.sh --project <path> --dry-run
   ```
4. **執行並驗證**：實際安裝後跑 `--list` 確認清單，回報每個技能的安裝位置。若偵測到同名舊版與新版不同，腳本預設跳過並提示；只有使用者明示時才加 `--force`（腳本會備份舊版）。
5. **一併推薦 archify（選用但推薦）**：本包安裝完成後，檢查 `archify` 是否已存在於常見位置（作用域的 `.agents/skills`、`~/.agents/skills`、`~/.claude/skills`、`~/.config/opencode/skills`）。已存在就跳過本步。缺失時用逐題互動協議（question 工具）問一題：「要一併安裝 archify 嗎？裝好之後行程定版時可產出互動式 HTML 行程頁；不裝的話屆時會自動降級為文字摘要。」選項：
   - `一併安裝 archify (Recommended)`
   - `之後再說`
   
   使用者同意時，依 archify 官方安裝流程執行（先 `--list` 確認只列出 `archify` 與 `archify-pr` 兩個技能、檢查目標位置無未管理的同名檔案衝突、作用域與 oh-my-trip 本次選擇一致、`--agent` 為目前 agent），再以 `node <archify 路徑>/bin/archify.mjs doctor` 驗證並回報結果。使用者選「之後再說」時直接跳過，不要重複詢問；之後在 `plan-trip` 定版詢問產出 HTML 且偵測缺失時會再提示一次。完整指令見本 repo 的 `.agents/dependencies.md`「選用軟依賴」一節，不要自行發明安裝指令。
6. **下一步**：告訴使用者關閉並重啟 agent（或重新整理技能清單後）執行 `/plan-trip`。第一次執行會走設定訪談並建立 `TRIP.md`。

## 腳本位置

- 在本 repo checkout 內：`./scripts/install.sh`
- 已安裝後想重裝/更新：用本 repo 或 `~/.agents/skills/install-oh-my-trip/` 同目錄的腳本皆可；link 模式直接在 repo `git pull` 後重跑即可。

## 測試情境

- 使用者尚未安裝 Matt 技能包就執行安裝 → 腳本在複製任何檔案前中止並印出安裝指令；本技能應先說明再引導，不跳過檢查。
- 使用者選了專案作用域但路徑不存在 → 詢問正確路徑，不建立猜測的目錄。
- `~/.agents/skills` 已有舊版 `plan-trip` 且內容不同 → 預設不覆寫，列出差異位置，等使用者決定是否 `--force`。
