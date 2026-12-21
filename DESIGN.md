---
version: "alpha"
name: "Comic Tactile Paper"
description: "Cinema-grade tactile comic design system fusing warm mineral gouache paper, double-sheet ink shadows, kiss-cut vinyl stickers, clear-line narrator frames, and lining tabular numerals."
colors:
  primary: "#1f1a24"
  secondary: "#4e4652"
  tertiary: "#685e6b"
  canvas: "#fdf3e1"
  surface: "#fffdf8"
  raised: "#ffffff"
  subtle: "#f4ebdc"
  selected: "#fbe28a"
  highlight: "#f6c445"
  highlight-hover: "#edb830"
  hover: "#f9f1e2"
  accent: "#2b4c9b"
  accent-hover: "#223d7e"
  on-accent: "#ffffff"
  playful: "#ee7863"
  pop-crimson: "#c4284b"
  mint: "#52b788"
  divider: "#e4d9c8"
  success: "#165239"
  success-bg: "#d9efe3"
  warning: "#7a4600"
  warning-bg: "#fdecc2"
  error: "#a62c1e"
  error-bg: "#fdede9"
typography:
  headline-lg:
    fontFamily: "'Inter', -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'PingFang SC', 'Hiragino Sans GB', system-ui, sans-serif"
    fontSize: "24px"
    fontWeight: 800
    lineHeight: "32px"
    letterSpacing: "-0.4px"
  headline-md:
    fontFamily: "'Inter', -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'PingFang SC', 'Hiragino Sans GB', system-ui, sans-serif"
    fontSize: "20px"
    fontWeight: 800
    lineHeight: "28px"
    letterSpacing: "-0.3px"
  body-md:
    fontFamily: "'Inter', -apple-system, BlinkMacSystemFont, 'SF Pro Text', 'PingFang SC', 'Hiragino Sans GB', system-ui, sans-serif"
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
    fontWeight: 600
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
  sm: "6px"
  md: "8px"
  lg: "16px"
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
    padding: "24px"
  inner-table-cell:
    backgroundColor: "{colors.raised}"
    textColor: "{colors.tertiary}"
    typography: "{typography.numeral-md}"
    rounded: "{rounded.sm}"
    padding: "12px"
  button-primary:
    backgroundColor: "{colors.highlight}"
    textColor: "{colors.primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: "12px"
    height: "40px"
  button-primary-hover:
    backgroundColor: "{colors.highlight-hover}"
    textColor: "{colors.primary}"
    rounded: "{rounded.md}"
  button-secondary-hover:
    backgroundColor: "{colors.hover}"
    textColor: "{colors.primary}"
    rounded: "{rounded.md}"
  button-accent:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.on-accent}"
    rounded: "{rounded.md}"
    padding: "12px"
    height: "40px"
  button-accent-hover:
    backgroundColor: "{colors.accent-hover}"
    textColor: "{colors.on-accent}"
    rounded: "{rounded.md}"
  tab-selected:
    backgroundColor: "{colors.selected}"
    textColor: "{colors.primary}"
    rounded: "{rounded.sm}"
    padding: "8px"
  narrator-subtle:
    backgroundColor: "{colors.subtle}"
    textColor: "{colors.primary}"
    rounded: "{rounded.sm}"
    padding: "12px"
  sticker-playful:
    backgroundColor: "{colors.playful}"
    textColor: "{colors.primary}"
    rounded: "{rounded.sm}"
    padding: "4px"
  sticker-crimson:
    backgroundColor: "{colors.pop-crimson}"
    textColor: "{colors.on-accent}"
    rounded: "{rounded.sm}"
    padding: "4px"
  sticker-mint:
    backgroundColor: "{colors.mint}"
    textColor: "{colors.primary}"
    rounded: "{rounded.sm}"
    padding: "4px"
  status-success:
    backgroundColor: "{colors.success-bg}"
    textColor: "{colors.success}"
    rounded: "{rounded.sm}"
    padding: "4px"
  status-warning:
    backgroundColor: "{colors.warning-bg}"
    textColor: "{colors.warning}"
    rounded: "{rounded.sm}"
    padding: "4px"
  status-error:
    backgroundColor: "{colors.error-bg}"
    textColor: "{colors.error}"
    rounded: "{rounded.sm}"
    padding: "4px"
  divider-rule:
    backgroundColor: "{colors.divider}"
    height: "1px"
---
<!-- frontend-taste:v1 -->
# Comic Tactile Paper · 电影水粉与清线漫画审美底座

## Overview

融合电影胶片美术（Wes Anderson 同底色温矿物水粉与 Annie Atkins 实体模切道具）、法比清线漫画（Hergé《丁丁历险记》贴顶旁白分镜格）与波普印刷（《平行宇宙》局部 45° 钢笔排线阴影垫）的手作纸墨视觉系统。保留饱满的实墨硬阴影、模切贴纸与明黄主按钮张力，同时以胶片级色域统调与“外圆内方”骨骼彻底消除廉价模板感。

跨场景四主题路由（遵循官方 `google-labs-code/design.md` 单文件规范）：
- `comic`（本文件）：机制科普白板、个人效率工具、对话气泡与灵感游乐场。
- `cupertino-tonal`（`clean`）：FDE 汇报投屏、分步定盘对比看板与消融定量大榜。
- `scholarly-atlas`（`atlas`）：知识图谱、多支谱系血缘与标准文献溯源慢读。
- `spatial-studio`（`studio`）：AI4S 与工程研发工作台、约束指令舱与多方案筛选审核。

## Colors

