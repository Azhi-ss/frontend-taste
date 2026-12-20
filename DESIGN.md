---
version: "3.0"
name: "Personal Frontend Taste & Comic Style"
slug: "personal-comic-taste"
updated: "2026-12-19"
tags:
  - personal-taste
  - comic
  - anti-slop
  - tactile
  - accessible
colors:
  background:
    canvas: "#fff5df"
    surface: "#fffdf7"
    raised: "#ffffff"
    subtle: "#f5edff"
    selected: "#ffe998"
    highlight: "#ffd166"
    highlightHover: "#ffc642"
    hover: "#dff5ff"
  text:
    primary: "#29243d"
    secondary: "#514a6b"
    tertiary: "#6c6482"
    disabled: "#998faa"
    onAccent: "#ffffff"
  border:
    ink: "#29243d"
    divider: "#dfd8ec"
    focusRing: "#6c5ce7"
  brand:
    ink: "#29243d"
    accent: "#6c5ce7"
    accentHover: "#5b4bd6"
    playful: "#ff8fa3"
    mint: "#2ec4a0"
  semantic:
    success: "#087f5b"
    successBackground: "#c9f6df"
    warning: "#8a5300"
    warningBackground: "#fff0b8"
    error: "#bc365f"
    errorBackground: "#ffe1ec"
typography:
  sans:
    family: "ui-rounded, 'Arial Rounded MT Bold', 'PingFang SC', 'Microsoft YaHei', system-ui, sans-serif"
    weights: [400, 500, 600, 700, 800]
  numeral:
    family: "'Inter', -apple-system, BlinkMacSystemFont, 'SF Pro Text', 'PingFang SC', system-ui, sans-serif"
    variantNumeric: "lining-nums tabular-nums"
  mono:
    family: "SFMono-Regular, Cascadia Code, Consolas, monospace"
    weights: [400, 500]
  title: "24px/32px/800"
  heading: "20px/28px/800"
  body: "14px/22px/400"
  compact: "13px/20px/400"
  metadata: "12px/18px/400"
  code: "12px/20px/400"
radius:
  xs: "6px"
  control: "10px"
  inner: "12px"
  panel: "18px"
  pill: "999px"
motion:
  press: "80ms"
  fast: "120ms"
  normal: "160ms"
  expand: "180ms"
  collapse: "140ms"
  highlight: "800ms"
  easingPress: "cubic-bezier(0.2, 0, 0, 1)"
spacing:
  unit: "4px"
  scale: [4, 8, 12, 16, 20, 24, 32, 40, 48]
borders:
  divider: "1px solid #dfd8ec"
  control: "1.5px solid #29243d"
  panel: "2px solid #29243d"
  lineWidth:
    divider: "1px"
    control: "1.5px"
    panel: "2px"
shadows:
  inner: "none"
  controlOffset: "2px"
  panelOffset: "6px"
  control: "2px 2px 0 0 #29243d"
  controlHover: "1px 1px 0 0 #29243d"
  panel: "6px 6px 0 0 #29243d"
texture:
  halftoneColor: "#6c5ce7"
  halftoneGrid: "18px"
  halftoneDot: "1px"
  halftoneOpacity: "0.09"
---
<!-- frontend-taste:v1 -->
# 个人前端审美底座与 Comic 主题（`DESIGN.md`）

### 两层架构与四主题路由

- **第一层 · 通用审美底座**：跨主题共享构图秩序、尺度、数字排版、文案与无障碍底线（宿主已有成熟视觉规范时优先服从宿主）。
- **第二层 · 四主题按场景直选**：
  - `comic`（CLI 缺省）：日常效率小工具、对话/灵感流、任务闯关与机制科普游乐场（组件：`comic-panel`、`bubble`）。
  - `cupertino-tonal`（`--theme clean`）：FDE 汇报投屏、定盘对比看板与消融定量大榜（组件：`tonal-panel`）。
  - `scholarly-atlas`（`--theme atlas`）：知识图谱、谱系拓扑与文献/条款溯源慢读（组件：`tree-card`、`evidence-card`）。
  - `spatial-studio`（`--theme studio`）：AI4S 与工程研发日常工作台、指令输入与多方案筛选审核（组件：`spatial-panel`）。

## 个人审美底座

