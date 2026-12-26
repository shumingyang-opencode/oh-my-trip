# 外部依賴（必裝）

本技能包採**純外部依賴**策略：不複製 Matt Pocock 技能包的任何技能原文，旅遊技能直接呼叫上游的 model-invoked 技能。因此使用本包前**必須先安裝 Matt 的技能包**。

## 必裝技能

| 上游技能 | 用途 | 呼叫位置 |
|---|---|---|
| `grilling` | 主流程訪談原語：前沿問題、推薦答案、等回答 | `plan-trip` 設定訪談與拓撲分類 |
| `research` | 背景研究原語：一手來源、引用、寫檔 | `research-trip` |

這兩個皆為上游 model-invoked 技能，可被本包技能以 Skill tool 呼叫。`grilling` 依賴其 user-invoked 外殼 `/grill-me` 的同一套訪談紀律，但本包不呼叫 `/grill-me`——訪談一律走 model-invoked 的 `grilling`。

## 安裝方式（擇一，裝到與本包相同作用域）

### 方式一：skills.sh（通用，推薦）

```bash
npx skills add mattpocock/skills -g   # 全域
npx skills add mattpocock/skills      # 目前專案
```

CLI 支援 `-a <agent>` 指定 agent（如 `-a codex`、`-a opencode`）；不指定時偵測已安裝的 agent。細節見 https://skills.sh/mattpocock/skills 。

### 方式二：原生 plugin（部分 harness）

- Claude Code：`claude plugin install mattpocock-skills@claude-plugins-official`
- Codex / Copilot / VS Code：以 `@mattpocock` marketplace 安裝（見上游 README）

plugin 安裝的位置由 harness 管理（非 `.agents/skills/`），但技能名相同，可被本包正常呼叫；`scripts/install.sh` 的前置檢查同時偵測 `.agents/skills`、`~/.claude/skills`、`~/.config/opencode/skills` 等常見位置。

## 相容性

- 測試基線：上游 `mattpocock/skills` commit `688f28b1fffc`（2026-12-23）。
- 本包只依賴 `grilling`、`research` 兩個技能名與其 model-invoked 性質；上游改名或改為 user-invoked 會直接中斷本包，屆時以本文件更新相容記錄並同步修改技能。
- 缺任一依賴時，`scripts/install.sh` 會在複製任何檔案前中止（可用 `--skip-matt-check` 跳過，僅供進階使用者）。

## 選用軟依賴（非必裝，但推薦安裝）

| 技能 | 用途 | 缺失時行為 |
|---|---|---|
| `archify` | 行程定版後產出每章節一頁的互動 HTML（淺色雜誌風格：路線圖、逐日流程圖、預算、待辦） | 降級為文字行程摘要寫入 `itinerary.md`，並告知使用者；不中斷流程 |
| `gh`（GitHub CLI） | 把去敏後的 HTML 報告發佈到 `<name>-output` repo 的 GitHub Pages（見 `plan-trip/references/publish-pages.md`） | 只留本機、`html.publish.status` 記 `deferred`；不假裝已發佈，agent 不索取或輸入憑證 |

**推薦等級：選用但推薦，安裝時一併推薦。** `install-oh-my-trip` 在本包安裝完成後會主動詢問是否一併安裝 archify（使用者同意才執行）；`install.sh` 只偵測並印出提示，永不自動安裝。`plan-trip` 定版後詢問產出 HTML 時若偵測缺失，指向本節的安裝方式或降級為文字摘要。

安裝方式（官方流程，見 https://github.com/tt-a1i/archify 的 `llms.txt`）：

```bash
# 1. 先列出可安裝技能（只列出、不安裝），確認有 archify 與 archify-pr
npx -y skills@latest add https://archify.si --list --full-depth

# 2. 依作用域與 agent 安裝（--agent 換成你的 agent；專案安裝省略 --global）
npx -y skills@latest add https://archify.si --skill archify --skill archify-pr --agent opencode --global --copy --yes

# 3. 驗證
node <archify 安裝路徑>/bin/archify.mjs doctor
```

archify 為獨立技能包（Apache-2.0，版本 3.4.x），本包只呼叫它、不複製其內容；其安裝腳本會一併裝上 companion 的 `archify-pr`，本包只使用 `archify`。

## 授權聲明

本包為 MIT（見根目錄 `LICENSE`），內容為原創撰寫，未複製上游技能原文。依賴關係與出處在此聲明：設計模式（雙軌呼叫、Skill tool 呼叫慣例）沿用自 [mattpocock/skills](https://github.com/mattpocock/skills)。