严格执行 **胶片同底色温矿物水粉纪律** 与 **75 / 18 / 7 色块聚拢配额**，严禁混入数码荧光冷紫或满屏碎撒彩虹底色：
- **Warm Parchment (`#fdf3e1`) & Ivory Sheet (`#fffdf8`)**：画布仅叠 `4.5%` 极淡暖墨纸纹，内层阅读面与表格（`#ffffff`）保持纯净，辅助槽位与旁白底统一使用暖亚麻燕麦色（`#f4ebdc`）。
- **Walnut-Sumi Ink (`#1f1a24`)**：主正文、分镜墨线、气泡实心发言人铭牌与硬阴影统一浓钢笔墨色；亮色水粉块（`#f6c445`、`#fbe28a`、`#ee7863`、`#52b788`）锁死深墨字，深钴蓝墨（`#2b4c9b`）与孔版绯红（`#c4284b`）配纯白字（`#ffffff`）。
- **Marigold Gold (`#f6c445`)**：全屏高饱和色彩集中砸在唯一主 CTA 与胜出结论分镜格；分段激活项退半档至柔和蜂蜜黄（`#fbe28a`），重点气泡改用 `4px` 局部竖标。

## Typography

兼顾漫画刊头的表现力与技术术语的现代干练度：
- 刊头与分镜标题采用 `800` 高字重与 `-0.3px ~ -0.4px` 紧凑字距；正文与英文技术缩写统一采用现代无衬线（`Inter` / `SF Pro Text` / `PingFang SC`），严禁在正文栈混入 `Arial Rounded MT Bold` 导致英文被劫持为少儿圆头粗体。
- 所有定量读数、编号与表格列强制开启无衬线等高等宽数字（`lining-nums tabular-nums` / `fontFeature: "'lnum' 1, 'tnum' 1"`），物理单位降为 `400` 轻字重退后。

## Layout

采用 `4px` 基线间距与连续画格叙事。机制图解优先使用两格或三格漫画分镜并列对照，把高饱和色块聚拢在主按钮与胜出结论格；多方案数值表采用右对齐数值列与静音空值 `—`，全视口零横向溢出，移动端输入框不小于 `16px`、触控热区不小于 `44×44px`。

## Elevation & Depth

执行 **双层画册书页落影 + 局部钢笔排线垫层** 层次法则：
- 外层主画板采用 `2px solid #1f1a24` 墨线与双层书页落影（`3px` 暖燕麦纸页夹层 + `1.5px` 墨边 + `7px` 实墨硬阴影，禁用 `filter: drop-shadow`）。
- 重点胜出分镜格可在背面垫一层 `45°` 钢笔排线阴影床（或局部半调网点），常规内部分区与密集数据表则退回 `1px solid #e4d9c8` 暖石细线且**零阴影**（`box-shadow: none`）。

## Shapes

打破“四层圆角胶囊套娃”，采用 **外圆内方（Outer-Round, Inner-Crisp）** 与 **真·白边模切贴纸** 结构：
- 外层手账画板 `16px` → 交互按钮/输入框 `8px` → 内层清线漫画分镜格与数据框 `6px`（配左上贴顶矩形旁白条 `.ft-comic-narrator`） → 气泡尖尾角与实墨发言人签 `4px`。
- 模切贴纸（`.ft-comic-sticker`）必须具备 `2.5px` 纯白乙烯基留边（Kiss-Cut Rim）+ 外圈 `1.75px` 墨线刀口 + `3px` 独立落影（微倾 `-2deg`，每屏最多 1 枚），杜绝像“写歪按钮”的裸胶囊。

## Motion & Micro-interaction

遵循**底座锚定按压物理**：按钮右下阴影底座全程静止——常态 `translate(0, 0)` + `2px`（主按钮 `3px`）硬阴影，`:hover`（包裹于 `@media (hover: hover) and (pointer: fine)`）半压收影，`:active` 贴底归零（`80ms`）。支持 `:focus-visible` `2px solid #2b4c9b` 正交钴蓝外环、`prefers-reduced-motion` 与 `forced-colors` 原生边框回退。

## Voice & Content Strategy

- **语气**：鲜活、笃定、一针见血的创作同伴口吻，善用两格分镜对照与带失效边界的生活类比讲透复杂机制。
- **操作文案**：按钮采用“动词 + 具体对象”（如“导出画板 PNG”），不用空泛的“确定/提交”或尾随箭头 `→`。
- **界面克制**：只展示真实业务信息与叙事分镜，不把内部设计口号印成页面横幅。

## Components

- **双层书页画板、旁白分镜格与模切贴纸套件** → `@components/comic-panel/comic-panel.html` — 双层落影主容器、真白边模切贴纸、贴顶旁白清线分镜格（含 `45°` 排线阴影垫）、底座锚定按钮组与右对齐等高数字表（样式见 `@components/comic-panel/comic-panel.css`）。
- **实墨铭牌矢量漫画气泡** → `@components/bubble/bubble.html` — 原生 CSS 边框拼接尖尾、实墨发言人铭牌、单黄防撞 `4px` 局部竖标与零阴影代码气泡（样式见 `@components/bubble/bubble.css`）。

## Do's and Don'ts

- Do 保持全色板处于同一暖底矿物水粉色域（羊皮纸 `#fdf3e1` + 燕麦槽 `#f4ebdc` + 琥珀金 `#f6c445` + 珊瑚/绯红印章），贴纸保留 `2.5px` 白边模切刀线。
- Do 采用外圆（`16px`）内方（`6px` 贴顶旁白格）骨骼，所有定量读数开启无衬线 `lining-nums tabular-nums`。
- Don't 混入发脏的数码荧光浅紫、电光紫或满屏高对比彩色波点背景，也不在正文字栈中使用 `Arial Rounded MT Bold`。
- Don't 连套三层以上大圆角胶囊，或在面向外部客户正式商务评审时强套漫画风（严肃汇报切 `cupertino-tonal`，工程寻优切 `spatial-studio`）。
