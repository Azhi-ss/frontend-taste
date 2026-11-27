---
version: "1.2"
name: "Comic Workbench · Personal Frontend Design System"
slug: "comic-workbench"
updated: "2026-11-28"
tags:
  - comic
  - productivity
  - master-detail
  - progressive-disclosure
  - accessible
colors:
  background:
    canvas: "#fff5df"
    surface: "#fffdf7"
    raised: "#ffffff"
    list: "#f5edff"
    selected: "#ffe998"
    highlight: "#ffd166"
    hover: "#dff5ff"
  text:
    primary: "#29243d"
    secondary: "#514a6b"
    tertiary: "#6c6482"
    disabled: "#998faa"
  brand:
    ink: "#29243d"
    accent: "#6c5ce7"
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
  mono:
    family: "SFMono-Regular, Cascadia Code, Consolas, monospace"
    weights: [400, 500]
  title: "24px/32px/800"
  sceneTitle: "22px/32px/800"
  body: "13px/20px/400"
  metadata: "12px/18px/400"
  evidence: "12px/20px/400"
radius:
  control: "10px"
  inner: "12px"
  panel: "18px"
  pill: "999px"
motion:
  fast: "120ms"
  scene: "160ms"
  expand: "180ms"
  collapse: "140ms"
  update: "800ms"
spacing:
  unit: "4px"
  scale: [4, 8, 12, 16, 20, 24, 32, 40, 48]
borders:
  control: "1.5px solid #29243d"
  panel: "2px solid #29243d"
shadows:
  control: "2px 2px 0 #29243d"
  panel: "6px 6px 0 #29243d"
texture:
  halftoneGrid: "18px"
  halftoneDot: "1px"
  halftoneOpacity: "0.09"
---
<!-- frontend-taste:v1 -->
# Comic Workbench · 我的前端设计系统（`DESIGN.md`）

> 起源：Herdr Arena Comic 主控台
>
> 一句话：**严肃、可信的生产工具信息架构，搭配明亮、有贴纸感的漫画皮肤。**

## 设计罗盘

1. **先美在秩序，再美在风格。** 首屏只有一个主焦点；标题、正文、元数据、证据各有稳定层级，避免整页都在争夺注意力。
2. **先介入，再现场，后证据。** 先回答“现在最需要关注什么”，再展示当前工作，最后提供路径、命令、JSON 等技术细节。
3. **活泼皮肤，克制结构。** 标题、选中项和关键提示可以俏皮；正文与技术信息仍遵守网格、对齐和可读性。
4. **连续表面优先。** 用完整工作区、分隔线和留白组织内容；统计带不是一排卡片，工作区里不做卡中卡。
5. **真实比热闹重要。** 缺失数据显示“未提供/未知”；状态同时有文字与图形；历史结果不冒充当前状态，不编造百分比、ETA、趋势或验收结论。
6. **反馈解释变化。** 动效只表达选中、展开、按压、刷新和新增提醒，不用持续运动制造“系统很活跃”的假象。

### 适用顺序

- 用户当前明确要求优先；其后是产品约束与本文件。
- 已有产品先沿用它的组件体系、语义 token 和品牌。本文件的信息层级、真实性、交互保留规则始终适用；Comic 皮肤默认用于新页面或用户要求漫画风时。
- 把偏好分成 **Core（通用交互）/ Comic（视觉皮肤）/ Domain（产品专属语义）**。Herdr 的 Gate、RESULT、Agent 状态与命令属于 Domain，不复制到普通产品。
- 可复用代码元件放在 `components/<slug>/`，按需读取模块 README 与实现；全局 tokens 仍以本文件 front matter 为准。

## 信息架构

### 生产力主控台默认骨架

```text
页头（一个标题 + 少量操作）
→ 一行最重要的介入/状态结论
→ 通道或上下文状态
→ 筛选 + 信息密度
→ 主工作区
   ├─ 列表：稳定名称、状态、摘要、时间
   └─ 工作现场：当前重点 → 详情 → 历史 → 技术证据
```

- 桌面主从两栏：宽屏列表约 360px，中等宽度约 300px，现场使用 `minmax(0, 1fr)`。
- 列表与现场可独立滚动，标题和关键摘要保持 sticky；短视口改为页面整体滚动，避免双层滚动陷阱。
- 统计是定位信息，不是视觉主角。只展示有真实来源的数据。
- 工作区内部用分隔线和 20–24px 留白分段，不堆叠无意义卡片、图表和装饰。
- 间距以 4px 为基线：`4 / 8 / 12 / 16 / 20 / 24 / 32 / 40 / 48`。
- 正文通常 `13px/20px`，元数据 `12px/18px`，证据使用 `12px/20px` 等宽字体；长路径和 token 使用 `overflow-wrap: anywhere`。

### 渐进披露

