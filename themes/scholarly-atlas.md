---
version: "2.7"
name: "Personal Frontend Taste & Scholarly Atlas Style"
slug: "scholarly-atlas"
updated: "2026-12-17"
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
# 我的前端审美与 Scholarly Atlas 风格（`scholarly-atlas`）

> 一句话：**以亚麻宣纸、松烟深墨、青瓷矿物绿、双阶古铜、中英古典衬线混排与四形正交本体双编码为骨，彻底剥离英文假眉标、满屏圆胶囊雨与假聊天气泡等 AI 模板暗号的温润博物图谱设计系统（Scholarly Atlas v2.7）。**

### 启发式选型空间与边界

- **共享第一层审美底座**：与 `comic`、`cupertino-tonal` 完全共用构图秩序、连续表面、行宽尺度、反套路禁令与平实文案契约。
- **何时主动选 `scholarly-atlas`（`--theme atlas`）**：当用户需要**连续数小时沉静慢读与严谨推演**、屏幕主角是**概念继承拓扑、关系图谱、标准/文献/法规逐字引注与公理核验**时——既涵盖知识图谱、本体档案与 AI4S 文献工作台，也适用于任何追求摆脱浮躁互联网后台感的证据链核对与学术编目产品。若同一课题转向「高管投屏汇报或消融实验定量大榜」，主动切 `cupertino-tonal` 更利落。

## 个人审美底座

1. **一屏一主舞台，操作权重分明。** 每个视口突出唯一核心工作舞台（如继承树画布或抽取复核表），主提交动作（如「确认入库」）使用实心青瓷绿（`#296b68`），视图切换采用克制的**书刊底线 Tab**，次要动作退回象牙白细边按钮，危险操作仅用朱砂褐文字收敛表达。
2. **温润纸本圆角层级与 `1px` 细线秩序。** 用 `#f4f1ea` 宣纸底、`#fffcf6` 象牙面板与 `1px solid #dddcd2` 暖石细线划分空间；保留温润耐看的纸本圆角递减层级——图谱画布 `17px` → 侧栏面板 `15px` → 树节点卡 `12px`（选中态配 `2px solid #b18a51` 古铜框与柔和暖铜层次）→ 按钮输入框 `8px–9px` → 档案状态方签 `4px`。
3. **可验证的阅读行宽与全宽舞台。** 右侧标准原文引注与说明段落单行不超过 `65ch`（中文 `32–40` 字）；中间图谱舞台与 Booktabs 知识表格吃满容器可用宽度。
4. **深度去 AI 模板味（De-AI Anti-Tells）。** 严禁任何全大写英文装饰假眉标（连顶栏也禁止写全大写英文刊头标语，一律改用真实中文学科路径与标准编号，如 `材料工艺本体库 / 变形铝合金 · GB/T 16923`）；严禁顶栏统计数字搞红绿紫三色彩虹配色；严禁满屏 `999px` 圆胶囊徽章雨与 `✓ / ⚠ / ↳` 符号堆砌；严禁在结构化核验面板里塞假 AI 提问聊天气泡或散乱标签云。

## Scholarly Atlas 风格主题

### 语义变量契约（`--design-*`）与零孤儿色值

与其余主题共用 `--design-*` 变量契约，所有中间态描边统一由 `color-mix(in srgb, ...)` 从语义令牌派生，杜绝散落硬编码孤儿色值：

- **基底与墨色**：`--design-canvas: #f4f1ea`（亚麻宣纸底）、`--design-surface: #fffcf6`（象牙面板）、`--design-raised: #fffdf7`（图谱舞台）、`--design-copper-tint: #f5ece0`（选中节点暖铜浅表头）、`--design-selected: #e4eee7`、`--design-hover: #edf3ed`、`--design-divider: #dddcd2`；主墨 `--design-text-primary: #263b3a`（`10.52:1` AAA），次级阅读墨 `--design-text-secondary: #5c6b66`（`4.96:1` AA）。
- **青瓷主色与双阶古铜（WCAG AA 校准）**：主操作色 `--design-accent: #296b68`（hover `--design-accent-strong: #215855`，树节点浅青表头 `--design-accent-soft: #e9f0e9`）；古铜色分两阶——`--design-highlight: #b57750` 用于边框、引文左细线与焦点环，小号标准编号、条款出处与值域约束文字使用深红铜 `--design-copper-ink: #965c39`（`4.79:1–5.28:1` AA）；保留加深灰紫墨 `--design-attribute-ink: #5e6287`（`5.70:1` AA）供专门属性维度文本按需调用。
- **克制档案方签状态（常规态静音、异常态方签）**：常规已校验/已归档条目仅用平实次级松烟灰字 `#5c6b66`（**零彩色胶囊底、零 `✓` 装饰符**）；仅待复核 `--design-warning: #8f5b14`（底 `#fcf6ea`）、约束冲突 `--design-error: #a64438`（底 `#fdf3f1`）与继承推导 `--design-info: #3f5878`（底 `#eef2f6`）渲染 `4px` 微方角档案批注签（`.ft-status-slip`，不带 `⚠ / ↳` 符号雨），边框由 `color-mix(in srgb, currentColor 24%, transparent)` 生成。

