# 首次設定訪談

`plan-trip` 在沒有 `TRIP.md` 時讀本檔。目標：用一輪高品質訪談集齊設定，摘要確認後建立狀態檔。

## 呼叫方式

沿用 `grilling` 的訪談紀律：Call the Skill tool with `"grilling"` 取得前沿問題的排序與推薦答案，但**呈現方式一律依 SKILL.md 的逐題互動協議**——用結構化提問工具一次問一題（選項含推薦答案），逐題累積，等全部主題問完才進摘要確認。不要用文字一次列出全部問題。

## 問題主題

下列每一項都要問到使用者答案或明示「依你的建議」；不要自行假設預設值（幣種與同行者尤其不可假設）。

1. **目的地與日期**：國家/城市範圍、預計日期或日期彈性（固定日期、月份區間、還沒決定）。
2. **同行者**：人數與組成（成人/兒童年齡、行動不便、飲食限制）， affects 預算分攤、交通與住宿選擇。
3. **進出點**：從哪個機場/車站出發、預計抵達與離開的點是否相同（決定拓撲是環線還是單向）。
4. **幣種與預算邊界**：預算幣種、是否有總額上限、要不要分攤基準（每人/全行程）。
5. **節奏**：偏好慢（每天 1–2 景點）、中、快（打包型）；有無絕對避開的時段（例如不排早班）。
6. **換宿上限**：最多能接受幾次搬家/換基地（影響拓撲心節的基地數量）。
7. **狀態檔位置**：建議專案根目錄 `TRIP.md` 或 `docs/trip/TRIP.md`——問使用者放哪。
8. **待辦延後**：機票/飯店是否要本趟追蹤（若否，定版後只產出訂位清單，不追蹤狀態）。

## 設定範例回覆格式

訪談結束後，用 `grilling` 的收尾方式確認整體理解，取得使用者明示同意後才建立 `TRIP.md`，寫入：

```markdown
---
phase: setup
config:
  destinations: <使用者答案>
  dates: <答案或彈性描述>
  travelers: <人數與組成>
  entry-exit: <起迄機場/車站，是否同點>
  currency: <幣種>
  budget-cap: <總額上限或無>
  pace: slow|medium|fast
  max-base-moves: <換宿上限>
  booking-tracking: yes|no
topology: { type: null, pattern: null, bases: [], edges: [] }
budget: { version: 0, currency: <幣種>, items: [], booked-total: 0, estimate-vs-actual: null }
bookings: []
html: { status: none }
last-session: { date: <今天>, decided: [setup 訪談完成], open-questions: [], next-actions: [拓撲分類] }
open-questions: []
---
# <旅程名稱>
（人類可讀行程本文之後增長；範本建立當下可在此加一行旅程摘要）
```

## 注意

- 兒童年齡要問確切歲數（票價與身高限制常以此分級）；不要接受「大概五歲」後自行定案，回問年份。
- 日期若未定，記為彈性描述，不要為了排程自行假設日期（開放時間與季節性會因日期而變）。
- 若使用者表示本趟只是先規劃、不需訂位追蹤，記錄 `booking-tracking: no`，之後步驟 5 只產出清單不追狀態。
