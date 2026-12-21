# Comic Panel · 双层书页画板、清线旁白分镜格与模切贴纸套件

面向 `comic` 默认主题的核心主舞台与交互控件参考模块，融合电影同底色温矿物水粉、双层画册书页落影、`2.5px` 白边模切贴纸、法比清线贴顶旁白分镜格（含 `45°` 钢笔排线阴影垫）、底座锚定按钮与无衬线等高数字表。

## 使用场景

- 机制科普白板、个人效率工具与灵感游乐场的主舞台骨架：外层面板（`.ft-comic-panel`）采用 `16px` 圆角、`2px` 浓钢笔墨线与双层画册落影（`3px` 燕麦纸夹层 + `1.5px` 墨边 + `7px` 实墨硬阴影）；内部叙事画格（`.ft-comic-frame`）采用**外圆内方**的 `6px` 直朗清线框与左上贴顶旁白条（`.ft-comic-narrator`），重点胜出画格通过 `data-hatch="true"` 开启 `45°` 钢笔排线阴影垫，常规功能分区（`.ft-comic-zone`）则退回 `1px solid #e4d9c8` 暖石细线零阴影。
- 道具级真·白边模切贴纸（`.ft-comic-sticker`）：自带 `2.5px` 纯白乙烯基留边（Kiss-Cut Rim）、`1.75px` 外围墨线刀口与 `3px` 独立落影（支持默认珊瑚红、`data-tone="crimson"` 孔版绯红与 `data-tone="mint"` 青瓷薄荷），告别像“写歪按钮”的裸胶囊。
- 底座锚定按钮（`.ft-comic-btn`）与暖燕麦分段器（`.ft-comic-tabs`）：唯一主 CTA 使用琥珀金 `#f6c445`（`3px` 实墨落影），次级强调按钮使用法式深钴蓝 `#2b4c9b`，分段激活项退半档至蜂蜜黄 `#fbe28a`，数据表数值列严格右对齐 `lining-nums tabular-nums`。

## 设计 Tokens

组件统一消费 `--design-*` 语义变量；值由 [DESIGN.md](../../DESIGN.md) 与 [tokens/comic.dtcg.json](../../tokens/comic.dtcg.json) 提供。

| 组件变量 | DESIGN 来源 | 用途 |
| --- | --- | --- |
| `--design-surface` / `--design-raised` | `colors.surface` / `raised` | 主画板暖象牙白底（`#fffdf8`）与内部分镜/表格纯白底（`#ffffff`） |
| `--design-subtle` | `colors.subtle` | 暖亚麻燕麦色槽位、旁白条与书页夹层（`#f4ebdc`，零数码冷紫） |
| `--design-highlight` / `--design-highlight-hover` | `colors.highlight*` | 唯一主 CTA 与胜出旁白格琥珀金（`#f6c445` → `#edb830`，锁死 `#1f1a24` 字） |
| `--design-selected` | `colors.selected` | 分段 Tab 激活柔和蜂蜜黄（`#fbe28a`） |
| `--design-accent` / `--design-text-on-accent` | `colors.accent` / `on-accent` | 深钴蓝辅助强调按钮（`#2b4c9b` 配 `#ffffff` 白字，`8.3:1` AA+） |
| `--design-playful` / `--design-pop-crimson` / `--design-mint` | `colors.*` | `-2deg` 白边模切贴纸三款矿物水粉底色（`#ee7863` / `#c4284b` / `#52b788`） |
| `--design-ink` / `--design-divider` | `colors.primary` / `divider` | 浓胡桃钢笔墨线（`#1f1a24`）与内层暖石细线（`#e4d9c8`） |
| `--design-focus-ring` | `colors.accent` | 正交解耦的 `2px` 钴蓝键盘焦点环（`#2b4c9b`） |

## 可访问性

- **底座锚定按压物理与正文字体排雷**：按钮右下阴影锚点在悬停半压与点击贴底时全程静止；正文与英文缩写彻底移除 `Arial Rounded MT Bold`，确保技术术语与等高数字清晰干练。
- **正交焦点环与高对比回退**：`:focus-visible` 使用 `outline: 2px solid #2b4c9b; outline-offset: 2px`；所有水粉填充与文本组合均满足 `5.61:1–16.2:1` WCAG AA/AAA 对比度。
- 窄屏（`<=768px`）下输入框自动提升至 `16px` 字号，按钮与 Tab 触控高度提升至 `44px`；支持 `prefers-reduced-motion` 与 `forced-colors`（高对比模式下自动隐藏排线阴影垫并映射为系统边框）。

## 参考实现

- [comic-panel.css](comic-panel.css)：双层画册落影、白边模切贴纸、贴顶旁白清线分镜格、底座锚定按钮、燕麦分段 Tab 与等高数字表格样式。
- [comic-panel.html](comic-panel.html)：**纯 HTML + CSS 静态样式样张**（无 JS 状态脚本：原生 CSS 可直接体验底座锚定按压物理，并展示两格清线分镜与工作台表格）。

最小结构：

```html
<section class="ft-comic-panel">
  <header class="ft-comic-panel__head">
    <div>
      <span class="ft-comic-sticker">★ 核心突破</span>
      <h2 class="ft-comic-title">机制分镜画板</h2>
    </div>
    <button type="button" class="ft-comic-btn" data-variant="primary">导出画板 PNG</button>
  </header>
  <article class="ft-comic-frame" data-hatch="true">
    <span class="ft-comic-narrator">01 · 关键结论 ★</span>
    <p>外圆内方清线分镜格与 45° 钢笔排线阴影垫。</p>
  </article>
</section>
```

来源：`DESIGN.md` Comic 风格主题核心套件沉淀模块。
