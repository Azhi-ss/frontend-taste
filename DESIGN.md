---
version: "2.5"
name: "Personal Frontend Taste & Comic Style"
slug: "personal-comic-taste"
updated: "2026-12-16"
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
# 我的前端审美与多主题规范（`DESIGN.md`）

> 一句话：**克制、耐看、反 AI 套路的个人审美底座，默认搭载 `comic` 漫画主题，并列提供 `cupertino-tonal` 纯净无框白底主题与 `scholarly-atlas` 温润博物图谱主题。**

### 两层与三主题注入规则

- **第一层 · 个人审美底座（全局常驻）**：无论构建落地页、对话应用、内容排版、小工具还是专业工作台，本文件的构图秩序、可观测尺度、反套路禁令、文案克制与可访问性规则始终生效（仅服从用户明确指令与宿主既有规范）。
- **第二层 · 并列视觉主题（`comic` 默认 / `cupertino-tonal` 纯净白底 / `scholarly-atlas` 学术图谱）**：个人创意界面默认用 `Comic`（配套 `tokens/comic.dtcg.json`）；现代 AI 产品、通用 SaaS 与苹果/谷歌式极简白底界面切 `themes/cupertino-tonal.md`（`--theme clean`）；知识图谱与科研政企工作台切 `themes/scholarly-atlas.md`（`--theme atlas`）；成熟宿主项目未要求换肤时仅注入第一层底座。
- **按需组件模块**：可复用元件（`bubble`、`comic-panel`、`tonal-panel`、`tree-card`、`evidence-card`）放在 `components/<slug>/` 中按需读取，全局规范不绑定单一业务骨架。

## 个人审美底座

### 构图与可观测尺度

1. **一屏一事，大胆只花在一处。** 每个视口只保留一个明确主焦点与一个主行动按钮（Primary CTA），其余元素退后保持安静；完稿前做一次减法，主动删掉一件纯装饰、不传达信息的元素。
2. **连续表面、外重内轻与严格对齐。** 优先用完整画布、4px 基线留白（`4 / 8 / 12 / 16 / 20 / 24 / 32 / 40 / 48`）与轻量弱分隔线（`1px solid #dfd8ec`）组织内部层次，同一版心左右边缘严格对齐；不做“万物皆切卡片”，更严禁重边框套重边框、阴影套阴影的“卡中卡套娃”。
3. **可验证的宽度与圆角层级。** 正文阅读单行控制在 `60–75` 英文字符（中文 `32–40` 字，约 `max-inline-size: 65ch`）以内，而数据表格、代码块与画布工具必须吃满可用容器宽度，不被正文窄列挤瘪；圆角随嵌套严格递减（外框 `18px` → 内层分区 `12px` → 按钮与输入框 `10px`），禁止内外同圆角。
4. **版式服从内容本质。** 按任务形态选择最自然的构图（叙事流、对话流、居中画布、分栏或真实界面切片），展示真实产品内容而非空洞概念插画，不把轻量页面硬塞进后台仪表盘网格。

### 反 AI 暗号清单（Anti-Tells）

- **禁廉价质感套路**：不使用蓝紫大渐变、毛玻璃（glassmorphism）、霓虹光晕、彩色弥散阴影、装饰性假图表或千篇一律的“三栏圆角图标特性卡”。
- **禁微排版暗号**：不在标题里专门挑单个词加斜体、换渐变色或换强调色；不在每个章节标题上方机械堆叠全大写字母小眉标（ALL-CAPS Eyebrow，如 `SECTION 01 // ...`）；非真实先后顺序的内容严禁硬标 `01 / 02 / 03`；不在所有按钮与链接末尾机械追加 `→`。

### 界面文案品味（UX Copy）

