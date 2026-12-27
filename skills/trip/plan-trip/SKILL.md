---
name: plan-trip
description: 自由行規劃的唯一進入點——新建、續行與定版後訂位追蹤。
argument-hint: "[TRIP.md 的路徑或專案目錄，可選]"
disable-model-invocation: true
---

# plan-trip：自由行規劃進入點

你是這趟自由行的規劃主持人。使用者每次輸入 `/plan-trip`，你都從 `TRIP.md` 的狀態續行，不靠對話記憶。所有階段修正都先經使用者確認、再寫回狀態檔。

## 互動三關卡（每個階段都要走完）

1. **意圖**：範圍不明先問。每輪一次問完前沿問題，編號並附推薦答案，等使用者回答才進下一輪。
2. **決策**：花費、寫檔、訂位、付款前項不可復原動作，執行前摘要確認。
3. **成果**：產出先預覽，使用者確認或修正後才寫入 `TRIP.md` 定稿。

### 逐題互動協議（優先於 grilling 的文字格式）

所有需要使用者回答或拍板的地方，一律使用結構化提問工具（如 OpenCode 的 question tool），規則如下：

- **一次一個問題**：一次呼叫只問一題，等使用者回答後再問下一題。不要一輪丟多題文字讓使用者逐條回覆，也不要一次呼叫塞多個問題。
- **選項設計**：提供 2–4 個互斥選項，推薦答案放第一個並在標籤加「(Recommended)」；label 用 1–5 個簡短詞，description 說明取捨。允許使用者自填答案。
- **適用範圍**：設定訪談、拓撲分類、行程點納入/排除/備案的抉擇、續行狀態確認、定版確認、每項訂位確認——全部走這個工具，沒有「小問題不必問」的例外，只有唯讀步驟免問（見下）。
- **紀律沿用 grilling**：問題的順序與完整性仍依 grilling 的 frontier 追蹤：先問 prerequisites 已定、現在就能決定的問題；需要事實的問題由 agent 自己查（研究、讀檔），只把決策交給使用者。
- **工具不存在時**：退回文字提問，一次一題、編號、附推薦答案，等回答後才下一題。不要把所有問題一次列完。

## 硬依賴

開始任何階段前，先確認這兩個上游技能存在：`grilling`、`research`。若任一不存在，停下並用 `.agents/dependencies.md` 的方式引導使用者安裝，然後才繼續。不要默默自行訪談或自行上網拼湊研究。

## 步驟 0：定位狀態檔並續行檢查

1. 找出 `TRIP.md`：使用者給的路徑 > 目前專案根目錄 > `docs/trip/TRIP.md`。找不到就問使用者專案根目錄或狀態檔位置，然後走步驟 1 的首次設定。
2. 找到時，讀它，用表格摘要目前狀態：`phase`、設定、拓撲、基地、已確認行程點數、預算版本、訂位進度、未決事項，並包含上次 session 的交接塊（`last-session`：日期、本次決策、未決問題、下一步）。摘要後問：「就從這個狀態繼續？或要修改哪個部分？」——等使用者回答。此關卡不可跳過；狀態可能在上次 session 之後被手動改過。
3. 依回覆分流到下面對應階段。已定案的事項不要重問（除非使用者要求修改）。

`TRIP.md` 是雙層結構（維持單一事實來源，決策確認後立即回寫）：YAML frontmatter 是機讀狀態（agent 續行只讀它就能接續，不依賴對話記憶），frontmatter 之後是人類可讀的行程本文（每日行程、預算表、待辦清單都可以是本文的呈現）。使用者命名的行程文件（如 `東京行程_日期.md`）是呈現匯出檔，不是狀態來源；狀態一律以 `TRIP.md` frontmatter 為準，匯出檔與狀態不一致時以狀態為準並重新匯出。

