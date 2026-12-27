---
version: "alpha"
name: "Atelier Blanc Kinetic"
description: "Haute-couture white sci-fi light-table system uniting a scroll-scrubbed 3D porcelain stage, zero-drift stationary typography, solid white anti-overlap vitrine slabs, 1:1 Retina HiDPI instruments, and 3-band non-overlapping spectrum charts."
colors:
  primary: "#111318"
  secondary: "#4E5462"
  muted: "#5C6474"
  canvas: "#FCFDFF"
  zenith: "#EAEFF7"
  surface: "#FFFFFF"
  subtle: "#F6F8FC"
  prism-hover: "#EEF3FB"
  champagne-ink: "#7A583B"
  champagne-bg: "#FAF5EF"
  slate-ink: "#465062"
  slate-bg: "#F3F6FB"
  hairline: "#E1E5EE"
  on-dark: "#FFFFFF"
typography:
  couture-display:
    fontFamily: "'Didot', 'Bodoni 72', 'Cormorant Garamond', 'Playfair Display', 'Songti SC', 'Noto Serif SC', serif"
    fontSize: "54px"
    fontWeight: 400
    lineHeight: "56px"
    letterSpacing: "-0.015em"
  section-serif:
    fontFamily: "'Didot', 'Bodoni 72', 'Cormorant Garamond', 'Songti SC', 'Noto Serif SC', serif"
    fontSize: "28px"
    fontWeight: 400
    lineHeight: "34px"
    letterSpacing: "-0.01em"
  vitrine-kpi:
    fontFamily: "'Inter', -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'PingFang SC', system-ui, sans-serif"
    fontSize: "32px"
    fontWeight: 400
    lineHeight: "38px"
    letterSpacing: "-0.025em"
    fontFeature: "'lnum' 1, 'tnum' 1"
  body-md:
    fontFamily: "'Inter', -apple-system, BlinkMacSystemFont, 'SF Pro Text', 'PingFang SC', system-ui, sans-serif"
    fontSize: "13.5px"
    fontWeight: 400
    lineHeight: "22px"
    letterSpacing: "0px"
    fontFeature: "'lnum' 1, 'tnum' 1"
  numeral-sm:
    fontFamily: "'Inter', -apple-system, BlinkMacSystemFont, 'SF Pro Text', 'PingFang SC', system-ui, sans-serif"
    fontSize: "12.5px"
    fontWeight: 500
    lineHeight: "18px"
    letterSpacing: "0px"
    fontFeature: "'lnum' 1, 'tnum' 1"
  telemetry-xs:
    fontFamily: "'SF Mono', 'JetBrains Mono', SFMono-Regular, ui-monospace, Menlo, Consolas, monospace"
    fontSize: "10px"
    fontWeight: 500
    lineHeight: "14px"
    letterSpacing: "0.18em"
rounded:
  sharp: "0px"
  micro: "2px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "24px"
  xl: "48px"
  gutter: "16px"
motion:
  shutter-type:
    duration: "680ms"
    delay: "0ms"
    timingFunction: "cubic-bezier(0.16, 1, 0.3, 1)"
  laser-perimeter:
    duration: "950ms"
    delay: "0ms"
    timingFunction: "cubic-bezier(0.16, 1, 0.3, 1)"
  meniscus-tilt:
    duration: "140ms"
    delay: "0ms"
    timingFunction: "cubic-bezier(0.22, 1, 0.36, 1)"
  vernier-glide:
    duration: "440ms"
    delay: "0ms"
    timingFunction: "cubic-bezier(0.16, 1, 0.3, 1)"
components:
  light-table-canvas:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
    typography: "{typography.body-md}"
    padding: "24px"
  cyclorama-zenith-band:
    backgroundColor: "{colors.zenith}"
    textColor: "{colors.primary}"
    padding: "16px"
  telemetry-coordinate-bar:
    backgroundColor: "{colors.subtle}"
    textColor: "{colors.muted}"
    typography: "{typography.telemetry-xs}"
    height: "50px"
  vitrine-glass-slab:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.secondary}"
    typography: "{typography.vitrine-kpi}"
    rounded: "{rounded.sharp}"
    padding: "24px"
  vitrine-slab-hover:
    backgroundColor: "{colors.prism-hover}"
    textColor: "{colors.primary}"
    rounded: "{rounded.sharp}"
    padding: "24px"
  couture-dossier-drawer:
    backgroundColor: "{colors.subtle}"
    textColor: "{colors.primary}"
    typography: "{typography.numeral-sm}"
    rounded: "{rounded.sharp}"
    padding: "16px"
  care-label-fact:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sharp}"
    padding: "14px"
  care-label-mechanism:
    backgroundColor: "{colors.champagne-bg}"
    textColor: "{colors.champagne-ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sharp}"
    padding: "14px"
  care-label-boundary:
    backgroundColor: "{colors.slate-bg}"
    textColor: "{colors.slate-ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sharp}"
    padding: "14px"
  charcoal-overdrive-cta:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-dark}"
    typography: "{typography.telemetry-xs}"
    rounded: "{rounded.sharp}"
    height: "32px"
  vernier-gain-span:
    backgroundColor: "{colors.primary}"
    height: "3px"
  architectural-hairline:
    backgroundColor: "{colors.hairline}"
    height: "1px"
