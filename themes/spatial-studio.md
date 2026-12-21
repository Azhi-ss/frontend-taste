---
version: "alpha"
name: "Spatial Studio R&D"
description: "Airy oxygenated ice-mist workspace with a 1.2px-icon collapsible rail, 20px zero-shadow Omnibox composer, and 6px concentric zero-shadow halo cards."
colors:
  primary: "#1D2129"
  input-ink: "#020C1A"
  secondary: "#4E5969"
  pill-ink: "#596069"
  disabled: "#6B7280"
  shell: "#F7FAFE"
  workspace: "#FFFFFF"
  nav-active: "#EBEEF3"
  slot: "#F8F9FA"
  baseline-row: "#FAFBFD"
  ice-pill: "#F8F9FF"
  ice-track: "#F7F8FF"
  action-pill: "#F4F6F9"
  halo-hover: "#F2F3F5"
  halo-selected: "#EAEEFF"
  border: "#E5E6EB"
  confirm-ring: "#E2E7FF"
  indigo: "#3C49DD"
  electric-base: "#0D00FF"
  on-dark: "#FFFFFF"
  verified-ink: "#008022"
  warning-ink: "#B54E00"
  warning-soft: "#FFF5EB"
  error-ink: "#C41C13"
  error-soft: "#FFEFEE"
typography:
  hero-title:
    fontFamily: "'MiSans', 'PingFang SC', -apple-system, BlinkMacSystemFont, system-ui, sans-serif"
    fontSize: "24px"
    fontWeight: 400
    lineHeight: "30px"
    letterSpacing: "0px"
  section-title:
    fontFamily: "'Inter', 'PingFang SC', -apple-system, BlinkMacSystemFont, 'SF Pro Text', system-ui, sans-serif"
    fontSize: "18px"
    fontWeight: 500
    lineHeight: "28px"
    letterSpacing: "0px"
  card-metric:
    fontFamily: "'Inter', -apple-system, BlinkMacSystemFont, 'SF Pro Display', Roboto, 'PingFang SC', sans-serif"
    fontSize: "17px"
    fontWeight: 600
    lineHeight: "22px"
    letterSpacing: "-0.015em"
    fontFeature: "'lnum' 1, 'tnum' 1"
  body-md:
    fontFamily: "'Inter', 'PingFang SC', -apple-system, BlinkMacSystemFont, 'SF Pro Text', system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: "22px"
    letterSpacing: "0px"
    fontFeature: "'lnum' 1, 'tnum' 1"
  numeral-sm:
    fontFamily: "'Inter', -apple-system, BlinkMacSystemFont, 'SF Pro Text', Roboto, 'PingFang SC', sans-serif"
    fontSize: "13px"
    fontWeight: 400
    lineHeight: "20px"
    letterSpacing: "0px"
    fontFeature: "'lnum' 1, 'tnum' 1"
  toolbar-xs:
    fontFamily: "'Inter', 'PingFang SC', -apple-system, system-ui, sans-serif"
    fontSize: "12px"
    fontWeight: 400
    lineHeight: "18px"
    letterSpacing: "0px"
  code-sm:
    fontFamily: "'JetBrains Mono', 'SF Mono', SFMono-Regular, ui-monospace, Menlo, Consolas, monospace"
    fontSize: "12px"
    fontWeight: 400
    lineHeight: "18px"
rounded:
  micro: "4px"
  collapse: "6px"
  slot: "8px"
  card: "12px"
  action-pill: "15px"
  workspace: "16px"
  halo: "18px"
  omnibox: "20px"
  full: "9999px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "24px"
  xl: "36px"
  gutter: "10px"
motion:
  state-change:
    duration: "150ms"
    delay: "0ms"
    timingFunction: "cubic-bezier(0.2, 0, 0, 1)"
  halo-ring:
    duration: "200ms"
    delay: "0ms"
    timingFunction: "ease-out"
  surface-enter:
    duration: "180ms"
    delay: "0ms"
    timingFunction: "ease-out"
