# Tonal Panel · 精修光学白底、`[data-surface]` 级联、微视觉锚点与 `5%` 炭黑压舱模块

面向 **FDE 工业驻场交付与评审汇报**、现代 AI 原生产品与高质感 SaaS 控制台的白底组件套件：在清爽浅底基调上补齐 `1px` 光学微描边与贴地微影、`12/9/8/6px` 干练工程同心圆角、KPI 微视觉锚点（淡彩 SVG 图标座 + 固定宽高比 Sparkline + 进度细轨）、表内微型进度条以及 `5%` 面积的 `#18181b` 深炭黑边缘遥测终端锚点。

## 使用场景

- 应用外壳（`L0 #f4f6f9`）+ 精修白底主工作区/数据面板（`L1 #ffffff, 12px + 1px 光学微描边 + 贴地微影`）+ 检视器浅槽（`L2 #f8fafc, 9px`）+ 局部深炭黑遥测终端窗（`.ft-tonal-terminal, #18181b`）的汇报与驻场后台布局。
- 任意 DOM 嵌套深度的自适应表单与控件：容器声明 `data-surface="canvas" | "sidebar" | "surface" | "recessed" | "overlay"` 后，内部的 `.ft-tonal-input`、`.ft-tonal-btn`、`.ft-tonal-segmented` 与 `.ft-tonal-divider` 自动级联色阶。
- 高信息密度 KPI 指标卡（`.ft-tonal-kpi-card`）：结合 `.ft-tonal-icon-tile`（淡彩 SVG 图标座）、`.ft-tonal-spark`（`68×24px` 等比迷你折线）与 `.ft-tonal-meter`（`4px` 目标进度轨），避免白卡干瘪单调。
- 交付工作包与实验批次台账（`.ft-tonal-table`）：`#f8fafc` 浅表头带、置顶基线参照行（`.ft-tonal-baseline-row`）、右对齐等高数值列（`[data-align="num"]`）、`.ft-tonal-delta` 微增量角标、`.ft-tonal-unit`（`400` 轻字物理单位）与 `.ft-tonal-empty`（静音 `—`）。
- 主趋势/对比图表配套约束：独立大图严禁对 `<svg>` 使用 `preserveAspectRatio="none"`，应使用 `ResizeObserver` + `devicePixelRatio` 的 `1:1` 高清 `<canvas>` 绘制平滑样条与里程碑微标。

## 设计 Tokens

组件统一消费 `--design-*` 语义变量；色值由 [cupertino-tonal.md](../../themes/cupertino-tonal.md) 与 [tokens/cupertino-tonal.dtcg.json](../../tokens/cupertino-tonal.dtcg.json) 提供。

| 组件变量 | Theme 来源 | 用途 |
| --- | --- | --- |
| `--design-canvas` / `--design-surface` / `--design-subtle` / `--design-recessed` | `colors.background.*` | 冷银白画布 `#f4f6f9`、白卡 `#ffffff`、表头/内槽 `#f8fafc` 与底轨 `#eef1f6` |
| `--design-card-ring` / `--design-shadow-panel` | `colors.border.cardRing` / `shadows.panel` | `1px rgba(15,23,42,0.075)` 光学微描边与贴地微影（防投屏泛白） |
| `--design-charcoal` / `--design-on-charcoal` | `colors.background.charcoal` / `colors.text.onCharcoal` | `5%` 深炭黑压舱锚点（`#18181b` / `#e4e4e7`，`13.96:1` AAA） |
| `--design-selected` / `--design-accent-soft-ink` | `colors.brand.accentSoft*` | 激活导航项与选中行（`#eff6ff` / `#0051a8`，`7.04:1` AAA） |
| `--design-accent` | `colors.brand.accent` | 全视口唯一实心主 CTA 与开启态 Switch 行动蓝（`#0071e3`） |
| `--design-text-primary` / `--design-text-secondary` | `colors.text.*` | 近黑主墨（`#1d1d1f`）与冷钢灰次级字（`#525e6f`，全底色 `>=6.08:1` AA+） |
| `--design-radius-panel` / `inner` / `control` / `segment-thumb` / `xs` | `radius.*` | `12px → 9px → 8px → 6px（同心滑块）→ 5px` |
| `--design-shadow-overlay` | `shadows.overlay` | 浮层专属 Shadow-as-Border 复合空气微影 |

## 可访问性

- `#525e6f` 次级文字在白底（`6.58:1`）、`#f8fafc` 浅槽（`6.29:1`）与 `#f4f6f9` 画布（`6.08:1`）上全部超越 WCAG AA；`#18181b` 炭黑终端内 `#e4e4e7`（`13.96:1`）、`#34d399`（`9.22:1`）与 `#60a5fa`（`6.97:1`）均达 AA+/AAA。
- 分段控制器支持 `role="tablist"` + `role="tab"` + `aria-selected`（可选 `data-tone="charcoal"` 深炭黑激活滑块）；拨杆开关使用 `role="switch"` + `aria-checked`。
- 所有 `:hover` 包裹在 `@media (hover: hover) and (pointer: fine)` 内防止触屏粘滞；移动端（`<=768px`）输入框自动升至 `16px` 阻止 iOS Safari 聚焦放大。
- `prefers-reduced-motion: reduce` 关闭过渡与浮层缩放；`forced-colors: active` 下所有组件自动恢复 `CanvasText` 物理边界。

## 参考实现

- [tonal-panel.css](tonal-panel.css)：光学微描边白卡、`[data-surface]` 级联、同心 `8px/6px` 分段器、KPI 微视觉锚点、`5%` 炭黑终端窗与表内进度条样式。
- [tonal-panel.html](tonal-panel.html)：**纯 HTML + CSS 静态样式样张**（无 JS 状态脚本：零内联样式展示 FDE 评审看板与命令浮层；左侧导航、分段 Tab、拨杆开关与操作按钮由静态 DOM 属性示意，宿主应用负责状态绑定）。

最小结构：

```html
<section class="ft-tonal-stage" data-surface="surface">
  <article class="ft-tonal-kpi-card">
    <span class="ft-tonal-kpi__label">单批交付周期</span>
    <strong class="ft-tonal-kpi__value">5.6 天</strong>
    <div class="ft-tonal-meter"><span class="ft-tonal-meter__fill"></span></div>
  </article>
  <section class="ft-tonal-terminal">
    <div>$ conf_gate=0.84 → auto_pass=<span class="ft-tonal-terminal__ok">81%</span></div>
  </section>
</section>
```

来源：`Cupertino Tonal`（`themes/cupertino-tonal.md`）FDE 精修白底与微视觉锚点沉淀模块。
