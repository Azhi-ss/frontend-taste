---
version: "alpha"
name: "Cupertino Tonal Briefing"
description: "Refined silver-white engineering design system with 1px optical stage borders, borderless #f1f4f8 recessed wells, 5% #18181b charcoal UI anchors separated from #0071e3 data signals, frameless single-channel optical beacons, strict 5-step typography capped at 600, and >=5.37:1 AA+ contrast."
colors:
  primary: "#1d1d1f"
  secondary: "#475467"
  disabled: "#586577"
  canvas: "#f4f6f9"
  surface: "#ffffff"
  subtle: "#f1f4f8"
  baseline-row: "#f5f7fb"
  recessed: "#e6ebf2"
  recessed-hover: "#dce3ed"
  hover: "#f3f6fb"
  selected: "#eef4fd"
  accent: "#0071e3"
  accent-hover: "#005bb5"
  accent-soft-ink: "#0051a8"
  on-accent: "#ffffff"
  charcoal: "#18181b"
  on-charcoal: "#e4e4e7"
  on-charcoal-muted: "#a1a1aa"
  terminal-ok: "#34d399"
  terminal-info: "#60a5fa"
  divider: "#e3e8f0"
  card-ring: "rgba(15, 23, 42, 0.095)"
  beacon-fact: "#047857"
  beacon-assume: "#92400e"
  error: "#b91c1c"
typography:
  headline-lg:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Inter', 'PingFang SC', system-ui, sans-serif"
    fontSize: "22px"
    fontWeight: 600
    lineHeight: "28px"
    letterSpacing: "0px"
  kpi-xl:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Inter', 'PingFang SC', system-ui, sans-serif"
    fontSize: "22px"
    fontWeight: 600
    lineHeight: "28px"
    letterSpacing: "-0.02em"
    fontFeature: "'lnum' 1, 'tnum' 1"
  headline-md:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Inter', 'PingFang SC', system-ui, sans-serif"
    fontSize: "16px"
    fontWeight: 600
    lineHeight: "22px"
    letterSpacing: "0px"
  body-md:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Inter', 'PingFang SC', system-ui, sans-serif"
    fontSize: "13.5px"
    fontWeight: 400
    lineHeight: "21px"
    letterSpacing: "0px"
  numeral-md:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Inter', 'PingFang SC', system-ui, sans-serif"
    fontSize: "12.5px"
    fontWeight: 500
    lineHeight: "19px"
    letterSpacing: "0px"
    fontFeature: "'lnum' 1, 'tnum' 1"
  label-xs:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Inter', 'PingFang SC', system-ui, sans-serif"
    fontSize: "11px"
    fontWeight: 500
    lineHeight: "16px"
    letterSpacing: "0px"
  code-xs:
    fontFamily: "'SF Mono', SFMono-Regular, ui-monospace, 'JetBrains Mono', Menlo, Consolas, monospace"
    fontSize: "11px"
    fontWeight: 500
    lineHeight: "16px"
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
    padding: "14px"
  recessed-well-muted:
    backgroundColor: "{colors.subtle}"
    textColor: "{colors.disabled}"
    typography: "{typography.label-xs}"
    rounded: "{rounded.md}"
  baseline-table-row:
    backgroundColor: "{colors.baseline-row}"
    textColor: "{colors.secondary}"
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
  segmented-thumb-active:
    backgroundColor: "{colors.charcoal}"
    textColor: "{colors.on-accent}"
    rounded: "{rounded.thumb}"
  row-hover:
    backgroundColor: "{colors.hover}"
    textColor: "{colors.primary}"
  row-selected:
    backgroundColor: "{colors.selected}"
    textColor: "{colors.accent-soft-ink}"
    rounded: "{rounded.sm}"
  button-primary:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.on-accent}"
    rounded: "{rounded.sm}"
    height: "36px"
  button-primary-hover:
    backgroundColor: "{colors.accent-hover}"
    textColor: "{colors.on-accent}"
  charcoal-terminal:
    backgroundColor: "{colors.charcoal}"
    textColor: "{colors.on-charcoal}"
    typography: "{typography.code-xs}"
    rounded: "{rounded.md}"
  charcoal-header:
    backgroundColor: "{colors.charcoal}"
    textColor: "{colors.on-charcoal-muted}"
  charcoal-status-ok:
    backgroundColor: "{colors.charcoal}"
    textColor: "{colors.terminal-ok}"
  charcoal-status-info:
    backgroundColor: "{colors.charcoal}"
    textColor: "{colors.terminal-info}"
  beacon-fact-readout:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.beacon-fact}"
  beacon-assume-readout:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.beacon-assume}"
  beacon-risk-readout:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.error}"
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
面向 FDE 交付阶段汇报、高管评审投屏、工艺参数校准简报与消融实验定量大榜的精密工程视觉系统（`--theme clean`），参照**苹果/博朗精密校准仪器面板与瑞士网格定量简报**。多轮自然语言约束筛选让位给 `spatial-studio`，知识图谱与长文献溯源让位给 `scholarly-atlas`。

