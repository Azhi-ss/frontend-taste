---
version: "2.4"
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
    hover: "#dff5ff"
  text:
    primary: "#29243d"
    secondary: "#514a6b"
    tertiary: "#6c6482"
    disabled: "#998faa"
  border:
    ink: "#29243d"
    divider: "#dfd8ec"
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
  fast: "120ms"
  normal: "160ms"
  expand: "180ms"
  collapse: "140ms"
  highlight: "800ms"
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
  control: "2px 2px 0 #29243d"
  panel: "6px 6px 0 #29243d"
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
- **第二层 · 并列视觉主题（`comic` 默认 / `cupertino-tonal` 纯净白底 / `scholarly-atlas` 学术图谱）**：个人创意界面默认用 `Comic`；现代 AI 产品、通用 SaaS 与苹果/谷歌式极简白底界面切 `themes/cupertino-tonal.md`（`--theme clean`）；知识图谱与科研政企工作台切 `themes/scholarly-atlas.md`（`--theme atlas`）；成熟宿主项目未要求换肤时仅注入第一层底座。
- **按需组件模块**：可复用元件（`bubble`、`tonal-panel`、`tree-card`、`evidence-card`）放在 `components/<slug>/` 中按需读取，全局规范不绑定单一业务骨架。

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

顶部 YAML front matter 是唯一 Token 来源，不在组件内散落硬编码色值。统一映射为以下 `--design-*` 语义变量（遵循“宿主变量 → 本地语义变量 → 字面值”回退）：

- **表面与色彩**：`--design-canvas`、`--design-surface`、`--design-raised`、`--design-subtle`、`--design-selected`、`--design-highlight`、`--design-hover`、`--design-ink`、`--design-divider`、`--design-accent`、`--design-playful`、`--design-mint`、`--design-text-{primary,secondary,tertiary,disabled}`、`--design-{success,warning,error}` 与 `--design-{success,warning,error}-bg`。
- **尺度、线宽与阴影**：`--design-radius-{xs,control,inner,panel,pill}`、`--design-space-{1..9}`（对应 `4px..48px`）、纯线宽 `--design-line-{divider,control,panel}`（`1px` / `1.5px` / `2px`）、复合边框 `--design-border-{divider,control,panel}`、阴影 `--design-shadow-{control,panel}`、字体 `--design-font-{sans,mono}` 与动效 `--design-motion-{fast,normal,expand,collapse,highlight}`。

### 色彩稀缺配额与表面层次

- **85 / 10 / 5 稀缺配额预算与单黄防撞**：整页保持约 **85%** 奶油纸画布与干净阅读表面（`#fff5df` / `#fffdf7` / `#ffffff`）、**10%** 深紫墨线与正文（`#29243d` / `#514a6b`）、**不超过 5%** 荧光与贴纸高光（`#ffd166` / `#ff8fa3` / `#6c5ce7` / `#2ec4a0`）。**实心铺满的荧光黄（`#ffd166`）每屏最多出现 1 处，严格留给唯一主行动按钮（Primary CTA）**；气泡重点态、提示框或标题强调一律使用暖白底配**局部 `#ffd166` 竖向马克笔条（`4px`）或荧光笔底纹**，严禁主按钮与大块黄色容器同屏抢戏。
- **奶油纸与点阵节奏**：页面底层为温暖奶油纸（`#fff5df`），叠加低对比紫色 halftone 圆点阵列（`#6c5ce7`，`18px` 间距、`1px` 点径、`9%` 透明度）。点阵只留在底层画布，阅读表面（`#fffdf7`）与抬升容器（`#ffffff`）保持纯色干净；长页面相邻区块交替使用画布底、暖白表面与淡薰衣草紫底（`#f5edff`）拉开节奏。
- **外重内轻的墨线与硬阴影层级**：不用死黑 `#000`，统一用深紫墨色（`#29243d`）定骨架。外层主面板（`18px` 圆角）用 `2px` 墨线配 `6px 6px 0` 硬阴影；**内层功能分区、表格外框与分组行（`12px` 圆角）降级为 `1px solid #dfd8ec` 浅紫灰弱边界且严禁叠加阴影（`box-shadow: none`）**；独立交互按钮、输入框与漫画气泡保留 `1.5px` 墨线配 `2px 2px 0` 硬阴影（气泡尾巴采用底部一侧垂直、一侧斜切的非对称直角漫画尖尾）。
- **圆润标题与受控微倾**：标题、重点名称与主按钮使用圆体无衬线（`ui-rounded`、圆体与中文黑体回退）及 `700/800` 高字重，正文保持 `400` 字重；代码与路径统一用等宽字体。荧光黄（`#ffd166`）马克笔横条与樱花粉（`#ff8fa3`）徽章可带约 `2°` 微旋转——**旋转严格限死在这两类点缀元素**，正文、表单与容器严禁歪斜。
- **清晰状态语义**：选中态用柔和暖黄（`#ffe998`）配墨线，悬停用清爽浅蓝（`#dff5ff`），正向语义用薄荷绿系（`#c9f6df` / `#087f5b`）；状态同时保留可读文字或图标，不只靠换色表达。

