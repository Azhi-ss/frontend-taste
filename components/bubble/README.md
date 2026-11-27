# Bubble · Comic 气泡

带墨线、硬阴影和小尾巴的漫画气泡。它是内容容器，不是卡片堆叠方案：一条消息或一个轻量提醒使用一个气泡即可。

## 使用场景

- 助手消息、状态说明、轻量提醒、角色对话、少量带代码的内容块。
- 默认尾部在左下；`data-tail="right"` 用于右侧消息，`data-align="end"` 控制整体对齐。
- `data-tone` 提供 `surface`、`highlight`、`accent`、`success` 四种语义。重要状态仍保留文字，不只换底色。
- 连续消息可设置 `data-tail="none"`，避免每个气泡都重复装饰。
- 大型表单、完整日志、复杂数据网格使用工作区，不塞进气泡。

## 设计 Tokens

组件只消费 `--design-*` 语义变量；值由 [DESIGN.md](../../DESIGN.md) 的 YAML front matter 映射。

| 组件变量 | DESIGN 来源 | 用途 |
| --- | --- | --- |
| `--design-surface` | `colors.background.surface` | 默认气泡底 |
| `--design-highlight` | `colors.background.highlight` | 重点消息 |
| `--design-list` | `colors.background.list` | 紫色辅助语气 |
| `--design-success-bg` | `colors.semantic.successBackground` | 正向状态 |
| `--design-text-primary` | `colors.text.primary` | 正文 |
| `--design-text-secondary` | `colors.text.secondary` | 元数据 |
| `--design-ink` | `colors.brand.ink` | 墨线与尾巴 |
| `--design-font-sans` | `typography.sans.family` | 正文字体 |
| `--design-font-mono` | `typography.mono.family` | 代码内容 |
| `--design-radius-panel` | `radius.panel` | 主圆角 |
| `--design-shadow-control` | `shadows.control` | 无模糊偏移阴影 |

`bubble.html` 顶部的少量字面变量只是独立预览映射；生产实现从 DESIGN 生成或映射变量，不把预览值当成第二套主题。

## 可访问性

- 使用 `article`、`p`、`time`、`pre > code` 等原生语义；消息列表需要实时播报时，在父级设置一个 `role="log" aria-live="polite"`，不要让每个气泡重复播报。
- 长文本和连续 token 会断行，代码区域只在自身横向滚动；气泡最大宽度受阅读行长与容器共同约束。
- 色调不是状态的唯一表达。按钮或链接放入气泡时保持原生交互与可见焦点。
- `prefers-reduced-motion` 关闭入场位移；`forced-colors` 移除装饰阴影并保留系统边框。

## 参考实现

- [bubble.css](bubble.css)：组件样式，无 JavaScript 依赖。
- [bubble.html](bubble.html)：可直接打开的独立预览，包含四种色调、右侧尾巴、长文本与代码内容。

最小结构：

```html
<article class="ft-bubble" data-tone="highlight">
  <p>这里是需要用户注意的一条真实消息。</p>
  <small class="ft-bubble__meta">刚刚</small>
</article>
```

来源：Comic Workbench 全局皮肤；2026-11-28 用户明确提出喜欢气泡组件并沉淀为模块。
