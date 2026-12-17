---
version: "2.6"
name: "Personal Frontend Taste & Cupertino Tonal Style"
slug: "cupertino-tonal"
updated: "2026-12-17"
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
# 我的前端审美与 Cupertino Tonal 风格（`cupertino-tonal`）

> 一句话：**融合 Apple / Stripe 精修白底、`1px` 光学微描边与贴地微影、`12px` 干练工程同心圆角、微视觉锚点（图标座 + Sparkline + 进度轨）、`5%` 深炭黑压舱石与 `1:1` 高清图表规范的现代白底系统（Cupertino Tonal v2.6）。**

### 启发式选型空间与边界

- **共享第一层审美底座**：与 `comic`、`scholarly-atlas` 完全共用构图秩序、连续表面、行宽尺度、反套路禁令与平实文案契约。
- **何时主动选 `cupertino-tonal`（`--theme clean`）**：当受众需要**冷静可信的现代工程确定感**、屏幕主角是**定量指标、收敛曲线、批次台账与实时状态**时——既涵盖 **FDE 工业驻场交付与高管评审投屏**、现代 AI/SaaS 生产工作台，也包括科研/个人项目中偏重「消融实验榜单、吞吐监控与一页纸进展汇报」的跨界场景。若重心转向长文献逐字溯源与概念拓扑，让位给 `scholarly-atlas`；若面向自用消阻或趣味科普拆解，让位给 `comic`。

## 个人审美底座

1. **90 / 5 / 5 白底压舱配比：白底通透不寡淡。** 全屏约 **90%** 保持冷银白画布（`#f4f6f9`）与纯白数据面板（`#ffffff`）的清爽秩序；引入不超过 **5%** 的**深炭黑压舱石（`#18181b`）**（用于顶部阶段徽标、激活筛选滑块或右侧边缘遥测/终端日志小窗），把大面积白底衬得更精神；实心行动蓝（`#0071e3`）全视口最多 **1 处**（唯一主 CTA），搭配不超过 **5%** 的淡彩微视觉锚点。
2. **精密光学微描边 + 干练工程同心圆角（`12px → 9px → 8px → 6px`）。** 纯靠微弱灰差的无描边白卡在会议室投影仪与高亮外接屏上极易泛白发飘；主面板与 KPI 白卡统一施加 `1px solid rgba(15, 23, 42, 0.075)` 光学微描边配 `0 1px 3px rgba(15, 23, 42, 0.04)` 贴地微影，内部嵌套浅槽保持零阴影以杜绝重框套娃。圆角从软萌的消费级 `20px` 收紧至干练工程尺度：外层面板 `12px` → KPI 卡/内槽/终端窗 `9px` → 按钮/输入框/分段外轨 `8px` → 分段内滑块 `6px`（`8px` 外轨减 `2px` 内距，同心闭合）→ 微标与代码签 `5px`。
3. **二轴合成：紧凑阅读行宽与高效汇报密度并存。** 说明段落与现场纪要单行不超过 `65ch`（中文 `32–40` 字）；图表与台账表格吃满容器宽度，表格采用 `#f8fafc` 极淡表头带与 `44px–46px` 紧凑行高。
4. **反 AI 暗号与零肌理纯净度。** 严禁蓝紫霓虹渐变、毛玻璃炫光、彩色弥散阴影、标题单词变色斜体、假 `01/02/03` 编号、按钮尾随 `→` 以及空洞营销黑话。

## Cupertino Tonal 风格主题

### 语义变量契约（`--design-*`）与多底色对比度铁律

所有表面与软高亮按 `surface + foreground` 成对绑定到 `--design-*` 语义变量：

- **三阶浅底与 `5%` 深炭黑锚点**：`--design-canvas: #f4f6f9`（冷银灰应用壳）、`--design-surface: #ffffff`（纯白主卡）、`--design-subtle: #f8fafc`（表头带与卡片内浅槽）、`--design-recessed: #eef1f6`（分段底轨，hover `#e2e7ef`）、`--design-charcoal: #18181b`（局部压舱终端窗与激活胶囊）。
- **全底色过线墨色阶梯**：主墨 `--design-text-primary: #1d1d1f`（白底 `16.83:1`、画布 `15.55:1` AAA）；可读次级文字、表头与坐标刻度强制使用冷钢灰 `--design-text-secondary: #525e6f`（白底 `6.58:1`、`#f8fafc` 浅槽 `6.29:1`、`#f4f6f9` 画布 `6.08:1`，全场景远超 WCAG AA）。深炭黑块（`#18181b`）内主文字用 `#e4e4e7`（`13.96:1` AAA）、辅助字 `#a1a1aa`（`6.91:1` AA+）、在线态 `#34d399`（`9.22:1` AAA）、镜像标签 `#60a5fa`（`6.97:1` AA+）。
- **行动蓝与语义软胶囊**：唯一主 CTA 使用 `--design-accent: #0071e3` 配白字（`4.70:1` AA）；导航激活项用 `--design-selected: #eff6ff` 配 `--design-accent-soft-ink: #0051a8`（`7.04:1` AAA）；达标/增益用 `#ecfdf5 / #047857`（`5.21:1` AA），联调/待复核用 `#fff5e5 / #9e5e00`（`4.80:1` AA），异常用 `#ffefee / #c41c13`（`5.35:1` AA）。

