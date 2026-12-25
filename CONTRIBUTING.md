# Contributing

## 新增或修改技能

1. 先讀 [`AGENTS.md`](./AGENTS.md) 與 [`.agents/invocation.md`](./.agents/invocation.md)。
2. 技能放在 `skills/trip/`（旅遊領域）或 `skills/productivity/`（基礎設施），目錄：`skills/<bucket>/<name>/SKILL.md`，目錄名 = frontmatter `name`。
3. 命名：動詞-trip（如 `plan-trip`）。基礎設施技能可用 `install-`、`setup-` 前綴。
4. 依賴其他技能時，用 Skill tool 呼叫寫法（見 invocation.md），且只能呼叫 model-invoked 技能。
5. 每個技能結尾附測試情境，並實際以一個 agent 呼叫驗證一次。

## 本 repo 以外的事情

- 本包外部依賴 [mattpocock/skills](https://github.com/mattpocock/skills) 的 `grilling` 與 `research`，不複製其原文（見 `.agents/dependencies.md`、ADR 0002）。
- 行程狀態寫入使用者專案的 `TRIP.md`，本 repo 內不存放任何使用者行程。

## 驗證安裝腳本

在沙箱中測試，不要直接動你真實的 `~/.agents/skills`：

```bash
TMPHOME=$(mktemp -d)
mkdir -p "$TMPHOME/.agents/skills/grilling" "$TMPHOME/.agents/skills/research"
touch "$TMPHOME/.agents/skills/grilling/SKILL.md" "$TMPHOME/.agents/skills/research/SKILL.md"
HOME="$TMPHOME" ./scripts/install.sh --global --dry-run
HOME="$TMPHOME" ./scripts/install.sh --global
HOME="$TMPHOME" ./scripts/install.sh --global --list
HOME="$TMPHOME" ./scripts/install.sh --global --uninstall
```
