# Bubble · Comic 矢量漫画气泡

带深紫墨线、原生矢量无模糊硬阴影与真实 CSS 边框拼接尖尾的漫画气泡。它是轻量对话与提醒容器，不是全页卡片套娃方案。

## 使用场景

- 助手消息、状态说明、轻量提醒、角色对话及少量带代码片段的对话气泡。
- 默认尖尾在左下，支持 `data-tail="right"` 切换至右下（采用逻辑圆角属性自动适配 RTL/LTR）或 `data-tail="none"` 隐藏连续消息尾巴；内置 `min-inline-size: 4.5rem` 防止单字气泡尖尾刺穿圆角。
- `data-tone` 支持默认暖白、`highlight`（暖白底 + 左侧 `4px` `#ffd166` 马克笔竖标与标题荧光底纹，坚守单黄防撞）、`accent`（淡薰衣草紫）、`success`（薄荷绿）、`warning` 与 `error`。
- 内嵌代码块（`.ft-bubble__code`）遵循「外重内轻」铁律，退回 `1px solid #dfd8ec` 弱边界且零阴影。

## 设计 Tokens

组件统一消费 `--design-*` 语义变量；色值与尺度由 [DESIGN.md](../../DESIGN.md) 及 [tokens/comic.dtcg.json](../../tokens/comic.dtcg.json) 提供。

| 组件变量 | DESIGN 来源 | 用途 |
| --- | --- | --- |
| `--design-surface` | `colors.background.surface` | 默认与重点气泡暖白底（`#fffdf7`） |
| `--design-highlight` | `colors.background.highlight` | 重点消息左侧 `4px` 竖标与标题底纹（`#ffd166`） |
| `--design-subtle` | `colors.background.subtle` | 淡紫辅助语气底色（`#f5edff`） |
| `--design-raised` / `--design-divider` | `colors.background.raised` / `border.divider` | 内嵌代码块纯白底与 `1px` 弱分隔线（`#dfd8ec`） |
| `--design-ink` | `colors.brand.ink` | `1.5px` 墨线边框、尖尾边框与硬阴影色（`#29243d`） |
| `--design-line-control` | `borders.lineWidth.control` | 气泡与尖尾动态同步线宽（`1.5px`） |
| `--design-shadow-offset-control` / `--design-shadow-control` | `shadows.control*` | 原生矢量硬阴影（`2px 2px 0 0 #29243d`，禁用 `filter: drop-shadow`） |
| `--design-focus-ring` | `colors.border.focusRing` | 内部交互元素 `2px` 正交焦点环（`#6c5ce7`） |

## 可访问性

- 彻底移除 `filter: drop-shadow(...)` 与硬编码像素 `clip-path`，改用原生矢量 `box-shadow` 与真实 CSS `border-right` / `border-bottom` 旋转拼接尖尾：既杜绝光栅化导致的汉字亚像素抗锯齿发虚，又能随 `--design-line-control` 动态缩放。
- 使用 `article`、`p`、`time`、`pre > code` 原生语义；气泡内链接或按钮聚焦时展示 `2px solid #6c5ce7`（`outline-offset: 2px`）正交焦点环。
- `prefers-reduced-motion: reduce` 关闭入场位移；`forced-colors: active` 高对比模式下自动清除硬阴影，真实 CSS 边框绘制的尖尾原生映射为 `CanvasText` + `Canvas`，不会在系统高对比下消失。

## 参考实现

- [bubble.css](bubble.css)：原生矢量 `box-shadow`、真实边框拼接尖尾与单黄防撞局部黄标样式。
- [bubble.html](bubble.html)：**纯 HTML + CSS 静态样式样张**（无 JS 状态脚本：可直接体验主按钮底座锚定按压物理，并同屏对照四类气泡语义变体）。

最小结构：

```html
<article class="ft-bubble" data-tone="highlight">
  <strong class="ft-bubble__title">重点消息</strong>
  <p>局部黄标突出重点，把实心荧光黄留给页面唯一主 CTA。</p>
  <small class="ft-bubble__meta">刚刚</small>
</article>
```

来源：`DESIGN.md` Comic 风格主题沉淀模块。
