---
version: "alpha"
name: "Scholarly Atlas Archival"
description: "Warm oatmeal archival paper design system for ontology trees, multi-branch lineage graphs, and clause-by-clause literature verification."
colors:
  primary: "#263b3a"
  secondary: "#5c6b66"
  copper-ink: "#965c39"
  attribute-ink: "#5e6287"
  paper: "#f4f1ea"
  surface: "#fffcf6"
  stage: "#fffdf7"
  table-head: "#f5f3ec"
  input-bg: "#f7f6ef"
  copper-tint: "#f5ece0"
  accent: "#296b68"
  accent-strong: "#215855"
  accent-soft: "#e9f0e9"
  on-accent: "#ffffff"
  hover: "#edf3ed"
  selected: "#e4eee7"
  copper-rule: "#b57750"
  selected-copper: "#b18a51"
  divider: "#dddcd2"
  marker-entity: "#4d8d87"
  marker-relation: "#bd865b"
  marker-attribute: "#8588aa"
  marker-metric: "#8a9264"
  success: "#25634d"
  success-bg: "#edf5f0"
  warning: "#8f5b14"
  warning-bg: "#fcf6ea"
  error: "#a64438"
  error-bg: "#fdf3f1"
  info: "#3f5878"
  info-bg: "#eef2f6"
typography:
  headline-lg:
    fontFamily: "'Noto Serif SC', 'Source Han Serif SC', 'Songti SC', 'STSong', serif"
    fontSize: "24px"
    fontWeight: 600
    lineHeight: "32px"
    letterSpacing: "0px"
  headline-md:
    fontFamily: "'Noto Serif SC', 'Source Han Serif SC', 'Songti SC', 'STSong', serif"
    fontSize: "18px"
    fontWeight: 600
    lineHeight: "26px"
    letterSpacing: "0px"
  body-md:
    fontFamily: "'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: "22px"
    letterSpacing: "0px"
  numeral-md:
    fontFamily: "'Inter', -apple-system, BlinkMacSystemFont, 'SF Pro Text', 'PingFang SC', system-ui, sans-serif"
    fontSize: "13px"
    fontWeight: 600
    lineHeight: "20px"
    letterSpacing: "0px"
    fontFeature: "'lnum' 1, 'tnum' 1"
  label-sm:
    fontFamily: "'Inter', -apple-system, BlinkMacSystemFont, 'SF Pro Text', 'PingFang SC', system-ui, sans-serif"
    fontSize: "11.5px"
    fontWeight: 500
    lineHeight: "18px"
    letterSpacing: "0px"
    fontFeature: "'lnum' 1, 'tnum' 1"
  code-sm:
    fontFamily: "SFMono-Regular, 'Cascadia Code', Consolas, monospace"
    fontSize: "12px"
    fontWeight: 400
    lineHeight: "20px"
rounded:
  xs: "4px"
  sm: "9px"
  md: "12px"
  lg: "15px"
  xl: "17px"
  full: "9999px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "24px"
  xl: "32px"
  gutter: "18px"
motion:
  state-change:
    duration: "160ms"
    delay: "0ms"
    timingFunction: "ease-out"
  surface-enter:
    duration: "180ms"
    delay: "0ms"
    timingFunction: "ease-out"
  surface-exit:
    duration: "140ms"
    delay: "0ms"
    timingFunction: "ease-in"
