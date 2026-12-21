---
version: "alpha"
name: "Cupertino Tonal Briefing"
description: "Refined silver-white engineering design system with 1px optical borders, 5% obsidian charcoal anchors, and pinned-baseline quantitative leaderboards."
colors:
  primary: "#1d1d1f"
  secondary: "#525e6f"
  disabled: "#64748b"
  canvas: "#f4f6f9"
  surface: "#ffffff"
  subtle: "#f8fafc"
  baseline-row: "#f5f7fb"
  recessed: "#eef1f6"
  recessed-hover: "#e2e7ef"
  hover: "#f1f5f9"
  selected: "#eff6ff"
  accent: "#0071e3"
  accent-hover: "#005bb5"
  accent-soft-ink: "#0051a8"
  on-accent: "#ffffff"
  charcoal: "#18181b"
  on-charcoal: "#e4e4e7"
  on-charcoal-muted: "#a1a1aa"
  terminal-ok: "#34d399"
  terminal-info: "#60a5fa"
  divider: "#ebeef3"
  card-ring: "rgba(15, 23, 42, 0.08)"
  success: "#047857"
  success-bg: "#ecfdf5"
  warning: "#92400e"
  warning-bg: "#fff5e5"
  error: "#b91c1c"
  error-bg: "#ffefee"
typography:
  headline-lg:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Inter', 'PingFang SC', system-ui, sans-serif"
    fontSize: "24px"
    fontWeight: 600
    lineHeight: "32px"
    letterSpacing: "-0.02em"
  kpi-xl:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Inter', 'PingFang SC', system-ui, sans-serif"
    fontSize: "28px"
    fontWeight: 600
    lineHeight: "34px"
    letterSpacing: "-0.02em"
    fontFeature: "'lnum' 1, 'tnum' 1"
  headline-md:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Inter', 'PingFang SC', system-ui, sans-serif"
    fontSize: "17px"
    fontWeight: 600
    lineHeight: "24px"
    letterSpacing: "0px"
  body-md:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Inter', 'PingFang SC', system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: "22px"
    letterSpacing: "0px"
  numeral-md:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Inter', 'PingFang SC', system-ui, sans-serif"
    fontSize: "13px"
    fontWeight: 500
    lineHeight: "20px"
    letterSpacing: "0px"
    fontFeature: "'lnum' 1, 'tnum' 1"
  label-sm:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Inter', 'PingFang SC', system-ui, sans-serif"
    fontSize: "12px"
    fontWeight: 500
    lineHeight: "18px"
    letterSpacing: "0px"
  code-sm:
    fontFamily: "'SF Mono', SFMono-Regular, ui-monospace, 'JetBrains Mono', Menlo, Consolas, monospace"
    fontSize: "12px"
    fontWeight: 500
    lineHeight: "19px"
rounded:
  xs: "5px"
  thumb: "6px"
  sm: "8px"
  md: "9px"
  lg: "12px"
  full: "9999px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "24px"
  xl: "32px"
  gutter: "16px"
motion:
  state-change:
    duration: "140ms"
    delay: "0ms"
    timingFunction: "cubic-bezier(0.23, 1, 0.32, 1)"
  surface-enter:
    duration: "200ms"
    delay: "0ms"
    timingFunction: "cubic-bezier(0.32, 0.72, 0, 1)"
  surface-exit:
    duration: "140ms"
    delay: "0ms"
    timingFunction: "ease-in"
