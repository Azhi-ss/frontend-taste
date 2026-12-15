---
version: "2.4"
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
    error: "#c9342b"
    errorBackground: "#feeceb"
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
  control: "10px"
  inner: "14px"
  panel: "20px"
  pill: "999px"
motion:
  fast: "120ms"
  normal: "160ms"
  expand: "180ms"
  collapse: "140ms"
  highlight: "600ms"
spacing:
  unit: "4px"
  scale: [4, 8, 12, 16, 20, 24, 32, 40, 48]
borders:
  divider: "1px solid #efeff4"
  control: "none"
  panel: "none"
  focus: "1px solid #0071e3"
  lineWidth:
    divider: "1px"
    control: "0px"
    panel: "0px"
shadows:
  inner: "none"
  control: "none"
  segmentThumb: "0 1px 2px rgba(0, 0, 0, 0.06)"
  panel: "none"
  overlay: "0 12px 32px rgba(29, 29, 31, 0.10), 0 2px 6px rgba(29, 29, 31, 0.04)"
texture:
  type: "none"
---
<!-- frontend-taste:v1 -->
# 我的前端审美与 Cupertino Tonal 风格（`cupertino-tonal`）

> 一句话：**融合 Apple `#f5f5f7 + #ffffff + #1d1d1f` 精密留白、Google M3 无边框色阶容器与开源 `Surface/Overlay` 分层哲学的纯净现代白底设计系统（Cupertino Tonal v1.0）。**

### 适用场景与注入边界

- **共享第一层审美底座**：与 `comic`、`scholarly-atlas` 完全共用构图秩序、连续表面、行宽尺度、反套路禁令与平实文案契约。
- **启用 `cupertino-tonal` 的场景**：现代 AI 原生产品、通用 SaaS 控制台、macOS 原生质感桌面/Web 应用、研发评测后台，以及追求干净冷白科技感的产品主页（支持 `--theme cupertino-tonal` 或简写 `--theme clean`）。

## 个人审美底座

1. **一屏一主舞台，98% 中性色托单点行动蓝。** 全屏 `98%` 以上面积严格保持白与冷银灰的无彩秩序；高饱和实心行动蓝（`#0071e3`）全视口最多出现 **1 处**（仅限右上或主表单的唯一主 CTA），次级操作全部退回浅灰槽或纯文字按钮。
2. **无框色阶嵌套（Zero Box-in-Box）与圆角严格递减。** 彻底摒弃「白底上套一圈圈 `1px` 灰框」的传统后台套娃，改用 `#f5f5f7 ↔ #ffffff` 表面明度翻转建立纵深；圆角按主舞台 `20px` → 指标槽/抽屉 `14px` → 按钮/输入框/内嵌卡 `10px` → 状态微标 `6px` 严格递减。
3. **二轴合成：紧凑阅读行宽与高效工具密度并存。** 说明段落与配置备注单行不超过 `65ch`（中文 `32–40` 字）；数据表格与指标带吃满主舞台宽度，外框留足 `24px–32px` 呼吸内边距，表格内部保持 `44px–48px` 紧凑行高，拒绝华而不实的超大空洞行距。
4. **反 AI 暗号与零肌理纯净度。** 严禁蓝紫霓虹渐变、大面积毛玻璃炫光、彩色弥散阴影、装饰性网点/噪点肌理、标题单词变色斜体、假 `01/02/03` 编号、按钮尾随 `→` 以及空洞营销口号。

## Cupertino Tonal 风格主题

### 语义变量契约（`--design-*`）与成对前背景

不暴露 `50–900` 数字色阶表，所有表面与软高亮均按 `surface + foreground` 成对绑定到 `--design-*` 语义变量：

- **无框表面四色阶**：`--design-canvas: #f5f5f7`（外层应用壳与内嵌浅槽）、`--design-surface: #ffffff`（纯白主舞台与槽内反色卡片）、`--design-recessed: #eaeaef`（位于 `#f5f5f7` 侧栏上的搜索框与分段底轨）、`--design-divider: #efeff4`（仅用于列表水平行线）。
- **双底过线墨色阶梯（Radix 对比度铁律）**：主墨 `--design-text-primary: #1d1d1f`（白底 `16.83:1`、灰底 `15.46:1` AAA）；所有可读次级文字、表头与辅助说明强制使用 `--design-text-secondary: #6e6e73`（在 `#ffffff` 上 `5.07:1`、在 `#f5f5f7` 灰槽内 `4.66:1`，双底均过 WCAG AA）。更浅的 `#86868b`（`--design-text-disabled`）仅限占位符与禁用态，严禁用于正文或图注。
- **双阶蓝色分工**：唯一主 CTA 使用 `--design-accent: #0071e3` 配纯白字 `#ffffff`（对比度 `4.70:1` AA，hover 提亮至 `#0077ed`）；侧栏导航当前项与激活筛选使用 Google M3 式无框冷冰蓝软容器 `--design-selected: #e8f2ff` 配深海蓝字 `--design-accent-soft-ink: #0051a8`（对比度 `6.7:1` AA+）。

### `Surface` vs `Overlay` 边界与 `isOnSurface` 自动反色

