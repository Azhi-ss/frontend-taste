---
version: "alpha"
name: "Cupertino Tonal Briefing"
description: "Refined silver-white engineering design system with 1px optical stage borders, borderless #f1f4f8 recessed wells, 5% #18181b charcoal UI anchors separated from #0071e3 data signals, frameless 3-shape orthogonal optical beacons (>=3.0:1 SC 1.4.11), strict 5-step typography capped at 600, and >=5.37:1 AA+ contrast."
colors:
  primary: "#1d1d1f"
  secondary: "#475467"
  disabled: "#525f71"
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
  charcoal-border: "#27272a"
  on-charcoal: "#e4e4e7"
  on-charcoal-muted: "#a1a1aa"
  terminal-ok: "#34d399"
  terminal-info: "#60a5fa"
  divider: "#e3e8f0"
  section-hairline: "#cbd5e1"
  neutral-indicator: "#64748b"
  card-ring: "rgba(15, 23, 42, 0.095)"
  beacon-fact: "#047857"
  beacon-assume: "#b45309"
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
  bar: "2px"
  xs: "5px"
  thumb: "6px"
  sm: "8px"
  md: "9px"
  lg: "12px"
  full: "999px"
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
    padding: "2px"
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
  charcoal-divider:
    backgroundColor: "{colors.charcoal-border}"
    height: "1px"
  charcoal-status-ok:
    backgroundColor: "{colors.charcoal}"
    textColor: "{colors.terminal-ok}"
  charcoal-status-info:
    backgroundColor: "{colors.charcoal}"
    textColor: "{colors.terminal-info}"
  beacon-fact-readout:
    backgroundColor: "{colors.subtle}"
    textColor: "{colors.beacon-fact}"
  beacon-assume-readout:
    backgroundColor: "{colors.subtle}"
    textColor: "{colors.beacon-assume}"
  beacon-risk-readout:
    backgroundColor: "{colors.subtle}"
    textColor: "{colors.error}"
  neutral-bar-fill:
    backgroundColor: "{colors.neutral-indicator}"
    rounded: "{rounded.bar}"
    height: "6px"
  section-caption-rule:
    backgroundColor: "{colors.section-hairline}"
    width: "1px"
    height: "14px"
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
严格执行 **90 / 5 / 5 白底压舱与控件/信号分离纪律**，守住 `>=5.37:1` AA+ 文本门禁（全浅底实测 `>=5.40:1`）与 WCAG 2.1 SC 1.4.11 `>=3.0:1` 非文本图形门禁：
- **Architectural Silver (`#f4f6f9`)、Crisp Stage (`#ffffff`) & Projector Well (`#f1f4f8`)**：占约 90% 画面。内嵌凹槽置于 `#ffffff` L1 主舞台内下沉至 `#f1f4f8`（`L* 96.07`，距白卡 `ΔL* = 3.93`）；次级钢灰 `#475467` 与辅助灰 `#525f71` 在 `#f1f4f8` 凹槽上达 **`6.84:1`** 与 **`5.87:1`**（在最深 `#e6ebf2` 轨底亦达 `5.40:1`），未高亮标尺/节点采用 `#64748b`（对 `#e6ebf2` 达 `3.91:1`）。
- **Obsidian Charcoal (`#18181b`) —— 控件激活与压舱锚点（`2%–5%` 门禁）**：统一承担顶栏阶段签、分段控件激活滑块（`.ft-tonal-segmented`）、榜首 `#01` 冠军秩块与示波器遥测顶栏。
- **Signal Blue (`#0071e3`) —— 唯一主行动与焦点数据信号**：从常规页签与曲线切换胶囊中剥离，全屏仅限唯一主 CTA / 开启拨杆及当前选中标本行的焦点数据曲线与零抑制标尺填充。
- **无框单通道三形正交光学微标**：严禁马卡龙薄荷绿/杏黄/浅红糖果底色胶囊与左粗边弯月；常规实测与外推文字保持中性墨色（`#1d1d1f` / `#475467`），以颜色 + 三种正交几何图形双编码：`●` `#047857` `6px` 实心圆（实测事实，白底 `5.48:1`）、`○` `#b45309` `6.5px` 真实 `1.5px border` 空心环（模型外推/临界余量，白底 `5.02:1`）、`◆` `#b91c1c` `5.5px` `45°` 实心菱形配 `#b91c1c` 暗红字（贴红线零余量风险，白底 `6.47:1`）。

## Typography
执行**严格 5 阶模数字号（`22 / 16 / 13.5 / 12.5 / 11px`）**与 **`600` 字重硬熔断**：
- 在主题壳层与所有独立原语根作用域声明 `strong, b, th { font-weight: 600; }`（仅用 `400 / 500 / 600`）消灭 `700` 粗黑泄漏；字号严格锁定 `22 / 16 / 13.5 / 12.5 / 11px` 五档，严禁混入 `20px` 或 `10.5px` 游离字号。
- `-0.02em` 紧凑字距仅限纯 ASCII 数字大数，中文标题与正文保持 `letter-spacing: 0px`（`<=72ch`）。定量读数强制无衬线 `lining-nums tabular-nums`（`fontFeature: "'lnum' 1, 'tnum' 1"`），物理单位降为 `400` 轻字重并留空（统一国际标准 `°C`，禁 `℃`）；不等位小数以等宽数字空格 `\u2007` 对齐小数点，禁伪造末尾 `0`。

