# Tree Card · 四形正交本体结构树卡片、跨界端口与书刊底线导航模块

用于知识图谱、工业本体与 Schema 结构画布的结构化节点卡片：保留温润的 `17px / 15px / 12px` 纸本圆角与暖铜选中层次，配套**四形正交**「几何形状 + 矿物色」语义双编码微标、跨界连线端口句柄（`.ft-port`）、属性折叠抽屉，配套**书刊底线 Tab（`.ft-underline-tabs`）**与无框内联图例。

## 使用场景

- 本体上位/子类继承树、实体属性结构节点（兼容 React Flow / D3 自定义节点）、无框四形图例与画布顶栏书刊底线切换器（`.ft-underline-tabs`）。
- **四形正交语义双编码（`.ft-marker[data-kind]`）**：`entity`（`8×8px` 青绿实心圆）、`relation`（`7×7px` 古铜 `45°` 菱形）、`attribute`（`8×8px` 灰紫 `2px` 圆角方块）、`metric`（`9×9px` 苔绿 `2px` 描边**空心圆环**）——四类几何形状互不碰撞，灰度打印、色觉障碍与高对比模式下均 100% 正交可辨。
- **跨界端口、多支汇合谱系与等高数字**：根节点取消 `overflow: hidden` 保留跨界 `.ft-port` 端口；除显式实线与继承虚线外，新增 `.ft-edge-converge`（青瓷有向汇合边）与 `.ft-stage-gate`（阶段节点 `4px` 方签），所有编号与公差数字统一使用现代无衬线 `lining-nums tabular-nums`。

## 设计 Tokens

组件统一消费 `--design-*` 语义变量（零硬编码孤儿色值）；色值由 [scholarly-atlas.md](../../themes/scholarly-atlas.md) 与 [tokens/scholarly-atlas.dtcg.json](../../tokens/scholarly-atlas.dtcg.json) 提供。

| 组件变量 | Theme 来源 | 用途 |
| --- | --- | --- |
| `--design-surface` / `--design-raised` | `colors.background.*` | 树卡片象牙白底（`#fffcf6`）与微点阵图谱舞台（`#fffdf7`，`17px` 圆角） |
| `--design-accent` / `--design-accent-strong` / `--design-accent-soft` | `colors.brand.*` | 激活书刊底线 Tab（`2px #296b68`）与树卡片浅青瓷表头（`#e9f0e9` / `#215855`） |
| `--design-copper-tint` / `--design-selected-border` | `colors.background.copperTint` / `border.selectedCopper` | 选中卡片暖铜表头（`#f5ece0`）、`2px` 古铜框（`#b18a51`）与柔和暖铜层次 |
| `--design-marker-entity` / `relation` / `attribute` / `metric` | `colors.semanticMarkers.*` | 四形正交矿物色微标（`#4d8d87` / `#bd865b` / `#8588aa` / `#8a9264`） |
| `--design-edge-explicit` / `--design-edge-inherited` | `colors.semanticMarkers.edge*` | 显式实线（`#a57551`）与父类继承虚线（`#a8a197`）连线及端口环 |

## 可访问性

- 视图切换采用语义 `role="tablist"` + `role="tab"` + `aria-selected`（兼容 `aria-pressed`），树卡片折叠表头采用 `button.nodrag[aria-expanded]`，聚焦时统一展示 `3px` 暖铜外扩焦点环（`outline-offset: 2px`）。
- 4 类语义微标对 `#fffcf6` 底色均跨过 `3:1` WCAG 1.4.11 非文本对比度；`forced-colors: active` 下实心微标填 `CanvasText`，而 `metric` 空心环保持 `Canvas` 内底 + `2px solid CanvasText` 描边。
- `<=720px` 窄屏自动取消 `236px` 固定宽改为流式全宽，支持 `prefers-reduced-motion: reduce`。

## 参考实现

- [tree-card.css](tree-card.css)：四形正交 `.ft-marker`、跨界 `.ft-port`、可折叠 `.ft-tree-card`、`.ft-underline-tabs` 与实虚连线样式。
- [tree-card.html](tree-card.html)：**纯 HTML + CSS 静态样式样张**（无 JS 状态脚本：同屏并排展示书刊底线 Tab、无框图例以及展开态、选中态 `data-selected="true"` 与折叠态 `data-collapsed="true"` 树卡片对照）。

最小结构：

```html
<article class="ft-tree-card" data-selected="true" aria-current="true">
  <span class="ft-port" data-side="in" data-edge="explicit" aria-hidden="true"></span>
  <button type="button" class="ft-tree-card__head nodrag" aria-expanded="true">
    <span class="ft-tree-card__title"><i class="ft-marker" data-kind="entity" aria-hidden="true"></i>固溶时效工序</span>
    <small class="ft-tree-card__state">2 项</small>
  </button>
  <div class="ft-tree-card__meta"><span>ENT_042</span><span>继承自 ENT_012</span></div>
  <ul class="ft-tree-card__attrs">
    <li><span><i class="ft-marker" data-kind="metric" aria-hidden="true"></i> 固溶窗口</span><small>495~515°C</small></li>
  </ul>
</article>
```

来源：`Scholarly Atlas`（`themes/scholarly-atlas.md`）本体结构画布沉淀模块。
