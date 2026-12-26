# Invocation 與互動規範

本文件是本 repo 所有技能的寫作憲法。新增或修改技能時先讀它。

## 呼叫雙軌

每個 `SKILL.md` 必屬其一：

- **User-invoked**：只有人類輸入技能名才可觸發。frontmatter 設 `disable-model-invocation: true`，`agents/openai.yaml` 設 `policy.allow_implicit_invocation: false`。`description` 是給人看的一行摘要，不寫觸發清單。
- **Model-invoked**：模型或使用者都可觸發。不設上述欄位。`description` 是給模型看的，寫滿觸發情境（"Use when the user wants…, mentions…, asks for…"）。

測試問題：這個技能需要模型自行判斷並觸發嗎，或另一個技能需要呼叫它嗎？需要就是 model-invoked；否則 user-invoked。

## 依賴強度

- **Hard dependency**（必裝，如 Matt 的 `grilling`、`research`）：缺了技能無法正確運作。技能開頭明示依賴，缺失時停下並引導安裝，不靜默降級。見 `.agents/dependencies.md`。
- **Soft dependency**（選用，如 `archify` HTML 行程頁）：缺了只是少一個產出形式。技能中明示降級路徑，降級時告知使用者，不假裝已產出。

## 技能間呼叫

- 依賴只能用明確指令表達：`Call the Skill tool with "research-trip" to …`。不用 `../other-skill/FILE.md` 深連結，不用裸 `/skill` 名稱暗示。
- Skill tool 一次只能呼叫一個技能；需要兩個就寫兩次呼叫。
- User-invoked 技能永遠不能被另一個技能呼叫。若步驟的前提是某個 user-invoked 技能，寫成給使用者的指令：「請使用者執行 `/plan-trip`」。
- Router 敘述中僅列名技能（不觸發動作）時，可用 `/skill` 形式當標籤。

## 三道關卡（互動確認）

每個會產出或改變狀態的技能都必須包含以下檢查點，缺一不可：

1. **意圖關卡**：範圍、對象或約束不明時，先問再做。問法比照 Matt 的 `grilling` 的紀律（frontier 追蹤、每題附推薦答案），但呈現方式：harness 有結構化提問工具（如 OpenCode question tool）時，**一次只問一題**、用選項（推薦答案放第一個）收集回答，逐題推進；沒有該工具時才退回編號文字、一次一題。已確認的事項不重問。此呈現規則優先於 `grilling` 原生的整輪文字格式。
2. **決策關卡**：涉及花費、寫檔、下單、付款、刪除、公開內容等不可輕易復原的動作，執行前先摘要給使用者確認。
3. **成果關卡**：產出先以預覽呈現，經使用者確認或修正後才定稿存檔。

唯一的豁免：唯讀且低風險的步驟（查閱已確認設定、讀取 `TRIP.md`）可免詢問。豁免時在技能中明示範圍。

完成判準：每一關寫成可檢查的條件（「使用者已回答」而非「理解使用者的情況」）。

## 命名與結構

- 技能以動詞開頭、單一名詞結尾：`plan-trip`、`research-trip`、`budget-trip`。`install-`、`setup-` 為前綴的基礎設施技能例外（如 `install-oh-my-trip`）。
- 目錄名必須與 frontmatter 的 `name` 一致。
- `SKILL.md` 以分支需要才引用的內容一律推入 `references/` 或子技能，維持主檔可讀；主檔建議 500 行以內。
- 每個技能附 `agents/openai.yaml`（`interface.display_name`、`interface.short_description`；user-invoked 再加 `policy` 欄位），並與 `SKILL.md` 同步。

## 狀態與續行

- 行程狀態的單一事實來源是專案內的 `TRIP.md`（路徑由首次設定決定，通常是專案根目錄或 `docs/trip/`），採雙層結構：YAML frontmatter 機讀狀態 + 人類可讀行程本文。使用者命名的行程文件是呈現匯出，不是狀態來源。
- `plan-trip` 每次決策經使用者確認後立即回寫 `TRIP.md`，不等到整趟規劃結束。
- 交接分兩層，不混用：專案層交接寫在 `TRIP.md` frontmatter 的 `last-session` 塊（日期、本次決策、未決問題、下一步），每個 session 結束時更新；對話層交接是上游 Matt 的 user-invoked `/handoff`，`plan-trip` 只能在收尾提示使用者執行，永遠不能代呼或自行產生第二份 handoff 文件。

## 測試情境驗收

每個技能結尾附 2–3 個可驗收的情境（file: line 形式或內嵌範例），至少包含：

- 模糊指令情境（例：「幫我估預算」→ 應先問人數與幣種，不得直接給數字）
- 缺依賴情境（例：Matt 技能不存在 → 停下並引導安裝）
- 不可復原動作情境（例：訂位/付款 → 執行前個別確認）
