# Spatial Panel · 冰雾轻侧栏、零阴影指令舱与 `6px` 同心光晕卡套件

面向 `spatial-studio` 主题的纯 HTML + CSS 静态样式参考模块（不含业务 JS 状态机），提供 `#F7FAFE` 可折叠 `1.2px` 线性图标侧栏、`16px` 纯白浮岛画布、点阵柔光标题、`20px` 零阴影指令舱、`38px` `#F8F9FF` 无框快捷胶囊、规则确认条、`18px/12px/8px` 三层同心 `6px` 无阴影光晕卡与置顶基线/实测核对数据表。

## 使用场景

- AI4S 与工程研发协同空间外壳：左侧 `226px` `#F7FAFE` 冰雾轻导航（宿主切换 `.ft-spatial-app[data-collapsed="true"]` 或样张页纯 CSS 预览开关即可收窄为 `64px` 图标轨，自动隐藏标题/徽标并将图标居中）托起右侧 `#FFFFFF` `16px` 圆角、`1px solid #E5E6EB` 零阴影主画布。
- 受控指令输入与显式确认（`.ft-omnibox` + `.ft-confirm-strip`）：整合自然语言输入、底栏 `36px` 控件坞（`999px` `#F7F8FF` 模式滑块、域选择器、径向电光圆形发送钮）与 `#F8F9FF` 快捷胶囊；状态切换（如 `aria-pressed`、规则解析与重排）由宿主框架绑定。
- 候选方案审核与实测核对（`.ft-halo-grid` / `.ft-spatial-matrix`）：卡片悬停以 `18px` 外圈 `6px` `#F2F3F5` 光晕环反馈（选中 `data-selected="true"` 为 `#EAEEFF`，零位移零阴影），内嵌 `#F8F9FA` `8px` 无框参数槽与双排底栏；配套置顶基线参数明细表与实测回填对比表。

## 设计 Tokens

消费 `--design-*` 语义变量（零硬编码孤儿色值），定义见 [spatial-studio.md](../../themes/spatial-studio.md) 与 [spatial-studio.dtcg.json](../../tokens/spatial-studio.dtcg.json)。

| 组件变量 | 用途 |
| --- | --- |
| `--design-shell` / `--design-surface` | `#F7FAFE` 冰雾侧栏外壳与 `#FFFFFF` 浮岛/内卡表面 |
| `--design-nav-active` / `--design-slot` | `#EBEEF3` 侧栏激活底与 `#F8F9FA` 卡内 `8px` 无框参数槽 |
| `--design-halo-hover` / `--design-halo-selected` | `6px` 外圈无阴影光晕环（悬停 `#F2F3F5`、选中 `#EAEEFF`） |
| `--design-ice-pill` / `--design-ice-track` / `--design-action-pill` | `#F8F9FF` 快捷胶囊、`#F7F8FF` 滑块底轨与 `#F4F6F9` `26px` 药丸操作底 |
| `--design-accent` / `--design-verified` / `--design-warning` | `#3C49DD` 科研靛蓝、透明底 `#008022` 核准绿字与 `#B54E00` 边界提示 |
| `--design-charcoal-cta` / `--design-border` | `#1D2129` `36px` 胶囊主按钮与 `#E5E6EB` `1px` 细边框 |

## 可访问性

- 全组件使用无衬线 `lining-nums tabular-nums` 等高数字与 `400/500` 轻字重，物理单位（`.ft-halo-unit`）降为 `400` 退后；`#008022` 与 `#B54E00` 均通过 WCAG AA（`>=4.85:1`）。
- 支持 `aria-pressed`、`aria-current="page"`、`2px solid #3C49DD` 键盘焦点环、`@media (hover: hover) and (pointer: fine)` 门控、窄屏 `16px` 输入防缩放、`prefers-reduced-motion` 与 `forced-colors` 边框回退。

## 参考实现

- [spatial-panel.css](spatial-panel.css)：空间外壳、`64px` 折叠轨、点阵标题、指令舱、`6px` 同心光晕卡与数值表样式。
- [spatial-panel.html](spatial-panel.html)：**纯 HTML + CSS 静态样式样张**（无 JS 脚本：左上折叠开关通过 CSS `:has(:checked)` 预览 `64px` 图标轨，侧栏“实测回填核对”与卡片“参数明细”通过页内 `#anchor` + `:target` 跳转对应表格样张；指令解析、重排与审批导出为静态视觉按钮）。
