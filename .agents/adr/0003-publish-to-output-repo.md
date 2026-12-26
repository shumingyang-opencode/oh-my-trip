# ADR 0003：報告發佈到獨立的 `<name>-output` repo（GitHub Pages）

## 背景

HTML 行程頁在旅行途中用手機閱讀最方便，但本機檔案需要開伺服器或傳檔案。GitHub Pages 可直接以網址閱讀，且不需要本機服務。

## 決策

- 報告發佈到**獨立於技能 repo 與行程專案**的 output repo（預設 `<技能 repo 名>-output`，如 `oh-my-trip-output`），一個 output repo 可放多個旅程（根列表頁 + 每旅程 `<slug>/`）。
- 該 repo **只放去敏後的 HTML 報告**（根列表頁與每旅程的產出 `.html`）；`TRIP.md`、研究筆記、草案等原始檔永不進版控。
- 可見性預設 **public**（免費帳號即可、方案失效不會下線）；private 僅在 owner 帳號方案支援且使用者明確選擇時使用。
- 發佈前必經去敏掃描與決策摘要確認；發佈後再抓公開網址複掃一次。
- 細節流程見 `skills/trip/plan-trip/references/publish-pages.md`。

## 理由

- 技能 repo 是程式碼、行程專案是個人資料、output repo 是公開成品——三者分離，任何一邊的版控都不會污染另一邊。
- 公開 repo 的 git 歷史不可真正撤回是主要風險，因此白名單＋掃描是發佈的硬關卡；private 只是額外的歷史保護選項，不是必要條件。
- 不把發佈做成必經流程：只留本機是合法選項，缺 `gh`/未登入一律降級 `deferred`。

## 後果

- 多帳號環境下要處理 owner 確認與 `gh` 帳號切換（切換前後核對並還原）。
- 報告更新需再問使用者是否同步發佈；同 slug 覆寫，歷史版本在該 repo 的 git 紀錄中。
