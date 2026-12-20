---
version: "3.0"
name: "Personal Frontend Taste & Cupertino Tonal Style"
slug: "cupertino-tonal"
updated: "2026-12-19"
tags:
  - personal-taste
  - cupertino-tonal
  - clean-white
  - fde-briefing
  - apple-m3
  - anti-slop
  - accessible
colors:
  background:
    canvas: "#f4f6f9"
    surface: "#ffffff"
    raised: "#ffffff"
    subtle: "#f8fafc"
    baselineRow: "#f5f7fb"
    recessed: "#eef1f6"
    recessedHover: "#e2e7ef"
    charcoal: "#18181b"
    selected: "#eff6ff"
    highlight: "#0071e3"
    hover: "#f1f5f9"
    rowHover: "#f5f9ff"
  text:
    primary: "#1d1d1f"
    secondary: "#525e6f"
    tertiary: "#525e6f"
    disabled: "#8492a6"
    onAccent: "#ffffff"
    onCharcoal: "#e4e4e7"
    onCharcoalMuted: "#a1a1aa"
    accentSoftInk: "#0051a8"
  border:
    ink: "#1d1d1f"
    cardRing: "rgba(15, 23, 42, 0.075)"
    divider: "#ebeef3"
    dividerOnCanvas: "rgba(15, 23, 42, 0.075)"
    fieldRing: "rgba(15, 23, 42, 0.08)"
    charcoalBorder: "#27272a"
    subtle: "#e2e8f0"
    overlayRing: "rgba(15, 23, 42, 0.08)"
    focusRing: "rgba(0, 113, 227, 0.24)"
  brand:
    ink: "#1d1d1f"
    charcoal: "#18181b"
    accent: "#0071e3"
    accentHover: "#0077ed"
    accentSoft: "#eff6ff"
    accentSoftInk: "#0051a8"
  semantic:
    mutedDot: "#16a34a"
    success: "#047857"
    successBackground: "#ecfdf5"
    meterGreen: "#10b981"
    meterAmber: "#f59e0b"
    slateTileInk: "#334155"
    slateTileBg: "#f1f5f9"
    terminalOk: "#34d399"
    terminalInfo: "#60a5fa"
    warning: "#9e5e00"
    warningBackground: "#fff5e5"
    error: "#c41c13"
    errorBackground: "#ffefee"
    info: "#0051a8"
    infoBackground: "#eff6ff"
typography:
  sans:
    family: "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Inter', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', system-ui, sans-serif"
    displayFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Inter', 'PingFang SC', system-ui, sans-serif"
    weights: [400, 500, 600]
  numeral:
    family: "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Inter', 'PingFang SC', system-ui, sans-serif"
    weights: [400, 500, 600]
    variantNumeric: "lining-nums tabular-nums"
  mono:
    family: "'SF Mono', SFMono-Regular, ui-monospace, 'JetBrains Mono', Menlo, Consolas, monospace"
    weights: [400, 500, 600]
  title: "24px/32px/600"
  heading: "17px/24px/600"
  subheading: "14.5px/22px/600"
  kpi: "28px/34px/600"
  body: "14px/22px/400"
  compact: "13px/20px/400"
  metadata: "12px/18px/500"
  code: "11.5px/19px/500"
radius:
  xs: "5px"
  segmentThumb: "6px"
  control: "8px"
  inner: "9px"
  panel: "12px"
  pill: "999px"
motion:
  fast: "140ms"
  normal: "180ms"
  overlay: "200ms"
  expand: "200ms"
  collapse: "140ms"
  highlight: "600ms"
  easingOut: "cubic-bezier(0.23, 1, 0.32, 1)"
  easingSpring: "cubic-bezier(0.32, 0.72, 0, 1)"
spacing:
  unit: "4px"
  scale: [4, 8, 12, 16, 20, 24, 32, 40, 48]
borders:
  divider: "1px solid #ebeef3"
  control: "1px solid rgba(15, 23, 42, 0.08)"
  panel: "1px solid rgba(15, 23, 42, 0.075)"
  focus: "1px solid #0071e3"
  lineWidth:
    divider: "1px"
    control: "1px"
    panel: "1px"
