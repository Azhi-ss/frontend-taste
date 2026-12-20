# Comic Panel · 外重内轻面板与底座锚定控件套件

面向 `comic` 默认主题的核心主面板与交互控件参考模块，涵盖「外重内轻」主容器、底座锚定按压按钮、零抖动分段切换器、单点微倾贴纸、触感输入框及零阴影内嵌数据表。

## 使用场景

- 个人效率工具、创意画板、科普游乐场与轻量工作台的主舞台骨架：外层面板采用 `18px` 圆角、`2px` 深紫墨线与 `6px 6px 0 0` 硬阴影；内部功能分区（`.ft-comic-zone`）与数据表（`.ft-comic-table-wrap`）严格退回 `12px` 圆角、`1px solid #dfd8ec` 浅紫灰弱边界且**零阴影**，表格数值列统一右对齐等高基线数字（`[data-align="num"]`）、物理单位降为 `400` 轻字重（`.ft-comic-unit`）、空值静音显示 `—`（`.ft-comic-empty`），彻底杜绝粗黑框套娃与符号胶囊雨。
- 符合真实贴纸物理的按钮组（`.ft-comic-btn`）：全屏唯一主操作用 `data-variant="primary"`（实心 `#ffd166` 配深紫墨字），辅助强调操作用 `data-variant="accent"`（实心 `#6c5ce7` 配纯白字），常规次级操作用纯白底。
- 面板内视图或状态筛选（`.ft-comic-tabs`）：未激活项预留 `1.5px` 透明边框防止切换抖动，激活项采用柔和暖黄 `#ffe998`（不与 `#ffd166` 主 CTA 撞色）。

## 设计 Tokens

组件统一消费 `--design-*` 语义变量；值由 [DESIGN.md](../../DESIGN.md) 与 [tokens/comic.dtcg.json](../../tokens/comic.dtcg.json) 提供。

| 组件变量 | DESIGN 来源 | 用途 |
| --- | --- | --- |
| `--design-surface` / `--design-raised` | `colors.background.*` | 主面板暖白底（`#fffdf7`）与内部分区/输入框纯白底（`#ffffff`） |
| `--design-highlight` / `--design-highlight-hover` | `colors.background.highlight*` | 唯一主 CTA 荧光黄（`#ffd166` → hover `#ffc642`，锁死 `#29243d` 字） |
| `--design-selected` | `colors.background.selected` | 分段 Tab 激活暖黄底（`#ffe998`，锁死 `#29243d` 字） |
| `--design-accent` / `--design-text-on-accent` | `colors.brand.accent` / `text.onAccent` | 紫色操作按钮（`#6c5ce7` 配 `#ffffff` 白字，`4.86:1` AA） |
| `--design-playful` / `--design-mint` | `colors.brand.*` | `-2deg` 单点非交互贴纸底色（`#ff8fa3` / `#2ec4a0`） |
| `--design-ink` / `--design-divider` | `colors.border.*` | 外层深紫墨线（`#29243d`）与内层弱分隔线（`#dfd8ec`） |
| `--design-shadow-offset-control` | `shadows.controlOffset` | 底座锚定标量偏移（`2px`：满足 $\vec{T} + \vec{S} = (2\text{px}, 2\text{px})$） |
| `--design-focus-ring` | `colors.border.focusRing` | 正交解耦的 `2px` 键盘焦点环（`#6c5ce7`） |

## 可访问性

- **底座锚定按压物理**：按钮常态 `translate(0, 0)` + `2px` 硬阴影，悬停半压 `translate(1px, 1px)` + `1px` 阴影，按下贴底 `translate(2px, 2px)` + `box-shadow: none`，右下阴影锚点全程静止不漂移；悬停态通过 `@media (hover: hover) and (pointer: fine)` 门控。
- **正交焦点环与对比度锁死**：`:focus-visible` 使用 `outline: 2px solid #6c5ce7; outline-offset: 2px`，既不覆盖 `box-shadow` 硬阴影也不与 `#29243d` 粗边框混成一团；所有亮色填充严格绑定深紫墨字（`6.74:1–12.28:1`）。
- 窄屏（`<=768px`）下输入框自动提升至 `16px` 字号防 iOS 自动放大，按钮与 Tab 触控高度提升至 `44px`；支持 `prefers-reduced-motion` 与 `forced-colors` 系统边框回退。

## 参考实现

- [comic-panel.css](comic-panel.css)：外重内轻面板、底座锚定按钮、零抖动分段 Tab、贴纸徽章、触感输入框与内层弱线表格样式。
- [comic-panel.html](comic-panel.html)：**纯 HTML + CSS 静态样式样张**（无 JS 状态脚本：原生 CSS 可直接体验按钮底座锚定按压物理，分段 Tab 切换与表单动作通过静态 DOM 属性示意）。

最小结构：

```html
<section class="ft-comic-panel">
  <header class="ft-comic-panel__head">
    <h2 class="ft-comic-title">任务面板</h2>
    <button type="button" class="ft-comic-btn" data-variant="primary">导出 PNG</button>
  </header>
  <div class="ft-comic-zone">内层 1px #dfd8ec 弱边界零阴影内容区</div>
</section>
```

来源：`DESIGN.md` Comic 风格主题核心套件沉淀模块。