## Layout
采用 `#ffffff` 主白卡舞台 + `#f1f4f8` 无框内嵌 KPI/检视槽架构（窄屏单列折行，`<=860px` 输入框切回 `var(--design-fs-title)` `16px` 防缩放）。多候选对比统一收拢为共享表头高密度对标台账：
- **置顶基线按需挂载（防背靠背重复）**：总榜 `#01` 即为基线时直接标明“基准”，不重复渲染 `BASE` 行；仅在筛选子榜排除基线方案时自动挂载 `#f5f7fb` 置顶参照行（`.ft-tonal-baseline-row`）。
- **原生表格语义、快捷键修饰键放行与双视图 `20×` 放大**：保持原生 `<tr>` 语义并在尾列放置 `<button aria-expanded>`（全局 `1–5` 快捷键须放行 `Cmd/Ctrl/Alt/Shift` 浏览器标签切换）。展开明细槽展示加权向量或真实物理温域 `4px` 红线余量尺（外层摘要与内层最紧子弹尺阈值 1:1 锁定）。局部平台受压缩时并排提供全貌与 `20×` 放大双画布（精确裁取真实区间、共线簇点击轮切、右缘直标槽宽 `>=104px` 防裁切）。

## Elevation & Depth
执行**严格边框预算（Border-Budget Rule）**根除四边框套娃：L1 主舞台白卡配 `1px solid rgba(15, 23, 42, 0.095)` 光学微边与贴地微影；L2 内嵌凹槽（`.ft-tonal-well` / KPI 槽 / 展开明细槽）置于 L1 白卡内部，仅靠 `#f1f4f8` 明度差下沉，**强制 `border: 0; box-shadow: none;`**，并通过 `[data-surface]` 级联同步切换 `--_field-bg` 与 `--_surface-bg`（确保时间轴节点光晕在白底与凹槽底上均无灰边残留）。严禁蓝左棍提示框与整宽浅黄警告条，章节主副标题采用 `1px` `#cbd5e1` 竖向标尺线（`.ft-tonal-sec-meta`）衔接。

## Shapes
全域严格收敛于同心工程递减圆角枚举 **`{12, 9, 8, 6, 5, 2}px`**：主白卡 `12px` → 无框凹槽/台账外框/炭黑终端/独立抽屉 `9px` → 按钮/输入框/分段外轨/画布内卡 `8px` → 分段炭黑滑块（`8px - 2px = 6px`）/秩号块/A-B 轨道 `6px` → 炭黑阶段签/代码微签 `5px` → `4px` 零抑制细标尺 `2px`（`999px` 仅限圆形微标与拨杆圆轨，`1px` + `rotate(45deg)` 专用于风险菱形微标）。

## Motion & Micro-interaction
分段切换、展开箭头与按钮按压（`scale(0.985)`）统一采用 `140ms–160ms` `cubic-bezier(0.23, 1, 0.32, 1)` 阻尼过渡；`:hover` 包裹于 `@media (hover: hover) and (pointer: fine)`，支持 `:focus-visible` `2px solid #0071e3`、`prefers-reduced-motion` 与 `forced-colors` 真实边框/三形微标回退，全页零内联 `style=""`。

## Voice & Content Strategy
- **语气**：克制、精确的工程校准口吻；页脚折叠抽屉仅承载真实模型口径、物理假设与产线安全联锁边界，不残留设计调试脚手架。
- **图表保真**：示波器与校准曲线统一使用 `ResizeObserver` + `devicePixelRatio` + `setTransform` 的 `1:1` `<canvas>` 或等比零抑制 `<svg>` 绘制，严禁对含圆点或文字的 `<svg>` 使用 `preserveAspectRatio="none"`。

## Components
- **精修白卡、无套娃凹槽与按需置顶基线台账**（`components/tonal-panel/`）— `1px` 光学微边主舞台、`#f1f4f8` 零边框 KPI/检视槽、`[data-surface]` 级联、`#18181b` 炭黑分段滑块与遥测顶栏、`1px` 竖向标尺副标（`.ft-tonal-sec-meta`）及置顶基线定量表。
- **精密校准折叠硬证据抽屉**（`.ft-tonal-drawer`）— 无缝附着主卡下方或 `data-standalone="true"` 独立放置，`#f1f4f8` 槽头配 `SF Mono` 等宽规格签，展开 `#ffffff` 零阴影口径明细。
- **无框单通道几何光学微标**（`.ft-tonal-pill[data-state="fact|assumption|unknown"]`）— 零底色、零外框、零左月牙粗脊，以 `●` `#047857` 实心圆、`○` `#b45309` 真实边框空心环与 `◆` `#b91c1c` `45°` 菱形实现 `>=3.0:1` 三形正交无障碍识别。
- **纯 CSS A/B 收益对比条与定盘演进轴**（`.ft-tonal-ab` / `.ft-tonal-timeline`）— `#f1f4f8` 无框轨道行配 `#0071e3` 焦点填充与 `#64748b` 达标灰轨，`1px` `#e3e8f0` 竖线串联自适应底色光晕的 `kill / pivot / lock` 节点。

## Do's and Don'ts
- Do 分离 `#18181b` 炭黑控件激活态（`2%–5%`）与 `#0071e3` 焦点数据信号，L2 凹槽置于白卡内用 `#f1f4f8` 零边框下沉并守住 `>=5.37:1` 文本与 `>=3.0:1` 图形对比度。
- Do 使用三形正交无框微标（`●` 实测 / `○` 外推 / `◆` 风险）、5 阶字号（`22/16/13.5/12.5/11px`）、`600` 字重熔断与无衬线 `lining-nums tabular-nums`。
- Don't 给圆角标签叠 `border-left: 2.5px/3px` 与马卡龙糖果底色挤出“指甲块胶囊”，也不用 `inset box-shadow` 伪造空心环导致高对比模式失效。
- Don't 在总榜 `#01` 已是基准时重复挂载 `BASE` 行，不裸绑无修饰键拦截的数字快捷键，不对 `<svg>` 设 `preserveAspectRatio="none"`。
