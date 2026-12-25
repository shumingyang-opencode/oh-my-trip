# ADR 0002：外部依賴 Matt 技能包（不 porting）

## 背景

本包需要兩個通用原語：訪談（`grilling`）與研究（`research`）。兩種取得方式：porting 原文入包並釘版同步，或外部依賴由使用者先安裝上游。

## 決策

採純外部依賴：

- 本包不複製任何上游技能原文；`plan-trip`、`research-trip` 以 Skill tool 名稱呼叫上游 model-invoked 技能。
- `scripts/install.sh` 在複製任何檔案前檢查 `grilling`、`research` 是否存在（偵測 `.agents/skills` 及常見 harness 目錄），缺失即中止並印出安裝指令。
- 相容基線（上游 commit）記錄於 `.agents/dependencies.md`。

## 理由

- 上游是活的上游；外部依賴讓使用者自動取得訪談/研究紀律的最新改進，不需本包每次同步與 diff 審查。
- 兩個原語都小且穩定，本包真正的價值在旅遊領域的編排（拓撲、逐點循環、預算版本），不在重製原語。
- Porting 需處理同名衝突、雙份相似觸發造成 agent 混淆、以及 MIT 署名與版本漂移的長期維護。

## 代價與緩解

- 上游改名或改為 user-invoked 會直接中斷本包 → 以 `dependencies.md` 的相容記錄追蹤，`plan-trip` 開場檢查依賴存在性。
- 使用者安裝變兩步 → `install-oh-my-trip` 與安裝腳本的前置檢查把這一步變成自動引導。

## 未來若改 porting

觸發條件：上游頻繁改名導致維護成本超過同步成本。屆時改名加入前綴（如 `omt-grilling`）並保留原樣僅改 `name`，附 `UPSTREAM.md` 記錄來源 commit 與 MIT 聲明。