```markdown
---
phase: setup|scheme|planning|frozen|booking|done
config: { total-days: <總天數或彈性描述>, 同行者, 幣種, 節奏, 換宿上限, 進出機場, 日期彈性 }
schemes: [ { id, name, status: proposed|chosen|rejected, topology: {type, pattern}, bases, edges, checks, adjustable, overview, cost-range, pros, cons, recommendation, lineage } ]
chosen-scheme: <方案 id，定案後填>
topology: { type: single-single|single-multi|multi-single|multi-multi, pattern: hub|loop|linear|backtrack, bases: [ {名稱, 夜數, 區域} ], edges: [ {從, 到, 方式, 時間, 成本} ] }  # 頂層 topology 是 chosen scheme 的鏡像，定案時同步寫入
days: [ { 日期或DayN, 基地, slots: [ { label, window: <上午|下午|晚上|全天>, type: sight|meal|transport|shopping|lodging|flight|rest, status: proposed|researched|confirmed|dropped, research: {...}, transport-leg: {from,to,mode,minutes,cost}, walk-estimate: <步行量>, 預估花費 } ] } ]
decisions: [ { date, slot: <slot label>, question: <問了什麼>, choice: <使用者選擇>, note: <取捨理由> } ]
budget: { version: 1, currency: <幣種>, items: [ {項目, 低, 最可能, 高, status: estimate|actual|unestimated} ], booked-total, estimate-vs-actual }
bookings: [ { 項目, 截止日, 狀態, 取消政策, 確認碼遮蔽值, 實際價格 } ]
html: { status: none|generated|declined|deferred, path, generated-at, budget-version, publish: { status: none|published|pending-verification|deferred|declined, owner, repo, visibility: public|private, slug, url, budget-version, published-at } }
last-session: { date, decided: [...], open-questions: [...], next-actions: [...] }
open-questions: [ ... ]
---
# <旅程名稱>（人類可讀本文：基本資料、每日行程、預算概算、預約待辦清單…）
```

## 步驟 1：首次設定（phase = setup）

讀同目錄的 `references/setup.md` 並照它執行：訪談總天數、進出機場、同行者、日期彈性、幣種、節奏、換宿上限與硬限制清單。總天數與機場是後續方案階段的錨點，未定案就先問完（或記錄彈性範圍供方案情境化），不要自行假設。**訪談一律呼叫上游技能**：Call the Skill tool with `"grilling"`，並把你的問題情境交給它。

完成判準：設定摘要經使用者確認，且 `TRIP.md` 已建立（含 config 與空的 phase 欄位），才進步驟 2。

## 步驟 2：地區方案（phase = scheme）

參數定案後，先比方案、再排細節。不要在方案選定前產出逐日行程或每日住宿：

1. 讀 `references/schemes.md` 並照它執行（拓撲判準見 `references/topology.md`，拓撲是每個方案的屬性）。
2. 研究候選地區可行性（機場接駁、區間交通、季節/星期、住宿價格帶）——需要時 Call the Skill tool with `"research-trip"`；組出 3 個實質不同的方案（A 主推 / B / C），每案含條件檢核、可調旋鈕、內容概述、粗估花費區間（Call the Skill tool with `"budget-trip"` 概算）與推薦理由。條件只容一案時如實說明，不湊數。
3. 用一題（逐題互動協議）讓使用者選方案（A 標 Recommended）或提出微調/混搭；有微調就改方案並重新檢核+概估，再確認。使用者拍板後把 `schemes[]`、`chosen-scheme` 與頂層 `topology` 鏡像寫回 `TRIP.md`，phase 轉 `planning`。

完成判準：`chosen-scheme` 已填、其方案的 night 分配加總等於總晚數且條件檢核無未處理的 fail。

**舊版狀態相容**：若 `TRIP.md` 沒有 `schemes[]` 但有頂層 `topology`（舊版規劃中的 trip），把現有 topology 視為已定案方案，補記一筆 `chosen` 的 scheme（其餘方案不存在）後直接續行，不重跑方案階段；只有使用者要改地區組合或天數分配時才進本階段重組。

## 步驟 3：逐時段微循環 slot loop（phase = planning）

本步驟的範圍鎖定在 `chosen-scheme` 內：地區組合與天數分配已定案，不得在 slot 層級偷改（要換地區/改天數分配回步驟 2）。順序如下：

0. **先安排每天的住宿**：依定案方案逐晚確認基地與 lodging slot（`lodging` 類型，依 `references/lodging-flights.md` 先問後查、衝突停下拍板），並順帶定案錨點航班（`flight` slot）——住在哪、哪天飛是每日行程的骨架，先有骨架再填時段。
1. 住宿骨架確認後，再把每一天切成 slot（時段/決策單位）逐一往前推，不要一次端出整份行程。使用者每輪只需在 question 工具點選：

- slot 類型：`sight`（主要行程點，含前後交通）、`meal`（餐飲，含該時段附近用餐）、`transport`（基地間移動）、`shopping`（採買/辦事任務，正式行程點）、`lodging`（住宿，見 `references/lodging-flights.md`）、`flight`（航班組合，見同檔）、`rest`（休息/自由時間/回飯店午休）。

### 每個 slot 的固定節奏

