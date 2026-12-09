---
version: "2.3"
name: "Personal Frontend Taste & Scholarly Atlas Style"
slug: "scholarly-atlas"
updated: "2026-12-09"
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
    selected: "#e4eee7"
    highlight: "#b57750"
    hover: "#edf3ed"
  text:
    primary: "#263b3a"
    secondary: "#5c6b66"
    tertiary: "#74817c"
    disabled: "#9aa39d"
    copper: "#965c39"
  border:
    ink: "#263b3a"
    divider: "#dddcd2"
    subtle: "#e6e4da"
    sage: "#b6c9ba"
    selectedCopper: "#b18a51"
  brand:
    ink: "#263b3a"
    accent: "#296b68"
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
  card: "0 4px 14px #294e4709"
  selected: "0 4px 18px #b18a5122"
texture:
  dotColor: "#dadfd3"
  dotGrid: "22px"
  dotRadius: "0.65px"
---
<!-- frontend-taste:v1 -->
# 我的前端审美与 Scholarly Atlas 风格（`scholarly-atlas`）

> 一句话：**在反 AI 套路的个人审美底座之上，以亚麻宣纸、松烟深墨、青瓷矿物绿、双阶古铜与中英古典衬线混排构建的温润博物图谱设计系统（Scholarly Atlas v1.0）。**

### 适用场景与注入边界

- **共享第一层审美底座**：与默认 `comic` 主题完全共用构图秩序、连续表面、行宽尺度、反套路禁令与平实文案契约。
- **启用 `scholarly-atlas` 的场景**：知识图谱与工业本体工作台、AI4S 科研分析平台、标准文献抽取复核界面，以及需要沉静权威质感的严肃政企 B 端交付。

## 个人审美底座

1. **一屏一主舞台，操作权重分明。** 每个视口突出唯一核心工作舞台（如继承树画布或抽取复核表），主提交动作（如「确认入库」或当前激活视图胶囊）使用实心青瓷绿（`#296b68`），次要动作退回象牙白细边按钮，危险操作仅用朱砂褐文字或细边收敛表达。
2. **连续纸本表面与 `1px` 细线秩序。** 摒弃厚重投影和「卡中卡套娃」，用 `#f4f1ea` 宣纸底、`#fffcf6` 象牙面板与 `1px solid #dddcd2` 暖石细线划分空间；圆角按画布 `17px` → 侧栏面板 `15px` → 树节点卡 `12px` → 按钮输入框 `8px–9px` → 语义微标 `5px` 严格递减。
3. **可验证的阅读行宽与全宽舞台。** 右侧详情定义、标准原文引用等连续段落单行不超过 `65ch`（中文 `32–40` 字）；中间图谱舞台与知识数据表格则吃满容器可用宽度。
4. **反 AI 暗号与平实专业文案。** 严禁蓝紫渐变、暗黑霓虹发光、毛玻璃、彩色弥散阴影、装饰性假图表、标题单词斜体变色、按钮尾随 `→` 与空洞黑话；仅允许在页面顶栏主标题上方保留一处 `10px Georgia` 版本眉标（如 `ONTOLOGY ATLAS / V1.0`），严禁在普通卡片上机械堆砌 `SECTION 01 //`。

## Scholarly Atlas 风格主题

### 语义变量契约（`--design-*`）

与 `comic` 主题共用同一套 `--design-*` 变量名，切换主题无需改写组件结构：

- **基底与墨色**：`--design-canvas: #f4f1ea`（亚麻宣纸底）、`--design-surface: #fffcf6`（象牙面板）、`--design-raised: #fffdf7`（图谱舞台）、`--design-subtle: #f2f4eb`（证据引用浅青底）、`--design-selected: #e4eee7`、`--design-hover: #edf3ed`、`--design-divider: #dddcd2`；主墨 `--design-text-primary: #263b3a`（对比度 `10.52:1` AAA），次级阅读墨 `--design-text-secondary: #5c6b66`（校准后 `4.96:1` AA，严禁把 `#74817c` 直接用于小字正文）。
- **青瓷主色与双阶古铜（WCAG AA 分层）**：主操作色 `--design-accent: #296b68`（白字 `6.18:1` AA，浅徽章底 `--design-accent-soft: #e9f0e9`）；古铜色严格拆为两阶——`--design-highlight: #b57750` 仅用于 `28px+` 大统计数字、`2px` 选中框与焦点光晕；`10px–12px` 眉标与分节小标题必须使用深红铜 `--design-copper-ink: #965c39`（宣纸底 `4.79:1`、面板底 `5.28:1` AA）。
- **矿物语义状态四色**：成功/已校验 `--design-success: #25634d`（底 `#edf5f0`，`6.37:1`）、待人工复核 `--design-warning: #8f5b14`（底 `#fcf6ea`，`5.31:1`）、约束冲突/驳回 `--design-error: #a64438`（底 `#fdf3f1`，`5.50:1`）、继承推导项 `--design-info: #3f5878`（底 `#eef2f6`）。严禁混入高饱和荧光红绿。

### 古典衬线混排与跨端防退化

