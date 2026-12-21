# Evidence Card · 文献溯源档案卡与考据原语

`scholarly-atlas` 主题（`--theme atlas`）下的**静态样式样张**，面向自然科学博物馆藏品档案、本体知识抽取以及标准/文献逐条引注核验场景。

## 使用场景

- 学科路径刊头、来源方签、透明底左铜线 `<blockquote cite>` 引注与三列对齐字段核验表（`.ft-spec-ledger`）。
- **典籍附注与原始卷宗折叠页（`<details class="ft-atlas-drawer">`）**：紧跟在 `.ft-evidence-card` 或 `.ft-table-wrap` 后时，通过 `:has(+ .ft-atlas-drawer)` 自动收平上方容器底部圆角与底边并无缝拼合；独立放置时添加 `data-standalone="true"`（`12px` 圆角）。右侧 `.ft-atlas-drawer__folio` 利用 CSS `[open]` / `:not([open])` `::after` 自动切换 `▴` / `▾`。
- **三态典籍考据书签方签（`.ft-atlas-pill`）**：采用 `4px` 档案微方签与 `2.5px` 左侧书签竖脊，通过 `data-state="fact | assumption | unknown"` 区分「文献实证 / 推导假设 / 待考阙如」。
- **纯 CSS Booktabs 对照落差条（`.ft-atlas-ab`）**：用于跨源条款覆盖率与置信度对比，`.ft-atlas-ab__row[data-winner="true"]` 标记主采信源；填充条 `.ft-atlas-ab__fill` 同时支持 CSS 变量 `--ab-pct` 与 `[data-pct="94 | 87 | 72 | 54 | 42"]` 属性选择器，避免 HTML 内联样式。
- **标准修订与谱系考据演进轴（`.ft-atlas-timeline`）**：以 `1px` 暖铜细丝串联 `.ft-atlas-timeline__step` 节点卡，通过 `data-step="kill | pivot | lock"` 编码废止旧标、条款修订与现行定本三种阶段状态。

## 设计 Tokens

直接复用 `themes/scholarly-atlas.md` 中已定义的纸本与矿物色 tokens（零孤儿色值）：

- 画布与纸层：`--design-paper`（`#f4f1ea`）、`--design-surface`（`#fffcf6`）、`--design-stage`（`#fffdf7`）、`--design-table-head`（`#f5f3ec`）
- 墨色与强调：`--design-primary`（`#263b3a`）、`--design-secondary`（`#5c6b66`）、`--design-accent`（`#296b68`）、`--design-accent-strong`（`#215855`）、`--design-accent-soft`（`#e9f0e9`）
- 铜色与细线：`--design-copper-ink`（`#965c39`）、`--design-copper-rule`（`#b57750`）、`--design-selected-copper`（`#b18a51`）、`--design-divider`（`#dddcd2`）、`--design-row-divider`（`#e6e4da`）
- 考据三态：`--design-success` / `--design-success-bg`、`--design-warning` / `--design-warning-bg`、`--design-error` / `--design-error-bg`
- 字体纪律：标题使用 `Noto Serif SC` `600`，所有数值、卷宗号、百分比与条款年代使用无衬线等高数字 `lining-nums tabular-nums`（`'lnum' 1, 'tnum' 1`）。

## 可访问性

- 折叠卷宗使用原生 `<details>` / `<summary>`，键盘可直接展开收起；`.ft-atlas-drawer > summary:focus-visible` 提供 `3px solid var(--design-focus-ring, rgba(181, 119, 80, 0.45))` 暖铜焦点环。
- 考据书签方签容器声明 `role="note"`，所有文字与背景色组合满足 WCAG AA（`>= 4.5:1`）对比度；`forced-colors: active` 下保留高对比边框、进度条与焦点环。
- 所有 `:hover` 样式包裹在 `@media (hover: hover) and (pointer: fine)` 中，避免触控设备粘滞悬停；`prefers-reduced-motion: reduce` 下移除全部过渡动画。

## 参考实现

- `evidence-card.html`：零 `<script>`、零 `style=""` 内联样式的完整静态样张，使用公开国标 `GB/T 16923` 变形铝合金场景。
- `evidence-card.css`：包含 4 项新增组件样式及无障碍回退规则，严禁引入旧式高低衬线数字字体。
