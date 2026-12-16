---
version: "2.5"
name: "Personal Frontend Taste & Cupertino Tonal Style"
slug: "cupertino-tonal"
updated: "2026-12-16"
tags:
  - personal-taste
  - cupertino-tonal
  - clean-white
  - apple-m3
  - anti-slop
  - accessible
colors:
  background:
    canvas: "#f5f5f7"
    surface: "#ffffff"
    raised: "#ffffff"
    subtle: "#f5f5f7"
    recessed: "#eaeaef"
    recessedHover: "#e2e2e8"
    selected: "#e8f2ff"
    highlight: "#0071e3"
    hover: "#f0f2f5"
    rowHover: "#f5f9ff"
  text:
    primary: "#1d1d1f"
    secondary: "#6e6e73"
    tertiary: "#6e6e73"
    disabled: "#86868b"
    onAccent: "#ffffff"
    accentSoftInk: "#0051a8"
  border:
    ink: "#1d1d1f"
    divider: "#efeff4"
    dividerOnCanvas: "rgba(0, 0, 0, 0.07)"
    fieldRing: "rgba(0, 0, 0, 0.04)"
    subtle: "#e5e5ea"
    overlayRing: "rgba(0, 0, 0, 0.06)"
    focusRing: "rgba(0, 113, 227, 0.24)"
  brand:
    ink: "#1d1d1f"
    accent: "#0071e3"
    accentHover: "#0077ed"
    accentSoft: "#e8f2ff"
    accentSoftInk: "#0051a8"
  semantic:
    mutedDot: "#248a3d"
    success: "#1d7a46"
    successBackground: "#eaf7ef"
    warning: "#9e5e00"
    warningBackground: "#fff5e5"
    error: "#c41c13"
    errorBackground: "#ffefee"
    info: "#0051a8"
    infoBackground: "#e8f2ff"
typography:
  sans:
    family: "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Inter', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', system-ui, sans-serif"
    displayFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Inter', 'PingFang SC', system-ui, sans-serif"
    weights: [400, 500, 600]
  mono:
    family: "'SF Mono', SFMono-Regular, ui-monospace, 'JetBrains Mono', Menlo, Consolas, monospace"
    weights: [400, 500]
  title: "26px/34px/600"
  heading: "18px/26px/600"
  subheading: "15px/22px/600"
  kpi: "30px/36px/600"
  body: "14px/22px/400"
  compact: "13px/20px/400"
  metadata: "12px/18px/500"
  code: "12px/20px/400"
radius:
  xs: "6px"
  segmentThumb: "7px"
  control: "10px"
  inner: "14px"
  panel: "20px"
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
  divider: "1px solid #efeff4"
  control: "1px solid transparent"
  panel: "none"
  focus: "1px solid #0071e3"
  lineWidth:
    divider: "1px"
    control: "1px"
    panel: "0px"
shadows:
  inner: "none"
  fieldRing: "inset 0 0 0 1px rgba(0, 0, 0, 0.04)"
  control: "none"
  segmentThumb: "0 0 0 0.5px rgba(0, 0, 0, 0.04), 0 1px 2px rgba(0, 0, 0, 0.08)"
  kbd: "0 0 0 1px rgba(0, 0, 0, 0.08), 0 1px 0 0 rgba(0, 0, 0, 0.10)"
  panel: "none"
  overlay: "0 0 0 1px rgba(0, 0, 0, 0.06), 0 12px 32px -6px rgba(29, 29, 31, 0.10), 0 2px 6px -1px rgba(29, 29, 31, 0.04)"
texture:
  type: "none"
---
<!-- frontend-taste:v1 -->
# 我的前端审美与 Cupertino Tonal 风格（`cupertino-tonal`）

> 一句话：**融合 Apple `#f5f5f7 + #ffffff + #1d1d1f` 精密留白、Google M3 无边框色阶容器、HeroUI v3 `[data-surface]` 变量级联与同心圆角几何的纯净现代白底设计系统（Cupertino Tonal v2.5）。**

### 适用场景与注入边界

- **共享第一层审美底座**：与 `comic`、`scholarly-atlas` 完全共用构图秩序、连续表面、行宽尺度、反套路禁令与平实文案契约。
- **启用 `cupertino-tonal` 的场景**：现代 AI 原生产品、通用 SaaS 控制台、macOS 原生质感桌面/Web 应用、研发评测后台，以及追求干净冷白科技感的产品主页（支持 `--theme cupertino-tonal` 或简写 `--theme clean`）。

## 个人审美底座

