# Component Modules

可复用组件的按需参考层。全局原则与设计 tokens 以 [DESIGN.md](../DESIGN.md)、[themes/](../themes/README.md) 及 [tokens/](../tokens/) 为准；这里保存可复制、可改造的零依赖模块，不引入重型组件框架。

## 模块索引

| 模块 | 主题亲和 | 类型 | 适用场景 | 参考实现 |
| --- | --- | --- | --- | --- |
| [Bubble](bubble/) | `comic` | HTML + CSS | 原生矢量硬阴影、真实边框拼接尖尾、单黄防撞局部黄标与带代码的对话漫画气泡 | [CSS](bubble/bubble.css) · [HTML](bubble/bubble.html) |
| [Comic Panel](comic-panel/) | `comic` | HTML + CSS | 外重内轻主工作台面板、底座锚定按压按钮组、零抖动 `#ffe998` 分段 Tab、`-2deg` 贴纸与弱线表格 | [CSS](comic-panel/comic-panel.css) · [HTML](comic-panel/comic-panel.html) |
| [Tonal Panel](tonal-panel/) | `cupertino-tonal` | HTML + CSS | `1px` 光学微描边与贴地微影白卡、`[data-surface]` 变量级联、同心 `8px/6px` 分段器、KPI 图标座/Sparkline/进度轨、`5%` `#18181b` 炭黑终端块与内联进度台账表 | [CSS](tonal-panel/tonal-panel.css) · [HTML](tonal-panel/tonal-panel.html) |
| [Tree Card](tree-card/) | `scholarly-atlas` | HTML + CSS | 四形正交（圆/菱/方/空心环）双编码微标、跨界 `.ft-port` 端口句柄、可折叠继承属性树卡片与青瓷视图胶囊 | [CSS](tree-card/tree-card.css) · [HTML](tree-card/tree-card.html) |
| [Evidence Card](evidence-card/) | `scholarly-atlas` | HTML + CSS | 古典三色 `Georgia` KPI 刊头、Tufte `<blockquote cite>` 溯源抽取卡片、零孤儿色矿物状态胶囊与 Booktabs 知识表格 | [CSS](evidence-card/evidence-card.css) · [HTML](evidence-card/evidence-card.html) |

## 模块契约

每个 `components/<slug>/` 目录保持扁平并包含：

- `README.md`：使用场景、设计 Tokens、可访问性、参考实现与来源。
- 一份最小参考实现：优先 HTML/CSS；只有交互语义确有需要时才引入框架代码。
- 使用 `--design-*` 语义变量消费 DESIGN / Theme tokens，不散落硬编码孤儿色值，不复制项目 API、状态管理、业务文案或机器路径。
- 覆盖长文本、窄屏（含移动端 `16px` 输入防缩放）、触屏 `:hover` 门控、`prefers-reduced-motion` 与 `forced-colors`；交互元素使用语义 HTML。

Agent 只读取与当前任务匹配的模块，不一次注入整个组件库。新增模块时更新本索引。