components:
  archival-page:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.primary}"
    typography: "{typography.body-md}"
    padding: "24px"
  dossier-panel:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.secondary}"
    rounded: "{rounded.lg}"
    padding: "20px"
  graph-stage:
    backgroundColor: "{colors.stage}"
    textColor: "{colors.attribute-ink}"
    rounded: "{rounded.xl}"
    padding: "20px"
  table-header:
    backgroundColor: "{colors.table-head}"
    textColor: "{colors.secondary}"
    typography: "{typography.label-sm}"
    padding: "10px"
  input-field:
    backgroundColor: "{colors.input-bg}"
    textColor: "{colors.primary}"
    rounded: "{rounded.sm}"
    padding: "10px"
  select-menu:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.primary}"
    rounded: "{rounded.sm}"
    padding: "4px"
  icon-button:
    backgroundColor: "{colors.hover}"
    textColor: "{colors.secondary}"
    rounded: "{rounded.sm}"
    size: "30px"
  source-tag-standard:
    backgroundColor: "{colors.copper-tint}"
    textColor: "{colors.copper-ink}"
    typography: "{typography.label-sm}"
    rounded: "{rounded.xs}"
    padding: "4px"
  tree-header:
    backgroundColor: "{colors.accent-soft}"
    textColor: "{colors.accent-strong}"
    rounded: "{rounded.md}"
    padding: "10px"
  button-primary:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.on-accent}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: "12px"
    height: "36px"
  button-primary-hover:
    backgroundColor: "{colors.accent-strong}"
    textColor: "{colors.on-accent}"
    rounded: "{rounded.sm}"
  row-hover:
    backgroundColor: "{colors.hover}"
    textColor: "{colors.primary}"
  row-selected:
    backgroundColor: "{colors.selected}"
    textColor: "{colors.primary}"
  status-verified:
    backgroundColor: "{colors.success-bg}"
    textColor: "{colors.success}"
    rounded: "{rounded.xs}"
    padding: "4px"
  status-review:
    backgroundColor: "{colors.warning-bg}"
    textColor: "{colors.warning}"
    rounded: "{rounded.xs}"
    padding: "4px"
  status-conflict:
    backgroundColor: "{colors.error-bg}"
    textColor: "{colors.error}"
    rounded: "{rounded.xs}"
    padding: "4px"
  status-inferred:
    backgroundColor: "{colors.info-bg}"
    textColor: "{colors.info}"
    rounded: "{rounded.xs}"
    padding: "4px"
  citation-left-rule:
    backgroundColor: "{colors.copper-rule}"
    width: "2px"
  selected-copper-frame:
    backgroundColor: "{colors.selected-copper}"
    height: "2px"
  stone-divider:
    backgroundColor: "{colors.divider}"
    height: "1px"
  marker-entity-dot:
    backgroundColor: "{colors.marker-entity}"
    size: "8px"
  marker-relation-diamond:
    backgroundColor: "{colors.marker-relation}"
    size: "7px"
  marker-attribute-square:
    backgroundColor: "{colors.marker-attribute}"
    size: "8px"
  marker-metric-ring:
    backgroundColor: "{colors.marker-metric}"
    size: "9px"
---
<!-- frontend-taste:v1 -->
# Scholarly Atlas Archival · 温润博物图谱与文献溯源主题

## Overview
面向长时沉静慢读、知识图谱、本体继承树、多分支谱系血缘以及标准/文献逐条引注核验的纸本视觉系统（`--theme atlas`），视觉参照物为**自然科学博物馆藏品档案卡与精装学术专著附图**。当任务转向多轮参数寻优筛选时让位给 `spatial-studio`，转向高管投屏定量大榜时让位给 `cupertino-tonal`。

## Colors
以温润低眩光的纸本与矿物色建立层次：
- **Oatmeal Paper (`#f4f1ea`) & Ivory Dossier (`#fffcf6`)**：主画布与档案面板底色，配 `#263b3a` 松烟深墨正文（`10.52:1` AAA）与 `#5c6b66` 校准暗青灰次级字（`4.96:1` AA）。
- **Celadon Mineral (`#296b68`) & Oxidized Copper (`#965c39` / `#b18a51`)**：青瓷绿用于主确认按钮、书刊底线激活 Tab、下拉选中浅底（`#e9f0e9`）配右侧 `1.5px` 细线勾标及多支汇合谱系边；深红铜用于标准编号、公差值域、透明纸底 `1.5px` 左引注线与选中节点 `2px` 边框。
- **静音状态纪律**：常规已归档行保持平实次级墨字留白，仅待复核、冲突或推导项渲染 `4px` 档案微方签。

