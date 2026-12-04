---
name: frontend-taste-publish
description: Save and publish updates to the user's personal frontend aesthetic taste, Comic visual style, and reusable component modules. Use when the user asks to summarize a finished UI's style, save a component, update/upload/sync/push their frontend-taste GitHub repository, or turn a design into reusable preferences (整理风格、保存组件、上传风格、更新个人审美). Not for ordinary UI implementation without a save/upload request.
---

# Frontend Taste Publish

从真实实现和用户反馈中提炼可复用的个人审美、Comic 主题细节与组件模块，发布 `DESIGN.md` 与经过审查的 `components/`。本 Skill 的调用本身就是上传授权；普通前端任务结束后不要自动推送。

## 步骤

1. **确认证据。** 阅读最终实现、相关样式和截图，并纳入用户对成品的明确评价。规范稿与实现冲突时以实现为准。

2. 将 `<skill-dir>` 解析为本 SKILL.md 所在目录，同步独立仓库：

   ```bash
   python3 "<skill-dir>/scripts/publish.py" sync
   ```

   默认目录是 `~/Projects/frontend-taste`，可用 `FRONTEND_TASTE_DIR` 覆盖；默认远端是 `Azhi-ss/frontend-taste`，可用 `FRONTEND_TASTE_REPO` 覆盖。

3. **先读现有文件，再按两层 + 组件职责归类：**
   - 跨皮肤、跨页面形态成立的排版、留白、反套路与交互原则 → 更新 `DESIGN.md` 的「个人审美底座」与「交互与动效品味」。
   - 漫画色彩、墨线、硬阴影、纹理与贴纸点缀规则 → 更新 `DESIGN.md` front matter tokens 与「Comic 风格主题」。
   - 可复用组件 → 新建或更新 `components/<slug>/`，并更新 `components/README.md` 索引。
   - 具体项目的页面骨架、业务 API、文案与产品专属领域逻辑 → 留在原项目，不写入个人设计库。

4. **组件保持小型参考模块。** 优先一份 HTML/CSS 或最小框架实现，并配 `README.md`，包含“使用场景、设计 Tokens、可访问性、参考实现”。组件消费 `--design-*` 语义变量，覆盖长文本、窄屏、reduced-motion 与 forced-colors；不粘贴整份项目代码，不写机器路径、凭证或私有业务数据。

5. 校验并审查完整差异：

   ```bash
   python3 "<skill-dir>/scripts/publish.py" check
   git -C "${FRONTEND_TASTE_DIR:-$HOME/Projects/frontend-taste}" diff -- DESIGN.md components
   ```

   若当前就在完整仓库中，同时运行 `python3 -m unittest discover -s tests -v`。差异只能包含预期的 `DESIGN.md` 与组件模块变化；若为空则停止，不制造空提交。

6. 确认 diff 后发布：

   ```bash
   python3 "<skill-dir>/scripts/publish.py" publish --reviewed --message "Update frontend taste: <本次变化>"
   ```

   发布脚本会再次验证远端、分支、内容、模块索引与文件范围，只提交已审查的设计资产。

7. 返回仓库 URL、远端 commit、DESIGN 的 `content_sha256` 和组件模块名。若 push 失败，区分“本地已提交”和“远端已更新”，不得把前者说成后者。

完成判据：GitHub `main` 包含预期的 DESIGN 与组件模块，本地与远端 commit 一致，模块可被 inject 按需读取。
