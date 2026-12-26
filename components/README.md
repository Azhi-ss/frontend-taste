# Component Modules

按需读取的零依赖 HTML/CSS 参考模块，全局原则与令牌见 [DESIGN.md](../DESIGN.md)、[themes/](../themes/README.md) 与 [tokens/](../tokens/)。

## 模块索引

| 模块 | 主题 | 职责 | 参考实现 |
| --- | --- | --- | --- |
| [Bubble](bubble/) | `comic` | 实墨发言人铭牌、原生矢量硬阴影、CSS 边框尖尾与单黄防撞局部竖标对话气泡 | [CSS](bubble/bubble.css) · [HTML](bubble/bubble.html) |
| [Comic Panel](comic-panel/) | `comic` | 双层书页画板、白边贴纸、清线分镜格、电影票根折叠抽屉、三态书签徽章、收益落差条与演进轴 | [CSS](comic-panel/comic-panel.css) · [HTML](comic-panel/comic-panel.html) |
| [Tonal Panel](tonal-panel/) | `cupertino-tonal` | `1px` 光学微描边白卡、`[data-surface]` 级联、精密校准折叠抽屉、三态光学左脊微签、A/B 收益条与里程碑轴 | [CSS](tonal-panel/tonal-panel.css) · [HTML](tonal-panel/tonal-panel.html) |
| [Tree Card](tree-card/) | `scholarly-atlas` | 四形正交微标、跨界端口、多支汇合谱系边、书刊底线 Tab、正下方紧凑下拉（`.ft-atlas-select`）、`30×30px` 无框矢量图标与 `761–1180px` 视口内右停靠抽屉 | [CSS](tree-card/tree-card.css) · [HTML](tree-card/tree-card.html) |
| [Evidence Card](evidence-card/) | `scholarly-atlas` | 支撑结论锚点＋完整句左铜线引注、PDF 原文慢读流（换页去重＋碎片表重组）、默认单行收起轨迹（`.ft-atlas-drawer`＋书名化芯片）、三态书签方签、落差条与演进轴 | [CSS](evidence-card/evidence-card.css) · [HTML](evidence-card/evidence-card.html) |
| [Spatial Panel](spatial-panel/) | `spatial-studio` | `#F7FAFE` 折叠图标轨、零阴影指令舱、`6px` 同心光晕卡、含氧软槽折叠舱、科研边界微签、靛蓝增益条与寻优轴 | [CSS](spatial-panel/spatial-panel.css) · [HTML](spatial-panel/spatial-panel.html) |
| [Blanc Panel](blanc-panel/) | `atelier-blanc` | `0px` 直角高定净白光桌、陀螺标尺舞台、悬停水光棱镜砖、铂金音叉光谱、直角档案抽屉、双发丝线水洗标三态签与光学游标尺 | [CSS](blanc-panel/blanc-panel.css) · [HTML](blanc-panel/blanc-panel.html) |

## 模块契约

- 扁平目录 `components/<slug>/`，包含 `README.md`（四节）与零内联 `style=""` 的 **纯 HTML + CSS 静态样式样张**（不含业务 JS 状态机；交互态通过 DOM 属性或原生 CSS 伪类展示）。
- 五套主题在保持零视觉串味的前提下共享 **4 类对位叙事/证据原语**（折叠硬证据 `<details>` 抽屉、三态左脊认知微签 `data-state="fact|assumption|unknown"`、纯 CSS 基线增益对比条、三态演进时间轴 `data-step="kill|pivot|lock"`）。
- 统一消费 `--design-*` 语义变量（零硬编码孤儿色值，不含具体项目接口或私有业务规则），支持触屏 `:hover` 门控、窄屏 `16px` 输入、`prefers-reduced-motion` 与 `forced-colors`。