---
<!-- frontend-taste:v1 -->
# Atelier Blanc Kinetic · 高定净白科幻流体光桌主题

## Overview

融合巴黎高定白瓷秀场（Immersive Garden 大留白摄影棚与高对比度时尚衬线）、连续三维世界界面（Igloo Inc. / Lusion 光标物理场）与科幻电影纯白遥测光桌（GMUNK《Oblivion》旋转陀螺锁定环与 `1px` 建筑标尺）的第五极视觉系统（`--theme blanc` / `atelier-blanc` / `couture` / `kinetic`）。专职**旗舰模型与开源发布页首屏、三维分子/材料微观机理展台、Keynote 压轴高动态交互原型**；高频多筛选项日常排障让位给 `spatial-studio`，纯静态投屏大榜让位给 `cupertino-tonal`。

## Colors

严禁暗黑赛博霓虹或企业后台浅蓝底，全屏维持 **85% 高定净白系 + 10% 铂金冷雾 + 5% 深墨与香槟铜**：
- **Grand Palais Pure (`#FCFDFF`) & Softbox Zenith (`#EAEFF7`)**：天顶冷光平滑过渡至纯白展台 `#FFFFFF`，在光桌地面叠极淡 `1px` 建筑微网格与摄影棚铂金负补光轮廓，避免白瓷器物淹没于白底。
- **Obsidian Sumi (`#111318`) & Champagne Nacre (`#7A583B`)**：主文字、游标菱形与唯一主按钮锁死深墨 `#111318`（白字 `#FFFFFF` `18.6:1` AAA）；核心焦点原子、机理水洗标与均值基准采用低饱和香槟铜 `#7A583B`（配 `#FAF5EF` `6.08:1` AA+），边界提示用冷岩蓝灰 `#465062`（配 `#F3F6FB` `7.38:1` AAA）。

## Typography

执行**高定时尚衬线标题 + 无衬线等高数字 + 等宽遥测微标**三轨分工，并死守**零文字漂移纪律（Zero-Drift Label Integrity）**：
- 主舞台与章节标题采用高对比度现代衬线（`Didot` / `Bodoni 72` / `Cormorant Garamond` / `Songti SC`），允许斜体副词营造秀场刊头张力；四角锚点与底部遥测统一 `10px` 大写宽字距（`0.18em–0.26em`）等宽字体。
- 一切 KPI 指标（`32px/400`）、游标尺、光谱读数与台账表格强制现代无衬线 `lining-nums tabular-nums`（`fontFeature: "'lnum' 1, 'tnum' 1"`），物理单位降为 `400` 轻字重退后。
- **零文字漂移硬护栏**：严禁背景流体扭曲文字，严禁在三维主体上方绘制随投影晃动的悬浮文字引线，严禁按钮磁吸平移、滚动斜切（`skewY`）、卡片 `:hover` 三维翻转倾斜或柱顶读数随拨弦摆动；所有标签与读数必须 100% 锁定在静止像素坐标。

## Layout

打破首屏堆砌十几个圆角框的 SaaS 看板模板，采用**「首屏 80% 留白三维光桌舞台 + 下屏实心纯白棱镜陈列矩阵」**无重叠纵向叙事：
- **空间分栏与跨幕淡出防重叠**：首屏与三维拆解幕将全部控制卡收归左侧单栏，右侧完整留白给三维主体与实底边角热点（`[ ⇄ ]` / `[ + ]`）；当滚入下方数据矩阵与台账章节时，底层常驻 3D 与 HUD 画布自动平滑淡出（`opacity → 0.08 / 0`），彻底杜绝三维几何体穿透数据卡片。
- **图表三段式防重叠图例带（3-Band Disjoint Chart Geometry）**：一切音叉光谱（`.ft-blanc-spectrum`）与示波器画布必须通过 `1px` 细线物理隔离为互不侵入的三段纵向带——**① 顶部图例均值带（`0..32px`，`.ft-blanc-spectrum-head`）**独立放置量纲上限（`<460px` 窄屏自动隐藏左侧副标）与虚线均值说明（`--- SERIES · MEAN`），严禁把均值文字直接印在柱区 `meanY` 虚线上与各折柱顶读数撞车；**② 中部绘图/准星区（`plotTop >= 60px .. h - 32px`）**限幅柱高 `<=88%`（柱顶读数距顶栏分隔线留白 `>=20px`）并将示波器十字准星严格裁剪于上下分隔线内；**③ 底部坐标带（`h - 32px .. h`）**固定承载 `FOLD 0..4` 或参数摘要。`<=960px` 四列折为双列/单列，全视口零横向溢出。