## Typography
执行**衬线标题 × 无衬线等高数字分治**：
- 刊头主标题与概念/文献标题采用 `Noto Serif SC`（`600`）建立典籍阅读质感，引注与慢读正文行宽 `<=65ch`。
- 一切 KPI 统计、标准编号、页码、段落角标（`¶N`）、公差区间与表格数值统一使用现代无衬线等高数字（`lining-nums tabular-nums` / `fontFeature: "'lnum' 1, 'tnum' 1"`），不使用 `Georgia` 等高低错落的旧式数字；物理单位降为 `400` 轻字重退后。

## Layout
顶栏采用中文学科面包屑刊头配右侧松烟墨竖线指标带；视图切换使用书刊底线 Tab（`.ft-underline-tabs`）配无框内联图例：
- **禁用原生 `<select>`，改用正下方紧凑浮层（`.ft-atlas-select`）**：工具栏与顶栏选择器通过 Portal 锚定在触发框**正下方 `+4~6px`** 处（`min-width: 100%` 并做视口右/底边缘防溢出），面板内边距 `4px`、选项紧凑行高 `28–32px`（`padding: 6px 10px`），选中态以青瓷浅底（`#e9f0e9`）配右侧 `1.5px` 矢量勾标，杜绝系统原生亮蓝弹窗叠盖上方主标题。
- **`30×30px` 无框工具图标与窄分屏视口内停靠抽屉**：分栏开关、缩放适配、设置与关闭按钮统一使用 `30×30px` 无框矢量图标（`.ft-atlas-icon-btn`，`1.5px` 描边、`currentColor`、悬停微底，禁用裸文本 `×` / `✕`）。在 **`761px–1180px`** 中窄分屏视口下，右侧辅助检查器/画板**不得纵向堆叠掉出折叠线外**（防止顶栏开关点击后视口内无变化形同死按钮），必须切换为**视口内右侧停靠浮动抽屉（`.ft-atlas-dock-drawer`）**配柔和抽屉影、遮罩与矢量关闭钮；`<=720px` 折为单列且输入框守住 `16px`。
- **原文慢读流与次级轨迹收敛**：PDF/档案慢读抽屉（`.ft-atlas-reader`）对同一物理页（`第 N 页`）仅在换页处渲染一次轻量细线分隔条（`.ft-atlas-page-break`，禁每段重复贴页码徽标），段落号（`¶N` / `¶N–M`）退居浅色页边角标（`.ft-atlas-para-num`）；同页连续短碎块自动聚合为紧凑结构化表卡（`.ft-atlas-frag-table`）并保留单元格原段锚点与命中高亮。跨范围建议看板与多步检索轨迹（`.ft-atlas-trace`）在正文可读后**默认以单行 `.ft-atlas-drawer` 收起**，不与 `65ch` 主阅读流争抢注意力。

## Elevation & Depth
依靠宣纸色阶与 `1px solid #dddcd2` 暖石细线分层，静态面板、按钮、折叠卷宗（`.ft-atlas-drawer`）、考据方签、对照落差条与演进轴默认零阴影；仅图谱节点卡、`.ft-atlas-select__menu` 正下方浮层与 `761px–1180px` 视口内停靠抽屉（`.ft-atlas-dock-drawer`）保留轻量定向纸本浮影（选中节点配 `2px solid #b18a51` 暖铜框）。原文摘录采用透明纸底配暖铜左竖线，折叠页头以左侧 `2px` `#b57750` 装订微线呼应纸本装帧。

## Shapes
纸本圆角按层级递减：微点阵图谱舞台 `17px` → 档案面板 `15px` → 本体树卡片、表格外框与独立卷宗抽屉 `12px` → 按钮、输入框、紧凑浮层下拉面板（`.ft-atlas-select__menu`）、对照条与演进轴节点 `9px` → 档案状态、自然来源签、考据书签方签与 `《文献标题》` 文献芯片（`.ft-atlas-doc-chip`）`4px`（严禁 `999px` 药丸胶囊）。本体微标采用**四形正交双编码**：实体实心圆、关系 `45°` 菱形、属性圆角方、指标 `2px` 空心圆环。

