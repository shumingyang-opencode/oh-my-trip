# 發佈報告到 GitHub Pages

HTML 行程頁經使用者確認 OK 之後，用一題詢問是否發佈到專用的 output repo 的 GitHub Pages，讓使用者在外出時用手機直接閱讀（不需要本機開伺服器）。

前提：output repo **只放去敏後的 HTML 報告**。原始碼私密與否不影響網站可見性——Pages 網站本身就是公開的（有連結就能看）。預設用 **public repo**（免費帳號即可、訂閱失效不會下線）；private repo 只在 owner 帳號方案支援且使用者明確選擇時使用（保護 git 歷史不被公開回溯，代價是方案失效時站台可能下線）。

## 觸發與詢問

- 時機一：步驟 4 的 HTML 頁面產出且使用者確認內容 OK 之後。
- 時機二：報告更新（步驟 5/6 重新生成）且 `html.publish.status` 為 `published` 時，詢問是否同步發佈新版。
- 用逐題互動協議問一題，選項：
  - `發佈到 GitHub Pages (Recommended)`
  - `只留本機`
  - `之後再說`
- 使用者選後兩者：記 `html.publish: { status: declined|deferred, budget-version: <當時版本> }`；同一個預算版本只問一次，版本變更才再問。

## Owner 與可見性確認（決策關卡）

執行任何建 repo / push 動作前，先摘要並取得確認，摘要必須包含：

- owner 帳號與 repo 名稱、可見性（public / private）
- 公開網址預覽：`https://<owner 小寫>.github.io/<repo>/<trip-slug>/`
- 將 commit 的檔案清單（白名單，見下）
- 警示：網站任何人有連結可讀；public repo 的 git 歷史一旦 push 無法真正撤回（刪除後瀏覽者仍可回溯 clone）；private repo 若日後方案失效，站台可能下線

Owner 選擇優先序：`TRIP.md` 的 `html.publish.owner` 已指定 > 目前 `gh` active 帳號 > 其他已登入帳號（以一題詢問，推薦選項放支援的帳號）。Repo 名稱優先序：`html.publish.repo` 已指定 > `oh-my-trip-output`（技能 repo 名 + `-output`）> 行程專案目錄名 + `-output`。

帳號操作規則：

- 兩個目標帳號若都已在 `gh` 登入，經確認後用 `gh auth switch --user <target>` 切換，並以 `gh api user --jq .login` 核對一致才繼續；流程結束（或失敗）切回原本 active 帳號。
- 目標帳號未登入時，停下引導使用者在終端機自行 `gh auth login`，agent 不在對話中索取或輸入任何憑證。使用者不處理就記 `deferred` 只留本機。
- `gh` 找不到時同理：引導安裝，記 `deferred`，不假裝已發佈。

## Repo 內容白名單（只放 HTML 報告）

只允許下列檔案進 output repo：

- 根目錄列表頁 `index.html`（列出所有已發佈旅程；更新時保留既有條目，只增改本筆）
- `<trip-slug>/` 下 archify 產出的 **`.html` 章節頁面**（`index.html` 總覽、`day-<N>.html` 每日頁、`lodging.html` 住宿專頁、`budget.html`、`todos.html`、`appendix.html`）

明確排除：`TRIP.md`、`itinerary.md`、`.archify/` 候選檔、研究筆記、草案、`decisions` 紀錄，以及任何非 `.html` 的附帶檔案。若 archify 產出引用了同目錄的外部資產檔，停下向使用者說明，不要默默把非 HTML 檔放進白名單。

## 去敏檢核（發佈前必做）

把待發佈檔案先複製到 staging 目錄再檢核（不要直接對行程專案目錄下手）：

1. **模式掃描**（命中任一即停下回報，不發佈）：
   - `(?i)confirmation code|確認碼|訂單號|訂位代號|票號|passport|護照|身分證|信用卡|password|密碼|token|secret|api[_-]?key`
   - email 格式 `[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}`
   - 電話格式（台灣手機/市話等常見格式，寧可寬一點誤報也不能漏）