## Elevation & Depth

常态全域**零厚重投影、零彩色胶囊、零透底撞字**：首屏粘性顶栏允许毛玻璃（`backdrop-filter: blur(20px)`），而**所有数据面板、棱镜砖（`.ft-blanc-tile`）、水洗标（`.ft-blanc-pill`）、档案抽屉（`.ft-blanc-drawer`）与固定底部遥测条（`.ft-blanc-telemetry-strip`）必须采用实心瓷白面**配 `1px solid #E1E5EE` 发丝线与 `inset 0 1px 0 #FFFFFF` 顶面微高光，严禁半透明卡片叠在三维线条上或透明 `position: fixed` 底部浮字遮挡滚动正文；立体纵深由天顶柔光箱光场、极轻落影与旗舰/常规的非对称瓷釉区分承担：旗舰砖（`data-flagship="true"`）配加深外框 `rgba(17, 19, 24, 0.22)`、暖瓷釉面（`#FFFFFF → #FDFBF8 → #F7EFE5`）与 `#111318` 深墨实心徽章/图标砖建立视觉锚点，常规砖保持冷白瓷面与 `#F1F5FA`/`#465062` 静默标签退后半阶。

## Shapes

全域执行 **`0px` 建筑直角裁剪纪律**（微标上限 `2px`），严禁 `12px–9999px` 圆角胶囊套娃与**外层卡片 `3px` 左侧粗色条**。卡片识别脊线统一置顶为 **`2px` 水平渐隐金属脊线**（普通铂金灰、香槟棕 `#7A583B` 或旗舰 `#111318 → #7A583B` 渐变）；图标采用 `40–42px` 无硬外框瓷釉凹槽（严禁图标或星标数字再套硬描边白框）；四角 `8–10px` 光学准星（`┌ ┐ └ ┘`）静止态默认 `opacity: 0`，仅在单卡悬停时 `180ms` 淡入；概念/领域砖右下角可置极淡线框几何水印（`0.055–0.085` 透明度）；舞台热点采用 `26×26px` 实白直角方框 `[ + ]` / `[ ⇄ ]`；游标锚点、时间轴锁定节点与光谱柱顶端统一使用 **`45°` 旋转正方菱形**作为全主题几何母题。

## Motion & Micro-interaction