- **用户视角说人话**：使用用户一眼能懂的平实词汇，禁用“赋能、一站式、全链路、丝滑体验”等营销黑话，也不把底层实现词（如 Webhook/Payload）直接抛给普通用户；禁止编造虚假百分比、假趋势或客套填充语。
- **按钮即具体动作**：按钮统一采用“动词 + 具体对象”（如“保存修改”“导出 PNG”，不用含糊的“提交”“立即开启”），且按钮词根与后续反馈提示保持一致。
- **空态与报错指路不卖惨**：报错直接说明原因与可执行的下一步，不低声下气道歉（不写“哎呀出错了”）；空状态直接提供主操作入口或示例。

## Comic 风格主题

### 语义变量契约（`--design-*`）

顶部 YAML front matter 与 `tokens/comic.dtcg.json` 是唯一 Token 来源，统一映射为 `--design-*` 语义变量（“宿主变量 → 本地语义变量 → 字面值”回退）：

- **表面与前背景锁死**：`--design-canvas`、`--design-surface`、`--design-raised`、`--design-subtle`、`--design-selected`、`--design-highlight`（hover `#ffc642`）、`--design-hover`、`--design-ink`、`--design-divider`、`--design-accent`、`--design-playful`、`--design-mint`、`--design-text-{primary,secondary,tertiary,disabled,on-accent}`。**对比度硬约束**：`#ffd166`、`#ffe998`、`#ff8fa3`、`#2ec4a0` 上严禁配白字，必须配 `#29243d` 深紫墨（`6.74:1–12.28:1` AA/AAA）；仅实心 `#6c5ce7` 配 `#ffffff`（`4.86:1` AA）。
- **尺度、标量阴影与线宽**：`--design-radius-{xs,control,inner,panel,pill}`、`--design-space-{1..9}`、纯线宽 `--design-line-{divider,control,panel}`（`1px` / `1.5px` / `2px`）、标量偏移 `--design-shadow-offset-control: 2px` / `--design-shadow-offset-panel: 6px` 及完整四值硬阴影 `--design-shadow-{control,control-hover,panel}`。

### 色彩稀缺配额与表面层次

- **85 / 10 / 5 稀缺配额预算与单黄防撞**：整页保持约 **85%** 奶油纸画布与干净阅读表面（`#fff5df` / `#fffdf7` / `#ffffff`）、**10%** 深紫墨线与正文（`#29243d` / `#514a6b`）、**不超过 5%** 荧光与贴纸高光（`#ffd166` / `#ff8fa3` / `#6c5ce7` / `#2ec4a0`）。**实心铺满的荧光黄（`#ffd166`）每屏最多出现 1 处，严格留给唯一主行动按钮（Primary CTA）**；气泡重点态、提示框或标题强调一律用暖白底配**局部 `#ffd166` 竖向马克笔条（`4px`）或荧光笔底纹**，Segmented Tabs 激活项用柔和暖黄 `#ffe998`（未激活项预留 `1.5px solid transparent` 透明边防文字跳动），严禁与主按钮撞色。
- **奶油纸与点阵节奏**：底层为奶油纸（`#fff5df`）叠加低对比紫色 halftone 圆点（`#6c5ce7`，`18px` 间距、`1px` 点径、`9%` 透明度）。点阵只留在底层画布，阅读表面（`#fffdf7`）与抬升容器（`#ffffff`）保持纯色干净。
- **外重内轻的矢量墨线与硬阴影**：不用死黑 `#000`，统一用深紫墨（`#29243d`）定骨架。外层主面板（`18px` 圆角）用 `2px` 墨线配 `6px 6px 0 0` 矢量硬阴影；**内层功能分区、表格外框与分组行（`12px` 圆角）降级为 `1px solid #dfd8ec` 浅紫灰弱边界且严禁叠加阴影（`box-shadow: none`）**；按钮、输入框与漫画气泡使用原生矢量 `box-shadow: 2px 2px 0 0 #29243d`（严禁用 `filter: drop-shadow` 导致汉字光栅化发虚，气泡尖尾采用真实 CSS `border` 旋转拼接以原生穿透高对比模式）。
- **圆润标题与单点微倾**：标题与主按钮用 `ui-rounded` 圆体 `700/800` 字重，正文保持 `400`；每个主面板最多允许 **1 枚**非交互贴纸徽章（`#ff8fa3` 或 `#ffd166` 局部标）带 `-2deg` 微倾，按钮、输入框、文本段落与外框严禁旋转。

