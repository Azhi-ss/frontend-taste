---
version: "alpha"
name: "Comic Tactile Paper"
description: "Playful flat-ink comic design system on warm cream paper with vector hard shadows, single-yellow CTA discipline, and full-height lining tabular numerals."
colors:
  primary: "#29243d"
  secondary: "#514a6b"
  tertiary: "#6c6482"
  canvas: "#fff5df"
  surface: "#fffdf7"
  raised: "#ffffff"
  subtle: "#f5edff"
  selected: "#ffe998"
  highlight: "#ffd166"
  highlight-hover: "#ffc642"
  hover: "#dff5ff"
  accent: "#6c5ce7"
  accent-hover: "#5b4bd6"
  on-accent: "#ffffff"
  playful: "#ff8fa3"
  mint: "#2ec4a0"
  divider: "#dfd8ec"
  success: "#065f46"
  success-bg: "#c9f6df"
  warning: "#7c4a00"
  warning-bg: "#fff0b8"
  error: "#9f1239"
  error-bg: "#ffe1ec"
typography:
  headline-lg:
    fontFamily: "ui-rounded, 'Arial Rounded MT Bold', 'PingFang SC', 'Microsoft YaHei', system-ui, sans-serif"
    fontSize: "24px"
    fontWeight: 800
    lineHeight: "32px"
    letterSpacing: "0px"
  headline-md:
    fontFamily: "ui-rounded, 'Arial Rounded MT Bold', 'PingFang SC', 'Microsoft YaHei', system-ui, sans-serif"
    fontSize: "20px"
    fontWeight: 800
    lineHeight: "28px"
    letterSpacing: "0px"
  body-md:
    fontFamily: "ui-rounded, 'Arial Rounded MT Bold', 'PingFang SC', 'Microsoft YaHei', system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: "22px"
    letterSpacing: "0px"
  numeral-md:
    fontFamily: "'Inter', -apple-system, BlinkMacSystemFont, 'SF Pro Text', 'PingFang SC', system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 600
    lineHeight: "20px"
    letterSpacing: "0px"
    fontFeature: "'lnum' 1, 'tnum' 1"
  label-sm:
    fontFamily: "'Inter', -apple-system, BlinkMacSystemFont, 'SF Pro Text', 'PingFang SC', system-ui, sans-serif"
    fontSize: "12px"
    fontWeight: 400
    lineHeight: "18px"
    letterSpacing: "0px"
    fontFeature: "'lnum' 1, 'tnum' 1"
  code-sm:
    fontFamily: "SFMono-Regular, 'Cascadia Code', Consolas, monospace"
    fontSize: "12px"
    fontWeight: 400
    lineHeight: "20px"
rounded:
  xs: "6px"
  sm: "10px"
  md: "12px"
  lg: "18px"
  full: "9999px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "24px"
  xl: "32px"
  gutter: "16px"
motion:
  press:
    duration: "80ms"
    delay: "0ms"
    timingFunction: "cubic-bezier(0.2, 0, 0, 1)"
  state-change:
    duration: "120ms"
    delay: "0ms"
    timingFunction: "cubic-bezier(0.2, 0, 0, 1)"
  surface-enter:
    duration: "180ms"
    delay: "0ms"
    timingFunction: "ease-out"
