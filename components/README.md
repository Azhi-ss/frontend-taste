# Component Modules

可复用组件的按需参考层。全局原则与设计 tokens 以 [DESIGN.md](../DESIGN.md) 及 [themes/](../themes/README.md) 为准；这里保存可复制、可改造的小模块，不引入重型组件框架。

## 模块索引

| 模块 | 主题亲和 | 类型 | 适用场景 | 参考实现 |
| --- | --- | --- | --- | --- |
| [Bubble](bubble/) | `comic` | HTML + CSS | 消息、状态说明、轻量提醒、带代码内容的漫画气泡 | [CSS](bubble/bubble.css) · [HTML](bubble/bubble.html) |
| [Tree Card](tree-card/) | `scholarly-atlas` | HTML + CSS | 几何+色彩双编码本体语义微标、结构化继承属性树卡片、显式/继承实虚连线图例 | [CSS](tree-card/tree-card.css) · [HTML](tree-card/tree-card.html) |
| [Evidence Card](evidence-card/) | `scholarly-atlas` | HTML + CSS | AI 抽取问答溯源卡片、标准原文引用块、矿物语义状态胶囊与低噪知识表格行 | [CSS](evidence-card/evidence-card.css) · [HTML](evidence-card/evidence-card.html) |
| [Tonal Panel](tonal-panel/) | `cupertino-tonal` | HTML + CSS | 双向无框色阶舞台与内嵌槽、`isOnSurface` 反色输入框、`10px` 分段控制器及「正常态静音」数据表 | [CSS](tonal-panel/tonal-panel.css) · [HTML](tonal-panel/tonal-panel.html) |

## 模块契约

每个 `components/<slug>/` 目录保持扁平并包含：

- `README.md`：使用场景、设计 Tokens、可访问性、参考实现与来源。
- 一份最小参考实现：优先 HTML/CSS；只有交互语义确有需要时才引入框架代码。
- 使用 `--design-*` 语义变量消费 DESIGN / Theme tokens，不复制项目 API、状态管理、业务文案或机器路径。
- 覆盖长文本、窄屏、`prefers-reduced-motion` 与 `forced-colors`；交互元素使用语义 HTML。

Agent 只读取与当前任务匹配的模块，不一次注入整个组件库。新增模块时更新本索引。