components:
  app-canvas:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
    typography: "{typography.body-md}"
    padding: "16px"
  panel-card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.secondary}"
    rounded: "{rounded.lg}"
    padding: "20px"
  recessed-well:
    backgroundColor: "{colors.subtle}"
    textColor: "{colors.primary}"
    rounded: "{rounded.md}"
    padding: "16px"
  baseline-table-row:
    backgroundColor: "{colors.baseline-row}"
    textColor: "{colors.secondary}"
    typography: "{typography.numeral-md}"
    padding: "10px"
  table-empty-cell:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.disabled}"
    typography: "{typography.numeral-md}"
    padding: "10px"
  segmented-track:
    backgroundColor: "{colors.recessed}"
    textColor: "{colors.primary}"
    rounded: "{rounded.sm}"
    padding: "4px"
  segmented-track-hover:
    backgroundColor: "{colors.recessed-hover}"
    textColor: "{colors.primary}"
    rounded: "{rounded.sm}"
  row-hover:
    backgroundColor: "{colors.hover}"
    textColor: "{colors.primary}"
  nav-selected:
    backgroundColor: "{colors.selected}"
    textColor: "{colors.accent-soft-ink}"
    rounded: "{rounded.sm}"
    padding: "8px"
  button-primary:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.on-accent}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: "12px"
    height: "36px"
  button-primary-hover:
    backgroundColor: "{colors.accent-hover}"
    textColor: "{colors.on-accent}"
    rounded: "{rounded.sm}"
  charcoal-terminal:
    backgroundColor: "{colors.charcoal}"
    textColor: "{colors.on-charcoal}"
    typography: "{typography.code-sm}"
    rounded: "{rounded.md}"
    padding: "12px"
  charcoal-header:
    backgroundColor: "{colors.charcoal}"
    textColor: "{colors.on-charcoal-muted}"
    typography: "{typography.code-sm}"
  charcoal-status-ok:
    backgroundColor: "{colors.charcoal}"
    textColor: "{colors.terminal-ok}"
    typography: "{typography.code-sm}"
  charcoal-status-info:
    backgroundColor: "{colors.charcoal}"
    textColor: "{colors.terminal-info}"
    typography: "{typography.code-sm}"
  status-gain:
    backgroundColor: "{colors.success-bg}"
    textColor: "{colors.success}"
    rounded: "{rounded.xs}"
    padding: "4px"
  status-review:
    backgroundColor: "{colors.warning-bg}"
    textColor: "{colors.warning}"
    rounded: "{rounded.xs}"
    padding: "4px"
  status-failed:
    backgroundColor: "{colors.error-bg}"
    textColor: "{colors.error}"
    rounded: "{rounded.xs}"
    padding: "4px"
  divider-rule:
    backgroundColor: "{colors.divider}"
    height: "1px"
  optical-card-ring:
    backgroundColor: "{colors.card-ring}"
    height: "1px"
---
<!-- frontend-taste:v1 -->
# Cupertino Tonal Briefing · 精修银白汇报与定量大榜主题

## Overview

面向 FDE 交付阶段汇报、高管评审投屏、分步定盘对比看板与消融实验定量大榜的冷静工程视觉系统（`--theme clean`），视觉参照物为**苹果精密仪器校准面板与高对比度现代技术简报**。当工作流转向高频自然语言提约束与多轮候选筛选时让位给 `spatial-studio`，转向知识图谱与长文献溯源时让位给 `scholarly-atlas`。

## Colors

执行 **90 / 5 / 5 白底压舱配比**：
- **Architectural Silver (`#f4f6f9`) & Crisp Stage (`#ffffff`)**：占约 90% 画面，次级钢灰字 `#525e6f` 在所有浅底上保持 `>=6.08:1` AA+ 对比度。
- **Obsidian Charcoal (`#18181b`)**：严格控制在 `<=5%` 面积，用作阶段胶囊、激活分段滑块或边缘遥测终端小窗，为大片白底提供重力锚点。
- **Action Blue (`#0071e3`)**：全视口仅限 1 处实心主 CTA 与开启态拨杆，避免多按钮抢焦。

## Typography

全局字重以 `600` 封顶（仅用 `400 / 500 / 600`）。`-0.02em` 紧凑字距仅用于 `>=18px` 标题与 KPI 大数；正文（`<=65ch`）与定量表格保持 `letter-spacing: 0px`、全面开启无衬线等高数字（`lining-nums tabular-nums` / `fontFeature: "'lnum' 1, 'tnum' 1"`），物理单位降为 `400` 轻字重退后。

## Layout

宽屏采用侧栏或顶栏 + 主白卡工作区 + `312px` 浅槽检视面板布局，窄屏自动流式单列折行（`<=768px` 输入框升至 `16px` 防缩放）。对比台账固定置顶 `#f5f7fb` 基线参照行（`.ft-tonal-baseline-row`），数值列右对齐配微增量角标，未变动或空值标静音 `—`。紧跟白卡下方的 `.ft-tonal-drawer` 以 `:has(+ .ft-tonal-drawer)` 自动收平上卡底角无缝衔接；`.ft-tonal-ab` 采用纯 CSS 上标题 + 下 `6px` 轨道行排布，`.ft-tonal-timeline` 以 `1px` `#dfe4ec` 垂直基准线串联里程碑节点。

