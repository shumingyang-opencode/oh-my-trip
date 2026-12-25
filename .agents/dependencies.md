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

## 選用軟依賴（非必裝）

| 技能 | 用途 | 缺失時行為 |
|---|---|---|
| `archify` | 行程定版後產出互動式單頁 HTML（路線圖、逐日行程、預算、訂位清單） | 降級為文字行程摘要寫入 `itinerary.md`，並告知使用者；不中斷流程 |

archify 不列入安裝前置檢查；`plan-trip` 的定版後詢問步驟（見 `references/render-html.md`）會檢查其可用性，缺失時走降級路徑。archify 為獨立技能包（Apache-2.0，見其自身宣告），本包只呼叫它、不複製其內容。

## 授權聲明

本包為 MIT（見根目錄 `LICENSE`），內容為原創撰寫，未複製上游技能原文。依賴關係與出處在此聲明：設計模式（雙軌呼叫、Skill tool 呼叫慣例）沿用自 [mattpocock/skills](https://github.com/mattpocock/skills)。
