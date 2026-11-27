---
name: frontend-taste-publish
description: Save and publish updates to the user's personal frontend design taste. Use when the user asks to summarize a finished UI's style, update/upload/sync/push their frontend-taste GitHub repository, or turn a design into reusable preferences (整理风格、上传风格、更新设计偏好). Not for ordinary UI implementation without a save/upload request.
---

# Frontend Taste Publish

从真实实现和用户反馈中提炼可复用偏好，只发布 `DESIGN.md`。本 Skill 的调用本身就是上传授权；普通前端任务结束后不要自动推送。

## 步骤

1. **确认证据。** 阅读最终实现、相关样式和截图，并纳入用户对成品的明确评价。规范稿与实现冲突时以实现为准；区分 Core（通用交互）、主题皮肤、Domain（产品专属语义），不要把领域字段写成通用审美。

2. 将 `<skill-dir>` 解析为本 SKILL.md 所在目录，同步独立仓库：

   ```bash
   python3 "<skill-dir>/scripts/publish.py" sync
   ```

   默认目录是 `~/Projects/frontend-taste`，可用 `FRONTEND_TASTE_DIR` 覆盖；默认远端是 `Azhi-ss/frontend-taste`，可用 `FRONTEND_TASTE_REPO` 覆盖。

3. **先读现有 `DESIGN.md` 再编辑。** 保留仍然有效的偏好，只加入本次已验证的新规则或修正冲突。保持单一文件、面向 Agent 的可执行表达，不粘贴整份项目规范或大段源码，不写机器路径、凭证或私有业务数据。

4. 校验并审查完整差异：

   ```bash
   python3 "<skill-dir>/scripts/publish.py" check
   git -C "${FRONTEND_TASTE_DIR:-$HOME/Projects/frontend-taste}" diff -- DESIGN.md
   ```

   若当前就在完整仓库中，同时运行 `python3 -m unittest discover -s tests -v`。差异必须只包含预期的风格变化；若为空则停止，不制造空提交。

5. 确认 diff 后发布：

   ```bash
   python3 "<skill-dir>/scripts/publish.py" publish --reviewed --message "Update frontend taste: <本次变化>"
   ```

   发布脚本会再次验证远端、分支、内容和其他文件改动；它只允许从同步的 `main` 提交 `DESIGN.md`。

6. 返回仓库 URL、远端 commit 和 `content_sha256`。若 push 失败，区分“本地已提交”和“远端已更新”，不得把前者说成后者。

完成判据：GitHub `main` 包含预期 `DESIGN.md`，本地与远端 commit 一致，且记录了内容 SHA-256。
