---
version: "2.5"
name: "Personal Frontend Taste & Scholarly Atlas Style"
slug: "scholarly-atlas"
updated: "2026-12-16"
tags:
  - personal-taste
  - scholarly-atlas
  - ontology
  - archival
  - anti-slop
  - accessible
colors:
  background:
    canvas: "#f4f1ea"
    surface: "#fffcf6"
    raised: "#fffdf7"
    subtle: "#f2f4eb"
    tableHeader: "#f5f3ec"
    input: "#f7f6ef"
    promptBubble: "#efece2"
    copperTint: "#f5ece0"
    selected: "#e4eee7"
    highlight: "#b57750"
    hover: "#edf3ed"
  text:
    primary: "#263b3a"
    secondary: "#5c6b66"
    tertiary: "#74817c"
    disabled: "#9aa39d"
    copper: "#965c39"
    attributeInk: "#5e6287"
  border:
    ink: "#263b3a"
    divider: "#dddcd2"
    subtle: "#e6e4da"
    sage: "#b6c9ba"
    selectedCopper: "#b18a51"
  brand:
    ink: "#263b3a"
    accent: "#296b68"
    accentStrong: "#215855"
    accentSoft: "#e9f0e9"
    copper: "#b57750"
    copperInk: "#965c39"
  semanticMarkers:
    entity: "#4d8d87"
    relation: "#bd865b"
    attribute: "#8588aa"
    metric: "#8a9264"
    edgeExplicit: "#a57551"
    edgeInherited: "#a8a197"
  semantic:
    success: "#25634d"
    successBackground: "#edf5f0"
    warning: "#8f5b14"
    warningBackground: "#fcf6ea"
    error: "#a64438"
    errorBackground: "#fdf3f1"
    info: "#3f5878"
    infoBackground: "#eef2f6"
typography:
  serif:
    family: "'Noto Serif SC', 'Source Han Serif SC', 'Songti SC', 'STSong', serif"
    weights: [600, 700]
  numeral:
    family: "Georgia, 'Source Serif 4', 'Times New Roman', serif"
    weights: [400, 600]
  sans:
    family: "'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', system-ui, sans-serif"
    weights: [400, 500, 600]
  mono:
    family: "SFMono-Regular, Cascadia Code, Consolas, monospace"
    weights: [400, 500]
  title: "30px/36px/600"
  heading: "23px/34px/600"
  subheading: "18px/26px/600"
  body: "14px/22px/400"
  compact: "12px/22px/400"
  metadata: "11px/18px/500"
  eyebrow: "10px/16px/400"
  code: "12px/20px/400"
radius:
  xs: "5px"
  control: "9px"
  inner: "12px"
  panel: "15px"
  stage: "17px"
  pill: "999px"
motion:
  fast: "120ms"
  normal: "160ms"
  expand: "180ms"
  collapse: "140ms"
  highlight: "800ms"
spacing:
  unit: "4px"
  scale: [4, 8, 12, 16, 20, 24, 32, 40, 48]
borders:
  divider: "1px solid #dddcd2"
  control: "1px solid #dddcd2"
  panel: "1px solid #dddcd2"
  selected: "2px solid #b18a51"
  lineWidth:
    divider: "1px"
    control: "1px"
    panel: "1px"
shadows:
  inner: "none"
  control: "none"
  panel: "none"
  card: "0 4px 14px rgba(38, 59, 58, 0.04)"
  selected: "0 4px 18px rgba(177, 138, 81, 0.14)"
texture:
  dotColor: "#dadfd3"
  dotGrid: "22px"
  dotRadius: "0.65px"
---
<!-- frontend-taste:v1 -->
# 我的前端审美与 Scholarly Atlas 风格（`scholarly-atlas`）

> 一句话：**在反 AI 套路的个人审美底座之上，以亚麻宣纸、松烟深墨、青瓷矿物绿、双阶古铜、中英古典衬线混排与四形正交本体双编码构建的温润博物图谱设计系统（Scholarly Atlas v2.5）。**

### 适用场景与注入边界

- **共享第一层审美底座**：与默认 `comic`、`cupertino-tonal` 主题完全共用构图秩序、连续表面、行宽尺度、反套路禁令与平实文案契约。
- **启用 `scholarly-atlas` 的场景**：知识图谱与工业本体工作台、AI4S 科研分析平台、标准文献抽取复核界面，以及需要沉静权威质感的严肃政企 B 端交付（`--theme scholarly-atlas` 或 `--theme atlas`）。

