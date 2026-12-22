---
version: "alpha"
name: "Atelier Blanc Kinetic"
description: "Haute-couture white sci-fi light-table system uniting a scroll-scrubbed 3D exploded porcelain stage, 60fps 3D-to-2D gyroscope reticles, curl-vortex photons, spring vernier calipers, and 3D specular vitrine slabs."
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
- **Obsidian Sumi (`#111318`) & Champagne Nacre (`#7A583B`)**：主文字、游标菱形与唯一主按钮锁死深墨 `#111318`（白字 `#FFFFFF` `18.6:1` AAA）；核心焦点原子、机理水洗标与陀螺副弧采用低饱和香槟铜 `#7A583B`（配 `#FAF5EF` `6.08:1` AA+），边界提示用冷岩蓝灰 `#465062`（配 `#F3F6FB` `7.38:1` AAA）。

## Typography

执行**高定时尚衬线标题 + 无衬线等高数字 + 等宽遥测微标**三轨分工，**严禁背景流体波纹扭曲任何 DOM 文字**：
- 主舞台与章节标题采用高对比度现代衬线（`Didot` / `Bodoni 72` / `Cormorant Garamond` / `Songti SC`），允许斜体副词营造秀场刊头张力；四角锚点与陀螺遥测统一 `10px` 大写宽字距（`0.18em–0.26em`）等宽字体。
- 一切 KPI 指标（`32px/400`）、游标尺、光谱读数与台账表格强制现代无衬线 `lining-nums tabular-nums`（`fontFeature: "'lnum' 1, 'tnum' 1"`），物理单位降为 `400` 轻字重退后。

## Layout

打破首屏堆砌十几个圆角框的 SaaS 看板模板，采用**「首屏 80% 留白三维光桌舞台 + 下屏建筑发丝线棱镜陈列矩阵」**纵向叙事：首屏四角仅锚定极简坐标与状态开关，左侧悬浮衬线刊头与 `.ft-blanc-vernier` 光学游标尺，右侧交由三维主体与陀螺瞄准环呼吸；下屏以 `1px` 直角网格铺开 `.ft-blanc-vitrine` 四列指标砖、`.ft-blanc-pill` 三列水洗标、`.ft-blanc-spectrum` 音叉光谱与 `.ft-blanc-drawer` 折叠台账。`<=960px` 四列折为双列/单列，全视口零横向溢出。

## Elevation & Depth

常态全域**零厚重投影、零彩色胶囊**：平面分区仅靠 `1px solid #E1E5EE` 发丝线、`rgba(255, 255, 255, 0.80)` 半透毛玻璃面板（`backdrop-filter: blur(20px)`）与双发丝线织唛内框建立秩序；立体纵深完全由背景三维摄影棚柔光箱高光、铂金负补光边缘以及悬停时唤醒的三维透视倾斜（`perspective(1100px)`）与柔光窗水光折射承担。

## Shapes

全域执行 **`0px` 建筑直角裁剪纪律**（微标上限 `2px`），严禁 `12px–9999px` 圆角胶囊套娃：光桌外框带 `10px` 直角瞄准折角（`┌ ┐ └ ┘`），舞台热点采用 `26×26px` 直角方框 `[ + ]` / `[ ⇄ ]`，而游标锚点、时间轴锁定节点与光谱柱顶端统一使用 **`45°` 旋转正方菱形**作为全主题几何母题。

## Motion & Micro-interaction

