# Evidence Card · 去 AI 味典籍刊头、文献溯源档案与三列核验表模块

面向科研与工业知识工作台的去 AI 模板味典籍刊头（`.ft-atlas-masthead`）、文献/标准参数抽取核验档案卡片（`.ft-evidence-card`）、纯纸本原文引注、三列对齐字段核验表（`.ft-spec-ledger`）、`4px` 档案状态方签及 Booktabs 低噪知识库表格（v2.7）。

## 使用场景

- 工作台顶栏刊头：弃用全大写英文装饰假眉标与彩虹三色数字，采用**真实中文学科面包屑 + `Georgia` 标准号**（`.ft-atlas-breadcrumb`）、`Noto Serif SC` 主标题与**统一松烟深墨 `#263b3a` + `1px` 细竖线分隔**的统计指标带。
- 文献/标准参数抽取核验档案卡：保留温润 `15px` 象牙面板圆角，移除假 AI 提问聊天气泡、豆绿底色『』块与散乱胶囊标签云，升级为**条款定位顶栏（`.ft-dossier-meta`）+ 纯纸本左铜线原文引注（`.ft-evidence-quote`）+ 三列对齐字段核验表（`.ft-spec-ledger`）**。
- Booktabs 知识目录与复核台账：常规「已归档」行平实留白（零彩色胶囊、零 `✓` 装饰符），仅待复核/冲突/推导行使用克制的 `4px` 档案方签（`.ft-status-slip`）。

## 设计 Tokens

组件完全消除硬编码孤儿色值，所有描边由 `color-mix(in srgb, ...)` 派生自 [scholarly-atlas.md](../../themes/scholarly-atlas.md) 与 [tokens/scholarly-atlas.dtcg.json](../../tokens/scholarly-atlas.dtcg.json)。

| 组件变量 | Theme 来源 | 用途 |
| --- | --- | --- |
| `--design-surface` / `--design-raised` | `colors.background.*` | 象牙面板（`#fffcf6`，`15px` 圆角）与舞台底色（`#fffdf7`） |
| `--design-accent` / `--design-accent-strong` | `colors.brand.accent*` | 主确认按钮青瓷绿（`#296b68` → hover `#215855`） |
| `--design-text-primary` / `--design-copper-ink` | `colors.text.*` | 统一松烟墨 KPI 大数（`#263b3a`）与校准过 AA 的深红铜标准号/值域墨（`#965c39`） |
| `--design-highlight` | `colors.brand.copper` | 纯纸本透明底原文引注 `1.5px` 暖铜左竖线（`#b57750`） |
| `--design-warning` / `error` / `info` | `colors.semantic.*` | `4px` 档案异常/推导状态方签文字与浅底（AA 对比度） |
| `--design-marker-entity` / `relation` / `attribute` / `metric` | `colors.semanticMarkers.*` | 与 `tree-card` 统一的四形正交微标（实心圆/菱形/圆角方/空心环） |

## 可访问性

- 统一复用四形正交 `.ft-marker`，确保指标（空心圆环）与实体（实心圆）在灰度及 `forced-colors: active` 下完全可辨；小号深红铜 `#965c39` 与次级墨 `#5c6b66` 均通过 WCAG AA。
- 原文摘录使用原生 `<blockquote cite="...">` 搭配 `<footer><cite>` 语义结构；三列核验表与知识台账表数值列均使用 `data-align="num"` 右对齐等宽衬线数字。
- 输入框强制 `box-sizing: border-box` 防止窄容器溢出，`<=720px` 自动升至 `16px` 字号防移动端缩放；聚焦统一展示 `3px` 暖铜焦点环。

## 参考实现

- [evidence-card.css](evidence-card.css)：真实面包屑刊头、统一松烟墨 KPI、克制 `4px` 状态方签、纯纸本引注与三列对齐字段核验表样式。
- [evidence-card.html](evidence-card.html)：零内联样式预览页，同屏展示去 AI 味刊头、Booktabs 台账表与结构化文献抽取核验档案。

最小结构：

```html
<article class="ft-evidence-card">
  <div class="ft-dossier-meta">
    <span>条款定位：<strong class="ft-dossier-meta__code">GB/T 16923 · §4.2</strong></span>
    <span class="ft-dossier-meta__conf">抽取置信度 0.94</span>
  </div>
  <blockquote class="ft-evidence-quote" cite="urn:std:gbt:16923:section-4.2">
    <p>固溶保温温度控制在 495~515°C，转移时间 ≤ 15s。</p>
    <footer>原文出处：<cite class="ft-citation">GB/T 16923 §4.2</cite></footer>
  </blockquote>
</article>
```

来源：`Scholarly Atlas v2.7`（`themes/scholarly-atlas.md`）去 AI 味刊头、复核与文献溯源沉淀模块。