## Colors
严格执行 **90 / 5 / 5 白底压舱与控件/信号分离纪律**，守住投影仪安全对比度门禁：
- **Architectural Silver (`#f4f6f9`)、Crisp Stage (`#ffffff`) & Projector Well (`#f1f4f8`)**：占约 90% 画面。内嵌凹槽下沉至 `#f1f4f8`（`L* 96.07`，距白卡 `ΔL* >= 3.9`）；次级钢灰 `#475467` 与辅助灰 `#586577` 在 `#f1f4f8` 凹槽底上分别达到 **`6.97:1`** 与 **`5.37:1`** AA+ 对比度，杜绝小字投屏擦线发虚。
- **Obsidian Charcoal (`#18181b`) —— 控件激活与压舱锚点（`2%–5%` 门禁）**：统一承担顶栏阶段签、分段控件激活滑块（`.ft-tonal-segmented`）、榜首 `#01` 冠军秩块与示波器遥测顶栏。
- **Signal Blue (`#0071e3`) —— 唯一主行动与焦点数据信号**：从常规页签与曲线切换胶囊中剥离，全屏仅限唯一主 CTA / 开启拨杆及当前选中标本行的焦点数据曲线与零抑制标尺填充。
- **无框单通道状态语义**：严禁马卡龙薄荷绿/杏黄/浅红糖果底色胶囊；常规实测与外推文字保持中性墨色（`#1d1d1f` / `#475467`），仅以 `6px` 几何微标区分（`●` `#059669` 实心点为实测事实，`○` `#d97706` `1.5px` 空心环为模型外推），唯独零余量贴红线风险项点亮 `#dc2626` 圆点与 `#b91c1c` 暗红字。

## Typography
执行**严格 5 阶模数字号（`22 / 16 / 13.5 / 12.5 / 11px`）**与 **`600` 全局字重硬熔断**：
- 全局声明 `strong, b, th { font-weight: 600; }`（仅用 `400 / 500 / 600`）消灭 `700` 粗黑泄漏；字号严格锁定 `22 / 16 / 13.5 / 12.5 / 11px` 五档，严禁混入 `20px` 或 `10.5px` 游离字号。
- `-0.02em` 紧凑字距仅限纯 ASCII 数字大数，中文标题与正文保持 `letter-spacing: 0px`（`<=72ch`）。定量读数强制无衬线 `lining-nums tabular-nums`（`fontFeature: "'lnum' 1, 'tnum' 1"`），物理单位降为 `400` 轻字重并留空（统一国际标准 `°C`，禁 `℃`）；不等位小数以等宽数字空格 `\u2007` 对齐小数点，禁伪造末尾 `0`。

## Layout
采用 `#ffffff` 主白卡舞台 + `#f1f4f8` 无框内嵌 KPI/检视槽架构（窄屏单列折行，`<=768px` 输入框 `16px` 防缩放）。多候选对比统一收拢为共享表头高密度对标台账：
- **置顶基线按需挂载（防背靠背重复）**：总榜 `#01` 即为基线时直接标明“基准”，不重复渲染 `BASE` 行；仅在筛选子榜排除基线方案时自动挂载 `#f5f7fb` 置顶参照行（`.ft-tonal-baseline-row`）。
- **整行标本交互与双视图 `20×` 放大**：整行作为可点击/键盘聚焦（`1–5` 快捷键）标本单元，展开明细槽展示加权向量或真实物理温域 `4px` 红线余量尺（外层摘要须与内层最紧子弹尺阈值 1:1 锁定）。局部平台受全量程压缩时并排提供全貌与关键窗 `20×` 放大双画布（精确裁取真实区间防截断伪斜率、标注共线簇并支持点击轮切，右缘直标防碰撞留白 `>=14px`）。