components:
  sidebar-shell:
    backgroundColor: "{colors.shell}"
    textColor: "{colors.primary}"
    typography: "{typography.body-md}"
    padding: "14px"
  sidebar-item-active:
    backgroundColor: "{colors.nav-active}"
    textColor: "{colors.primary}"
    rounded: "{rounded.slot}"
    height: "36px"
  workspace-island:
    backgroundColor: "{colors.workspace}"
    textColor: "{colors.secondary}"
    rounded: "{rounded.workspace}"
    padding: "24px"
  omnibox-composer:
    backgroundColor: "{colors.workspace}"
    textColor: "{colors.input-ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.omnibox}"
    padding: "14px"
  mode-slider-track:
    backgroundColor: "{colors.ice-track}"
    textColor: "{colors.indigo}"
    rounded: "{rounded.full}"
    height: "36px"
  quick-constraint-pill:
    backgroundColor: "{colors.ice-pill}"
    textColor: "{colors.primary}"
    rounded: "{rounded.omnibox}"
    height: "38px"
  candidate-card:
    backgroundColor: "{colors.workspace}"
    textColor: "{colors.primary}"
    typography: "{typography.card-metric}"
    rounded: "{rounded.card}"
    padding: "16px"
  parameter-soft-slot:
    backgroundColor: "{colors.slot}"
    textColor: "{colors.secondary}"
    typography: "{typography.numeral-sm}"
    rounded: "{rounded.slot}"
    padding: "10px"
  baseline-matrix-row:
    backgroundColor: "{colors.baseline-row}"
    textColor: "{colors.secondary}"
    typography: "{typography.numeral-sm}"
    padding: "8px"
  matrix-quiet-cell:
    backgroundColor: "{colors.workspace}"
    textColor: "{colors.disabled}"
    typography: "{typography.numeral-sm}"
    padding: "8px"
  card-action-pill:
    backgroundColor: "{colors.action-pill}"
    textColor: "{colors.pill-ink}"
    typography: "{typography.toolbar-xs}"
    rounded: "{rounded.action-pill}"
    height: "26px"
  charcoal-export-cta:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.omnibox}"
    height: "36px"
  send-electric-orb:
    backgroundColor: "{colors.electric-base}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.full}"
    size: "36px"
  verified-readout:
    backgroundColor: "{colors.workspace}"
    textColor: "{colors.verified-ink}"
    typography: "{typography.toolbar-xs}"
  warning-readout:
    backgroundColor: "{colors.warning-soft}"
    textColor: "{colors.warning-ink}"
    rounded: "{rounded.micro}"
    padding: "4px"
  error-readout:
    backgroundColor: "{colors.error-soft}"
    textColor: "{colors.error-ink}"
    rounded: "{rounded.micro}"
    padding: "4px"
  halo-ring-hover:
    backgroundColor: "{colors.halo-hover}"
    rounded: "{rounded.halo}"
    height: "6px"
  halo-ring-selected:
    backgroundColor: "{colors.halo-selected}"
    rounded: "{rounded.halo}"
    height: "6px"
  workspace-border:
    backgroundColor: "{colors.border}"
    height: "1px"
  confirm-strip-ring:
    backgroundColor: "{colors.confirm-ring}"
    height: "1px"
---
<!-- frontend-taste:v1 -->
# Spatial Studio R&D · 清透科研空间与寻优工作台主题

## Overview

面向 AI4S 与工业研发日常协同空间的清透亮色视觉系统（`--theme studio` / `spatial` / `bohrium`），视觉参照物为**洁净通透的现代科研实验计算空间**，核心服务「指令舱提约束 → 显式规则确认重排 → 成组方案对比放行 → 实测回填核对」闭环。纯静态高管投屏大榜让位给 `cupertino-tonal`，长文献与本体谱系慢读让位给 `scholarly-atlas`。

## Colors

拒绝暗沉深灰黑外壳，以含氧冰雾色阶拉开空间：
- **Oxygenated Ice-Mist (`#F7FAFE`) & Pure Island (`#FFFFFF`)**：左侧栏与外框采用浅雾冰白 `#F7FAFE`（激活项 `#EBEEF3` 无边框），托起右侧纯白主画布与卡片（`1px solid #E5E6EB`）。
- **Scientific Indigo (`#3C49DD`) & Single Radial Orb**：交互高亮、选中滑块与参数增量统一用科研靛蓝 `#3C49DD`；径向电光渐变仅限空间徽标与指令舱 `36×36px` 圆形发送钮两处。
- **克制状态墨色**：主导出动作用 `36px` 高 `#1D2129` 深墨胶囊；已核准态用透明无底色 `#008022` 学术绿字（`5.11:1` AA），边界提示用 `#B54E00`（`5.18:1` AA）。

## Typography

执行 **`400 / 500` 轻字重纪律**与**全无衬线等高数字**：
- 首屏引导标题用 `24px/400` 炭墨微渐变，菜单、快捷胶囊、正文与工具栏全部保持 `400` 轻字重，区块标题用 `18px/500`。
- 全局禁用任何衬线体与旧式高低数字：方案编号、核心指标（`17px/600`）与表格读数强制现代无衬线 `lining-nums tabular-nums`（`fontFeature: "'lnum' 1, 'tnum' 1"`），物理单位（如 `g/cm³`、`°C`、`μm`）降为 `400` 字重退后。

