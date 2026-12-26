<!-- 本區塊為 README 安裝段落的唯一來源，README 直接引用，勿在兩處各維護一份。 -->

## 安裝（30 秒概覽）

本包有一個必裝前置：[Matt Pocock 的技能包](https://github.com/mattpocock/skills)（`grilling`、`research` 技能）。請依序完成兩步：

### 1. 先裝 Matt 的技能包

```bash
# 全域（所有專案共用）
npx skills add mattpocock/skills -g

# 或只裝目前專案
npx skills add mattpocock/skills
```

Claude Code 使用者亦可：`claude plugin install mattpocock-skills@claude-plugins-official`。

### 2. 再裝 oh-my-trip

```bash
git clone https://github.com/shumingyang-opencode/oh-my-trip.git
cd oh-my-trip

# 全域安裝到 ~/.agents/skills/
./scripts/install.sh --global

# 或專案安裝到 <你的專案>/.agents/skills/
./scripts/install.sh --project ../你的專案
```

安裝目標一律使用 `.agents/skills/`（跨 agent 的通用慣例）。

### 選用但推薦：archify（HTML 行程頁）

行程定版後可以產出每章節一頁的互動 HTML（淺色雜誌風格：路線圖、每日流程圖、預算、待辦），需要另一個獨立技能包 [archify](https://github.com/tt-a1i/archify)（Apache-2.0）。不是必裝，沒裝的話行程頁會自動降級為文字摘要；建議在安裝本包時一併裝好：

```bash
# 先列出（只列不裝），再依你的 agent 與作用域安裝，最後驗證
npx -y skills@latest add https://archify.si --list --full-depth
npx -y skills@latest add https://archify.si --skill archify --skill archify-pr --agent opencode --global --copy --yes
node <archify 安裝路徑>/bin/archify.mjs doctor
```

`--agent` 換成你的 agent（cursor / codex / claude-code / opencode / github-copilot / devin）；專案作用域安裝時省略 `--global`。完整官方流程見 archify 的 `llms.txt`。

### 3. 開始使用

在你的 agent 中執行 `/plan-trip`。第一次執行會先訪談設定（同行者、預算幣種、節奏、換宿上限），並建立 `TRIP.md` 狀態檔；之後每次執行同一指令即從上次確認的進度續行。