2. **人工核對**：旅客只顯示人數與年齡組成、不出現姓名；沒有文件名稱以外的個人聯絡資訊；待辦清單不含確認碼。
3. 掃描範例指令：
   ```bash
   grep -RInE "(confirmation|確認碼|訂單號|訂位代號|票號|passport|護照|身分證|信用卡|password|token)" "$STAGING" || echo "patterns-ok"
   grep -RInE "[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}" "$STAGING" || echo "emails-ok"
   ```
4. push 成功後再抓一次公開網址內容（根列表頁與本旅程總覽頁）重掃，確認真正上線的內容是去敏版。

## 執行流程

1. **前置**：`gh auth status` 確認目標帳號已登入；依上節切換並核對 active 帳號（記下原 active 供結束時還原）。任一帳號未登入或 `gh` 缺失 → `html.publish.status: deferred`，結束，只留本機。
2. **建 repo**：`gh repo view <owner>/<repo>` 不存在才建——預設 `gh repo create <owner>/<repo> --public`；使用者明確選 private 且方案支援才用 `--private`。建立 private 失敗（方案不支援）時停下，以一題詢問是否改 public，不得默默降級。repo 已存在但可見性與本次選擇不符時，停下詢問，不擅自更改可見性。
3. **Clone 與複製**：clone 到行程專案同層目錄（避免巢狀 repo）。只把白名單檔案複製到 `<trip-slug>/`；根 `index.html` 讀現有內容合併本筆條目（旅程名、日期、連結、更新日期），不存在才新建簡單列表頁。
4. **Commit**：只 `git add` 白名單路徑（`index.html` 與 `<trip-slug>/*.html`），禁用 `git add -A`。訊息格式：`trip(<slug>): publish itinerary v<budget-version>`。push 到 `main`。
5. **啟用 Pages**：先 `gh api repos/<owner>/<repo>/pages` 查詢；404（未啟用）才以 legacy 模式啟用：
   ```bash
   gh api -X POST repos/<owner>/<repo>/pages -f build_type=legacy -F source[branch]=main -F source[path]=/
   ```
6. **驗證**：輪詢公開網址直到 HTTP 200（每次間隔約 10 秒、上限約 3 分鐘）。逾時未建成記 `pending-verification`，下次續行（步驟 0）時覆核；只有拿到 200 才回報「已發佈」。 Pages subnet 延遲屬正常，不要因第一次 404 就重複建立。
7. **回寫與還原**：`html.publish: { status: published|pending-verification|deferred|declined, owner, repo, visibility, slug, url, budget-version, published-at }` 寫入 `TRIP.md`；切回原本 active 帳號。

## 更新已發佈報告

報告重新生成（新 budget 版本或內容變更）且 `html.publish.status` 為 `published` 時，一題詢問是否同步發佈；同意後以同 slug 覆寫 `<slug>/*.html`、更新列表頁條目日期，commit 訊息格式相同。未發佈過的旅程不主動建立 repo。

## 失敗處理總則

- 任何一步失敗（登入、建 repo、push、Pages 啟用）都不得宣稱已發佈；在 `html.publish.status` 記下實際狀態與原因，只留本機報告，規劃流程不受影響。
- 已經 push 但掃描後發現問題：立即告知使用者該版本曾公開（public 歷史無法撤回），並依其決定處理（改版覆蓋內容、必要時私密化 repo——可見性變更亦須經確認）。

## 測試情境

- HTML 產出完成 → 應以一題詢問是否發佈，不得自動建立 repo 或 commit。
- `gh` 未登入目標帳號 → 引導使用者自行登入並記 `deferred`，不得索取憑證、不假裝已發佈。
- 使用者選發佈 → 先摘要（owner/repo/可見性/公開網址/檔案清單/掃描結果）取得確認後才 push，完成後回報公開網址與 HTTP 驗證結果。
- 待發佈 HTML 中含確認碼字樣 → 掃描命中即停，指出位置，不發佈。