components:
  page-canvas:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
    typography: "{typography.body-md}"
    padding: "24px"
  panel-surface:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.secondary}"
    rounded: "{rounded.lg}"
    padding: "20px"
  inner-table-cell:
    backgroundColor: "{colors.raised}"
    textColor: "{colors.tertiary}"
    typography: "{typography.numeral-md}"
    rounded: "{rounded.md}"
    padding: "12px"
  button-primary:
    backgroundColor: "{colors.highlight}"
    textColor: "{colors.primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: "12px"
    height: "40px"
  button-primary-hover:
    backgroundColor: "{colors.highlight-hover}"
    textColor: "{colors.primary}"
    rounded: "{rounded.sm}"
  button-secondary-hover:
    backgroundColor: "{colors.hover}"
    textColor: "{colors.primary}"
    rounded: "{rounded.sm}"
  button-accent:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.on-accent}"
    rounded: "{rounded.sm}"
    padding: "12px"
    height: "40px"
  button-accent-hover:
    backgroundColor: "{colors.accent-hover}"
    textColor: "{colors.on-accent}"
    rounded: "{rounded.sm}"
  tab-selected:
    backgroundColor: "{colors.selected}"
    textColor: "{colors.primary}"
    rounded: "{rounded.sm}"
    padding: "8px"
  bubble-subtle:
    backgroundColor: "{colors.subtle}"
    textColor: "{colors.primary}"
    rounded: "{rounded.md}"
    padding: "12px"
  sticker-playful:
    backgroundColor: "{colors.playful}"
    textColor: "{colors.primary}"
    rounded: "{rounded.xs}"
    padding: "4px"
  sticker-mint:
    backgroundColor: "{colors.mint}"
    textColor: "{colors.primary}"
    rounded: "{rounded.xs}"
    padding: "4px"
  status-success:
    backgroundColor: "{colors.success-bg}"
    textColor: "{colors.success}"
    rounded: "{rounded.xs}"
    padding: "4px"
  status-warning:
    backgroundColor: "{colors.warning-bg}"
    textColor: "{colors.warning}"
    rounded: "{rounded.xs}"
    padding: "4px"
  status-error:
    backgroundColor: "{colors.error-bg}"
    textColor: "{colors.error}"
    rounded: "{rounded.xs}"
    padding: "4px"
  divider-rule:
    backgroundColor: "{colors.divider}"
    height: "1px"
---
<!-- frontend-taste:v1 -->
# Comic Tactile Paper · 个人前端审美底座与漫画纸墨主题

## Overview

面向个人效率工具、对话灵感流、任务闯关与机制科普游乐场的轻快纸墨视觉系统，视觉参照物为**温润奶油活页纸上的丝网印刷贴纸与深紫钢笔线稿**。每屏严守唯一视觉主舞台与单个主行动按钮（Primary CTA），兼顾手作触感与工程秩序。

跨场景四主题路由（遵循官方 `google-labs-code/design.md` 单文件规范）：
- `comic`（本文件）：日常效率小工具、对话气泡、互动科普游乐场。
- `cupertino-tonal`（`clean`）：FDE 汇报投屏、分步定盘对比看板与消融定量大榜。
- `scholarly-atlas`（`atlas`）：知识图谱、多支谱系血缘与标准文献溯源慢读。
- `spatial-studio`（`studio`）：AI4S 与工程研发工作台、约束指令舱与多方案筛选审核。

## Colors

严格执行 **85 / 10 / 5 面积配额**（约 85% 奶油纸与白底阅读面、10% 深紫墨线与正文、不超过 5% 高光点缀）与**单黄防撞纪律**：
- **Cream Paper (`#fff5df`) & Warm Surface (`#fffdf7`)**：底层画布仅叠 `9%` 低对比圆点网纹，内表面与表格（`#ffffff`）一律保持纯色。
- **Deep Violet Ink (`#29243d`)**：主正文、外层 `2px` 墨线与硬阴影统一墨色；一切亮色填充（`#ffd166`、`#ffe998`、`#ff8fa3`、`#2ec4a0`）强制配深紫墨字，仅实心 `#6c5ce7` 配纯白字（`#ffffff`）。
- **Marker Yellow (`#ffd166`)**：每屏仅限唯一主 CTA 实心填充；重点气泡改用暖白底配 `4px` 局部竖标，分段 Tab 激活项退半档至暖黄 `#ffe998`。

## Typography

