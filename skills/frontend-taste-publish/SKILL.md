---
name: frontend-taste-publish
description: Save and publish updates to the user's personal frontend aesthetic taste, visual themes (Comic, Cupertino Tonal, and Scholarly Atlas), DTCG design tokens, and reusable component modules. Use when the user asks to summarize a finished UI's style, save a theme or component, update/upload/sync/push their frontend-taste GitHub repository, or turn a design into reusable preferences (整理风格、沉淀主题、保存组件、上传风格、更新个人审美). Not for ordinary UI implementation without a save/upload request.
---

# Frontend Taste Publish

从真实实现和用户反馈中提炼可复用的个人审美底座、视觉主题（`comic` / `cupertino-tonal` / `scholarly-atlas`）、W3C DTCG Tokens 与组件模块，校验后发布至 `frontend-taste` 仓库。普通前端实现任务结束后不要自动推送。

## 步骤

1. **确认设计证据**：核对最终实现代码、样式变量、对比度与视觉稿，纳入用户明确确认的审美决策；规范稿与实现冲突时以实现为准。

2. **同步本地仓库**（将 `<skill-dir>` 解析为本 `SKILL.md` 所在目录；若当前环境仅托管单文件 `SKILL.md`，回退至 `${FRONTEND_TASTE_DIR:-$HOME/Projects/frontend-taste}/skills/frontend-taste-publish`）：

   ```bash
   python3 "<skill-dir>/scripts/publish.py" sync
   ```

3. **先读现有规范，再按职责分层归档**：
   - 跨所有皮肤通用的构图秩序、行宽尺度、反套路禁令与无障碍规则 → 更新 `DESIGN.md`（及对应主题）的「个人审美底座」「交互与动效品味」「响应式与可访问性」。
   - `Comic` 主题色板、矢量墨线与底座锚定硬阴影规则 → 更新 `DESIGN.md` 的 YAML front matter、「Comic 风格主题」及 `tokens/comic.dtcg.json`。
   - `Cupertino Tonal`、`Scholarly Atlas` 或新并列主题的色板、字体层级与交互契约 → 更新 `themes/<slug>.md`（保留必需的 8 个 YAML front matter 键与 5 个一级章节）、`themes/README.md` 索引及 `tokens/<slug>.dtcg.json`。
   - 小型可复用组件 → 新建或更新 `components/<slug>/`（含 `README.md` 必需四节与最小 HTML/CSS 参考实现），并登记到 `components/README.md`。
   - 具体项目的业务路由、接口与私有数据留在原项目内，不写入风格仓库。

4. **执行自动化校验与完整 diff 审查**：

   ```bash
   python3 "<skill-dir>/scripts/publish.py" check
   python3 -m unittest discover -s "${FRONTEND_TASTE_DIR:-$HOME/Projects/frontend-taste}/tests" -v
   git -C "${FRONTEND_TASTE_DIR:-$HOME/Projects/frontend-taste}" diff -- DESIGN.md themes tokens components
   ```

   确保所有主题包含 `<!-- frontend-taste:v1 -->` 与完整必需章节，组件消费 `--design-*` 语义变量（零硬编码孤儿色值）并覆盖触屏 `:hover` 门控、移动端 `16px` 输入防缩放、`prefers-reduced-motion` 与 `forced-colors`。

5. **确认无误后发布**：

   ```bash
   python3 "<skill-dir>/scripts/publish.py" publish --reviewed --message "Update frontend taste: <本次变化>"
   ```

6. **汇报结果**：返回仓库 URL、最新远端 commit、`DESIGN.md` 及更新主题的 `content_sha256`、主题列表与组件模块名；若远端推送受阻，明确区分「本地已提交」与「远端已更新」。