- **`Surface`（文档流内零投影、零外框）**：侧栏直接落在 `L0 (#f5f5f7)` 外壳上不画竖分割线；右侧 `L1 (#ffffff, 20px)` 主舞台无框浮起；主舞台内的 KPI 统计卡与右侧详情抽屉退回 `L2 (#f5f5f7, 14px)`；抽屉内的备注卡与分段滑块再翻回 `L3 (#ffffff, 10px)`。以上页面内层严禁添加 `box-shadow`（仅分段控制器激活滑块允许 `0 1px 2px rgba(0,0,0,0.06)` 物理微抬升）。
- **`isOnSurface` 表单反色规则**：输入框与次级按钮不靠描边抠轮廓——置于 `#ffffff` 白舞台上时取 `#f5f5f7` 底；置于 `#f5f5f7` 侧栏或抽屉内时自动反色取 `#ffffff`（或 `#eaeaef` 凹槽底）；聚焦时统一翻为 `#ffffff` 并亮起 `1px solid #0071e3` 内边与 `3px rgba(0,113,227,0.24)` 柔和外环。
- **`Overlay`（浮空层专属微影）**：仅脱离文档流的 `Modal`、`Popover`、下拉菜单与 `⌘K` 命令面板属于 `Overlay`，使用 `#ffffff` 底、`1px solid rgba(0,0,0,0.06)` 微边环与 `--design-shadow-overlay` 空气阴影。

### `600` 字重封顶与中英混排字距解耦

- **字重封顶 `600`**：全局仅使用 `400`（阅读正文）、`500`（导航/表头/按钮）、`600`（页面主标题 `26px`、分节标题 `16px–18px` 与 KPI 大数字 `30px`），禁用 `700/800` 粗黑字重，保持冷静轻盈的现代精密感。
- **中英负字距正交隔离**：`-0.02em` 光学紧缩负字距**仅限 `>=20px` 标题与大号西文数字**；`12px–14px` 中文正文、表格与表单标签严格保持 `letter-spacing: 0`，避免汉字笔画挤压粘连。
- **等宽对齐数据层**：批次编号、百分比、毫秒延迟、模型参数（如 `FP16`、`0.20`）统一开启 `tabular-nums` 或使用 `--design-font-mono` 等宽字体。

### 统一 `10px` 精密控件与「正常态静音」状态降噪

- **告别大胶囊按钮，统一 `10px` 精密圆角**：所有主次按钮、搜索输入框、分段控制器外框及侧栏导航激活块统一采用 `10px` 圆角矩形（`--design-radius-control: 10px`），不混用 `999px` 全圆胶囊按钮。
- **列表状态列「正常态静音、异常态着色」**：表格不画外包围框与竖线，仅留 `1px solid #efeff4` 极淡水平行线（激活行底 `#f5f9ff`）。常规高频状态（如 `已完成`、`正常`）**严禁铺彩色胶囊背景**，仅用 `6px` 绿点（`#248a3d`）配 `#6e6e73` 静音文字；只有需要视线介入的 `进行中`（`#e8f2ff / #0051a8`）、`待复核`（`#fff5e5 / #9e5e00`）、`异常失败`（`#feeceb / #c9342b`）或核心 KPI 涨跌徽章（`#eaf7ef / #1d7a46`）才渲染 `6px` 圆角软底色标签。

## 交互与动效品味

- **克制瞬时色阶响应**：悬停与切换仅做 `120ms–160ms` 背景色阶与文字色过渡（白底行 hover 切 `#f5f9ff`，次级灰槽按钮 hover 切 `#eaeaef`），不做卡片上浮弹跳或缩放炫技。
- **分段滑块与键盘优先**：分段控制器与列表选中态保持即时响应，鼓励在搜索槽显式提示 `⌘K` / `/` 快捷键并保留上下文焦点。

## 响应式与可访问性

- **三档自适应无横滚**：`>=1200px` 展开「无框侧栏 + 纯白主舞台（内含自适应列表与 `290px–320px` 右侧浅灰详情抽屉）」；`768px–1199px` 右侧详情抽屉收拢为按需滑出或下沉双列；`<768px` 侧栏收起为顶栏抽屉，KPI 槽转为单列流式堆叠，表格外包局部横滚容器，严禁撑破视口。
- **无框控件的高对比兜底**：分段切换使用原生 `button[aria-pressed]` 或 `role="tablist"`，报错输入绑定 `aria-invalid="true"`；支持 `prefers-reduced-motion: reduce` 关闭过渡；在 `forced-colors: active` 高对比模式下为所有原本无边框的 `Surface` 容器、按钮与输入框自动恢复 `1px solid CanvasText` 物理边界（激活态加粗为 `2px solid Highlight`），确保无色阶环境下结构依然完整。

## 验收清单

- **色阶纵深与单点蓝纪律**：核对外壳 `#f5f5f7` 与主舞台 `#ffffff` 之间无多余分割框线、页内 `Surface` 零悬浮阴影，且全视口实心 `#0071e3` 按钮不超过 1 处。
- **对比度与状态降噪**：核对可读次级文字全部使用 `#6e6e73`（无 `#86868b` 正文误用）；表格常规 `已完成` 行无绿底胶囊，仅异常/进行中行带软底色微标。
- **圆角、字重与混排一致性**：所有按钮、输入框与导航激活项统一为 `10px` 圆角；全局字重不超过 `600`，中文小字无负字距粘连，纯键盘焦点环与 `forced-colors` 降级正常。
