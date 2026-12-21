# Bubble · 实墨铭牌与矢量尖尾漫画气泡

带胡桃钢笔墨线、实心墨底发言人铭牌（`.ft-bubble__speaker`）、原生矢量硬阴影与真实 CSS 边框拼接尖尾的图像小说（Graphic Novel）对话气泡。

## 使用场景

- 机制科普问答拆解、评审追问对白、助手提醒及少量带代码片段的轻量对话流。
- 默认尖尾在左下（尖尾所在角收束至 `4px`，其余三角保持 `14px` 形成漫画气泡张力），支持 `data-tail="right"` 切换至右下或 `data-tail="none"` 隐藏连续消息尾巴；内置 `min-inline-size: 4.5rem` 防止单字穿帮。
- `data-tone` 支持默认暖象牙白、`highlight`（暖羊皮底 `#fbf3e3` + 左侧 `4px` `#f6c445` 琥珀金竖标与标题荧光底纹，坚守单黄防撞）、`accent`（同色温暖亚麻燕麦底 `#f4ebdc`，告别显脏浅紫）、`success`、`warning` 与 `error`。
- 内嵌代码块（`.ft-bubble__code`）退回 `6px` 直朗微圆角、`1px solid #e4d9c8` 暖石细线且零阴影。

## 设计 Tokens

组件统一消费 `--design-*` 语义变量；色值与尺度由 [DESIGN.md](../../DESIGN.md) 及 [tokens/comic.dtcg.json](../../tokens/comic.dtcg.json) 提供。

| 组件变量 | DESIGN 来源 | 用途 |
| --- | --- | --- |
| `--design-surface` | `colors.surface` | 默认气泡与发言人铭牌反白文字暖象牙色（`#fffdf8`） |
| `--design-highlight` | `colors.highlight` | 重点消息左侧 `4px` 竖标与标题底纹（`#f6c445`） |
| `--design-subtle` | `colors.subtle` | 暖亚麻燕麦辅助语气底色（`#f4ebdc`） |
| `--design-raised` / `--design-divider` | `colors.raised` / `divider` | 内嵌代码块纯白底与 `1px` 暖石分隔线（`#e4d9c8`） |
| `--design-ink` | `colors.primary` | `1.75px` 墨线边框、实墨发言人铭牌与 `3px` 硬阴影色（`#1f1a24`） |
| `--design-line-frame` | `dimension.lineWidth.frame` | 气泡与尖尾动态同步线宽（`1.75px`） |
| `--design-focus-ring` | `colors.accent` | 内部交互元素 `2px` 正交深钴蓝焦点环（`#2b4c9b`） |

## 可访问性

- 彻底移除 `filter: drop-shadow(...)` 与 `Arial Rounded MT Bold` 正文字栈，改用现代无衬线字体、原生矢量 `box-shadow` 与真实 CSS `border-right` / `border-bottom` 旋转拼接尖尾，确保中英混排术语锐利清晰。
- 使用 `article`、`p`、`time`、`pre > code` 原生语义；气泡内交互控件聚焦时展示 `2px solid #2b4c9b`（`outline-offset: 2px`）正交焦点环。
- `prefers-reduced-motion: reduce` 关闭入场位移；`forced-colors: active` 高对比模式下自动清除硬阴影并保留真实边框尖尾与铭牌轮廓。

## 参考实现

- [bubble.css](bubble.css)：实墨发言人铭牌、原生矢量 `box-shadow`、真实边框拼接尖尾与单黄防撞局部黄标样式。
- [bubble.html](bubble.html)：**纯 HTML + CSS 静态样式样张**（无 JS 状态脚本：可直接体验主按钮底座锚定按压物理，并同屏对照问答铭牌与四类语义气泡）。

最小结构：

```html
<article class="ft-bubble" data-tone="highlight" data-tail="right">
  <span class="ft-bubble__speaker">A1 · 人话拆解</span>
  <strong class="ft-bubble__title">重点结论</strong>
  <p>局部琥珀金竖标突出重点，把实心黄留给页面唯一主 CTA。</p>
  <small class="ft-bubble__meta">刚刚</small>
</article>
```

来源：`DESIGN.md` Comic 风格主题沉淀模块。