**AI 自主高定科幻动态编码母法（克制静置默认态 + 零文字漂移八维物理引擎）**：构建交互展台或科学可视化时，冷启动必须默认处于克制的 **`1.0×` 静置高定态**（首帧读数直接静止呈现，不自动播放随机跳数、无限呼吸菱形或循环扫光），以单 `requestAnimationFrame` 主循环按需编排以下 **8 维可编程物理引擎**（至少实装 4 项，旗舰展台全量实装）：
1. **常驻世界画布与滚动爆炸拆解（World-as-Interface）**：将 WebGL/3D 画布设为 `position: fixed; inset: 0`，把滚动映射为柔和镜头俯仰与对称轴拆解量 `uExplode`（同步升起三维水晶环），并在滚入纯数据幕时自动跨幕淡出画布不透明度。
2. **湿白漆推脊 MatCap 与交互激波环**：维护独立高度图（不扭曲 DOM 文字），光标划过犁出温润白漆高光脊并以摄影棚球面 MatCap 着色；仅在用户点击或切换状态瞬间释放双层扩散激波环。
3. **`60fps` `3D → 2D` 纯几何陀螺锁定环（无浮动字标）**：每帧将三维焦点投影至二维屏幕坐标 `(sx, sy)`，仅绘制克制的 `1px` 几何刻度环与中心对焦方框，**严禁在三维画布上绘制随帧飘移的悬浮文字标注**（实时坐标统一写入底部实白遥测条）。
4. **焦点约束微光子环（Restrained Curl-Vortex Micro-Motes）**：严禁千级全屏漫天飞散粒子干扰阅读；仅在焦点局部轨道内约束 `<=60` 枚低不透明度微光子（`Curl-Vortex` 切向微流），随滚出舞台一并淡出。
5. **按需触发百叶窗跳字与滚轮数字（On-Demand Shutter & Odometer）**：仅在用户主动切换标本/队列时触发标题 `translateY(112%) rotateX(-72deg) → 0` 与 `420ms` 数字滚轮锁定至 `lining-nums tabular-nums`；冷启动首屏保持零闪烁直出。
6. **二阶欠阻尼游标弹簧（`a = -k(x - target) - c·v`）**：仅用真实弹簧积分驱动 `.ft-blanc-vernier` 菱形游标滑块过冲回弹；**所有按钮、面板与文字严禁磁吸位移或滚动倾斜**。
7. **平面零倾角水光棱镜砖（`.ft-blanc-tile`）**：全程锁定 `0deg` 文字平面（严禁 `rotateX/rotateY` 偏转字标）；`:hover`（包裹于 `@media (hover: hover) and (pointer: fine)`）仅更新平面 `--mx/--my` 柔光窗径向折射光斑、四角激光括号显形与单次柔光扫掠。
8. **`1:1` Retina 自适应耦合音叉（`.ft-blanc-spectrum`）与相空间示波器**：所有仪器 `<canvas>` 必须按 `getBoundingClientRect()` 与 `dpr = Math.min(devicePixelRatio || 1, 2.5)` 动态重设物理宽高并调用 `ctx.setTransform(dpr, 0, 0, dpr, 0, 0)` 消除横向拉伸发虚；音叉受拨时仅簧片曲线与 `45°` 菱形微振，**柱顶读数必须死锁于静止列中心 `cx`**，严格执行三段式防重叠图例带。完整支持 `prefers-reduced-motion: reduce`、`:focus-visible` 与 `forced-colors`。

## Voice & Content Strategy

- **语气**：克制、锋利的高定策展人与精密实验物理学家双声部——主标题凝练如秀场刊名，遥测微标只报精确坐标、统计显著性与物理量纲。
- **图表与版面保真**：一切 `<canvas>` 仪器强制 `devicePixelRatio` `1:1` CSS 像素坐标绘制，均值基准统一上移至独立顶部图例带，绝不压盖柱顶数字。

## Components

- **高定科幻流体光桌、防重叠三段式音叉谱与悬停水光棱镜套件**（参考实现：`components/blanc-panel/`）— 涵盖四角直角瞄准外框、常驻光桌舞台（`.ft-blanc-plinth` + 实白 `[ ⇄ ]` 方形热点）、零偏转平面水光棱镜砖（`.ft-blanc-vitrine` / `.ft-blanc-tile`）、带独立顶部均值图例带（`.ft-blanc-spectrum-head`）与 `1:1` 高清画布舱（`.ft-blanc-canvas-wrap`）的铂金音叉五折光谱（`.ft-blanc-spectrum`），以及实心纯白底部遥测条（`.ft-blanc-telemetry-strip`）。
- **4 项对位叙事与证据原语**（参考实现：`components/blanc-panel/`）：`.ft-blanc-drawer`（`<details>` 实白直角档案抽屉）；`.ft-blanc-pill[data-state="fact|assumption|unknown"]`（实底双发丝线高定水洗标三态签，深墨/香槟铜/冷岩灰 `2.5px` 左脊）；`.ft-blanc-vernier` / `.ft-blanc-ab`（`1px` 刻度光学游标尺 + `45°` 菱形锚点）；`.ft-blanc-timeline`（`1px` 铂金竖轨 + 零横移 `kill/pivot/lock` 节点）。

## Do's and Don'ts

- Do 首屏留出 75% 以上净白呼吸空间，卡片用顶部 `2px` 渐隐金属脊线、无框瓷釉图标槽与悬停显形光学准星；旗舰项配 `#111318` 深墨锚点徽章/图标砖与暖瓷釉面拉开主次。
- Do 死守零文字漂移、`<canvas>` `devicePixelRatio` + `setTransform` `1:1` 高清防拉伸、图表三段式独立顶部均值图例带，以及按真实数值比例伸缩的 `.ft-blanc-vernier` 光学游标尺。
- Don't 在外层卡片左侧画 `3px` 实心色条、给图标或星标再套一层硬描边白框、在卡片底部画与真实数值无关的假进度条，或在静止态满屏常驻四角准星。
- Don't 在三维模型上挂飘移文字引线、给按钮/卡片加磁吸漂移或三维文字偏转、把均值说明印在 `meanY` 柱区内撞字，或把整套主题漂白成无光桌质感的纯白极简风。