### `[data-surface]` 级联 `isOnSurface` 与 Shadow-as-Border 浮层

- **`[data-surface]` 上下文级联**：在容器声明 `[data-surface="canvas" | "sidebar" | "surface" | "recessed" | "overlay"]`，自动向下级联 `--_field-bg`、`--_track-bg` 与 `--_divider-color`。输入框在白卡上取 `#f8fafc`、在浅槽内自动翻为 `#ffffff` 并带细描边，聚焦时亮起 `1px solid #0071e3` 与 `3px rgba(0,113,227,0.24)` 外环。
- **`Overlay` 浮层**：脱离文档流的 `Modal`、`Popover` 与 `⌘K` 命令面板采用 `border: 1px solid transparent` 配 `--design-shadow-overlay` 复合微影，兼容浅底融合与 `forced-colors` 边框显形。

### 白底微视觉锚点与 `1:1` 高清图表反拉伸铁律

- **KPI 卡微视觉锚点（告别干瘪纯字卡）**：白底 KPI 卡片除 `28px` 等宽核心大数与涨跌胶囊外，推荐搭配右上 **`28×28px`（`7px` 圆角）淡彩底线性 SVG 图标座**（`.ft-tonal-icon-tile`，蓝/翠/石板灰/琥珀四色软底）、右侧固定宽高比的**迷你趋势折线（Sparkline）**与底部 **`4px` 目标达成细进度轨**（`.ft-tonal-meter`），让高管一眼读出「当前值 + 变化趋势 + 距离目标红线进度」。
- **台账表格微构件**：编号列使用等宽浅石板代码签（`.ft-tonal-code`），覆盖率/完成度列内嵌 `48×5px` 微型进度条（`.ft-tonal-inline-bar`）；常规态保持克制，联调/异常行用软底色胶囊精准点亮。
- **主图表 `1:1` 等比高清渲染（严禁 `preserveAspectRatio="none"`）**：
  - **反变形硬禁令**：**严禁对含圆形数据点或 `<text>` 坐标文字的 `<svg>` 施加 `preserveAspectRatio="none"`**——容器横向拉宽会把圆点压扁成椭圆并拉扯变形坐标轴字体。
  - **推荐实现**：主趋势/对比图统一使用 `ResizeObserver` + `devicePixelRatio` 缩放的 `1:1` 高清 `<canvas>`（或等比坐标系配外部 HTML 刻度），刻度字体使用 `500 11px SF Pro Text / Inter`（`tabular-nums`）而非粗糙浏览器默认 `monospace`。
  - **消除曲线空洞区**：双曲线对比（如基线 vs FDE 闭环）应在顶部附摘要指标条，在图内绘制浅色效率收益带、目标参考虚线（如一期达标线）、首尾里程碑数值微标与悬停十字准星浮层。

### `600` 字重封顶与中英混排字距解耦

- **字重封顶 `600`**：全局仅用 `400`、`500`、`600`，禁用 `700/800` 粗黑字重；`-0.02em` 紧缩字距仅限 `>=18px` 标题与 KPI 大数字，`12px–14px` 中文正文与表格保持 `letter-spacing: 0` 并开启 `lining-nums tabular-nums`。

## 交互与动效品味

- **iOS 阻尼曲线与触屏 Hover 门控**：微按压（`:active` `scale(0.985)`）使用 `140ms cubic-bezier(0.23, 1, 0.32, 1)`；`Overlay` 与 Switch 滑块使用 `200ms cubic-bezier(0.32, 0.72, 0, 1)`。所有 `:hover` 背景变色必须包裹在 `@media (hover: hover) and (pointer: fine)` 中。
- **键盘优先与深炭黑分段激活态**：分段控制器支持默认纯白滑块或高对比 `#18181b` 深炭黑激活滑块（`data-tone="charcoal"`），键盘焦点环使用 `outline: 2px solid #0071e3`。

## 响应式与可访问性

- **容器查询与三档自适应**：分栏看板推荐结合 `@container` 容器查询与媒体查询（宽屏 4 列 KPI + 主表/检视双栏，窄分屏自动折为 `2×2` KPI + 单栏流式堆叠）；`<=768px` 输入框字号自动升至 `16px` 防 iOS 聚焦放大。
- **系统偏好兜底**：`prefers-reduced-motion: reduce` 关闭过渡与缩放；`forced-colors: active` 下所有透明边与光学微描边自动回退 `CanvasText` 物理边界。

## 验收清单

- **光学微描边与压舱配比**：核对白卡具备 `1px rgba(15,23,42,0.075)` 描边与贴地微影（投屏不泛白），`#18181b` 深炭黑锚点控制在 `5%` 以内，实心 `#0071e3` 主按钮全视口不超过 1 处。
- **微视觉锚点与图表零变形**：KPI 卡具备淡彩 SVG 图标座、Sparkline 或目标细轨；主图表圆点正圆、刻度无横向拉伸变形（零 `preserveAspectRatio="none"` 误用）。
- **同心圆角、对比度与触控防坑**：圆角遵循 `12/9/8/6/5px` 递减，次级字 `#525e6f` 与炭黑终端字对比度全部过 AA/AAA，`:hover` 受 `pointer: fine` 门控，移动端输入守住 `16px`。
