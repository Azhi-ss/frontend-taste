# Blanc Panel · 高定净白科幻光桌与悬停水光棱镜套件

本目录提供 `atelier-blanc`（`--theme blanc` / `couture` / `kinetic`）主题的**静态样式样张**与核心组件参考实现，严格遵循 85/10/5 净白摄影棚配比、`0px` 建筑直角裁剪、`45°` 旋转正方菱形几何母题与无衬线等高数字纪律，并为交互态预留完整的八维科幻动态类名钩子。

## 使用场景

- 旗舰模型与开源项目发布门面页、三维微观分子/材料光学表征展台及 Keynote 高动态交互原型。
- 首屏采用大留白纯白光桌舞台（`.ft-blanc-plinth`），四角锚定 `10px` 宽字距遥测坐标、旋转陀螺瞄准环与 `[ ⇄ ]` 方形热点，左侧配高对比度衬线刊头与光学游标折光尺（`.ft-blanc-vernier`）。
- 下屏采用静态 100% 锐利、悬停唤醒柔光窗水光折射与四角激光括号锁定的棱镜砖矩阵（`.ft-blanc-vitrine` / `.ft-blanc-tile`）与铂金音叉五折光谱柱（`.ft-blanc-spectrum`）。
- 内置与其他四套主题严格对位的 4 类叙事与证据原语：直角发丝线折叠档案抽屉（`.ft-blanc-drawer`）、双发丝线高定水洗标三态签（`.ft-blanc-pill`）、纯 CSS 光学游标增益对比尺（`.ft-blanc-vernier` / `.ft-blanc-ab`）与铂金竖轨演进时间轴（`.ft-blanc-timeline`）。

## 设计 Tokens

直接消费 `themes/atelier-blanc.md` 与 `tokens/atelier-blanc.dtcg.json` 定义的 `--design-*` 语义变量，零孤儿硬编码色值：

- 画布与面层：`#FCFDFF` 大皇宫冷净白光桌、`#EAEFF7` 天顶柔光渐变、`#FFFFFF` 棱镜砖实底、`#F6F8FC` 遥测浅槽、`#EEF3FB` 悬停水光折射高亮。
- 压舱与三态认知语义：
  - `data-state="fact"`（实测事实）：深墨 `#111318` 文字与 `2.5px` 左脊，纯白 `#FFFFFF` 织唛内底。
  - `data-state="assumption"`（机理/前置假设）：香槟铜 `#7A583B` 文字与左脊，`#FAF5EF` 珠光暖丝内底（对比度 `6.08:1` AA+）。
  - `data-state="unknown"`（物理边界/待测盲区）：冷岩蓝灰 `#465062` 文字与左脊，`#F3F6FB` 光学冷雾内底（对比度 `7.38:1` AAA）。
- 核心与对位四件套类名清单：
  - `.ft-blanc-plinth` / `.ft-blanc-reticle` / `.ft-blanc-vitrine` / `.ft-blanc-tile` / `.ft-blanc-bracket` / `.ft-blanc-spectrum`
  - `.ft-blanc-drawer` / `.ft-blanc-drawer__meta` / `.ft-blanc-drawer__body`（支持 `data-standalone="true"`）
  - `.ft-blanc-pill-group` / `.ft-blanc-pill[data-state="fact | assumption | unknown"]`
  - `.ft-blanc-vernier` / `.ft-blanc-ab` / `.ft-blanc-ab__row[data-winner="true"]` / `.ft-blanc-ab__fill[data-pct="..."]`
  - `.ft-blanc-timeline` / `.ft-blanc-timeline__step[data-step="kill | pivot | lock"]`

## 可访问性

- 展示标题使用高对比度时尚衬线，而一切定量指标、游标刻度与核验台账强制使用现代无衬线等高数字（`lining-nums tabular-nums`），物理单位降为 `400` 轻字重，次级文本 `#4E5462` 与微标 `#5C6474` 全部满足 WCAG AA `>=4.5:1`。
- 所有 `:hover` 水光折射、扫描光束与激光括号动效均包裹在 `@media (hover: hover) and (pointer: fine)` 内，绝不扭曲或模糊任何文字像素。
- 提供 `2px solid var(--design-primary, #111318)` 键盘 `:focus-visible` 焦点环，完整支持 `@media (prefers-reduced-motion: reduce)` 动效归零与 `@media (forced-colors: active)` 原生边框回退。
- `blanc-panel.html` 保留 `role="note"`，不含 `<script>` 标签，不含任何 `style=""` 内联样式属性。

## 参考实现

- `blanc-panel.css`：光桌外框、陀螺标尺舞台、悬停水光棱镜砖、铂金音叉光谱及 4 项对位叙事原语完整样式。
- `blanc-panel.html`：独立可预览的**静态样式样张**，演示对映体构象与离轴相位校准通用场景（已完全脱敏）。