1. **一屏一主焦点。** 每屏保留唯一视觉主舞台与单个主行动按钮（Primary CTA），其余控件退后；完稿前删掉纯装饰元素。
2. **连续表面与外重内轻。** 用完整画布、4px 基线留白与 `1px` 弱分隔线组织内部层次，同版心边缘对齐；避免层层套框与阴影叠加。
3. **行宽、圆角递减与等高数字。** 说明正文单行不超过 `65ch`（中文 `32–40` 字），表格、代码与画布吃满容器宽度；圆角随嵌套递减。所有定量读数、编号与区间统一使用现代无衬线等高等宽数字（`lining-nums tabular-nums`，不使用高低错落的旧式衬线数字），物理单位降为 `400` 字重退后。
4. **纵向可扫视的数值对比。** 多方案或多批次参数比较采用置顶基线参照行 + 右对齐数值列 + 微增量角标，未变动或待填项以静音长横 `—` 表达，不堆叠横排参数胶囊墙。
5. **去模板套路与平实文案。** 不用大面积炫光渐变、毛玻璃、全大写英文假眉标、非顺序 `01/02/03` 编号或按钮尾随 `→`；界面只呈现业务对象与控件状态（只读、禁用、锁态），不把需求规则或底层实现词印成说明横幅；按钮采用“动词 + 具体对象”，禁用空洞营销词。

## Comic 风格主题

- **语义令牌映射**：YAML front matter 与 `tokens/comic.dtcg.json` 映射为 `--design-*` 变量。亮色填充（`#ffd166`、`#ffe998`、`#ff8fa3`、`#2ec4a0`）一律配深紫墨 `#29243d` 文字，仅实心 `#6c5ce7` 配白字。
- **85 / 10 / 5 配额与单黄防撞**：约 85% 奶油纸与白底阅读面、10% 深紫墨线与正文、不超过 5% 高光点缀。实心 `#ffd166` 每屏仅限唯一主 CTA；重点提示用暖白底配 `4px` 局部竖条，Segmented Tab 激活项用 `#ffe998`（未激活项预留透明边防跳动）。
- **外重内轻与矢量阴影**：底层画布 `#fff5df` 叠低对比圆点，内表面保持纯色；外框 `18px` 圆角配 `2px` 墨线与 `6px` 矢量硬阴影，内层分区与表格（`12px`）退回 `1px solid #dfd8ec` 弱边且零阴影；禁用 `filter: drop-shadow` 防文字发虚，每个面板最多 1 枚非交互贴纸带 `-2deg` 微倾。
- **适用边界**：默认仅亮色纸感；内嵌密集表格自动关闭贴纸与荧光块，收敛为纯白底与右对齐等高数字；面向外部严肃汇报或工程研发作业时切换其余三套主题。

## 交互与动效品味

- **短促状态反馈**：按压 `80ms`、悬停/选中 `120ms`、过渡 `160ms`；不做滚动集体上浮、静态卡片悬浮位移或呼吸流光；局部刷新保留输入、选中与滚动上下文。
- **底座锚定按压**：Comic 按钮阴影底座静止——常态 `translate(0, 0)` + `2px` 硬阴影，`:hover` 半压 `translate(1px, 1px)` + `1px` 阴影，`:active` 贴底 `translate(2px, 2px)` + `box-shadow: none`。

## 响应式与可访问性

- **多端防溢出与触控底线**：全视口无页面级横滚；窄屏输入框字号不小于 `16px` 防移动端自动缩放，触控目标不小于 `44×44px`，`:hover` 包裹在 `@media (hover: hover) and (pointer: fine)` 内。
- **原生语义与系统偏好**：优先原生语义标签；`:focus-visible` 采用与阴影正交的 `2px solid #6c5ce7` 外环；支持 WCAG AA 对比度、`prefers-reduced-motion` 与 `forced-colors` 边框回退。

## 验收清单

- 外框 `2px + 6px` 硬阴影，内层 `12px` 分区与表格 `1px #dfd8ec` 零阴影；实心 `#ffd166` 仅 1 处主 CTA，按钮按压底座不漂移。
- 正文 `<=65ch`，定量数字为无衬线 `lining-nums tabular-nums` 且单位 `400` 退后，参数表纵向对齐无胶囊墙，界面无自证规则横幅。
- 桌面与移动端无横向溢出，键盘焦点环、`reduced-motion` 与 `forced-colors` 生效。
