---
version: "3.0"
name: "Personal Frontend Taste & Scholarly Atlas Style"
slug: "scholarly-atlas"
updated: "2026-12-19"
tags:
  - personal-taste
  - scholarly-atlas
  - ontology
  - lineage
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
    edgeConverge: "#296b68"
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
    family: "'Inter', -apple-system, BlinkMacSystemFont, 'SF Pro Text', 'PingFang SC', system-ui, sans-serif"
    weights: [400, 500, 600]
    variantNumeric: "lining-nums tabular-nums"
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
  code: "12px/20px/400"
radius:
  xs: "4px"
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
# Scholarly Atlas 温润博物图谱主题（`scholarly-atlas`）

### 定位与分界

- **主场（`--theme atlas`）**：长时沉静慢读、知识图谱、本体继承树、多分支谱系血缘拓扑以及标准/文献/台账逐条引注核验（配套组件：`tree-card`、`evidence-card`）。
- **让位边界**：转向多轮参数寻优与交互筛选时切 `spatial-studio`；转向高管投屏 ROI 定量大榜时切 `cupertino-tonal`。

## 个人审美底座

1. **纸本层次与操作权重。** 以 `#f4f1ea` 亚麻宣纸底、`#fffcf6` 象牙面板与 `1px solid #dddcd2` 暖石细线划分主舞台；主确认动作用实心青瓷绿（`#296b68`），视图切换用书刊底线 Tab，次要动作用象牙细边按钮。
2. **纸本圆角递减。** 图谱舞台 `17px` → 侧栏档案面板 `15px` → 树节点卡 `12px`（选中配 `2px solid #b18a51` 古铜框）→ 控件 `9px` → 档案状态与来源方签 `4px`。
3. **行宽与静音状态。** 引注与说明正文单行 `<=65ch`，图谱与表格吃满容器；常规已归档行保持平实次级墨字 `#5c6b66` 留白，仅待复核、冲突或推导项渲染 `4px` 微方签（`.ft-status-slip`）。

## Scholarly Atlas 风格主题

- **衬线标题 × 无衬线等高数字分治**：刊头主标题与概念/文献标题采用 `Noto Serif SC`（`600`）建立典籍阅读质感；一切 KPI 统计、标准编号、公差值域与表格数值统一使用现代无衬线等高数字（`--design-font-numeral` + `lining-nums tabular-nums`，不使用 `Georgia` 等高低错落的旧式数字），物理单位以 `400` 轻字重退后。
- **中文路径刊头与书刊底线 Tab**：刊头（`.ft-atlas-masthead`）上方为真实中文学科路径与标准号，右侧统计指标统一用松烟深墨 `#263b3a` 配 `1px` 细竖线分隔；视图切换采用青瓷下划线 Tab（`.ft-underline-tabs`）配无框内联图例。
- **四形正交双编码与多支谱系边**：实体为实心圆（`#4d8d87`）、关系为 `45°` 菱形（`#bd865b`）、属性为圆角方块（`#8588aa`）、指标为空心圆环（`#8a9264`）；树卡片根节点不裁切跨界端口（`.ft-port`），连线区分显式实线（`#a57551`）、父类继承虚线（`#a8a197`）与多支汇合有向边（`#296b68`，`.ft-edge-converge`）。
- **多源引注档案与三列核验表**：核验卡（`.ft-evidence-card`）顶栏标注条款定位与数据来源类型（`.ft-source-tag`，区分公开文献/标准源与内部实验台账源）；原文摘录使用透明纸底配 `1.5px solid #b57750` 暖铜左竖线；抽取字段排入上下细线闭合的三列对齐核验表（`.ft-spec-ledger`），空值标 `—`。

## 交互与动效品味

- 按钮与书刊底线 Tab 仅做 `160ms` 颜色与边框过渡，不做位移阴影炫技；画布折叠按钮标记 `.nodrag`，筛选与折叠保持画布视口位置。

## 响应式与可访问性

- `<=1150px` 双列折行，`<=720px` 单列堆叠且输入框守住 `16px` 字号；支持 `tablist`、`button[aria-expanded]`、`3px rgba(181, 119, 80, 0.45)` 暖铜焦点环、`prefers-reduced-motion` 与 `forced-colors` 四形几何回退。

## 验收清单

- 背景保持 `#f4f1ea / #fffcf6` 与 `17/15/12/9/4px` 圆角；中文标题用 `Noto Serif SC`，所有数字与单位均为现代无衬线 `lining-nums tabular-nums` 等高排印。
- 具备中文学科刊头、单色松烟墨 KPI、青瓷底线 Tab 与四形正交微标（指标为空心圆环），常规状态零胶囊底色。
- 档案卡具备来源标记、透明底左铜线引注与三列对齐字段核验表。
