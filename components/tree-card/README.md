# Tree Card · 双编码本体结构树卡片

用于知识图谱、工业本体与 Schema 结构画布的结构化类型节点卡片，配套「几何形状 + 矿物色」语义双编码微标与显式/继承实虚连线契约。

## 使用场景

- 本体上位/子类继承树、实体属性结构卡片、Schema 概览图例与类型目录行微标。
- 四种核心语义通过 `data-kind` 同时切换几何形态与矿物色：`entity`（青绿圆点）、`relation`（古铜 `45°` 菱形）、`attribute`（灰紫 `2px` 圆角方块）、`metric`（苔绿圆点），避免仅靠颜色区分抽象类别。
- 节点卡片默认使用 `1px` 鼠尾草细边与浅青瓷表头；选中态（`data-selected="true"` 或 `aria-current="true"`）切换为 `2px` 氧化古铜边框与柔和暖铜微光。
- 连线图例区分 `explicit`（显式允许端点，古铜实线）与 `inherited`（按父类继承适用，暖石虚线）。

## 设计 Tokens

组件统一消费 `--design-*` 语义变量；色值由 [scholarly-atlas.md](../../themes/scholarly-atlas.md) 提供。

| 组件变量 | Theme 来源 | 用途 |
| --- | --- | --- |
| `--design-surface` | `colors.background.surface` | 树卡片象牙白底（`#fffcf6`） |
| `--design-raised` | `colors.background.raised` | 图谱舞台底色（`#fffdf7`） |
| `--design-accent-soft` | `colors.brand.accentSoft` | 树卡片浅青瓷表头（`#e5efe7` / `#e9f0e9`） |
| `--design-text-primary` | `colors.text.primary` | 属性名与主文案（`#263b3a`） |
| `--design-text-secondary` | `colors.text.secondary` | 元信息与连线说明（`#5c6b66`） |
| `--design-tree-border` | `colors.border.sage` | 默认卡片细边（`#b6c9ba`） |
| `--design-selected-border` | `colors.border.selectedCopper` | 选中态 `2px` 古铜边框（`#b18a51`） |
| `--design-marker-entity` | `colors.semanticMarkers.entity` | 实体圆点（`#4d8d87`） |
| `--design-marker-relation` | `colors.semanticMarkers.relation` | 关系菱形（`#bd865b`） |
| `--design-marker-attribute` | `colors.semanticMarkers.attribute` | 属性方块（`#8588aa`） |
| `--design-marker-metric` | `colors.semanticMarkers.metric` | 指标圆点（`#8a9264`） |

## 可访问性

- 树卡片表头与属性行采用原生 `button` 或语义列表结构，选中态同步设置 `aria-pressed` 或 `aria-current="true"`，聚焦时展示 `3px` 暖铜外扩焦点环。
- 4 类几何语义微标对 `#fffcf6` 面板底色均跨过 `3:1` WCAG 1.4.11 非文本对比度门槛，且具备形状冗余编码，色觉障碍与灰度打印仍可分辨。
- 超长英文标识符或单位支持 `overflow-wrap: anywhere`；`<=720px` 窄屏自动取消固定列宽改为自适应流式宽度。
- `prefers-reduced-motion: reduce` 关闭过渡；`forced-colors: active` 下保留几何轮廓边框并将选中卡片加粗为系统高亮边框。

## 参考实现

- [tree-card.css](tree-card.css)：双编码微标、结构化 `.ft-tree-card` 与实虚连线样式。
- [tree-card.html](tree-card.html)：独立可打开的微点阵舞台预览（含上位类、选中子类及显式/继承双连线对照）。

最小结构：

```html
<article class="ft-tree-card" data-selected="true" aria-current="true">
  <button type="button" class="ft-tree-card__head">
    <span><i class="ft-marker" data-kind="entity" aria-hidden="true"></i>固溶时效工序</span>
    <small class="ft-tree-card__state">Selected</small>
  </button>
  <div class="ft-tree-card__meta"><span>SolutionAging</span><span>2 项属性</span></div>
  <ul class="ft-tree-card__attrs">
    <li><span>固溶温度</span><small>float · °C</small></li>
    <li><span>淬火介质</span><small>enum</small></li>
  </ul>
</article>
```

来源：`Scholarly Atlas v1.0`（`themes/scholarly-atlas.md`）本体结构画布沉淀模块。