## 个人审美底座

1. **一屏一主舞台，操作权重分明。** 每个视口突出唯一核心工作舞台（如继承树画布或抽取复核表），主提交动作（如「确认入库」或当前激活视图胶囊）使用实心青瓷绿（`#296b68`），次要动作退回象牙白细边按钮，危险操作仅用朱砂褐文字或细边收敛表达。
2. **连续纸本表面与 `1px` 细线秩序。** 摒弃厚重投影和「卡中卡套娃」，用 `#f4f1ea` 宣纸底、`#fffcf6` 象牙面板与 `1px solid #dddcd2` 暖石细线划分空间；圆角按画布 `17px` → 侧栏面板 `15px` → 树节点卡 `12px` → 按钮输入框 `8px–9px` → 语义微标 `5px` 严格递减。
3. **可验证的阅读行宽与全宽舞台。** 右侧详情定义、标准原文引用等连续段落单行不超过 `65ch`（中文 `32–40` 字）；中间图谱舞台与知识数据表格则吃满容器可用宽度。
4. **反 AI 暗号与平实专业文案。** 严禁蓝紫渐变、暗黑霓虹发光、毛玻璃、彩色弥散阴影、装饰性假图表、标题单词斜体变色、按钮尾随 `→` 与空洞黑话；仅允许在页面顶栏主标题上方保留一处 `10px Georgia` 刊头眉标（如 `ONTOLOGY ATLAS / V2.5`），严禁在普通卡片上机械堆砌 `SECTION 01 //`。

## Scholarly Atlas 风格主题

### 语义变量契约（`--design-*`）与零孤儿色值

与其余主题共用 `--design-*` 变量契约，所有中间态描边统一由 `color-mix(in srgb, ...)` 从语义令牌派生，杜绝散落硬编码孤儿色值：

- **基底与墨色**：`--design-canvas: #f4f1ea`（亚麻宣纸底）、`--design-surface: #fffcf6`（象牙面板）、`--design-raised: #fffdf7`（图谱舞台）、`--design-subtle: #f2f4eb`（证据引用浅青底）、`--design-copper-tint: #f5ece0`（选中节点暖铜浅表头）、`--design-selected: #e4eee7`、`--design-hover: #edf3ed`、`--design-divider: #dddcd2`；主墨 `--design-text-primary: #263b3a`（`10.52:1` AAA），次级阅读墨 `--design-text-secondary: #5c6b66`（`4.96:1` AA）。
- **青瓷主色、双阶古铜与深灰紫文本墨（WCAG AA 校准）**：主操作色 `--design-accent: #296b68`（hover `--design-accent-strong: #215855`，浅底 `--design-accent-soft: #e9f0e9`）；古铜色分两阶——`--design-highlight: #b57750` 仅限 `2px` 边框、引用竖线与焦点环，`10px–24px` 眉标、分节小标题与统计数字使用深红铜 `--design-copper-ink: #965c39`（`4.79:1–5.28:1` AA）；灰紫属性维度作文字或统计数字时使用加深墨 `--design-attribute-ink: #5e6287`（面板底 `5.70:1` AA，而 `#8588aa` 仅作几何图形填充）。
- **矿物语义状态四色**：已校验 `--design-success: #25634d`（底 `#edf5f0`）、待复核 `--design-warning: #8f5b14`（底 `#fcf6ea`）、约束冲突 `--design-error: #a64438`（底 `#fdf3f1`）、继承推导 `--design-info: #3f5878`（底 `#eef2f6`），胶囊边框统一由 `color-mix(in srgb, currentColor 24%, transparent)` 自动生成。

### 古典衬线刊头与跨端防退化混排

- **中文学术衬线标题（`--design-font-serif`）**：刊头主标题（`24px–30px`）、详情主标题（`22px–23px`）与卡片标题（`18px`）统一采用 `'Noto Serif SC', 'Source Han Serif SC', 'Songti SC', serif`（`600` 字重）。生产环境优先引入 `Noto Serif SC` WebFont，防止 Windows 退化为点阵锯齿 `SimSun`。
- **三色古典数字刊头（`--design-font-numeral`）**：顶栏统计指标带（`.ft-atlas-masthead`）的数字依次按松烟墨 `#263b3a`、深红铜 `#965c39`、深灰紫 `#5e6287` 着色，与表格数值列、目录编号（如 `ENT_042`）统一采用 `Georgia, serif` 并开启 `font-variant-numeric: lining-nums tabular-nums`。
- **高频控件与正文（`--design-font-sans`）**：目录检索、树卡片属性行、表格文本列与说明正文使用 `12px–14px` `'PingFang SC'` 无衬线；代码与单位辅以等宽字体。