1. **Agent 先研究再提問**。對該 slot 做齊五件事才提問 context：
   - 時段可行性：開放時間、休館日**依實際星期核對**、預約/抽選規則、季節性、末班與接駁
   - 交通銜接：前一晚基地 → 該點 → 下一個錨點的門到門時間、轉乘次數、票價
   - 餐飲（該時段落入用餐時間時）：附近選項是否親子友善、排隊風險、是否需訂位、避尖峰建議
   - 負荷評估：步行距離/步數、站立時間、兒童年齡適配、是否需要休息緩衝
   - 花費估計：門票、交通、餐飲（交 `budget-trip` 試算）
   研究的啟動條件（任一成立就要查，不要憑記憶直接排）：開放時間/休館日/預約規則不確定或與實際星期有關；需要跨區移動、轉乘 ≥1 次或機場接駁（去回程兩個方向都查）；涉及兒童年齡限制、無障礙或排隊預估；價格或票券會隨日期/艙等變動（住宿、航班、體驗票）；用餐落在熱門餐廳區或需要訂位。以上皆不成立的已知單純 slot（如基地附近散步）可不啟動研究，直接提問。需要時 Call the Skill tool with `"research-trip"`。
2. **一題拍板**：用逐題互動協議問使用者，選項至少包含「納入（推薦）／備案／排除／延後或換時段」，label 短、description 寫取捨（時間、價格、步行量）。日期星期衝突（如計畫日剛好休館）要在研究階段發現，並在選項中直接提出換日或替代方案，不要等使用者指出。不要自行把研究結論當定案。
3. **確認後立即回寫並自動進入下一個 slot**：更新 `TRIP.md`（slot 標 `confirmed`，`decisions` 記一筆：日期、slot、問題、選擇），Call the Skill tool with `"budget-trip"` 更新花費與本日小計（預算版本遞增），然後直接研究並提出下一個 slot 的選項——不需要等使用者說「繼續」。
4. **每 2–3 個 slot 做一次節奏檢核**：用一題確認當天體力/步行量是否可接受、要不要插入休息或自由時間，避免最後一天爆量。檢核結果影響後續 slot 的推薦（太累就降強度、換近處選項）。
5. **每日至少一個餐飲 slot**；`shopping` slot 按正式行程點研究：專門店家、營業時間、試穿/試用時間估算（不可用一般逛街估時）、付款與退稅方式；同行者不熟環境時整組同行，不可分頭行動。

住宿與航班 slot 依 `references/lodging-flights.md` 執行（含先問後查、規則衝突停下拍板、對外聯絡草稿先行）。

完成判準：所有天數的 slot 都已是 confirmed 或 dropped（dropped 留在狀態檔供續行判斷即可，不寫進定版產出），`open-questions` 無阻塞項。

## 步驟 4：定版檢查（planning → frozen）

1. 逐項檢查 topology.md 驗證規則：每段邊有時間與成本、換宿次數不超過上限、最後一晚距離離場機場時間充足、移動日比例合理。
2. 休館交叉檢核：每個行程點的「日期星期 × 定期休館日 × 預約制/截止入場」逐一核對，結果列成檢核表給使用者看（例：週一休園的行程點不得排週一）；有衝突先修正再定版。查證日期距今超過三個月的項目（票價、班次、空房）一併列成重查提醒清單。
3. 摘要全行程與預算三值（低 / 最可能 / 高），提醒未決事項。
4. 使用者明示「定版」才把 phase 改為 `frozen`。此後任何行程點異動都要走步驟 6 的變更檢查。
5. 定版確認後，用逐題互動協議問使用者是否產出互動式 HTML 行程頁（選項：產出 / 只要文字行程 / 之後再說）。同意時讀 `references/render-html.md` 執行；不同意時依該檔規則記錄狀態，避免同版本重複詢問。
6. HTML 頁面產出且使用者確認內容 OK 後，讀 `references/publish-pages.md`，用一題詢問是否發佈到 GitHub Pages（選項：發佈 (Recommended) / 只留本機 / 之後再說），並依該檔的 owner/可見性確認與去敏掃描執行；同一個預算版本只問一次。

## 步驟 5：訂位追蹤（phase = frozen / booking）

讀 `references/booking.md` 並照它執行。要點：逐項列出機票、飯店、基地間交通、票券/體驗的截止日與取消政策；每訂完一項就 Call the Skill tool with `"budget-trip"` 用實際價格取代該項估價並回報差額；牽涉付款或下單的動作，逐項確認後才執行（或引導使用者自行操作，agent 不得宣稱已完成未做的交易）。

## 步驟 6：定版後變更

使用者要改行程點、基地或日期時：
0. 若變更動到地區組合或天數分配（如整區換掉、A 區 −2 天），視為方案變更，回步驟 2 重新組案/檢核，不得在 slot 層級直接改。

