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
- **Celadon Mineral (`#296b68`) & Oxidized Copper (`#965c39` / `#b18a51`)**：青瓷绿用于主确认按钮、书刊底线激活 Tab 与多支汇合谱系边；深红铜用于标准编号、公差值域、透明纸底 `1.5px` 左引注线与选中节点 `2px` 边框。
- **静音状态纪律**：常规已归档行保持平实次级墨字留白，仅待复核、冲突或推导项渲染 `4px` 档案微方签。

## Typography

执行**衬线标题 × 无衬线等高数字分治**：
- 刊头主标题与概念/文献标题采用 `Noto Serif SC`（`600`）建立典籍阅读质感，引注与说明行宽 `<=65ch`。
- 一切 KPI 统计、标准编号、公差区间与表格数值统一使用现代无衬线等高数字（`lining-nums tabular-nums` / `fontFeature: "'lnum' 1, 'tnum' 1"`），不使用 `Georgia` 等高低错落的旧式数字；物理单位降为 `400` 轻字重退后。

## Layout

顶栏采用真实中文学科面包屑刊头配右侧松烟墨竖线分隔指标带；视图切换使用书刊底线 Tab（`.ft-underline-tabs`）配无框内联图例；主工作区按图谱舞台与文献核验档案分栏（`<=720px` 折为单列且输入框守住 `16px`）。抽取字段排入上下细线闭合的三列对齐核验表（`.ft-spec-ledger`），空值标 `—`。当 `.ft-atlas-drawer` 紧接 `.ft-evidence-card` 或 `.ft-table-wrap` 时自动无缝拼合底部圆角；跨源落差条（`.ft-atlas-ab`）与标准演进轴（`.ft-atlas-timeline`）以单列纵向节奏嵌入卷宗内页或台账下方。

## Elevation & Depth

依靠宣纸色阶与 `1px solid #dddcd2` 暖石细线分层，面板、按钮、折叠卷宗（`.ft-atlas-drawer`）、考据方签（`.ft-atlas-pill`）、对照落差条（`.ft-atlas-ab`）与演进轴卡片（`.ft-atlas-timeline__step`）默认均零阴影；仅图谱节点卡保留极轻纸张浮影（选中态配 `2px solid #b18a51` 暖铜框）。原文摘录采用纯透明纸底配暖铜左竖线，折叠页头以左侧 `2px` `#b57750` 装订微线呼应纸本装帧。

## Shapes

纸本圆角按层级递减：微点阵图谱舞台 `17px` → 档案面板 `15px` → 本体树卡片、表格外框与独立卷宗抽屉 `12px` → 按钮、输入框、对照条卡片与演进轴节点卡 `9px` → 档案状态、考据书签方签与来源方签 `4px`（严禁 `999px` 药丸胶囊）。本体微标采用**四形正交双编码**：实体实心圆、关系 `45°` 菱形、属性圆角方、指标 `2px` 空心圆环。

## Motion & Micro-interaction

按钮与书刊底线 Tab 仅做 `160ms` 颜色与边框过渡，不做悬浮位移；画布折叠按钮标记 `.nodrag` 并保持视口位置不变；支持 `3px` 暖铜焦点环、`prefers-reduced-motion` 与 `forced-colors` 四形几何回退。

## Voice & Content Strategy

- **语气**：审慎、考据、克制的学术档案口吻，区分公开标准/文献源与内部实验台账源。
- **操作文案**：采用明确馆藏动作（“确认入库 / 退回修订 / 驳回”），不用互联网营销话术。

## Components

- **四形正交本体树卡片**（参考实现：`components/tree-card/`）— 四形正交 `.ft-marker`、不裁切跨界 `.ft-port` 端口、多支汇合谱系边 `.ft-edge-converge` 与书刊底线 Tab。
- **文献溯源档案与四项考据原语**（参考实现：`components/evidence-card/`）— 在学科路径刊头、来源方签、透明底左铜线 `<blockquote cite>` 与三列核验表基础上，配套连体卷宗折叠页（`.ft-atlas-drawer`）、三态考据书签方签（`.ft-atlas-pill`）、纯 CSS Booktabs 对照落差条（`.ft-atlas-ab`）与标准修订演进轴（`.ft-atlas-timeline`）。

## Do's and Don'ts

- Do 保持 `#f4f1ea / #fffcf6` 纸本层次、中文 `Noto Serif SC` 标题与全量无衬线 `lining-nums tabular-nums` 数字。
- Do 使用四形正交微标（指标为空心圆环）区分节点语义，常规表格行零胶囊底色。
- Don't 使用全大写英文假眉标、彩虹三色统计大字、满屏 `999px` 药丸胶囊或旧式高低衬线数字。