### 已知边界（Known Gaps）

- **默认仅亮色纸面**：Comic 奶油纸与深紫墨线专为亮色纸感校准；除非用户明确要求暗色模式，否则不自行捏造灰暗浑浊的“暗黑漫画主题”。
- **重密度区域自动收敛**：在密集数据表格、长文阅读器或复杂表单内部，统一退回 `#ffffff` 纯净底与 `1px solid #dfd8ec` 弱分隔线，自动关闭微倾贴纸与大块荧光色干扰。

## 交互与动效品味

- **动效只解释状态变化**：按压物理响应 `80ms cubic-bezier(0.2, 0, 0, 1)`，悬停与选中 `120ms`，视图过渡 `160ms`，展开 `180ms`、收起 `140ms`，字段更新柔和提示 `800ms`。
- **禁绝噪音与滚动套路**：禁止每滚一屏集体淡入上浮（section fade-up）、禁止给静态卡片加 hover 浮起、禁止无限呼吸灯、整页 shimmer 流光或夸张弹簧特效。
- **底座锚定按压物理（$\vec{T} + \vec{S} = \vec{O}$）**：启用 Comic 主题时，阴影底座锚定在纸面不动——可点击按钮常态 `translate(0, 0)` + `2px 2px 0 0 #29243d`；`:hover` 半程压下 `translate(1px, 1px)` + `1px 1px 0 0 #29243d`（主 CTA 切 `#ffc642`，次级按钮切 `#dff5ff`）；`:active` 完全贴合纸面 `translate(2px, 2px)` + `box-shadow: none`；严禁向左上漂移或对静态面板套位移。
- **保留用户上下文**：局部刷新或异步操作不得重置输入、选中项、展开态、滚动位置或焦点；复制与提交给出明确反馈。

## 响应式与可访问性

- **全视口无横向溢出**：桌面、平板与窄屏手机均无页面级横滚；超长 Token 局部断行（`overflow-wrap: anywhere`）或局部横滚；移动端输入框字号在窄屏自动守住 `16px` 防 iOS 自动缩放，触控热区不小于 `44×44px`。
- **正交焦点环与原生语义**：优先采用原生 `button`、`input`、`a`、`article`、`dialog` 与 `tablist`；`:focus-visible` 统一使用与 `box-shadow` 正交解耦的 `outline: 2px solid #6c5ce7; outline-offset: 2px`，既不覆盖硬阴影也不被深紫粗墨线吞没。
- **对比度与系统偏好**：正文对比度至少 `4.5:1`，大字与控件边界至少 `3:1`；`prefers-reduced-motion: reduce` 下移除位移动画；`forced-colors: active` 下移除硬阴影并回退系统边框（矢量 `border` 气泡尖尾自动映射 `CanvasText`）。

## 验收清单

- **3 秒主焦点与外重内轻**：首屏一眼看清唯一核心内容与单个主操作；外框 `2px + 6px` 硬阴影，内层 `12px` 分区与表格采用 `1px #dfd8ec` 弱边界且零阴影，无重黑框套娃。
- **零 AI 暗号与平实文案**：排查无毛玻璃、廉价渐变、标题单词斜体/变色、机械全大写眉标、假 `01/02/03` 编号、按钮尾随 `→` 或空洞营销黑话。
- **单黄防撞与底座锚定**：正文行宽不超过 `65ch`，圆角按 `18/12/10px` 递减；实心 `#ffd166` 仅用于唯一主 CTA，激活 Tab 用 `#ffe998` 无抖动切换，按钮按压符合 $\vec{T} + \vec{S} = (2\text{px}, 2\text{px})$ 底座锚定律。
- **多端与无障碍**：验证 `1440px`、`768px`、`390px` 无页面横滚，文字高清无 `drop-shadow` 发虚，纯键盘正交焦点环、`reduced-motion` 与 `forced-colors` 全部达标。
