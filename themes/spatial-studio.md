---
version: "3.0"
name: "Personal Frontend Taste & Spatial Studio Style"
slug: "spatial-studio"
updated: "2026-12-19"
tags:
  - personal-taste
  - spatial-studio
  - ai4s
  - industrial-rd
  - anti-slop
  - accessible
colors:
  background:
    shell: "#F7FAFE"
    canvas: "#FFFFFF"
    navActive: "#EBEEF3"
    haloHover: "#F2F3F5"
    haloSelected: "#EAEEFF"
    slot: "#F8F9FA"
    icePill: "#F8F9FF"
    iceTrack: "#F7F8FF"
    actionPill: "#F4F6F9"
    baselineRow: "#FAFBFD"
  text:
    input: "#020C1A"
    primary: "#1D2129"
    secondary: "#4E5969"
    pillInk: "#646A73"
    tertiary: "#86909C"
    disabled: "#C9CDD4"
    onDark: "#FFFFFF"
  border:
    default: "#E5E6EB"
    sidebarDivider: "#E5E7EB"
    track: "#EEF0F7"
    thumb: "#EEF0F5"
    hairline: "#F2F3F5"
    focusIndigo: "#BFC7F8"
    confirmRing: "#E2E7FF"
  brand:
    charcoalCta: "#1D2129"
    indigo: "#3C49DD"
    sky: "#258AFF"
    cyanGlow: "#2EBEFF"
    violetGlow: "#B936FF"
    electricBase: "#0D00FF"
    microBadgeBg: "rgba(228, 233, 255, 0.7)"
    microBadgeInk: "#3C49DD"
  semantic:
    verifiedInk: "#008022"
    warningInk: "#B54E00"
    warningSoft: "#FFF5EB"
    errorInk: "#C41C13"
    errorSoft: "#FFEFEE"
typography:
  sans:
    family: "'Inter', 'PingFang SC', -apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Segoe UI', Roboto, 'Helvetica Neue', system-ui, sans-serif"
    weights: [400, 500, 600]
  hero:
    family: "'MiSans', 'PingFang SC', -apple-system, BlinkMacSystemFont, system-ui, sans-serif"
    weights: [400, 500]
  numeral:
    family: "'Inter', -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'SF Pro Text', Roboto, 'PingFang SC', sans-serif"
    weights: [400, 500, 600]
    variantNumeric: "lining-nums tabular-nums"
  mono:
    family: "'JetBrains Mono', 'SF Mono', SFMono-Regular, ui-monospace, Menlo, Consolas, monospace"
    weights: [400, 500]
  heroTitle: "24px/30px/400"
  sectionTitle: "18px/28px/500"
  cardMetric: "17px/22px/600"
  body: "14px/22px/400"
  compact: "13px/20px/400"
  toolbar: "12px/18px/400"
  microBadge: "11px/14px/400"
radius:
  micro: "4px"
  collapse: "6px"
  slot: "8px"
  card: "12px"
  actionPill: "15px"
  workspace: "16px"
  halo: "18px"
  omnibox: "20px"
  pill: "999px"
motion:
  fast: "150ms"
  normal: "180ms"
  halo: "200ms"
  easing: "cubic-bezier(0.2, 0, 0, 1)"
spacing:
  unit: "4px"
  scale: [4, 8, 12, 16, 20, 24, 28, 36, 40]
borders:
  workspace: "1px solid #E5E6EB"
  card: "1px solid #E5E6EB"
  haloRest: "6px solid rgba(0, 0, 0, 0)"
  haloHover: "6px solid #F2F3F5"
  haloSelected: "6px solid #EAEEFF"
shadows:
  omnibox: "none"
  card: "none"
  confirmStrip: "0 2px 6px rgba(87, 83, 83, 0.05)"
  popover: "0 4px 16px rgba(2, 12, 26, 0.06)"
texture:
  dotFieldColor: "rgba(60, 73, 221, 0.28)"
  dotFieldGrid: "18px"
---
<!-- frontend-taste:v1 -->
# Spatial Studio 清透科研空间主题（`spatial-studio`）

### 定位与分界

- **主场（`--theme studio` / `spatial` / `bohrium`）**：AI4S 与工业研发日常协同空间，核心闭环包含「指令舱提约束 → 显式规则确认重排 → 成组方案对比放行 → 实测回填核对」（配套组件：`spatial-panel`）。
- **让位边界**：纯静态高管评审投屏与消融大榜让位给 `cupertino-tonal`；知识图谱与长文献溯源慢读让位给 `scholarly-atlas`。