- 密度提供 **概览 / 标准 / 调试** 三档，默认标准；它改变字段和预览数量，不是缩放字体，也不隐藏关键警示。
- 关键警示拥有持久摘要；每个对象同时最多一个主要详情槽，展开新详情时收起旧详情。
- 自动优先级：**当前阻断 > 新鲜错误 > 当前工作 > 历史记录 > 技术证据**。历史结果不自动展开。
- 手动展开或手动全部收起优先于自动仲裁，并提供“恢复自动”。新警示以持久摘要出现，不打断用户正在阅读的详情。
- 长文本先按密度显示 4 / 8 / 12 行；显示全文后在最高 65vh 的区域内部滚动，附真实字符数与复制操作。

## Comic 视觉语言

### Token 使用

文档顶部的 YAML front matter 是色彩、排版、圆角、动效、间距、边框、阴影和纹理的唯一事实来源。实现时将这些值映射为项目的语义 CSS variables，避免在组件里散落字面色值。

- 组件消费语义 token；字面色值集中在主题层。宿主变量存在时采用“宿主语义变量 → 本地语义变量 → 字面 fallback”的适配思路。
- 页面底色是奶油纸，叠加低对比紫色 halftone 点阵：18px 网格、约 1px 点径、约 9% 透明度。点阵只放在画布，不干扰正文。
- 标题约 `24px/32px/800`，现场标题约 `22px/800`；700/800 只给标题、名称和少量控件，正文保持正常字重。
- 标题下可有一条轻微旋转的黄色荧光标记；徽章可用粉色和约 2° 旋转。旋转只用于这两个展示元素，正文与控件保持稳定。
- 主外框使用 2px 墨线和 6px 无模糊硬阴影；小按钮用 1.5px 墨线和 2px 硬阴影。分区可用淡紫虚线。
- 字体优先 `ui-rounded, "Arial Rounded MT Bold", "PingFang SC", "Microsoft YaHei", system-ui, sans-serif`；证据始终使用等宽字体。
- 选中行用黄色底、墨线和紫色偏移阴影；hover 用浅蓝底。状态 pill 同时保留可读文字，不能只靠颜色。
- Comic 的个性来自纸张、墨线、贴纸和局部荧光色，不使用玻璃拟态、霓虹光晕、彩色模糊阴影或装饰性大渐变。

## 交互逻辑

### 状态与刷新

- 首次加载才使用骨架；后续刷新保留最后成功的真实内容。
- 刷新不得重置选择、筛选、展开、滚动位置或焦点。失败时增加持久横幅，不清空列表、不把全部状态改成离线。
- 轮询采用 single-flight；页面隐藏时暂停，重新可见时立即刷新一次。自动刷新只更新小型状态文字。
- 空数据、筛选为空、离线无缓存、数据陈旧是四种不同状态，文案不能互换。
- 所有复制操作都有成功或失败反馈；失败时文本保持可选，不假报成功。

### 动效与按压

- 选中 120ms，现场切换 160ms，展开 180ms，收起 140ms；变化字段可高亮 800ms一次。
- 场景淡入并上移 4px，Toast 上移 8px；旋转 spinner 只存在于真实请求期间。
- 按钮 hover 可 `translate(-1px, -1px)` 并增加硬阴影，active 用 `translate(1px, 1px)` 和缩小阴影表现按压；此物理效果不扩展到所有容器。
- 不使用无限呼吸、整页 shimmer、自动轮播、弹簧 3D 或庆祝动画。

## 响应式与可访问性

- `≥1200px`：约 360px 列表；`900–1199px`：约 300px 列表；`<900px`：列表与现场单栏钻取，并提供返回。
- `<600px`：页面左右 12px，工具栏换行，密度控件独占一行，命令与复制操作可分行。
- 粗指针目标至少 44×44px；页面本身不横向滚动，只有确有必要的技术内容局部横滚。
- 使用语义 HTML 和原生 button/input。列表采用 listbox/option 时只保留一个 Tab 停点，支持方向键、Home/End；披露按钮带 `aria-expanded` 与 `aria-controls`。
- Comic 焦点使用 3px 紫色 outline、3px offset；自动刷新不移动焦点，也不反复播报。
- 正文对比度至少 4.5:1，大字、关键图形和控件边界至少 3:1；每次改色板都重新测量，不沿用上套色板的结论。
- `prefers-reduced-motion` 下直接呈现最终状态；`forced-colors` 下移除硬阴影，使用系统边框、文字和焦点表达状态。

## 验收清单

- **5 秒焦点**：首屏先看到最重要的介入或当前工作，而不是统计卡和调试字段。
- **30 秒理解**：无需翻找即可回答对象、状态、当前工作和下一步；缺失字段明确标注。
- 检查 1440、1024、899、390px；无页面横滚，移动端不隐藏警示，返回列表恢复滚动与焦点。
- 只用键盘完成筛选、密度调整、列表浏览、展开、复制和主要操作；刷新后焦点不丢。
- 验证真实空、筛选空、离线有缓存、离线无缓存、陈旧、长文本、无空格长 token。
- reduced-motion、forced-colors 和对比度均单独验收；颜色不是状态的唯一载体。
- 搜索并解释所有百分比、ETA、趋势、进度条和“成功”文案；没有原始依据就移除。
- 最终界面应像**有生命力的生产工具**：结构可信、视觉讨喜、细节安静，而不是密集调试面板或营销展示页。
