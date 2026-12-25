# 產出互動式 HTML 行程頁（archify）

定版後把 `TRIP.md` 做成一頁可互動、離線可分享的行程頁。archify 是**選用軟依賴**：技能存在才做，不存在時降級為文字行程摘要，不中斷規劃流程。

## 觸發與確認

- 時機一：步驟 4 定版經使用者確認後。
- 時機二：訂位階段完成主要變更（定版後異動、大量訂位回寫）後，詢問是否更新既有頁面。
- 每次先用逐題互動協議問一題（question 工具），選項：
  - `產出互動式 HTML 行程頁 (Recommended)`
  - `只要文字行程`
  - `之後再說`
- 使用者選「只要文字行程」或「之後再說」時，記入 `TRIP.md` 的 `html: { status: declined|deferred, budget-version: <當時版本> }`；同一預算版本不要重複詢問，版本有變才再問。

## 前置檢查

- 確認 `archify` 技能可用（Skill tool 可呼叫，或本機存在 `~/.agents/skills/archify/SKILL.md`）。
- 不可用時：改產出文字行程摘要（依序為拓撲、逐日行程、預算三值、待訂清單），寫到 `TRIP.md` 同目錄的 `itinerary.md`，並在回覆中說明「未偵測到 archify，已降級為文字版」。

## 資料規則（只讀定版狀態，不編造）

- 來源只有 `TRIP.md` 目前 frozen 版本；`phase` 不是 frozen 時不要產出（行程未定會誤導同行者）。
- 價格標示 `估計` 或 `實際`（已訂），並帶幣種與分攤基準（每人/全行程）；匯率換算註明基準日。
- 行程點沒有確切時間時不用 timeline span 硬湊，改用順序型呈現；查證過的開放時間才可上時間軸，並標查證日期。
- 不放確認碼、訂單號、票號、完整姓名、聯絡方式、住家地址；飯店名稱可放（行程需要），確認碼欄位整欄省略。
- 頁面是單檔 HTML，放在 `TRIP.md` 同目錄，檔名 `<trip-slug>-itinerary-<YYYYMMDD>.html`。提醒使用者：若該目錄在 git repo 內，行程日期與飯店會隨版控公開，提交前先確認。

## 頁面結構（archify explainer）

Call the Skill tool with `"archify"`，以 explainer 模式產出（使用者已明確同意此頁，符合 archify「explicit request 直接做」規則）。`candidate.archify.md` 結構：

1. **結論段**：一句話講完旅程（目的地、日期、拓撲型態），接著 facts 列出總天數、基地數、預算最可能值（含幣種與分攤基準）。
2. **面板「路線怎麼走」**：`@architecture`（或路線為單向序列時 `@workflow`）—節點是基地，sublabel 寫夜數與區域；邊標交通方式、時間、成本。圖例 role 改名為領域詞彙（基地 / 移動）。
3. **面板「每天怎麼排」**：行程點都有可信時間時用 `@timeline`（lane = 天，span = 行程點）；只有順序時用逐日表格面板 + `@steps` 走讀每日動線。不混用同一個面板兩種呈現方式。
4. **面板「錢怎麼花」**：表格列各類別（交通/住宿/餐飲/門票/其他）的低·最可能·高，及已訂實際總額與估計差額。
5. **面板「出發前訂位清單」**：僅列尚未完成的 bookings 為 checklist（`- [ ]`），帶截止日；已訂項目不列。
6. 需要時在結論或預算面板加 callout：未決事項、價格查證日期、季節性提醒——只放會影響決定的 caveat，不複製整份研究筆記。

## 交付與回寫

- 依 archify 的 finalize 流程驗證後交付，候選檔留在 archify 約定的 `.archify/` 工作目錄。
- 回覆用一句話結論 + 最後一行 Markdown 連結（絕對路徑，含空格時用 `<...>` 包裹），不列出 gates/hash。
- 使用者確認頁面 OK 後，在 `TRIP.md` 寫入 `html: { status: generated, path: <相對路徑>, generated-at: <日期>, budget-version: <版本> }`。
- 使用者要求局部修正時，用 archify 的 panel patch 只改該面板；改到結構/結論/共用來源時重跑完整 finalize。

## 重新生成

定版異動（步驟 6）導致拓撲、逐日行程或預算版本變更時，詢問是否更新頁面；同意後以新版 `TRIP.md` 重新產出（新檔名帶新日期，舊頁保留或經確認後取代），書面路徑以 `TRIP.md` 的 `html.path` 為準。