## Layout

桌面端采用 `226px` 可折叠 `1.2px` 线性图标侧栏（可收窄为 `64px` 居中图标轨）+ 右侧 `16px` 圆角纯白浮岛画布；`<=1020px` 双列候选卡折为单列，`<=820px` 侧栏收为顶栏且输入框守住 `16px`。候选方案支持切换为置顶 `#FAFBFD` 基线行的右对齐对齐矩阵，未变动或待回填项标静音 `—`。折叠舱 `.ft-spatial-drawer` 衔接 `.ft-halo-card`/矩阵底部（独立态 `data-standalone="true"`），增益条 `.ft-spatial-ab` 按行堆叠，演进轴 `.ft-spatial-timeline` 以 `1.5px` `#E2E7FF` 垂直导轨串联各轮节点。

## Elevation & Depth

全域**零厚重投影**：浮岛、指令舱、卡片及新增 4 原语均保持 `box-shadow: none`；悬停与选中不靠阴影和上浮，而由外圈 `6px` 实色同心光晕环（悬停 `#F2F3F5`、选中 `#EAEEFF`）、轻量 `3px` `outline` 光晕边（优胜条、锁定节点）与 `#F8F9FA` 无框软槽建立清透景深。

## Shapes

严格同心圆角：`20px` 指令舱/快捷胶囊/深墨主胶囊 → `18px` 外圈 `6px` 光晕环 → `16px` 纯白浮岛 → `15px` 底栏操作药丸（`26px` 高）→ `12px` 内卡/确认条/折叠舱/演进卡（`18px - 6px = 12px`）→ `8px` 侧栏/软槽/对比行 → `6px` 折叠钮/边界微签 → `4px` 微徽标。

## Motion & Micro-interaction

光晕环、快捷胶囊、模式滑块与折叠舱顶栏仅做 `150ms–200ms` 颜色过渡，卡片严禁 `translateY` 悬浮跳动；`:hover` 包裹于 `@media (hover: hover) and (pointer: fine)`，支持 `2px solid #3C49DD` 键盘焦点环（含 `summary:focus-visible`）、`prefers-reduced-motion` 与 `forced-colors` 边框显形。

## Voice & Content Strategy

- **语气**：清朗、精准的科研协作口吻；自然语言或退回意见必须先解析为显式规则确认条（`.ft-confirm-strip`），人工确认后再重排方案。
- **数据表达**：数值与物理单位间留微距并以字重区分，不在界面顶部堆砌内部算法公式或自证免责声明横幅。

## Components

- **冰雾侧栏、零阴影指令舱与同心光晕卡套件**（参考实现：`components/spatial-panel/`）— 覆盖 `#F7FAFE` `226px/64px` 折叠侧栏、点阵柔光标题、`20px` 零阴影指令舱（含 `36px` `#F7F8FF` 模式滑块与径向发送圆钮）、`#F8F9FF` 无框快捷胶囊、规则确认条、`18px/12px/8px` 三层同心 `6px` 光晕卡与置顶基线/实测核对矩阵。
- **4 项叙事与证据原语**（参考实现：`components/spatial-panel/`）：`.ft-spatial-drawer`（`<details>` 软槽折叠舱，展开 `#F8F9FF`，等宽 `.ft-spatial-drawer__meta` 配 `▴/▾`）；`.ft-spatial-pill[data-state="fact|assumption|unknown"]`（`6px` 圆角、`2.5px` 左脊：`#008022` / `#B54E00` / `#C41C13`）；`.ft-spatial-ab`（纯 CSS `data-pct` 对比条，优胜行 `3px` `#EAEEFF` `outline` + `#3C49DD`）；`.ft-spatial-timeline`（`1.5px` `#E2E7FF` 导轨 + `kill/pivot/lock` 节点）。

## Do's and Don'ts

- Do 保持 `#F7FAFE` 侧栏 + `16px` `#FFFFFF` 零阴影浮岛、`400/500` 轻字重及 `18px/12px/8px` 同心 `6px` 无阴影光晕卡。
- Do 一切方案号、读数与单位使用无衬线 `lining-nums tabular-nums`，单位降为 `400` 轻字重。
- Don't 使用暗沉黑灰顶栏、卡片悬浮上移投影、衬线旧式高低数字或满屏绿底胶囊标签。