**AI 自主高定科幻动态编码母法（Agent Generative Kinetic Directives）**：当 Agent 基于本主题构建交互 Demo、发布页或科学可视化时，**严禁只写静态白卡片或单一 CSS 淡入**；必须在保持文字 100% 锐利可读的前提下，以单 `requestAnimationFrame` 主循环自主编排以下 **8 维可编程物理与着色器动态引擎**（至少实装 4 项，旗舰展台全量实装）：
1. **常驻世界画布与滚动爆炸拆解（World-as-Interface）**：将 WebGL/3D 画布设为 `position: fixed; inset: 0`，把页面滚动进度映射为镜头环绕俯仰与径向拆解量 `uExplode`（各子部件沿对称轴分离 `pos += dir * uExplode`，同步升起反向自旋三维水晶陀螺环）。
2. **湿白漆推脊 MatCap 与超音速激波环**：维护独立高度图（不扭曲 DOM 文字），光标划过犁出厚润高光白漆脊并以摄影棚球面 MatCap 着色；点击或切换状态时从交互点释放双层扩散圆环激波。
3. **`60fps` `3D → 2D` 实时投影陀螺锁定环与光子引线**：每帧将三维运动焦点投影至二维屏幕坐标 `(sx, sy)`，绘制反向旋转的 `1px` 游标刻度圆、虚线罗盘弧与直角折线引线，并令光子脉冲（`t = fract(time * 0.85)`）沿折线滑向实时坐标读数。
4. **千级涡流光子场（Curl-Vortex Photons）**：在前景透明 HUD 画布驱动 `800–1,400` 枚铂金与香槟微光子围绕焦点做切向涡旋，叠加光标速度尾流冲量（`v += pointerVel * falloff`）。
5. **三维百叶窗跳字与机械滚轮数字（Shutter Type & Cipher Odometer）**：主标题按字元包裹 `overflow: hidden` 执行 `translateY(112%) rotateX(-72deg) → 0`（`22ms` 错峰）；定量指标更新时运行 `420ms` 随机数字滚轮锁定至 `lining-nums tabular-nums`。
6. **二阶欠阻尼弹簧物理（`a = -k(x - target) - c·v`）**：用真实弹簧积分驱动 `.ft-blanc-vernier` 菱形游标过冲回弹、按钮 `75px` 磁吸力场位移以及快速滚动时的微倾角 `--scroll-skew`（限幅 `±1.8deg`）。
7. **三维透视悬浮水光棱镜砖（`.ft-blanc-tile`）**：常态 100% 静止锐利；`:hover`（包裹于 `@media (hover: hover) and (pointer: fine)`）实时计算 `--rx/--ry`（`±7deg`）与 `--mx/--my` 柔光窗径向折射光斑、四角激光括号收拢与垂直扫描光束。
8. **耦合谐振铂金音叉（`.ft-blanc-spectrum`）与相空间示波器**：将数据立柱建模为耦合阻尼弦（`y'' = -w²y - d·y' + kc(y_{L}+y_{R}-2y)`），鼠标横扫即拨弦起振，右侧配实时李萨如/测地线轨迹示波器。所有动效必须监听 `prefers-reduced-motion: reduce` 自动降增益或静止回退，并支持 `:focus-visible` 与 `forced-colors`。

## Voice & Content Strategy

- **语气**：克制、锋利的高定策展人与精密实验物理学家双声部——主标题凝练如秀场刊名，遥测微标只报精确坐标、统计显著性与物理量纲。
- **诚实边界**：不在首屏堆砌口号式大段说明文；深度台账收纳于折叠抽屉，并用三态水洗标坦诚并列已核验增益、核心机理与失效边界。

## Components

- **高定科幻流体光桌与悬停水光棱镜套件**（参考实现：`components/blanc-panel/`）— 涵盖四角直角瞄准外框、常驻光桌舞台（`.ft-blanc-plinth` + `[ ⇄ ]` 方形热点）、静态零畸变悬停水光棱镜砖（`.ft-blanc-vitrine` / `.ft-blanc-tile`，含四角激光括号与扫描光束）及铂金音叉五折光谱柱（`.ft-blanc-spectrum`）。
- **4 项对位叙事与证据原语**（参考实现：`components/blanc-panel/`）：`.ft-blanc-drawer`（`<details>` 直角发丝线档案抽屉，`+` 展开旋转 `45°`）；`.ft-blanc-pill[data-state="fact|assumption|unknown"]`（双发丝线高定水洗标三态签，深墨/香槟铜/冷岩灰 `2.5px` 左脊）；`.ft-blanc-vernier` / `.ft-blanc-ab`（`1px` 刻度光学游标尺 + `45°` 菱形锚点，支持 `data-pct` 纯 CSS 档位）；`.ft-blanc-timeline`（`1px` 铂金竖轨 + `kill/pivot/lock` 方块与 `45°` 菱形节点）。

## Do's and Don'ts

- Do 首屏留出 75% 以上净白摄影棚呼吸空间，在交互页实装多维物理动态（三维拆解、陀螺锁定环、弹簧游标、悬停水光砖与音叉拨弦）且保持文字零折射畸变。
- Do 全域坚持 `0px` 建筑直角、`45°` 菱形节点与无衬线 `lining-nums tabular-nums` 定量数字（单位 `400` 轻字重）。
- Don't 退回暗黑霓虹蓝紫背景、首屏塞满圆角彩色胶囊按钮，或只写死板无物理反馈的静态白卡片。
