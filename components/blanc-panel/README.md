# Blanc Panel · 高定净白科幻光桌与悬停水光棱镜套件

本目录提供 `atelier-blanc`（`--theme blanc` / `couture` / `kinetic`）主题的**静态样式样张**与核心组件参考实现，严格遵循 85/10/5 净白摄影棚配比、`0px` 建筑直角裁剪、`45°` 旋转正方菱形母题、**零文字漂移纪律**、**`1:1` Retina 自适应画布**与**图表三段式防重叠图例带**规范。

## 使用场景

- 旗舰模型与开源项目发布门面页、三维微观分子/材料光学表征展台及 Keynote 高动态交互原型。
- 首屏采用大留白纯白光桌舞台（`.ft-blanc-plinth`），控制卡统一收归左栏，右侧完整留白给三维主体、纯几何陀螺对焦环与实白 `[ ⇄ ]` 方形热点（`.ft-blanc-reticle`），严禁在三维几何体上方叠加随投影晃动的悬浮文字引线。
- 下屏采用 `100%` 实心纯白 `#FFFFFF` 底面的零偏转平面水光棱镜砖（`.ft-blanc-vitrine` / `.ft-blanc-tile`，悬停唤醒平面柔光折射与四角激光括号，文字保持 `0deg` 绝对静止）、三段式防重叠铂金音叉五折光谱（`.ft-blanc-spectrum-head` + `.ft-blanc-spectrum` + `.ft-blanc-spectrum__labels`）与 `1:1` 高清画布舱（`.ft-blanc-canvas-wrap`），滚入数据幕时底层三维背景画布自动淡出。
- 内置与其他四套主题严格对位的 4 类叙事与证据原语：实白直角折叠档案抽屉（`.ft-blanc-drawer`）、双发丝线高定水洗标三态签（`.ft-blanc-pill`）、纯 CSS 光学游标增益对比尺（`.ft-blanc-vernier` / `.ft-blanc-ab`）与零横移铂金竖轨演进时间轴（`.ft-blanc-timeline`），配实心纯白底部遥测状态条（`.ft-blanc-telemetry-strip`）。

## 设计 Tokens

直接消费 `themes/atelier-blanc.md` 与 `tokens/atelier-blanc.dtcg.json` 定义的 `--design-*` 语义变量，零孤儿硬编码色值：

- 画布与面层：`#FCFDFF` 大皇宫冷净白光桌、`#EAEFF7` 天顶柔光渐变、`#FFFFFF` 实心棱镜砖与底部遥测底条、`#F6F8FC` 遥测浅槽、`#EEF3FB` 平面悬停水光折射高亮。
- 压舱与三态认知语义：
  - `data-state="fact"`（实测事实）：深墨 `#111318` 文字与 `2.5px` 左脊，纯白 `#FFFFFF` 织唛内底。
  - `data-state="assumption"`（机理/前置假设）：香槟铜 `#7A583B` 文字、均值虚线图例与左脊，`#FAF5EF` 珠光暖丝内底（对比度 `6.08:1` AA+）。
  - `data-state="unknown"`（物理边界/待测盲区）：冷岩蓝灰 `#465062` 文字与左脊，`#F3F6FB` 光学冷雾内底（对比度 `7.38:1` AAA）。
- 核心与对位四件套类名清单：
  - `.ft-blanc-plinth` / `.ft-blanc-reticle` / `.ft-blanc-vitrine` / `.ft-blanc-tile` / `.ft-blanc-bracket` / `.ft-blanc-telemetry-strip`
  - `.ft-blanc-canvas-wrap`（配合 JS `devicePixelRatio` + `ctx.setTransform(dpr, 0, 0, dpr, 0, 0)` `1:1` 高清自适应重绘）
  - `.ft-blanc-spectrum-head` / `.ft-blanc-spectrum-scale` / `.ft-blanc-spectrum-mean` / `.ft-blanc-spectrum`（三段式纵向物理隔离，均值说明独立置顶不压柱顶读数，柱顶数值锁定静止列中心 `cx`）
  - `.ft-blanc-drawer` / `.ft-blanc-pill[data-state="fact | assumption | unknown"]` / `.ft-blanc-vernier` / `.ft-blanc-ab` / `.ft-blanc-timeline`

## 可访问性

- 展示标题使用高对比度时尚衬线，而一切定量指标、游标刻度与核验台账强制使用现代无衬线等高数字（`lining-nums tabular-nums`），物理单位降为 `400` 轻字重，次级文本 `#4E5462` 与微标 `#5C6474` 全部满足 WCAG AA `>=4.5:1`。
- 所有 `:hover` 水光折射与激光括号显形均包裹在 `@media (hover: hover) and (pointer: fine)` 内，禁止按钮磁吸漂移、滚动倾斜与卡片三维文字偏转，确保全站字标零漂移、零畸变。
- 提供 `2px solid var(--design-primary, #111318)` 键盘 `:focus-visible` 焦点环，`<460px` 窄屏自动折叠左侧次级量纲签防横向挤压，完整支持 `@media (prefers-reduced-motion: reduce)` 动效归零与 `@media (forced-colors: active)` 原生边框回退。
- `blanc-panel.html` 保留 `role="note"`，不含 `<script>` 标签，不含任何 `style=""` 内联样式属性。

## 参考实现

- `blanc-panel.css`：光桌外框、实白准星热点、零偏转水光棱镜砖、`1:1` 高清仪器舱、三段式防重叠音叉光谱、实心底部遥测条及 4 项对位叙事原语完整样式。
- `blanc-panel.html`：独立可预览的**静态样式样张**，演示对映体构象与三段式无重叠光谱校准通用场景（已完全脱敏）。
