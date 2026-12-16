# Evidence Card · 古典刊头、溯源抽取问答与 Booktabs 知识表格模块

面向科研与工业知识工作台的古典衬线三色 KPI 刊头（`.ft-atlas-masthead`）、AI 文献抽取复核卡片、Tufte 语义标准原文引用块、矿物四色状态胶囊及 Booktabs 低噪知识库表格（v2.5）。

## 使用场景

- 工作台顶栏刊头：仅保留唯一一处 `10px Georgia` 深红铜版本眉标（`ONTOLOGY ATLAS / V2.5`）、`Noto Serif SC` 主标题与松烟墨 / 深红铜 / 深灰紫三色 `Georgia tabular-nums` 统计指标带。
- 文献/标准参数抽取结果的人工审核卡片（含提问气泡、置信度胶囊、带 `cite` 属性与 `<footer><cite>` 落款的语义 `blockquote`、统一四形正交 `.ft-marker` 参数胶囊与三级操作按钮）。
- Booktabs 知识目录与抽取批次复核列表（`#f5f3ec` 暖石表头、`data-align="num"` 数值列严格右对齐与 `#e4eee7` 青瓷浅绿选中行）。

## 设计 Tokens

组件完全消除硬编码孤儿色值，所有描边由 `color-mix(in srgb, ...)` 派生自 [scholarly-atlas.md](../../themes/scholarly-atlas.md) 与 [tokens/scholarly-atlas.dtcg.json](../../tokens/scholarly-atlas.dtcg.json)。

| 组件变量 | Theme 来源 | 用途 |
| --- | --- | --- |
| `--design-surface` / `--design-raised` / `--design-subtle` | `colors.background.*` | 象牙面板（`#fffcf6`）、结果卡（`#fffdf7`）与引用块浅青底（`#f2f4eb`） |
| `--design-accent` / `--design-accent-strong` | `colors.brand.accent*` | 主确认按钮青瓷绿（`#296b68` → hover `#215855`） |
| `--design-copper-ink` / `--design-attribute-ink` | `colors.text.*` | 校准过 AA 的深红铜（`#965c39`）与深灰紫 KPI/文本墨（`#5e6287`，`5.70:1`） |
| `--design-highlight` | `colors.brand.copper` | 原文引用块 `2px` 暖铜左竖线（`#b57750`） |
| `--design-success` / `warning` / `error` / `info` | `colors.semantic.*` | 矿物四色状态文字与背景（`5.31:1–6.37:1` AA） |
| `--design-marker-entity` / `relation` / `attribute` / `metric` | `colors.semanticMarkers.*` | 与 `tree-card` 统一的四形正交微标（实心圆/菱形/圆角方/空心环） |

## 可访问性

- 统一复用四形正交 `.ft-marker`（废弃早期仅支持 2 类的 `.ft-chip__dot`），确保指标（空心圆环）与实体（实心圆）在灰度及 `forced-colors: active` 下完全可辨；三色 KPI 数字全部满足 WCAG AA（深灰紫提升至 `#5e6287` 达 `5.70:1`）。
- 原文摘录使用原生 `<blockquote cite="...">` 搭配 `<footer><cite>` 语义结构；表格数值列使用 `data-align="num"` 右对齐等宽衬线数字。
- 输入框强制 `box-sizing: border-box` 防止窄容器溢出，`<=720px` 自动升至 `16px` 字号防移动端缩放；聚焦统一展示 `3px` 暖铜焦点环。

## 参考实现

- [evidence-card.css](evidence-card.css)：古典刊头、统一四形微标、零孤儿色状态胶囊、Tufte 引用块与 Booktabs 知识表格样式。
- [evidence-card.html](evidence-card.html)：独立预览页，同屏展示三色 KPI 刊头、校验输入框、Booktabs 知识表格与 AI 抽取溯源卡片。

最小结构：

```html
<article class="ft-evidence-card">
  <header class="ft-evidence-card__head">
    <h3 class="ft-evidence-card__title">6061-T6 固溶参数抽取</h3>
    <span class="ft-status-pill" data-status="verified">置信度 0.94</span>
  </header>
  <blockquote class="ft-evidence-quote" cite="urn:std:gbt:16923:section-4.2">
    <p>固溶保温温度控制在 495~515°C，转移时间 ≤ 15s。</p>
    <footer>依据标准：<cite class="ft-citation">GB/T 16923 §4.2</cite></footer>
  </blockquote>
</article>
```

来源：`Scholarly Atlas v2.5`（`themes/scholarly-atlas.md`）刊头、复核与问答溯源沉淀模块。
