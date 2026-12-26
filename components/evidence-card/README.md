# Evidence Card · 文献溯源档案卡、原文慢读流与考据原语

`scholarly-atlas` 主题（`--theme atlas`）下的**静态样式样张**，面向自然科学博物馆藏品档案、本体知识抽取、PDF 原文慢读以及文献逐条引注核验场景。

## 使用场景

- **先立支撑结论，再摆完整句摘录（`.ft-evidence-claim` + `.ft-evidence-quote`）**：标题下方先展示一行平实**支撑结论（Claim Anchor）**，点明该引注在证明正文哪一句论断（外文摘录亦可一眼看懂用途）；`<blockquote cite>` 原文须补齐至完整句界，来源标签（`.ft-source-tag`）使用读者可懂的自然词（`本地文献` / `原文实证` / `页码定位` / `公开标准`），严禁露出内部流水线词或哈希 ID。
- **PDF / 档案原文慢读抽屉（`.ft-atlas-reader`）**：同一物理页（`第 N 页`）仅在换页处渲染一次轻量细线分隔条（`.ft-atlas-page-break`，禁每段重复贴页码徽标），段落号（`¶N` / `¶N–M`）退居浅色页边角标（`.ft-atlas-para-num`）；同页连续短碎块自动聚合为紧凑结构化表卡（`.ft-atlas-frag-table`），同时保留每个单元格对应的底层原始段落锚点（`.ft-atlas-frag-table__anchor`）与命中高亮（`.ft-atlas-hit` / `[data-hit="true"]`）。
- **次级引导与检索轨迹默认单行收起（`<details class="ft-atlas-drawer">` + `.ft-atlas-trace` + `.ft-atlas-doc-chip`）**：正文可读后，跨范围建议看板与多步检索轨迹默认不加 `open` 以单行摘要横条收起，不与 `65ch` 主阅读流争抢注意力；轨迹步骤按语义合并同类查阅动作，文献芯片映射为人类可读的 `《文献标题》`，严禁裸露内部文件哈希编码或 `exit 0` 等命令退出码。紧跟在 `.ft-evidence-card` 或 `.ft-table-wrap` 后时通过 `:has(+ .ft-atlas-drawer)` 自动无缝拼合底部圆角；独立放置时添加 `data-standalone="true"`。
- **三态典籍考据书签方签（`.ft-atlas-pill`）**：`4px` 档案微方签与 `2.5px` 左侧书签竖脊，通过 `data-state="fact | assumption | unknown"` 区分「原文实证 / 推导假设 / 待考阙如」。
- **纯 CSS Booktabs 对照落差条（`.ft-atlas-ab`）与标准演进轴（`.ft-atlas-timeline`）**：跨源覆盖率对照（支持 `--ab-pct` 与 `[data-pct]`）及 `kill | pivot | lock` 三态修订演进轴。

## 设计 Tokens

直接复用 `themes/scholarly-atlas.md` 中已定义的纸本与矿物色 tokens（零孤儿色值）：

- 画布与纸层：`--design-paper`（`#f4f1ea`）、`--design-surface`（`#fffcf6`）、`--design-stage`（`#fffdf7`）、`--design-table-head`（`#f5f3ec`）
- 墨色与强调：`--design-primary`（`#263b3a`）、`--design-secondary`（`#5c6b66`）、`--design-text-tertiary`（`#74817c`）、`--design-accent`（`#296b68`）、`--design-accent-strong`（`#215855`）、`--design-accent-soft`（`#e9f0e9`）
- 铜色与细线：`--design-copper-ink`（`#965c39`）、`--design-copper-rule`（`#b57750`）、`--design-selected-copper`（`#b18a51`）、`--design-divider`（`#dddcd2`）、`--design-row-divider`（`#e6e4da`）
- 考据三态：`--design-success` / `--design-success-bg`、`--design-warning` / `--design-warning-bg`、`--design-error` / `--design-error-bg`
- 字体纪律：标题使用 `Noto Serif SC` `600`，所有数值、页码、段号角标（`¶N`）、百分比与年代使用无衬线等高数字 `lining-nums tabular-nums`（`'lnum' 1, 'tnum' 1`）。

## 可访问性

- 折叠卷宗与默认收起的检索轨迹使用原生 `<details>` / `<summary>`，键盘可直接展开收起；`.ft-atlas-drawer > summary:focus-visible` 与 `.ft-atlas-doc-chip:focus-visible` 均提供 `3px` 暖铜焦点环。
- 考据书签方签容器声明 `role="note"`，换页细线声明 `role="separator"`，所有文字与高亮组合满足 WCAG AA（`>= 4.5:1`）对比度；`forced-colors: active` 下保留高对比边框、`Mark`/`MarkText` 命中高亮与焦点环。
- 所有 `:hover` 样式包裹在 `@media (hover: hover) and (pointer: fine)` 中，避免触控设备粘滞悬停；`prefers-reduced-motion: reduce` 下移除全部过渡动画。

## 参考实现

- `evidence-card.html`：零 `<script>`、零 `style=""` 内联样式的完整静态样张，采用通用古气候沉积文献核验占位场景。
- `evidence-card.css`：包含支撑结论锚点、原文慢读流（页眉去重与碎片表重组）、默认收起检索轨迹与书名化文献芯片及无障碍回退规则，严禁引入旧式高低衬线数字字体。