- **中文学术衬线标题（`--design-font-serif`）**：页标题（`30px`）、详情主标题（`23px`）与舞台小标题（`18px`）统一采用 `'Noto Serif SC', 'Source Han Serif SC', 'Songti SC', serif`（`600` 字重）。生产环境优先加载开源 `Noto Serif SC` WebFont，防止未装思源字库的 Windows 设备退化为点阵锯齿明显的 `SimSun`（中易宋体）。
- **古典数字与编码（`--design-font-numeral`）**：顶栏大统计数字（依次按松烟墨 `#263b3a`、暖铜 `#b57750`、灰紫 `#8588aa` 着色）、Tab 计数、目录右侧编号（如 `ENT_042`）统一使用 `Georgia, serif` 并开启 `font-variant-numeric: lining-nums tabular-nums`，保证动态筛选时列宽不抖动。
- **高频控件与正文（`--design-font-sans`）**：目录检索、树卡片属性行、表格与说明正文使用 `12px–14px` `'PingFang SC'` 无衬线；代码与类型标识符辅以等宽字体。

### 几何 + 色彩双编码与五类核心界面契约

- **四类本体语义双编码（跨 `3:1` 非文本对比度）**：所有目录项、表格类型列与画布图例均以 `8×8px` 几何微标双重编码——**实体**为 `#4d8d87` 青绿圆点（`50%` 圆角）、**关系**为 `#bd865b` 古铜 `45°` 旋转菱形（`1px` 圆角）、**数据属性**为 `#8588aa` 灰紫圆角方块（`2px` 圆角）、**指标参数**为 `#8a9264` 苔绿圆点，禁止堆砌杂乱的装饰 Emoji 或写实小图标。
- **全视口三栏工作台骨架**：桌面端采用 `260px | minmax(350px, 1fr) | 310px`（`>=1600px` 扩至 `290px | 1fr | 350px`），`16px` 间距。仅中央 `#fffdf7` 图谱舞台叠加 `22px` 间距、`0.65px` 半径的 `#dadfd3` 极淡鼠尾草微点阵，左右侧栏保持纯净象牙色。
- **结构化树卡片与实虚连线**：树节点采用 `236px` 宽 `.ft-tree-card`（`1px solid #b6c9ba` 鼠尾草细边、`#e5efe7` 浅青瓷表头配 `#275c55` 标题、`1px solid #eeeee4` 分割属性行配 `#9a8370` 暖铜类型名）；选中卡片升级为 `2px solid #b18a51` 古铜边框与 `0 4px 18px #b18a5122` 柔光。关系连线以 `#a57551` 实线表达显式允许关系，以 `#a8a197` 虚线表达按父类继承适用。
- **低噪知识表格与 AI 抽取溯源卡片**：表格表头使用 `#f5f3ec` 暖石浅底，行间 `1px solid #e6e4da` 细线，悬停/选中行 `#edf3ed`；AI 抽取问答区中，用户提问用 `#efece2` 暖石气泡右对齐，抽取结果卡用 `#fffdf7` 配 `1px solid #d8e2d5` 细边、青瓷置信度胶囊、行内古铜色标准引用 `[GB/T ...]`，以及 `#f2f4eb` 底、`2px solid #bccbb8` 左竖线的标准原文 `blockquote`。

## 交互与动效品味

- **沉静纸面反馈（零弹跳、零位移炫技）**：按钮与胶囊切换仅做 `160ms` 背景色与边框色过渡（hover 切 `#edf3ed` + `#296b68` 细边，`aria-pressed="true"` 切 `#296b68` 实心绿底白字），不做 Comic 主题的贴纸抬起位移。
- **画布与筛选状态保持**：检索输入做 `120ms–150ms` 防抖；切换局部关联、展开后代或复核条目时保留画布缩放比例、当前选中节点与右侧滚动上下文。

## 响应式与可访问性

- **三档断点无横滚**：`<=1150px` 时右侧详情面板下沉为底部通栏双列工作台；`<=720px` 时流式单列堆叠并将目录转为双列紧凑网格；页面级严禁横向溢出，触控操作区保持可用间距。
- **原生状态与暖铜焦点环**：视图切换与筛选胶囊统一使用原生 `button[aria-pressed]`，状态播报区绑定 `role="status" aria-live="polite"`；所有交互元素聚焦时统一展示 `3px solid #b5775066` 暖铜焦点环（`outline-offset: 3px`）；支持 `prefers-reduced-motion: reduce` 与 `forced-colors: active` 高对比降级。

## 验收清单

- **纸本调性与对比度全过线**：核对背景为 `#f4f1ea` / `#fffcf6` 且无冷灰或荧光刺眼色；小字古铜与次级墨色严格使用 `#965c39` 与 `#5c6b66`（`>=4.5:1`），4 类几何语义微标清晰可辨（`>=3:1`）。
- **衬线混排与数字对齐**：中文标题走 `Noto Serif SC` 衬线栈（Windows 不退化为锯齿中易宋体），统计与 ID 走 `Georgia` 等宽对齐数字，正文走清晰无衬线。
- **图谱、表格与溯源一致性**：微点阵仅出现在中央画布；树卡片选中态、实虚连线语义、低噪表格与原文证据引用块风格完全统一，多端与纯键盘操作顺畅。
