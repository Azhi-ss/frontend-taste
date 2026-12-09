# Bubble · Comic 气泡

带深紫墨线、无模糊硬阴影和底部非对称直角尖尾的漫画气泡。它是轻量内容容器，不是卡片堆叠方案：一条消息或一个轻量提醒使用一个气泡即可。

## 使用场景

- 助手消息、状态说明、轻量提醒、角色对话、少量带代码的内容块。
- 默认尾部在左下（左侧垂直墨线 + 右侧斜切尖角）；`data-tail="right"` 镜像到右下，`data-align="end"` 控制整体右对齐。
- `data-tone` 提供默认（暖白）、`highlight`（暖白底 + 左侧 `4px` `#ffd166` 竖向马克笔条与标题荧光笔底纹，避免与页面唯一实心 `#ffd166` 主按钮撞色）、`accent`（淡薰衣草紫）、`success`（薄荷绿）四种语义。重要状态仍保留文字或图标，不只靠换色。
- 连续消息可设置 `data-tail="none"`，避免每个气泡都重复装饰。
- 大型表单、完整日志、复杂数据集合使用连续表面与 `1px #dfd8ec` 弱分隔线排版，不塞进气泡。

## 设计 Tokens

组件只消费 `--design-*` 语义变量；值由 [DESIGN.md](../../DESIGN.md) 的 YAML front matter 映射。

| 组件变量 | DESIGN 来源 | 用途 |
| --- | --- | --- |
| `--design-surface` | `colors.background.surface` | 默认与重点气泡暖白底 |
| `--design-highlight` | `colors.background.highlight` | 重点消息左侧 `4px` 竖标与标题荧光底纹 |
| `--design-subtle` | `colors.background.subtle` | 淡紫辅助语气 |
| `--design-success-bg` | `colors.semantic.successBackground` | 正向状态底色 |
| `--design-raised` | `colors.background.raised` | 嵌套代码块纯白底 |
| `--design-text-primary` | `colors.text.primary` | 正文 |
| `--design-text-secondary` | `colors.text.secondary` | 元数据 |
| `--design-ink` | `colors.brand.ink` | 墨线边框与直角尾巴轮廓 |
| `--design-line-divider` | `borders.lineWidth.divider` | 内部代码块 `1px` 虚线框宽 |
| `--design-line-control` | `borders.lineWidth.control` | 气泡 `1.5px` 边框线宽 |
| `--design-font-sans` | `typography.sans.family` | 正文字体 |
| `--design-font-mono` | `typography.mono.family` | 代码内容 |
| `--design-radius-panel` | `radius.panel` | 主圆角（`18px`） |
| `--design-radius-control` | `radius.control` | 内部代码块圆角（`10px`） |
| `--design-radius-xs` | `radius.xs` | 贴近尾巴一侧的收敛圆角（`6px`） |
| `--design-shadow-control` | `shadows.control` | 无模糊偏移硬阴影（`2px 2px 0`） |

`bubble.html` 顶部的 `:root` 变量块是按 `DESIGN.md` 契约生成的独立预览映射；生产实现统一从 DESIGN 语义变量注入，不维护第二套色板。

## 可访问性

- 使用 `article`、`p`、`time`、`pre > code` 等原生语义；消息列表需要实时播报时，在父级设置一个 `role="log" aria-live="polite"`，不要让每个气泡重复播报。
- 长文本和连续 token 会断行，代码区域只在自身横向滚动；气泡最大宽度受阅读行长与容器共同约束。
- 色调不是状态的唯一表达。按钮或链接放入气泡时保持原生交互与可见焦点。
- `prefers-reduced-motion` 关闭入场位移；`forced-colors` 下移除渐变背景与装饰阴影，将重点气泡转为 `4px` 实线左边框与标题下划线，保留高对比系统边框。

## 参考实现

- [bubble.css](bubble.css)：组件样式，纯 CSS 非对称直角尖尾与局部黄标，无 JavaScript 依赖。
- [bubble.html](bubble.html)：可直接打开的独立预览，包含唯一实心黄主按钮与四种气泡变体同屏防撞示例。

最小结构：

```html
<article class="ft-bubble" data-tone="highlight">
  <strong class="ft-bubble__title">重点消息</strong>
  <p>局部黄标强调重点，不与页面主按钮抢实心荧光黄配额。</p>
  <small class="ft-bubble__meta">刚刚</small>
</article>
```

来源：`DESIGN.md` v2.2 Comic 风格主题沉淀模块。
