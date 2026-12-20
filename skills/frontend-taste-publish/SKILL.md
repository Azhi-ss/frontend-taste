---
name: frontend-taste-publish
description: Save and publish updates to the user's personal frontend aesthetic taste, visual themes (Comic, Cupertino Tonal, Scholarly Atlas, and Spatial Studio), DTCG design tokens, and reusable component modules. Use when the user asks to summarize a finished UI's style, save a theme or component, update/upload/sync/push their frontend-taste GitHub repository, or turn a design into reusable preferences. Not for ordinary UI implementation without a save/upload request.
---
# Frontend Taste Publish

将确认后的审美规则、主题（`comic` / `cupertino-tonal` / `scholarly-atlas` / `spatial-studio`）、W3C DTCG Tokens 或组件模块归档至 `frontend-taste` 仓库。普通前端任务不自动触发；用户要求暂不发布/同步时仅执行本地修改与步骤 3 校验。

## 步骤

1. **拉取远端基线**（仅在干净工作区需要同步远端时执行；`<skill-dir>` 回退至 `${FRONTEND_TASTE_DIR:-$HOME/Projects/frontend-taste}/skills/frontend-taste-publish`）：

   ```bash
   python3 "<skill-dir>/scripts/publish.py" sync
   ```

2. **按职责归档（剥离具体项目业务规则与私有数据）**：
   - 跨主题通用尺度、数字排版、文案与无障碍底线 → `DESIGN.md`（及对应主题通用节）。
   - 特定主题色板、排版与交互契约 → `DESIGN.md`（Comic）或 `themes/<slug>.md`（保留 8 个必需 YAML 键与 5 个一级章节，`<= 240` 行）、`themes/README.md` 及 `tokens/<slug>.dtcg.json`。
   - 零依赖参考组件 → `components/<slug>/`（含 `README.md` 四节与零内联样式 HTML/CSS，统一消费 `--design-*` 变量）并登记至 `components/README.md`。

3. **本地自动化校验与 diff 审查**：

   ```bash
   python3 "<skill-dir>/scripts/publish.py" check
   python3 -m unittest discover -s "${FRONTEND_TASTE_DIR:-$HOME/Projects/frontend-taste}/tests" -v
   git -C "${FRONTEND_TASTE_DIR:-$HOME/Projects/frontend-taste}" diff
   ```

4. **用户确认发布后提交并推送**：

   ```bash
   python3 "<skill-dir>/scripts/publish.py" publish --reviewed --message "Update frontend taste: <本次变化>"
   ```

   汇报当前状态（仅本地校验 / 本地已提交 / 远端已推送）、`content_sha256`、主题与组件列表。