圆体标题传递亲和手作感，定量数据则无条件收敛至现代无衬线等高数字：
- 说明正文单行不超过 `65ch`（中文 `32–40` 字），圆润无衬线排印。
- 所有定量读数、编号与表格数值统一启用无衬线等高等宽数字（`lining-nums tabular-nums` / `fontFeature: "'lnum' 1, 'tnum' 1"`），不使用高低错落的旧式衬线数字；物理单位降为 `400` 字重退后。

## Layout

采用 `4px` 基线间距与连续表面组织层级，同版心边缘严格对齐。多方案或批次数值对比采用置顶基线行 + 右对齐数值列 + 微增量角标，未变动或空缺项统一标静音长横 `—`，不堆叠横排参数胶囊墙。全视口零横向溢出，移动端输入框字号不小于 `16px`、触控热区不小于 `44×44px`。

## Elevation & Depth

执行**外重内轻（Outer-Heavy, Inner-Light）**层级铁律：
- 外层主面板使用 `2px solid #29243d` 墨线配 `6px 6px 0 0 #29243d` 原生矢量硬阴影（禁用 `filter: drop-shadow` 防高分屏汉字发虚）。
- 面板内部的功能分区、代码块与数据表一律退回 `1px solid #dfd8ec` 浅紫灰弱边界且**零阴影**（`box-shadow: none`），杜绝粗黑框套娃。

## Shapes

圆角随嵌套深度严格递减：外层主面板 `18px` → 内部分区/表格/气泡 `12px` → 按钮/输入框/分段器 `10px` → 贴纸微标 `6px`。每个主面板最多保留 1 枚 `-2deg` 微倾非交互贴纸，密集数据表区域自动关闭贴纸。

## Motion & Micro-interaction

遵循**底座锚定按压物理**：按钮阴影右下底座保持静止——常态 `translate(0, 0)` + `2px` 硬阴影，`:hover`（包裹于 `@media (hover: hover) and (pointer: fine)`）半压 `translate(1px, 1px)` + `1px` 阴影，`:active` 贴底 `translate(2px, 2px)` + `box-shadow: none`（`80ms`）。不做滚动集体上浮或呼吸流光；支持 `:focus-visible` `2px solid #6c5ce7` 正交外环、`prefers-reduced-motion` 与 `forced-colors` 边框回退。

## Voice & Content Strategy

- **语气**：轻快、直白、有分寸的同伴口吻，避免空洞营销词与感叹号轰炸。
- **操作文案**：按钮采用“动词 + 具体对象”（如“导出画板 PNG”），不用模糊的“确定/提交”或尾随箭头 `→`。
- **界面克制**：只呈现真实业务对象与控件状态，不把内部需求规则或底层实现名词印成横幅标语。

## Components

- **外重内轻工作台与按压控件** → `@components/comic-panel/comic-panel.html` — 主容器、底座锚定按钮组、零抖动 `#ffe998` 分段 Tab 与右对齐等高数字弱线表（样式见 `@components/comic-panel/comic-panel.css`）。
- **矢量尖尾漫画气泡** → `@components/bubble/bubble.html` — 原生 CSS 边框拼接尖尾、单黄防撞 `4px` 局部竖标与零阴影内嵌代码气泡（样式见 `@components/bubble/bubble.css`）。

## Do's and Don'ts

- Do 每屏仅保留 1 处实心 `#ffd166` 主按钮，内层分区与表格退回 `1px solid #dfd8ec` 零阴影。
- Do 所有定量读数与表格列开启无衬线 `lining-nums tabular-nums`，物理单位降为 `400` 轻字重。
- Don't 使用蓝紫霓虹发光、毛玻璃套娃、全大写英文假眉标、非顺序 `01/02/03` 编号或 `filter: drop-shadow`。
- Don't 在面向外部客户严肃汇报或重度科研筛选时强套漫画风（应切换 `cupertino-tonal`、`scholarly-atlas` 或 `spatial-studio`）。