## 个人审美底座

1. **含氧冰雾空间，通透零暗沉。** 外框与侧栏采用浅雾冰白 `#F7FAFE`，托起右侧 `16px` 圆角、`1px solid #E5E6EB` 的 `#FFFFFF` 纯白零阴影主画布，不使用暗沉深灰黑顶栏或厚重投影。
2. **`400 / 500` 轻字重与全无衬线等高数字。** 菜单、快捷胶囊、正文与工具栏统一保持 `400` 轻字重，区块标题用 `18px/500`；全局不使用任何衬线体与旧式高低数字，一切方案号、指标（`600`）与物理单位（`400` 退后）强制 `lining-nums tabular-nums`。
3. **单点电光与克制状态。** 交互高亮与增量微标统一用科研靛蓝 `#3C49DD`；三层径向电光（`#0D00FF / #258AFF / #B936FF / #2EBEFF`）仅限空间徽标与指令舱圆形发送钮两处；已核准态用透明无底色 `#008022` 绿字，主导出动作用 `36px` 高 `#1D2129` 深墨胶囊。

## Spatial Studio 风格主题

- **`226px` 可折叠 `1.2px` 图标侧栏**：顶栏配径向光感徽标与 `28×28px`（`6px` 圆角）折叠开关（可收窄为 `64px` 图标轨）；`36px` 高菜单项（`8px` 圆角，激活底 `#EBEEF3`）搭配 `16×16` `stroke-width="1.2"` 线性 SVG 图标与 `4px` 淡靛蓝微标；底栏放置上弹工具入口与 `#1D2129` 主导出胶囊。
- **点阵柔光标题与 `20px` 零阴影指令舱（`.ft-omnibox`）**：首屏引导标题采用 `24px/400` 横向炭墨渐变（`#414141 → #242424`）叠微弱径向点阵光场；下方 `20px` 圆角无阴影输入框内嵌 `36px` 底栏控件坞（`+` 圆钮、`#F7F8FF` `999px` 模式滑块、无框域选择与 `36×36` 径向电光圆钮）及 `38px` `#F8F9FF` 无框快捷胶囊。自然语言或退回意见先解析为显式规则确认条（`.ft-confirm-strip`），确认后再重排结果。
- **三层同心 `6px` 无阴影光晕卡（`.ft-halo-card`）与对齐表双视图**：
  - 外圈 `18px` 圆角预留 `6px` 透明边环，悬停显出 `#F2F3F5` 光晕（选中 `#EAEEFF`），**零位移、零外阴影**；
  - 内层 `12px` 纯白主卡嵌 `8px` `#F8F9FA` 无框参数软槽，底部采用双排设计（上排 `26px` 高、`15px` 圆角 `#F4F6F9` 药丸操作钮 + 下排 `1px` 细线分隔的无底色 `12px` 线性工具条）；
  - 区块头右侧支持切为置顶 `#FAFBFD` 基线行的右对齐数值矩阵，未变动或待回填值标 `—`。

## 交互与动效品味

- 光晕环、胶囊与模式滑块仅做 `150ms–200ms` 颜色过渡，卡片不上浮；`:hover` 包裹在 `@media (hover: hover) and (pointer: fine)` 内；切换卡片/矩阵视图与折叠侧栏保留当前选中态与输入草稿。

## 响应式与可访问性

- `<=1020px` 双列光晕卡折为单列，`<=820px` 侧栏收为顶栏且窄屏输入框守住 `16px`；键盘聚焦展示 `2px solid #3C49DD` 外环；支持 WCAG AA、`prefers-reduced-motion` 与 `forced-colors` 边框显形。

## 验收清单

- 外壳 `#F7FAFE` + `16px` `#FFFFFF` 浮岛通透无暗沉块；全局无衬线体与高低错落数字，中文保持 `400/500` 轻字重，单位 `400` 退后。
- `20px` 零阴影指令舱具备 `36px` 控件坞、单点径向光感圆钮、`#F8F9FF` 无框快捷胶囊与显式规则确认条。
- 候选卡遵循 `18px/12px/8px` 同心 `6px` 无阴影光晕结构与双排底栏，支持切换置顶基线对齐数值表。