shadows:
  inner: "none"
  fieldRing: "inset 0 0 0 1px rgba(15, 23, 42, 0.05)"
  control: "0 1px 2px rgba(15, 23, 42, 0.03)"
  segmentThumb: "0 0 0 0.5px rgba(15, 23, 42, 0.06), 0 1px 2px rgba(15, 23, 42, 0.10)"
  kbd: "0 0 0 1px rgba(15, 23, 42, 0.09), 0 1px 0 0 rgba(15, 23, 42, 0.12)"
  panel: "0 1px 3px rgba(15, 23, 42, 0.04), 0 1px 2px rgba(15, 23, 42, 0.02)"
  overlay: "0 0 0 1px rgba(15, 23, 42, 0.08), 0 14px 34px -6px rgba(15, 23, 42, 0.12), 0 2px 6px -1px rgba(15, 23, 42, 0.05)"
texture:
  type: "none"
---
<!-- frontend-taste:v1 -->
# Cupertino Tonal 精修白底汇报主题（`cupertino-tonal`）

### 定位与分界

- **主场（`--theme clean`）**：FDE 交付阶段汇报、高管评审投屏、分步定盘对比（预测预览 → 实测揭晓）、消融实验定量大榜与现代 SaaS 监控面板（配套组件：`tonal-panel`）。
- **让位边界**：进入高频自然语言/规则提约束与多轮候选筛选作业时切 `spatial-studio`；进入知识图谱与长文献溯源时切 `scholarly-atlas`。

## 个人审美底座

1. **90 / 5 / 5 白底压舱配比。** 约 90% 冷银灰画布（`#f4f6f9`）与纯白面板（`#ffffff`）；不超过 5% 深炭黑压舱块（`#18181b`，用于阶段徽标、激活滑块或遥测终端小窗）；实心行动蓝（`#0071e3`）全视口仅限 1 处主 CTA。
2. **光学微描边与同心圆角。** 白卡统一配 `1px solid rgba(15, 23, 42, 0.075)` 光学微描边与贴地微影防投屏泛白，内嵌浅槽零阴影；圆角按面板 `12px` → 内槽/KPI `9px` → 控件/外轨 `8px` → 分段滑块 `6px` → 代码签 `5px` 递减。
3. **紧凑行宽与对齐榜单。** 说明文本单行 `<=65ch`；对比表格吃满容器，采用置顶基线参照行 + 右对齐数值列 + 微增量角标，未变动或空值标 `—`。

## Cupertino Tonal 风格主题

- **`[data-surface]` 上下文级联（`isOnSurface`）**：容器声明 `[data-surface="canvas" | "sidebar" | "surface" | "recessed" | "overlay"]` 自动级联输入框与分割线底色（白卡上取 `#f8fafc`，浅槽内翻为 `#ffffff`）；脱离文档流的浮层采用 `1px` 透明边配 `--design-shadow-overlay`。
- **KPI 与台账微视觉锚点**：KPI 卡片组合大号核心读数、右上 `28×28px` 淡彩 SVG 图标座、固定宽高比迷你折线（Sparkline）与底部 `4px` 进度细轨；对比表在表头下固定 `#f5f7fb` 基线行（`.ft-tonal-baseline-row`），支持分步定盘对照与异常/超范围状态标注。
- **`1:1` 高清图表反拉伸**：严禁对含圆点或坐标文字的 `<svg>` 使用 `preserveAspectRatio="none"`；趋势对比、分位区间带与 `y = x` 校准散点图统一使用 `ResizeObserver` + `devicePixelRatio` 的 `1:1` `<canvas>` 绘制。
- **`600` 字重封顶**：全局仅用 `400 / 500 / 600` 字重；`-0.02em` 字距仅限 `>=18px` 标题与 KPI 大数，正文与表格保持 `letter-spacing: 0`、开启 `lining-nums tabular-nums`，物理单位降为 `400` 字重。

## 交互与动效品味

- 按钮微按压 `scale(0.985)` 采用 `140ms` 阻尼曲线，Switch 与浮层采用 `200ms` 曲线；所有 `:hover` 包裹在 `@media (hover: hover) and (pointer: fine)` 内。

## 响应式与可访问性

- 宽屏双栏/多列 KPI 在窄屏流式折行，`<=768px` 输入框字号升至 `16px` 防移动端聚焦放大；键盘焦点环为 `2px solid #0071e3`；支持 WCAG AA、`prefers-reduced-motion` 与 `forced-colors` 物理边框回退。

## 验收清单

- 白卡带 `1px` 光学微描边与贴地微影，`#18181b` 炭黑锚点 `<=5%`，实心 `#0071e3` 主按钮不超过 1 处，圆角符合 `12/9/8/6/5px`。
- 定量表具备置顶基线行、右对齐等高数字与 `400` 轻字单位；主图表无横向拉伸变形。
- 触屏 `:hover` 门控、移动端 `16px` 输入、`reduced-motion` 与 `forced-colors` 正常生效。
