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

### 3. 開始使用

在你的 agent 中執行 `/plan-trip`。第一次執行會先訪談設定（同行者、預算幣種、節奏、換宿上限），並建立 `TRIP.md` 狀態檔；之後每次執行同一指令即從上次確認的進度續行。
