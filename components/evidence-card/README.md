# Evidence Card · 溯源抽取问答与知识表格模块

面向科研与工业知识工作台的 AI 文献抽取复核卡片、标准原文引用块、矿物语义四色状态胶囊及低噪知识库表格。

## 使用场景

- 文献/标准参数抽取结果的人工审核卡片（含提问气泡、置信度胶囊、行内标准条款引用、双编码属性胶囊与三级操作按钮）。
- 右侧 Inspector 面板中的标准原文依据与出处摘录（`blockquote` 左竖线引用块）。
- 知识目录与抽取批次复核列表（`#f5f3ec` 低噪暖石表头 + `#edf3ed` 青瓷浅绿激活行 + `Georgia` 等宽对齐编号）。
- 表单校验与流程状态提示（青玉绿已校验、赭石黄待复核、朱砂褐约束冲突、花青蓝继承推导）。

## 设计 Tokens

组件统一消费 `--design-*` 语义变量；色值由 [scholarly-atlas.md](../../themes/scholarly-atlas.md) 提供。

| 组件变量 | Theme 来源 | 用途 |
| --- | --- | --- |
| `--design-surface` | `colors.background.surface` | 面板象牙白底（`#fffcf6`） |
| `--design-raised` | `colors.background.raised` | 抽取结果卡底色（`#fffdf7`） |
| `--design-subtle` | `colors.background.subtle` | 原文引用块浅青底（`#f2f4eb`） |
| `--design-accent` | `colors.brand.accent` | 主确认按钮青瓷绿（`#296b68`） |
| `--design-copper-ink` | `colors.brand.copperInk` | 标准条款引用与分节标题（`#965c39`） |
| `--design-success` / `--design-success-bg` | `colors.semantic.success*` | 已校验通过（`#25634d` / `#edf5f0`） |
| `--design-warning` / `--design-warning-bg` | `colors.semantic.warning*` | 待人工复核（`#8f5b14` / `#fcf6ea`） |
| `--design-error` / `--design-error-bg` | `colors.semantic.error*` | 约束冲突或表单报错（`#a64438` / `#fdf3f1`） |
| `--design-info` / `--design-info-bg` | `colors.semantic.info*` | 继承推导项（`#3f5878` / `#eef2f6`） |
| `--design-font-serif` | `typography.serif.family` | 抽取卡片学术标题（`Noto Serif SC`） |
| `--design-font-numeral` | `typography.numeral.family` | 表格编号与置信度等宽数字（`Georgia`） |

## 可访问性

- 四组矿物状态色文字对比度全部处于 `5.31:1–6.37:1`（跨过 WCAG 1.4.3 AA `4.5:1` 标准），且胶囊内固定搭配符号与明确状态词，不单靠色彩传达。
- 表格使用原生 `table`、`thead`、`th scope="col"`，外包局部横滚容器避免窄屏撑破页面；数字与编号开启 `font-variant-numeric: lining-nums tabular-nums`。
- 报错输入框关联 `aria-invalid="true"` 与 `aria-describedby` 说明文本，焦点态统一展示 `3px` 暖铜焦点环。
- `prefers-reduced-motion: reduce` 关闭颜色过渡；`forced-colors: active` 回退系统边框与语义文本色。

## 参考实现

- [evidence-card.css](evidence-card.css)：矿物状态胶囊、低噪知识表格、原文引用块与 AI 抽取审核卡片样式。
- [evidence-card.html](evidence-card.html)：独立预览页，同屏展示知识表格、状态校验输入框与 AI 抽取溯源卡片。

最小结构：

```html
<article class="ft-evidence-card">
  <header class="ft-evidence-card__head">
    <h3 class="ft-evidence-card__title">6061-T6 固溶参数抽取</h3>
    <span class="ft-status-pill" data-status="verified">置信度 0.94</span>
  </header>
  <p class="ft-evidence-card__lead">根据标准提取关键工艺参数 <cite class="ft-citation">[GB/T 16923 §4.2]</cite>：</p>
  <blockquote class="ft-evidence-quote">固溶保温温度控制在 495~515°C，转移时间 ≤ 15s。</blockquote>
</article>
```

来源：`Scholarly Atlas v1.0`（`themes/scholarly-atlas.md`）工作台复核与问答溯源沉淀模块。
