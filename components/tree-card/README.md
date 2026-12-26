# Tree Card · 四形正交本体结构树卡片、紧凑下拉与停靠抽屉模块

用于知识图谱、学科本体与 Schema 结构画布的结构化节点卡片与工具栏套件：保留温润的 `17px / 15px / 12px` 纸本圆角与暖铜选中层次，配套**四形正交**「几何形状 + 矿物色」语义双编码微标、跨界连线端口句柄（`.ft-port`）、书刊底线 Tab（`.ft-underline-tabs`）、**正下方紧凑浮层下拉（`.ft-atlas-select`）**、**`30×30px` 无框矢量工具图标（`.ft-atlas-icon-btn`）**与 **`761px–1180px` 视口内右停靠抽屉（`.ft-atlas-dock-drawer`）**。

## 使用场景

- 本体上位/子类继承树、实体属性结构节点（兼容 React Flow / D3 自定义节点）、无框四形图例与画布顶栏书刊底线切换器（`.ft-underline-tabs`）。
- **正下方紧凑浮层下拉（`.ft-atlas-select`）**：工具栏与顶栏禁用系统原生 `<select>`（避免亮蓝系统弹窗叠盖上方主标题）；通过 Portal 锚定在触发框**正下方 `+4~6px`**（`min-width: 100%` 并做右/底视口防溢出），面板内边距 `4px`、选项行高 `28–32px`（`padding: 6px 10px`），选中态以青瓷浅底（`#e9f0e9`）配右侧 `1.5px` 细线矢量勾标。
- **`30×30px` 无框矢量工具图标（`.ft-atlas-icon-btn`）与 `761px–1180px` 视口内停靠抽屉（`.ft-atlas-dock-drawer`）**：分栏开关、缩放适配、设置与关闭钮统一使用 `30×30px` 无框 `1.5px` 描边 SVG（`currentColor`，悬停微底，禁用裸文本 `×`/`✕`）；在 `761px–1180px` 中窄分屏下，右侧辅助检查器自动切为**视口内右侧停靠浮动抽屉**（带柔和抽屉阴影、遮罩与矢量关闭钮），防止纵向掉出首屏折叠线外导致顶栏开关形同死按钮。
- **四形正交语义双编码（`.ft-marker[data-kind]`）与跨界端口**：`entity`（`8×8px` 青绿实心圆）、`relation`（`7×7px` 古铜 `45°` 菱形）、`attribute`（`8×8px` 灰紫 `2px` 圆角方块）、`metric`（`9×9px` 苔绿 `2px` 描边**空心圆环**）；根节点不设 `overflow: hidden` 保留跨界 `.ft-port` 端口，并配套 `.ft-edge-converge` 多支汇合边与无衬线等高数字 `lining-nums tabular-nums`。

## 设计 Tokens

组件统一消费 `--design-*` 语义变量（零硬编码孤儿色值）；色值与尺寸令牌由 [scholarly-atlas.md](../../themes/scholarly-atlas.md) 与 [tokens/scholarly-atlas.dtcg.json](../../tokens/scholarly-atlas.dtcg.json) 提供。

| 组件变量 | Theme 来源 | 用途 |
| --- | --- | --- |
| `--design-surface` / `--design-raised` | `colors.surface` / `colors.stage` | 树卡片、下拉浮层、停靠抽屉象牙白底（`#fffcf6`）与微点阵图谱舞台（`#fffdf7`） |
| `--design-accent` / `--design-accent-strong` / `--design-accent-soft` | `colors.accent*` | 激活书刊底线 Tab、下拉选中浅底（`#e9f0e9`）+ `1.5px` 勾标与激活图标钮底色 |
| `--design-hover` / `--design-divider` | `colors.hover` / `colors.divider` | `30×30px` 图标钮与下拉选项悬停微底（`#edf3ed`）及 `1px` 暖石细线 |
| `--design-copper-tint` / `--design-selected-border` | `colors.copper-tint` / `selected-copper` | 选中卡片暖铜表头（`#f5ece0`）与 `2px` 古铜框（`#b18a51`） |
| `--design-marker-entity` / `relation` / `attribute` / `metric` | `colors.marker-*` | 四形正交矿物色微标（`#4d8d87` / `#bd865b` / `#8588aa` / `#8a9264`） |

## 可访问性

- 视图切换采用 `role="tablist"` + `role="tab"` + `aria-selected`；紧凑下拉使用 `role="combobox"` + `aria-haspopup="listbox"` + `aria-expanded` 与 `role="option"` + `aria-selected`；图标按钮均配清晰 `aria-label` 与 `aria-pressed`，聚焦统一展示 `3px` 暖铜焦点环。
- 4 类语义微标对 `#fffcf6` 底色均跨过 `3:1` WCAG 1.4.11 非文本对比度；`forced-colors: active` 下保留高对比边框、`Highlight` 选中轮廓与 `metric` 空心环。
- `761px–1180px` 视口切换右停靠抽屉防死按钮，`<=720px` 树卡片取消 `236px` 固定宽改为流式全宽，完整支持 `prefers-reduced-motion: reduce`。

## 参考实现

- [tree-card.css](tree-card.css)：四形正交 `.ft-marker`、跨界 `.ft-port`、`.ft-tree-card`、`.ft-underline-tabs`、`.ft-atlas-select`、`.ft-atlas-icon-btn` 与 `.ft-atlas-dock-drawer` 样式。
- [tree-card.html](tree-card.html)：**纯 HTML + CSS 静态样式样张**（无 JS 状态脚本，采用通用古气候沉积本体占位示例）。

最小结构：

```html
<article class="ft-tree-card" data-selected="true" aria-current="true">
  <span class="ft-port" data-side="in" data-edge="explicit" aria-hidden="true"></span>
  <button type="button" class="ft-tree-card__head nodrag" aria-expanded="true">
    <span class="ft-tree-card__title"><i class="ft-marker" data-kind="entity" aria-hidden="true"></i>全新世岩芯序列</span>
    <small class="ft-tree-card__state">2 项</small>
  </button>
  <div class="ft-tree-card__meta"><span>ENT_042</span><span>继承自 ENT_012</span></div>
  <ul class="ft-tree-card__attrs">
    <li><span><i class="ft-marker" data-kind="metric" aria-hidden="true"></i> δ¹⁸O 区间</span><small>-9.4~-6.2‰</small></li>
  </ul>
</article>
```

来源：`Scholarly Atlas`（`themes/scholarly-atlas.md`）本体结构画布沉淀模块。
