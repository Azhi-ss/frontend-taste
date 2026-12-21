# Component Modules

按需读取的零依赖 HTML/CSS 参考模块，全局原则与令牌见 [DESIGN.md](../DESIGN.md)、[themes/](../themes/README.md) 与 [tokens/](../tokens/)。

## 模块索引

| 模块 | 主题 | 职责 | 参考实现 |
| --- | --- | --- | --- |
| [Bubble](bubble/) | `comic` | 实墨发言人铭牌、原生矢量硬阴影、CSS 边框尖尾与单黄防撞局部竖标对话气泡 | [CSS](bubble/bubble.css) · [HTML](bubble/bubble.html) |
| [Comic Panel](comic-panel/) | `comic` | 双层画册落影、2.5px 白边模切贴纸、贴顶旁白清线分镜格、燕麦 `#fbe28a` Tab 与等高数字表 | [CSS](comic-panel/comic-panel.css) · [HTML](comic-panel/comic-panel.html) |
| [Tonal Panel](tonal-panel/) | `cupertino-tonal` | `1px` 光学微描边白卡、`[data-surface]` 级联、KPI 微锚点、`5%` 炭黑终端与置顶基线表 | [CSS](tonal-panel/tonal-panel.css) · [HTML](tonal-panel/tonal-panel.html) |
| [Tree Card](tree-card/) | `scholarly-atlas` | 四形正交微标、跨界端口、多支汇合谱系边、无衬线等高数字与书刊底线 Tab | [CSS](tree-card/tree-card.css) · [HTML](tree-card/tree-card.html) |
| [Evidence Card](evidence-card/) | `scholarly-atlas` | 中文学科刊头、单色松烟墨 KPI、多源出处签、透明底左铜线引注与三列核验表 | [CSS](evidence-card/evidence-card.css) · [HTML](evidence-card/evidence-card.html) |
| [Spatial Panel](spatial-panel/) | `spatial-studio` | `#F7FAFE` 可折叠 `1.2px` 图标侧栏、`16px` 纯白浮岛、`20px` 零阴影指令舱与 `6px` 同心光晕卡 | [CSS](spatial-panel/spatial-panel.css) · [HTML](spatial-panel/spatial-panel.html) |

## 模块契约

- 扁平目录 `components/<slug>/`，包含 `README.md`（四节）与零内联 `style=""` 的 **纯 HTML + CSS 静态样式样张**（不含业务 JS 状态机；交互态通过 DOM 属性或原生 CSS 伪类展示）。
- 统一消费 `--design-*` 语义变量（零硬编码孤儿色值，不含具体项目接口或私有业务规则），支持触屏 `:hover` 门控、窄屏 `16px` 输入、`prefers-reduced-motion` 与 `forced-colors`。