1. **一屏一主舞台，98% 中性色托单点行动蓝。** 全屏 `98%` 以上面积严格保持白与冷银灰的无彩秩序；高饱和实心行动蓝（`#0071e3`）全视口最多出现 **1 处**（仅限右上或主表单的唯一主 CTA），次级操作全部退回浅灰槽或纯文字按钮。
2. **无框色阶嵌套与同心圆角律（$R_{\text{outer}} = R_{\text{inner}} + \text{padding}$）。** 彻底摒弃「白底上套 `1px` 灰框」的传统后台套娃，改用 `#f5f5f7 ↔ #ffffff` 表面明度翻转建立纵深；圆角按主舞台 `20px` → 指标槽/抽屉/浮层 `14px` → 按钮/输入框/分段外轨 `10px` → 分段内滑块 `7px`（`10px` 外轨减 `3px` 内距，严丝合缝）→ 状态微标与按键标 `6px` 严格同心递减。
3. **二轴合成：紧凑阅读行宽与高效工具密度并存。** 说明段落与配置备注单行不超过 `65ch`（中文 `32–40` 字）；数据表格与指标带吃满主舞台宽度，外框留足 `24px–32px` 呼吸内边距，表格内部保持 `44px–48px` 紧凑行高，拒绝空洞大行距。
4. **反 AI 暗号与零肌理纯净度。** 严禁蓝紫霓虹渐变、大面积毛玻璃炫光、彩色弥散阴影、装饰性网点/噪点肌理、标题单词变色斜体、假 `01/02/03` 编号、按钮尾随 `→` 以及空洞营销口号。

## Cupertino Tonal 风格主题

### 语义变量契约（`--design-*`）与成对前背景

不暴露 `50–900` 数字色阶表，所有表面与软高亮均按 `surface + foreground` 成对绑定到 `--design-*` 语义变量：

- **无框表面与自适应细线**：`--design-canvas: #f5f5f7`（外层应用壳与内嵌浅槽）、`--design-surface: #ffffff`（纯白主舞台与槽内反色卡片）、`--design-recessed: #eaeaef`（灰底上的搜索槽与分段底轨，hover `#e2e2e8`）。分割线随容器级联自适应：白底上用 `#efeff4`，而在 `#f5f5f7` 灰底抽屉或侧栏内自动切换为 `rgba(0, 0, 0, 0.07)`，杜绝 `#efeff4` 在灰底上（`1.04:1`）隐形失效。
- **双底过线墨色阶梯（Radix 对比度铁律）**：主墨 `--design-text-primary: #1d1d1f`（白底 `16.83:1`、灰底 `15.46:1` AAA）；所有可读次级文字、表头与辅助说明强制使用 `--design-text-secondary: #6e6e73`（在 `#ffffff` 上 `5.07:1`、在 `#f5f5f7` 灰槽内 `4.66:1`，双底均过 WCAG AA）。`#86868b` 仅限占位符与禁用态。
- **双阶蓝色分工**：唯一主 CTA 使用 `--design-accent: #0071e3` 配纯白字 `#ffffff`（`4.70:1` AA，hover `#0077ed`）；导航当前项与激活筛选使用无框冰蓝软容器 `--design-selected: #e8f2ff` 配深海蓝字 `--design-accent-soft-ink: #0051a8`（`6.7:1` AA+）。

### `[data-surface]` 级联 `isOnSurface` 与 Shadow-as-Border 浮层

- **`Surface`（文档流内零悬浮投影）与 `[data-surface]` 变量级联**：不用脆弱的 DOM 子选择器硬写反色，而是在容器声明 `[data-surface="canvas" | "sidebar" | "surface" | "recessed" | "overlay"]`，向下级联 `--_field-bg`、`--_track-bg` 与 `--_divider-color`。输入框、次级按钮与分段底轨消费上下文变量自动完成 `isOnSurface` 双向反色（白舞台上取 `#f5f5f7`，灰槽内自动翻为 `#ffffff`，侧栏内取 `#eaeaef`），并附带 `inset 0 0 0 1px rgba(0,0,0,0.04)` 极微光学内环保证高亮显示器边缘清晰；聚焦时统一翻为 `#ffffff` 并亮起 `1px solid #0071e3` 内边与 `3px rgba(0,113,227,0.24)` 外环。
- **`Overlay`（Shadow-as-Border + `1px solid transparent` 黄金配对）**：仅脱离文档流的 `Modal`、`Popover` 与 `⌘K` 命令面板（`cmdk` 模式）属于 `Overlay`，采用 `border: 1px solid transparent` 配 `0 0 0 1px rgba(0,0,0,0.06), 0 12px 32px -6px rgba(29,29,31,0.10), 0 2px 6px -1px rgba(29,29,31,0.04)` 复合微影（兼顾浅底无缝融合与 `forced-colors` 自动显形），开启 `overscroll-behavior: contain`。