### 典籍刊头、书刊底线 Tab 与衬线混排

- **真实学科路径与统一松烟墨 KPI 刊头（`.ft-atlas-masthead`）**：主标题上方使用平实中文学科面包屑 + `Georgia` 标准号（`.ft-atlas-breadcrumb`）；主标题（`22px–30px`）与卡片标题（`17px–18px`）采用 `'Noto Serif SC', 'Source Han Serif SC', 'Songti SC', serif`（`600` 字重）。顶栏统计指标数字**统一使用松烟深墨 `#263b3a` + `Georgia tabular-nums`**，指标间以 `1px solid #dddcd2` 细竖线分隔，杜绝彩虹多色数字。
- **书刊底线视图切换与无框图例（`.ft-underline-tabs`）**：弃用 `999px` 满屏圆胶囊切换器，改用带 `1px` 底部分隔线的书刊底线 Tab（激活项 `2px solid #296b68` 青瓷绿下划线 + `#215855` 字色，后附 `Georgia` 计数小字）；右侧四形图例采用无框内联排印。
- **高频控件与正文（`--design-font-sans`）**：检索框、树卡片属性行、表格文本列与说明正文使用 `12px–14px` `'PingFang SC'` 无衬线。

### 四形正交双编码与结构化档案核验契约

- **四形正交本体语义双编码（跨 `3:1` 对比度 + 灰度/高对比 100% 正交可辨）**：严禁两类语义共用同一种几何形状——**实体（`entity`）**为 `8×8px` `#4d8d87` 青绿**实心圆**、**关系（`relation`）**为 `7×7px` `#bd865b` 古铜 `45°` **实心菱形**、**数据属性（`attribute`）**为 `8×8px` `#8588aa` 灰紫 `2px` 圆角**实心方块**、**指标参数（`metric`）**为 `9×9px` `#8a9264` 苔绿 `2px` 描边**空心圆环**。
- **跨界端口句柄与可折叠结构树卡片**：`.ft-tree-card`（`12px` 圆角，选中态 `2px solid #b18a51` + 暖铜柔和阴影）根节点不设 `overflow: hidden`，使左右 `10×10px` 关系端口句柄（`.ft-port`）精准跨在边界中线上（`-5px`）；折叠计数徽标采用 `4px` 微方签。
- **档案级文献溯源与三列对齐字段核验表（`.ft-evidence-card` + `.ft-spec-ledger`）**：
  - **去假聊天气泡**：顶部采用条款定位顶栏（`.ft-dossier-meta`，左列标准条款页码如 `GB/T 16923-2008 · §4.2, p.7`，右列平实置信度读数）。
  - **纯纸本透明底引注**：原文摘录 `<blockquote class="ft-evidence-quote" cite="...">` 采用透明纸底 + `1.5px solid #b57750` 细暖铜左竖线（不套豆绿底盒，不加装饰性双重『』括号），下附 `<footer>原文出处：<cite>...</cite></footer>`。
  - **三列对齐字段核验表（替代散乱胶囊标签云）**：抽取出的属性与指标排入上下细线闭合的三列对齐核验表（`.ft-spec-ledger`：`本体属性 / 指标` 附四形微标 | 右对齐 `抽取结果` | 右对齐深红铜 `上位值域`）。

## 交互与动效品味

- **沉静纸面反馈（零弹跳、零位移炫技）**：按钮与书刊底线 Tab 仅做 `160ms` 颜色与边框过渡，不做贴纸位移。
- **画布拖拽隔离与上下文保持**：图谱画布内的卡片折叠按钮标记 `.nodrag`；切换筛选、折叠节点或复核条目时保留画布位置与焦点。

## 响应式与可访问性

- **断点与防溢出**：所有输入框与卡片强制 `box-sizing: border-box`；`<=1150px` 双列折行；`<=720px` 单列堆叠且移动端输入框守住 `16px` 字号防缩放。
- **原生语义与暖铜焦点环**：底线 Tab 支持 `role="tablist"` + `aria-selected`（或 `aria-pressed`），树卡片折叠用 `button[aria-expanded]`；聚焦展示 `3px solid rgba(181, 119, 80, 0.45)` 暖铜焦点环；支持 `prefers-reduced-motion` 与 `forced-colors` 四形几何降级。

## 验收清单

- **原色纸本调性与去 AI 刊头**：核对背景为 `#f4f1ea` / `#fffcf6` 且保留 `17/15/12/9/4px` 温润圆角层级；顶栏使用真实中文学科面包屑（无全大写英文假眉标），统计大数统一为松烟深墨 `#263b3a` 细竖线分隔（无彩虹三色数字）。
- **书刊底线 Tab 与克制方签**：视图切换为青瓷底线 Tab（无满屏 `999px` 圆胶囊），表格已归档行平实留白，仅待复核/冲突/推导行带 `4px` 方签且无 `✓/⚠/↳` 符号堆砌。
- **档案引注与三列对齐核验表**：核验面板无假聊天气泡、无豆绿底『』块、无散乱胶囊标签云，具备条款定位栏、纯纸本左铜线引注与三列对齐字段核验表。