### 已知边界（Known Gaps）

- **默认仅亮色纸面**：Comic 奶油纸与深紫墨线专为亮色纸感校准；除非用户明确要求暗色模式，否则不自行捏造灰暗浑浊的“暗黑漫画主题”。
- **重密度区域自动收敛**：在密集数据表格、长文阅读器或复杂表单内部，统一退回 `#ffffff` 纯净底与 `1px solid #dfd8ec` 弱分隔线，自动关闭微旋转徽章与大块荧光色干扰。

## 交互与动效品味

- **动效只解释状态变化**：悬停与选中 `120ms`，视图过渡 `160ms`，展开 `180ms`、收起 `140ms`，字段更新单次柔和提示 `800ms`，位移控制在 `4px–8px` 以内。
- **禁绝噪音与滚动套路**：禁止每滚一屏集体淡入上浮（section fade-up）、禁止给所有静态卡片加 hover 浮起、禁止无限呼吸灯、整页 shimmer 流光、自动轮播或夸张弹簧特效；加载指示器只在真实请求期间出现。
- **实体贴纸按压手感**：启用 Comic 主题时，可点击按钮 hover 轻微抬起 `translate(-1px, -1px)` 并拉开硬阴影，active 按下 `translate(1px, 1px)` 并收拢阴影；普通静态容器不加位移。
- **保留用户上下文**：局部刷新或异步操作不得重置当前的输入、选中项、展开态、滚动位置或焦点；空数据、筛选无结果与加载失败文案彼此独立；复制操作给出真实成败反馈。

## 响应式与可访问性

- **全视口无横向溢出**：桌面、平板与窄屏手机均保持自然呼吸感，页面级绝不出现横向滚动条；超长链接、Token 或代码在局部容器内断行（`overflow-wrap: anywhere`）或局部横滚；触控热区不小于 `44×44px`。
- **原生语义与键盘可达**：优先采用原生 `button`、`input`、`a`、`article`、`dialog` 等语义元素，披露控件补齐 `aria-expanded`；焦点环清晰醒目（Comic 主题下为 `3px` `#6c5ce7` outline、`3px` offset）。
- **对比度与系统偏好**：正文对比度至少 `4.5:1`，大字与关键控件边界至少 `3:1`，改色必重测；`prefers-reduced-motion: reduce` 下移除位移动画直接展示终态；`forced-colors: active` 下移除装饰硬阴影并回退系统边框。

## 验收清单

- **3 秒主焦点与外重内轻**：首屏一眼看清唯一核心内容与单个主操作；内层 `12px` 分区采用 `1px #dfd8ec` 弱边界且零阴影，无重黑框套娃，并删掉多余纯装饰。
- **零 AI 暗号与平实文案**：排查无毛玻璃、廉价渐变、标题单词斜体/变色、机械全大写眉标、假 `01/02/03` 编号、按钮尾随 `→` 或空洞营销黑话。
- **单黄防撞与尺度达标**：正文行宽不超过 `65ch`（中文 `32–40` 字），圆角按 `18/12/10px` 递减；启用 Comic 主题时遵守 `85/10/5` 配额，实心 `#ffd166` 仅用于唯一主 CTA，重点气泡改用局部黄标。
- **多端与无障碍**：验证 `1440px`、`768px`、`390px` 无页面横滚，纯键盘可走通主流程，`reduced-motion`、`forced-colors` 与对比度全部达标。