### `600` 字重封顶与中英混排字距解耦

- **字重封顶 `600`**：全局仅使用 `400`（正文）、`500`（导航/表头/按钮/表单标签）、`600`（主标题 `26px`、分节标题 `16px–18px` 与 KPI 大数字 `30px`），禁用 `700/800` 粗黑字重。
- **中英负字距正交隔离与等宽数据层**：`-0.02em` 光学紧缩负字距**仅限 `>=20px` 标题与大号西文数字**；`12px–14px` 中文正文与表格严格保持 `letter-spacing: 0`。批次编号、百分比、毫秒延迟与快捷键微标（`.ft-tonal-kbd`）统一开启 `tabular-nums` 或使用 `--design-font-mono`。

### 统一 `10px` 精密控件群与「正常态静音」状态降噪

- **精密控件群（Field / Segmented / Switch / Kbd）**：按钮、输入框（配套 Label + Hint + `#c41c13/#ffefee` Error 的 `.ft-tonal-field`）与分段外轨统一采用 `10px` 圆角；双态开关（`.ft-tonal-switch`，`role="switch"`）作为唯一物理拨杆采用 `999px` 胶囊轨（开态 `#0071e3`、关态 `#e2e2e8`）；快捷键徽章（`.ft-tonal-kbd`）采用 `6px` 圆角与 `1px` 底部物理微厚感。
- **列表状态列「正常态静音、异常态着色」**：表格不画外框与竖线，仅留 `1px` 极淡水平行线（激活行 `#f5f9ff`）。常规状态（`已完成`、`正常`）**严禁铺彩色胶囊底**，仅用 `6px` 绿点（`#248a3d`）配 `#6e6e73` 静音文字；仅 `进行中`（`#e8f2ff/#0051a8`）、`待复核`（`#fff5e5/#9e5e00`）、`异常失败`（`#ffefee/#c41c13`）或 KPI 增益（`#eaf7ef/#1d7a46`）渲染 `6px` 软底色标签。

## 交互与动效品味

- **iOS 阻尼曲线与触屏 Hover 门控**：色阶与微按压（按钮 `:active` `scale(0.985)`）使用 `140ms cubic-bezier(0.23, 1, 0.32, 1)`；`Overlay` 进场（`opacity + scale(0.97 -> 1)`）与 Switch 滑块采用 iOS 弹簧阻尼曲线 `200ms cubic-bezier(0.32, 0.72, 0, 1)`。所有 `:hover` 背景变色必须包裹在 `@media (hover: hover) and (pointer: fine)` 中，防止触屏点击残留粘滞灰底。
- **键盘优先与 `⌘K` 命令流**：分段切换采用语义 `role="tablist"` + `role="tab"`（激活滑块 `outline-offset: -2px; z-index: 1` 防焦点环裁切），搜索槽显式内嵌 `.ft-tonal-kbd` 提示。

## 响应式与可访问性

- **三档自适应与 iOS 防缩放守卫**：`>=1200px` 展开「无框侧栏 + 纯白主舞台 + 右侧浅灰详情抽屉」；`768px–1199px` 抽屉下沉双列；`<=768px` 单列流式堆叠、表格局部横滚，且输入框字号在移动端自动升至 `16px` 阻止 iOS Safari 聚焦强行放大视口。
- **无框控件的高对比兜底**：`prefers-reduced-motion: reduce` 关闭过渡与缩放；所有无框控件与 `Overlay` 预设 `border: 1px solid transparent`，在 `forced-colors: active` 下自动恢复 `CanvasText` 物理边界（激活态 `2px solid Highlight`，静音状态点填充 `CanvasText`）。

## 验收清单

- **色阶级联与单点蓝纪律**：核对 `[data-surface]` 在白舞台、灰抽屉与侧栏中自动反色且分割线清晰可见，页内 `Surface` 零悬浮阴影，全视口实心 `#0071e3` 按钮不超过 1 处。
- **对比度与状态降噪**：核对可读次级文字全部使用 `#6e6e73`；表格常规 `已完成` 行无绿底胶囊，仅异常/进行中行带 `6px` 软底色微标。
- **同心圆角、字重与触控防坑**：分段外轨 `10px` 配内滑块 `7px`，全局字重不超过 `600`，`:hover` 受 `pointer: fine` 门控，移动端输入框 `16px` 不触发自动放大，`forced-colors` 边框完整。