## Elevation & Depth
执行**严格边框预算（Border-Budget Rule）**根除四边框套娃：L1 主舞台白卡配 `1px solid rgba(15, 23, 42, 0.095)` 光学微边与贴地微影；L2 内嵌凹槽（`.ft-tonal-well` / KPI 槽 / 展开明细槽）仅靠 `#f1f4f8` 明度差下沉，**强制 `border: 0; box-shadow: none;`**，并通过 `[data-surface]` 级联将凹槽内子表/控件底色翻回 `#ffffff`。严禁 `border-left: 3px` 蓝左棍提示框与整宽浅黄警告条，章节主副标题采用 `1px` 竖向标尺线（`.ft-tonal-sec-meta`）衔接。

## Shapes
全域严格收敛于同心工程递减圆角枚举 **`{12, 9, 8, 6, 5}px`**：主白卡 `12px` → 无框凹槽/台账外框/炭黑终端/独立抽屉 `9px` → 按钮/输入框/分段外轨/画布内卡 `8px` → 分段炭黑滑块（`8px - 2px = 6px`）/秩号块/对比轨道 `6px` → 炭黑阶段签/代码微签 `5px`（`50%`/`9999px` 仅限 `6px` 几何圆点与拨杆圆轨）。

## Motion & Micro-interaction
分段切换、展开箭头与按钮按压（`scale(0.985)`）统一采用 `140ms–160ms` `cubic-bezier(0.23, 1, 0.32, 1)` 阻尼过渡；`:hover` 包裹于 `@media (hover: hover) and (pointer: fine)`，支持 `:focus-visible` `2px solid #0071e3`、`prefers-reduced-motion` 与 `forced-colors` 边框回退，全页零内联 `style=""`。

## Voice & Content Strategy
- **语气**：克制、精确的工程校准口吻；页脚折叠抽屉仅承载真实模型口径、物理假设与产线安全联锁边界，不残留设计调试脚手架。
- **图表保真**：示波器与校准曲线统一使用 `ResizeObserver` + `devicePixelRatio` + `setTransform` 的 `1:1` `<canvas>` 或等比零抑制 `<svg>` 绘制，严禁对含圆点或文字的 `<svg>` 使用 `preserveAspectRatio="none"`。

## Components
- **精修白卡、无套娃凹槽与按需置顶基线台账**（`components/tonal-panel/`）— `1px` 光学微边主舞台、`#f1f4f8` 零边框 KPI/检视槽、`[data-surface]` 级联、`#18181b` 炭黑分段滑块与遥测顶栏、`1px` 竖向标尺副标（`.ft-tonal-sec-meta`）及置顶基线定量表。
- **精密校准折叠硬证据抽屉**（`.ft-tonal-drawer`）— 无缝附着主卡下方或 `data-standalone="true"` 独立放置，`#f1f4f8` 槽头配 `SF Mono` 等宽规格签，展开 `#ffffff` 零阴影口径明细。
- **无框单通道几何光学微标**（`.ft-tonal-pill[data-state="fact|assumption|unknown"]`）— 零底色、零边框、零左月牙粗脊，以 `6px` 实心绿点、空心琥珀环与暗红风险点/字搭配中性墨色，根除 AI 糖果胶囊味。
- **纯 CSS A/B 收益对比条与定盘演进轴**（`.ft-tonal-ab` / `.ft-tonal-timeline`）— `#f1f4f8` 无框轨道行配 `#0071e3` 焦点优胜填充，`1px` `#e3e8f0` 竖线串联 `kill / pivot / lock` 炭黑锁定节点。

## Do's and Don'ts
- Do 分离 `#18181b` 炭黑控件激活态（`2%–5%`）与 `#0071e3` 焦点数据信号，L2 凹槽用 `#f1f4f8` 零边框下沉并守住 `>=5.37:1` 小字对比度。
- Do 使用无框单通道几何微标（`●` 实测 / `○` 外推）、5 阶字号（`22/16/13.5/12.5/11px`）、全局 `600` 字重熔断与无衬线 `lining-nums tabular-nums`。
- Don't 给圆角标签叠 `border-left: 2.5px/3px` 与马卡龙糖果底色挤出“指甲块胶囊”，也不用蓝左棍提示框或整宽黄底警告条。
- Don't 在总榜 `#01` 已是基准时重复挂载 `BASE` 行，不对 `<svg>` 设 `preserveAspectRatio="none"`，也不让外层摘要与内层子弹尺阈值打架。
