# 首次設定訪談

`plan-trip` 在沒有 `TRIP.md` 時讀本檔。目標：用一輪高品質訪談集齊設定，摘要確認後建立狀態檔。

## 呼叫方式

沿用 `grilling` 的訪談紀律：Call the Skill tool with `"grilling"` 取得前沿問題的排序與推薦答案，但**呈現方式一律依 SKILL.md 的逐題互動協議**——用結構化提問工具一次問一題（選項含推薦答案），逐題累積，等全部主題問完才進摘要確認。不要用文字一次列出全部問題。

## 問題主題

下列每一項都要問到使用者答案或明示「依你的建議」；不要自行假設預設值（幣種與同行者尤其不可假設）。

1. **目的地、總天數與日期**：國家/城市範圍、先問**總天數（幾天幾晚）**——這是方案階段分配夜數的硬錨點，未定案就記錄彈性範圍（如 5–7 天），不要自行假設；預計日期或日期彈性（固定日期、月份區間、還沒決定）。
2. **同行者**：成人數、兒童**確切年齡**（影響共床免費門檻、門票、身高限制）、行動不便、飲食限制。
3. **進出點**：偏好機場、直飛必要性、起降時間窗、排除的航空公司、是否需要哩程累積；抵達與離開是否同點（決定拓撲是環線還是單向）。
4. **幣種與預算邊界**：總預算上限＋幣種、分攤基準（每人/全行程）、**每晚住宿上限（獨立一題，不要只問總預算）**。
5. **節奏**：偏好慢（每天 1–2 景點）、中、快；每日可接受步行量、每天景點上限、是否強制午休/回飯店休息；有無絕對避開的時段（例如不排早班）。
6. **換宿上限**：最多能接受幾次搬家/換基地（影響拓撲心節的基地數量）。
7. **狀態檔位置**：建議專案根目錄 `TRIP.md` 或 `docs/trip/TRIP.md`——問使用者放哪。
8. **待辦延後**：機票/飯店是否要本趟追蹤（若否，定版後只產出訂位清單，不追蹤狀態）。

## 硬限制清單（逐題問完，只剩細節才用文字補充）

實際經驗：使用者習慣自由文本一次丟限制，agent 又容易默默假設。設定階段把以下每一項用選項問完、給推薦答案點選即可；問不到的才請使用者文字補充。確認後的答案全部寫入 `config`，之後住宿/航班 slot 研究都以此為硬條件（衝突時依 `lodging-flights.md` 停下來讓使用者選放寬哪一項）。

**住宿規則**
- 房間數（只能一房？可否兩房相連？）、禁煙是否必填
- 床型最低寬度（例如雙床房每床 ≥140cm）、和式布團是否可接受（例外條款，接受與否要分開問）
- 上下舖是否排除、兒童同床的年齡門檻期望
- 早餐（要/可有可無/不要）、廚房、洗衣機偏好
- 電梯需求（行李量大時）、每晚住宿上限（見問題 4，獨立成題）

**航班規則**
- 偏好機場（例如松山 vs 桃園）、直飛必要性、起降時間窗（最早/最晚）
- 排除的航空公司（明確排除，不要只問「有沒有偏好」）
- 哩程計畫需求（要累積哪家聯盟）

**餐飲與任務**
- 忌口、親子餐廳偏好、願意否排隊美食、晚餐預留時間
- 購物/辦事任務清單：專程物品、地點、預估需時（試穿/試用類要按實際耗時估，例如抓 2.5–3 小時，不能用一般逛街估時）

**體力與安全紅線**
- 每日步行上限、是否強制午休/回飯店休息
- 明確排除事項（例：不自駕雪地、避開高海拔/高步數景點、夜間回程時間上限）

## 設定範例回覆格式

訪談結束後，用 `grilling` 的收尾方式確認整體理解，取得使用者明示同意後才建立 `TRIP.md`，寫入：

```markdown
---
phase: setup
config:
  destinations: <使用者答案>
  total-days: <總天數（天/晚）或彈性範圍，方案階段分配夜數的錨點>
  dates: <答案或彈性描述>
  party: { adults: <數>, children: [{ age: <確切歲數> }] }
  entry-exit: { from: <機場>, to: <機場>, same-point: true|false }
  flight-rules: { nonstop-required: true|false, excluded-airlines: [...], time-window: <起降窗>, loyalty: <哩程需求或無> }
  currency: <預算幣種>
  budget-cap: <總額上限或無>
  lodging-rules: { rooms: 1, nonsmoking: true, bed-min-cm: 140, twin-required: true,
                   washitsu-exception: true|false, bunk-excluded: true|false,
                   per-night-cap: { amount: <每晚上限>, currency: <幣種> },
                   breakfast: required|optional|none, kitchen: true|false,
                   washer: true|false, elevator: required|preferred|none }
  pace: { level: slow|medium|fast, max-walking-km-per-day: <數或無>, max-spots-per-day: <數>,
          rest-buffer: <強制午休/回飯店休息與否> }
  tasks: [ { item: <採買/辦事任務>, minutes-estimate: <預估需時> } ]
  red-lines: [ <排除事項，如不自駕雪地、夜間回程上限> ]
  max-base-moves: <換宿上限>
  booking-tracking: yes|no
topology: { type: null, pattern: null, bases: [], edges: [] }
budget: { version: 0, currency: <幣種>, items: [], booked-total: 0, estimate-vs-actual: null }
bookings: []
html: { status: none, publish: { status: none } }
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
- 硬限制之間可能互相衝突（例如床寬 ≥140cm 與每晚上限同時成立的房型極少）：設定階段不硬湊，記錄時標出衝突，住宿 slot 研究時依 `lodging-flights.md` 用一題讓使用者選放寬哪一項。