## Elevation & Depth

纯白卡片统一配 `1px solid rgba(15, 23, 42, 0.075)` 光学微描边与贴地微影（`0 1px 3px rgba(15, 23, 42, 0.04)`），防止会议室投屏泛白糊成一片；内嵌浅槽（`#f8fafc`）零阴影，并通过 `[data-surface]` 上下文级联自动翻转内部输入框底色（白卡上 `#f8fafc`，浅槽内 `#ffffff`）。折叠证据抽屉展开体 `.ft-tonal-drawer__body`、三态认知微签 `.ft-tonal-pill` 与演进轴节点 `.ft-tonal-timeline__step` 均坚持零阴影纯面层表达。

## Shapes

采用干练的工程同心递减圆角：主面板 `12px` → KPI 卡/炭黑终端/内槽/独立抽屉 `[data-standalone="true"]` `9px` → 按钮/输入框/分段外轨/演进轴节点 `8px` → 分段内滑块/对比条轨道 `6px` → 代码、三态认知微签（左脊 `2.5px`）与状态微签 `5px`。

## Motion & Micro-interaction

按钮按压采用 `scale(0.985)` `140ms` 阻尼反馈，拨杆与命令浮层采用 `200ms` 减速曲线；所有 `:hover` 包裹在 `@media (hover: hover) and (pointer: fine)` 内，支持 `:focus-visible` `2px solid #0071e3` 焦点环、`prefers-reduced-motion` 与 `forced-colors` 物理边框回退。

## Voice & Content Strategy

- **语气**：冷静、笃定、重证据的驻场工程汇报口吻，用实测数字与基线差值说话。
- **操作文案**：按钮使用“动词 + 交付对象”（如“导出评审快照”），禁用感叹号与空洞口号。
- **图表保真**：独立趋势与 `y = x` 校准散点图统一使用 `ResizeObserver` + `devicePixelRatio` 的 `1:1` `<canvas>` 绘制，严禁对带圆点或文字的 `<svg>` 使用 `preserveAspectRatio="none"`。

## Components

- **精修白卡与汇报台账套件**（参考实现：`components/tonal-panel/`）— 覆盖 `1px` 光学微描边白卡、`[data-surface]` 变量级联、KPI 淡彩 SVG 图标座 + 等比 Sparkline + `4px` 进度轨、`5%` `#18181b` 炭黑遥测终端窗与置顶基线对比表。
- **精密校准折叠硬证据抽屉**（`.ft-tonal-drawer`）— 无缝附着主卡下方或 `data-standalone="true"` 独立放置，`#f8fafc` 槽头配 `SF Mono` 等宽规格签与 `[open]` 状态指示符，展开 `#ffffff` 零阴影证据明细。
- **三态光学左脊认知微签**（`.ft-tonal-pill[data-state="fact|assumption|unknown"]`）— `5px` 圆角、`1px` 细边加 `2.5px` 校准色脊，区分实测事实、前置假设与待测盲区。
- **纯 CSS A/B 基线收益对比条**（`.ft-tonal-ab`）— 零 JS 与零内联样式，支持 `--ab-pct` 与 `[data-pct]` 属性档位驱动 `6px` 轨道填充，胜出行配 `#0071e3` 光学细边与增益微签。
- **交付里程碑与消融定盘演进轴**（`.ft-tonal-timeline`）— `1px` `#dfe4ec` 垂直光学基准线与 `9px` 三态校准圆点（`kill` / `pivot` / `lock`），结构化沉淀剪枝、重标定与定盘决策。

## Do's and Don'ts

- Do 白卡配齐 `1px` 光学微描边与贴地微影，`#18181b` 炭黑锚点控制在 `<=5%`，实心 `#0071e3` 主按钮不超过 1 处。
- Do 定量表固定置顶基线行、右对齐无衬线等高数字与 `400` 轻字单位。
- Don't 对含圆点或坐标刻度的 `<svg>` 设置 `preserveAspectRatio="none"` 导致图表横向拉扁。
- Don't 使用 `700/800` 粗黑字重、大面积暗黑底或彩虹胶囊雨。
