# ADR 0001：單一進入點 `plan-trip`

## 背景

自由行規劃橫跨設定、拓撲分類、逐行程點研究、預算試算、訂位追蹤等多個階段，使用者需要記住每個階段的技能名與調用時機， cognitive load 高，且階段間狀態靠對話記憶，換 session 即遺失。

## 決策

- 只有一個 user-invoked 進入點：`/plan-trip`。它同時負責首次設定、續行判斷（讀 `TRIP.md`）、拓撲分類、逐點規劃循環與定版後訂位追蹤。
- 原本的 setup / router / booking 職責併入 `plan-trip` 的 `references/`（`setup.md`、`topology.md`、`booking.md`），主檔只保留主流程與狀態機。
- `research-trip`、`budget-trip` 維持 model-invoked 內部技能，由 `plan-trip` 以 Skill tool 呼叫，可在循環中反覆觸發。
- `install-oh-my-trip` 例外獨立：進入點技能在安裝前不存在，無法自舉。

## 後果

- 使用者只需記一個指令，且所有續行都以 `TRIP.md` 為單一事實來源。
- `plan-trip` 主檔必須嚴守漸進式揭露，各階段細節下放 `references/`，否則膨脹成上帝技能。
- 新增階段時，先評估能否併入 `plan-trip` 的參考模組；只有需要模型自行觸發的獨立能力才另立 model-invoked 技能。