### 四形正交双编码与五类核心界面契约

- **四形正交本体语义双编码（跨 `3:1` 对比度 + 灰度/高对比 100% 正交可辨）**：严禁两类语义共用同一种几何形状——**实体（`entity`）**为 `8×8px` `#4d8d87` 青绿**实心圆**、**关系（`relation`）**为 `7×7px` `#bd865b` 古铜 `45°` **实心菱形**、**数据属性（`attribute`）**为 `8×8px` `#8588aa` 灰紫 `2px` 圆角**实心方块**、**指标参数（`metric`）**为 `9×9px` `#8a9264` 苔绿 `2px` 描边**空心圆环**（内填面板底色，`forced-colors` 下内填 `Canvas` 外描 `CanvasText`，彻底消除灰度与高对比模式下的形状碰撞）。
- **全视口三栏工作台与画布点阵隔离**：桌面端采用 `260px | minmax(350px, 1fr) | 310px`，顶栏配青瓷胶囊视图切换器（`.ft-pill-tabs`）。仅中央 `#fffdf7` 图谱舞台叠加 `22px` 间距、`0.65px` 半径的 `#dadfd3` 鼠尾草微点阵，左右侧栏保持纯净象牙色。
- **跨界端口句柄与可折叠结构树卡片（React Flow 范式）**：`.ft-tree-card`（`236px` 宽）根节点**不设 `overflow: hidden`**（圆角在表头与末行独立裁剪），使左右两侧 `10×10px` 关系端口句柄（`.ft-port`，显式古铜实线环 / 继承暖石虚线环）精准跨在卡片边界中线上（`-5px`）；支持 `aria-expanded` 折叠属性抽屉并在折叠态展示属性计数摘要。
- **Booktabs 知识表格与 Tufte 溯源引用块**：表格数值列严格右对齐并开启 `tabular-nums`；AI 抽取卡片（`.ft-evidence-card`）复用统一的 `.ft-marker` 双编码微标，原文依据采用带 `cite` 属性的语义 `<blockquote class="ft-evidence-quote">`（`2px` 暖铜左竖线）与 `<footer><cite>` 条款落款。

## 交互与动效品味

- **沉静纸面反馈（零弹跳、零位移炫技）**：按钮与视图胶囊仅做 `160ms` 背景色与边框色过渡（hover 切 `#edf3ed` + `#296b68` 细边，`aria-pressed="true"` 切 `#296b68` 实心青瓷绿底白字），不做贴纸位移。
- **画布拖拽隔离与上下文保持**：放入图谱画布的卡片折叠按钮与表单控件标记 `.nodrag` 防止误触发节点拖拽；切换筛选、折叠节点或复核条目时保留画布缩放与滚动位置。

## 响应式与可访问性

- **三档断点与盒模型防溢出**：所有输入框与卡片强制 `box-sizing: border-box`；`<=1150px` 右侧面板下沉为双列；`<=720px` 单列堆叠且移动端输入框守住 `16px` 字号防缩放，页面级零横向滚动。
- **原生状态与暖铜焦点环**：视图胶囊用 `button[aria-pressed]`，树卡片折叠用 `button[aria-expanded]`；聚焦展示 `3px solid rgba(181, 119, 80, 0.45)` 暖铜焦点环（`outline-offset: 2px`）；支持 `prefers-reduced-motion` 与 `forced-colors` 四形几何保留降级。

## 验收清单

- **纸本调性、零孤儿色与对比度达标**：核对背景为 `#f4f1ea` / `#fffcf6`，小字古铜 `#965c39`、次级墨 `#5c6b66` 与灰紫文字 `#5e6287` 均 `>=4.5:1`，无散落硬编码孤儿色值。
- **四形正交双编码与衬线混排**：核对实体（实心圆）、关系（菱形）、属性（圆角方块）、指标（空心圆环）四形互不重复；中文标题走 `Noto Serif SC`，刊头三色 KPI 与表格数值走 `Georgia tabular-nums` 右对齐。
- **跨界端口、折叠树卡与溯源闭环**：微点阵仅限中央画布，树卡片 `.ft-port` 跨边不被裁切，`<blockquote cite>` 溯源卡片与多端纯键盘焦点全部正常。