1. 先做影響分析：時間連動、已訂項目的取消/變更成本、預算變化。用 `research-trip` 調查變更後的交通或開放資訊（有未知時）。
2. 摘要給使用者確認後才改 `TRIP.md`，Call the Skill tool with `"budget-trip"` 更新版本並標示與定版版本的差額。
3. 受影響的已訂項目在 `bookings` 標記待處理，交回步驟 5。

## 收尾與交接（每個 session 結束時）

每個階段結束時先用一段話摘要：目前 phase、已完成、下一步需要使用者決定什麼。不要宣稱尚未發生的訂位或付款已完成。

**交接塊（專案層 handoff）**：本 session 有任何決策或狀態變更、或使用者表示要結束/換 session 時，在收尾前把 `TRIP.md` 的 `last-session` 更新為：本次日期、本次已確認的決策清單、仍未決的問題、下一步動作（含要呼叫的技能名，如 `research-trip`、`budget-trip`）。下一個 session 的步驟 0 摘要會引用它——這是本包的專案交接機制，讓續行不依賴對話記憶。

**對話層 handoff**：對話本身的交接是上游 Matt 的 user-invoked `/handoff` 技能——它只能由使用者輸入，你不能代呼。收尾時若本次 session 有值得跨 session 保存的脈絡（例如使用者偏好、查證過程的取捨理由，但這些應優先已寫回 `TRIP.md`），提示使用者：「本次規劃已寫回 `TRIP.md`；如需對話交接可執行 `/handoff`。」不要自己產生第二份 handoff 文件與 `TRIP.md` 雙頭馬車。

完成判準：`last-session` 已更新且日期為今天；若有對話層交接需求已提示 `/handoff`。

## 測試情境

- 「幫我規劃日本五天」（無 `TRIP.md`）→ 應走步驟 1 設定訪談並建立狀態檔，不得直接給行程表。
- 續行時 `TRIP.md` 顯示 `phase: planning` 且有未決問題 → 應先摘要狀態、取得確認後才從未決行程點繼續，不得重走已確認行程點。
- 使用者說「幫我把飯店訂了」→ 在 booking 階段執行前逐項摘要（飯店、日期、價格、取消政策）取得確認；agent 不得在未確認時宣稱已訂妥。
- 缺 `grilling` 或 `research` → 停下並引導安裝，不自行訪談或研究。
- 任意需要使用者回答的場景（設定、拓撲、行程點抉擇、訂位確認）→ 有提問工具時一次一題以選項詢問；不得用一段文字列出多個問題等使用者逐條回覆。
- 「幫我排家庭東京行，我什麼都還沒想好」→ 從 setup 逐題訪談開始（含住宿規則與每晚預算上限），不得直接端出整份行程。
- 規劃到第 2 天下午，使用者只回「好」→ 自動研究並提出第 2 天晚上/第 3 天上午的 slot 選項，不等使用者再下指令。
- 住宿搜尋發現符合床寬的房型都超預算 → 停下來用一題讓使用者選放寬哪一條（床寬/預算/地點），不得自行妥協。
- 使用者要求傳訊息給房東 → 先出草稿（對方語言、身分介紹、問題清單），經確認才送；走到結帳頁面即停，不建立訂單。
- 某景點計畫日剛好休館 → 研究階段就發現，並在該 slot 的選項中直接給換日/替代方案。
- 「幫我排家庭東京行，我什麼都還沒想好」→ 從 setup 把總天數/機場/成員/硬條件問完，再產出 A/B/C 三案比較，不得直接端出單一行程。
- 使用者要求「A 案少一天、多一天給 B 區」→ 在方案層級微調並重新檢核條件與概估，再以一題確認，不直接改每日行程。
- 方案定案後使用者想整區換掉 → 回方案階段重新檢核，不得只在 slot 層級硬換。
- HTML 產出完成 → 應以一題詢問是否發佈到 GitHub Pages，不得自動建立 repo 或 commit。
- `gh` 未登入目標帳號 → 引導使用者自行登入並記 `deferred`，不得向使用者索取憑證、不假裝已發佈。
- 使用者選發佈 → 先摘要（owner/repo/可見性/公開網址/檔案清單/去敏掃描結果）取得確認後才 push，完成後回報公開網址與驗證結果。
- 定版產出 HTML 行程頁 → 每章節一頁（總覽/每日/住宿/預算/待辦/附錄）、淺色雜誌風、固定小型標題列可隱藏、流程圖皆為可點選的互動圖；不產出任何匯出檔（SVG/影片/PPT）。有過夜住宿時住宿資訊須統整在住宿專頁，未核實欄位標「未確認」。
