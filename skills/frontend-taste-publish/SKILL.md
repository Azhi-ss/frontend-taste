---
name: frontend-taste-publish
description: Save and publish updates to the user's personal frontend aesthetic taste, visual themes (Comic, Cupertino Tonal, Scholarly Atlas, and Spatial Studio), google-labs-code/design.md specifications, DTCG design tokens, and reusable component modules. Use when the user asks to summarize a finished UI's style, distill a project's DESIGN.md back into their taste repo, save a theme or component, or update/upload/sync/push their frontend-taste GitHub repository. Not for ordinary UI implementation without a save/upload request.
---
# Frontend Taste Publish

将确认后的审美规则、业务项目中调顺眼的 `DESIGN.md`、四套主题（`comic` / `cupertino-tonal` / `scholarly-atlas` / `spatial-studio`）、W3C DTCG Tokens 或组件模块校验并归档至 `frontend-taste` 仓库。普通前端任务不自动触发；用户要求暂不发布/同步时仅执行本地修改与步骤 3 校验。

## 步骤

1. **拉取远端基线**（仅在干净工作区需要同步远端时执行；`<skill-dir>` 回退至 `${FRONTEND_TASTE_DIR:-$HOME/Projects/frontend-taste}/skills/frontend-taste-publish`）：

   ```bash
   python3 "<skill-dir>/scripts/publish.py" sync
   ```

2. **按 `google-labs-code/design.md` 规范分层归档（剥离具体项目业务名与私有数据）**：
   - **主题规范（`DESIGN.md` 与 `themes/<slug>.md`）**：严格保持官方 `google-labs-code/design.md` 两层结构——顶部 YAML front matter 包含 `version: "alpha"`、`name`、`description`、`colors`（含 `primary`，且所有色值均被 `components` 引用、零孤儿令牌）、结构化 `typography` 对象（定量样式含 `fontFeature: "'lnum' 1, 'tnum' 1"`）、`rounded`、`spacing`、`motion` 与 `components`（仅用官方 8 个属性且文本/背景对满足 WCAG AA `>=4.5:1`）；下方正文按官方章节顺序排列（`Overview → Colors → Typography → Layout → Elevation & Depth → Shapes → Motion & Micro-interaction → Voice & Content Strategy → Components → Do's and Don'ts`，总行数 `<= 260`）。
   - **配套令牌与零依赖组件**：同步更新 `themes/README.md`、`tokens/<slug>.dtcg.json`，以及 `components/<slug>/`（含 `README.md` 四节与纯 HTML + CSS 静态样式样张，统一消费 `--design-*` 变量）并登记至 `components/README.md`。

3. **本地自动化校验（内置 `@google/design.md` Schema + WCAG AA 对比度 + 孤儿令牌/断链检查）**：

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
