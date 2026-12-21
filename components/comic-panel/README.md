# Comic Panel · 画册主舞台、清线分镜、票根抽屉与科研叙事套件

面向 `comic` 默认主题的核心主舞台与科研科普叙事组件套件，融合电影同底色温矿物水粉、双层画册书页落影、`2.5px` 白边模切贴纸、法比清线贴顶旁白分镜格（含双伪元素 `45°` 钢笔排线阴影垫）、**电影票根撕线副联折叠抽屉**、**左书签实墨三态语义徽章**、**纯 CSS A/B 收益落差条**、**踩坑转向竖向演进轴**、底座锚定按钮与无衬线等高数字表。

## 使用场景

- **主画板与清线分镜（`.ft-comic-panel` / `.ft-comic-frame`）**：外层面板采用 `16px` 圆角、`2px` 墨线与双层书页落影；内部叙事画格采用 `6px` 直朗清线框与负外边距文档流贴顶旁白条（`.ft-comic-narrator`），重点胜出画格通过 `data-hatch="true"` 开启双伪元素 `45°` 钢笔排线阴影垫（`::after` 纯白遮罩底板确保排线绝不压字）。
- **电影票根撕线副联抽屉（`details.ft-comic-drawer`）**：紧跟在 `.ft-comic-frame` 或 `.ft-comic-zone` 下方时，自动消除上卡下圆角并以 `1.5px` 虚线裁切线 + 左右半圆票根打孔缺口连体挂载，0 JS 原生收起底层实验数据表与代码出处（单独放置时可加 `data-standalone="true"`）。
- **科研科普高频三小件**：
  - **三态语义书签徽章（`.ft-comic-pill`）**：端正零阴影、`1.25px` 清线墨边配 `3.5px` 左书签色脊，区分 `data-state="fact"`（事实）、`"assumption"`（假设/示意）与 `"unknown"`（未知/失效边界），防止页面滥用歪贴纸。
  - **A/B 收益落差对比条（`.ft-comic-delta`）**：通过 `--delta-pct` 纯 CSS 渲染基线短条与 `data-winner="true"` 琥珀金胜出长条，配 `.ft-comic-delta__chip` 实墨净收益牌（如 `+30.1 pp`）。
  - **踩坑转向演进轴（`.ft-comic-timeline`）**：`2px` 竖向实墨主轴配 `data-step="kill"`（证伪止损）、`"pivot"`（拆出转向）与 `"lock"`（锁死封版）三态圆点节点。
- **底座锚定按钮（`.ft-comic-btn`）、燕麦分段器（`.ft-comic-tabs`）与等高数字表（`.ft-comic-table`）**：唯一主 CTA 使用 `#f6c445`，分段激活项退半档至 `#fbe28a`，数值列严格右对齐 `lining-nums tabular-nums`。

## 设计 Tokens

组件统一消费 `--design-*` 语义变量；值由 [DESIGN.md](../../DESIGN.md) 与 [tokens/comic.dtcg.json](../../tokens/comic.dtcg.json) 提供。

| 组件变量 | DESIGN 来源 | 用途 |
| --- | --- | --- |
| `--design-surface` / `--design-raised` | `colors.surface` / `raised` | 主画板暖象牙白底（`#fffdf8`）与分镜/抽屉内页/表格纯白底（`#ffffff`） |
| `--design-subtle` | `colors.subtle` | 暖亚麻燕麦色槽位、旁白条与对比条底轨（`#f4ebdc`） |
| `--design-highlight` / `--design-selected` | `colors.highlight` / `selected` | 唯一主 CTA 琥珀金（`#f6c445`）与分段激活柔和蜂蜜黄（`#fbe28a`） |
| `--design-playful` / `--design-pop-crimson` / `--design-mint` | `colors.*` | `-2deg` 白边模切贴纸与转向节点矿物水粉色（`#ee7863` / `#c4284b` / `#52b788`） |
| `--design-success*` / `--design-warning*` / `--design-error*` | `colors.status*` | `.ft-comic-pill` 事实 / 假设 / 未知三态书签底色与文字色 |
| `--design-ink` / `--design-divider` | `colors.primary` / `divider` | 浓胡桃钢笔墨线（`#1f1a24`）与内层暖石细线（`#e4d9c8`） |
| `--design-focus-ring` | `colors.accent` | 按钮、Tab、输入框与抽屉 `<summary>` 的 `2px` 正交钴蓝焦点环（`#2b4c9b`） |

## 可访问性

- 原生 `<details>` + `<summary>` 键盘回车/空格即可开合票根抽屉，具备 `:focus-visible` `2px solid #2b4c9b` 正交焦点环；所有文本/背景对均满足 WCAG AA/AAA 对比度。
- 窄屏（`<=768px`）下输入框提升至 `16px` 字号，按钮与 Tab 触控高度提升至 `44px`；支持 `prefers-reduced-motion` 与 `forced-colors`（高对比下自动隐藏排线伪元素与票根缺口伪元素，回退为清晰系统边框）。

## 参考实现

- [comic-panel.css](comic-panel.css)：完整套件样式表（共 12 个组件原语）。
- [comic-panel.html](comic-panel.html)：**纯 HTML + CSS 静态样式样张**（无 JS 状态脚本、无内联 `style=""` 属性，可直接体验票根抽屉原生开合与按钮底座锚定按压物理）。

最小连体票根抽屉结构：

```html
<article class="ft-comic-frame">
  <span class="ft-comic-narrator">01 · 核心结论</span>
  <p>表层只讲大白话结论。</p>
</article>
<details class="ft-comic-drawer">
  <summary><span>硬证据副联 · 实验口径</span><span class="ft-comic-drawer__stub">撕开核验</span></summary>
  <div class="ft-comic-drawer__body">底层折叠同口径核验数据与来源路径。</div>
</details>
```

来源：`DESIGN.md` Comic 风格主题核心套件沉淀模块。