## Motion & Micro-interaction
按钮、`.ft-atlas-icon-btn`、下拉选项与书刊底线 Tab 仅做 `160ms` 颜色与边框过渡，不做悬浮位移；画布折叠按钮标记 `.nodrag` 并保持视口位置不变；支持 `3px` 暖铜焦点环、`prefers-reduced-motion` 与 `forced-colors` 四形几何回退。

## Voice & Content Strategy
- **先立支撑结论，再摆完整句摘录**：`evidence-card` 标题下方先渲染一行平实**支撑结论（`.ft-evidence-claim`）**，点明该文献在证明正文哪一句论断（外文引文亦可一眼看懂用途）；原文摘录须向前后补齐至**完整句界**，拒绝半截残句。
- **读者可懂的自然语义与芯片书名化**：来源标签仅使用读者可懂的自然词（`本地文献` / `原文实证` / `页码定位` / `公开标准`），检索轨迹按语义合并同类动作并将文献芯片映射为可读 `《文献标题》`（`.ft-atlas-doc-chip`）；严禁向界面裸露内部流水线术语、文件/数据库哈希 ID 或 `exit 0` 等命令退出码。操作文案采用馆藏动作（“确认入库 / 退回修订 / 驳回”）。

## Components
- **本体树画布、紧凑下拉与停靠抽屉**（参考实现：`components/tree-card/`）— 四形正交 `.ft-marker`、跨界 `.ft-port`、多支汇合 `.ft-edge-converge`、书刊底线 Tab、正下方紧凑浮层下拉（`.ft-atlas-select`）、`30×30px` 无框矢量工具图标（`.ft-atlas-icon-btn`）与 `761px–1180px` 视口内右停靠抽屉（`.ft-atlas-dock-drawer`）。
- **文献溯源档案、慢读流与考据原语**（参考实现：`components/evidence-card/`）— 在学科刊头、自然来源签、**支撑结论（`.ft-evidence-claim`）**、完整句左铜线 `<blockquote cite>` 与三列核验表基础上，配套原文慢读流（`.ft-atlas-reader`：换页细线 `.ft-atlas-page-break`、页边段号 `.ft-atlas-para-num`、碎片重组表 `.ft-atlas-frag-table`）、默认单行收起的次级卷宗/检索轨迹抽屉（`.ft-atlas-drawer` + `.ft-atlas-trace` + `《文献标题》` `.ft-atlas-doc-chip`）、三态书签方签（`.ft-atlas-pill`）、Booktabs 落差条（`.ft-atlas-ab`）与演进轴（`.ft-atlas-timeline`）。

## Do's and Don'ts
- Do 保持 `#f4f1ea / #fffcf6` 纸本层次、中文 `Noto Serif SC` 标题与全量无衬线 `lining-nums tabular-nums` 数字；工具栏用 `.ft-atlas-select` 正下方紧凑浮层与 `30×30px` 无框矢量图标，并在 `761px–1180px` 中窄屏将右侧检查器切为视口内右停靠抽屉。
- Do 在 `evidence-card` 先立一行支撑结论再摆完整句摘录，慢读抽屉换页一次渲染页眉并重组同页碎片表格，次级引导与检索轨迹默认单行收起且芯片书名化为 `《文献标题》`。
- Don't 在顶栏/工具栏使用原生 `<select>` 或裸文本 `×`/`✕` 关闭钮，不让右侧画板在窄分屏掉出折叠线形成死按钮。
- Don't 在同页每段重复贴页码徽标、截取半截残句，或向界面裸露内部流水线词、哈希编码、`exit 0`、全大写假眉标、满屏 `999px` 胶囊及旧式高低数字。
