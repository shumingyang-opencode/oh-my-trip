# oh-my-trip

自由行規劃技能包：一個進入點，走完整趟旅程的規劃、預算試算與訂位追蹤。

Design you can hack on. 技能是小而可組合的 Markdown 檔案；進入點 `/plan-trip` 在每個階段都先與你確認、把決策寫進 `TRIP.md`，之後任何 session、任何 agent 都能從上次確認的進度續行。

## 它做了什麼不同

- **單一進入點**：設定、拓撲分類、逐行程點規劃、預算更新、訂位追蹤，全都從 `/plan-trip` 進入；它會先讀 `TRIP.md` 摘要進度，確認後才往下走。
- **方案先行**：天數、機場、成員與條件定案後，先產出 A/B/C 三個地區＋天數分配方案（各自含條件檢核、可調旋鈕與概估花費，主推附理由），選定後才逐晚安排住宿與每日行程——單點行程不會被硬排成搬家巡迴。
- **逐點循環**：每個行程點都是「研究（官方來源）→ 你確認納入 → 即時更新預算版本」，預算不再是最後才算一次的總價。
- **訂位銜接**：行程定版後，同一進入點改為訂位追蹤模式，逐項確認機票／飯店／交通／票券，實際價格回寫預算並標示誤差。
- **互動式行程頁（選用）**：定版後可詢問是否用 [archify](https://github.com/tt-a1i/archify) 技能把行程做成每章節一頁的互動 HTML（淺色雜誌風格：總覽路線圖、每日流程圖、預算、待辦各一頁）；沒有 archify 時自動降級為文字摘要，不影響規劃流程。報告完成後可再一鍵詢問是否發佈到 GitHub Pages（獨立的 `<name>-output` repo、只含去敏 HTML 報告，預設 public、private 為選項），手機上直接開連結就能看。

技能分工：

| 技能 | 類型 | 說明 |
|---|---|---|
| [`plan-trip`](./skills/trip/plan-trip/SKILL.md) | user-invoked | 唯一進入點：設定、續行、拓撲、逐點規劃、訂位追蹤 |
| [`research-trip`](./skills/trip/research-trip/SKILL.md) | model-invoked | 目的地與交通研究的一手來源調查，產出基地/行程點格式 |
| [`budget-trip`](./skills/trip/budget-trip/SKILL.md) | model-invoked | 版本化預算：區間估價、實際價回寫、差額說明 |
| [`install-oh-my-trip`](./skills/productivity/install-oh-my-trip/SKILL.md) | user-invoked | 安裝引導（選擇全域/專案、先裝前置再裝本包） |

## 安裝（30 秒概覽）

<!-- 內容由 .agents/install-block.md 唯一維護 -->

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

## 設計原則

- **三道關卡**：每個階段先確認意圖、再確認決策、最後預覽成果才定稿；涉及花費與交易的動作逐項確認。見 [`.agents/invocation.md`](./.agents/invocation.md)。
- **狀態集中**：所有進度只寫一份 `TRIP.md`，不靠對話記憶。
- **依賴透明**：訪談與研究原語直接呼叫上游 [mattpocock/skills](https://github.com/mattpocock/skills)（必裝，見 [`.agents/dependencies.md`](./.agents/dependencies.md)），本包不複製其原文。
- 適用對象：以自由行（自助）為主的個人旅遊規劃；不處理代訂票、代付款等交易執行，僅追蹤與提醒。

## License

MIT，見 [`LICENSE`](./LICENSE)。
