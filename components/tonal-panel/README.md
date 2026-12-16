# Tonal Panel · `[data-surface]` 无框色阶级联、同心控件与静音状态表模块

面向现代极简白底应用的双向无框色阶（`#f5f5f7 ↔ #ffffff`）嵌套容器、`[data-surface]` 变量级联 `isOnSurface` 反色表单、同心圆角分段控制器、iOS 阻尼开关、`⌘K` 命令浮层（`Overlay`）及「正常态静音、异常态着色」降噪数据表（v2.5）。

## 使用场景

- 应用外壳（`L0 #f5f5f7`）+ 纯白主工作区（`L1 #ffffff, 20px`）+ 内嵌 KPI 指标槽与详情抽屉（`L2 #f5f5f7, 14px`）+ 槽内备注卡片（`L3 #ffffff, 10px`）的四层无边框嵌套布局。
- 任意 DOM 嵌套深度的自适应表单与控件：容器声明 `data-surface="canvas" | "sidebar" | "surface" | "recessed" | "overlay"` 后，内部的 `.ft-tonal-input`、`.ft-tonal-btn`、`.ft-tonal-segmented` 与 `.ft-tonal-divider` 自动级联反色，无需脆弱的父子选择器硬绑定。
- 脱离文档流的 `⌘K` 命令菜单与弹出面板（`.ft-tonal-overlay`）：采用 `border: 1px solid transparent` 配 `0 0 0 1px rgba(0,0,0,0.06)` 复合空气阴影（Shadow-as-Border）。
- 评测批次、部署任务与日志列表：常规完成行仅显示 `6px` 绿点与次级灰字，仅 `running`、`review`、`failed`、`gain` 渲染 `6px` 软底色标签。

## 设计 Tokens

组件统一消费 `--design-*` 语义变量；色值由 [cupertino-tonal.md](../../themes/cupertino-tonal.md) 与 [tokens/cupertino-tonal.dtcg.json](../../tokens/cupertino-tonal.dtcg.json) 提供。

| 组件变量 | Theme 来源 | 用途 |
| --- | --- | --- |
| `--design-canvas` / `--design-surface` / `--design-recessed` | `colors.background.*` | 四层无框表面色阶（`#f5f5f7` / `#ffffff` / `#eaeaef`） |
| `--design-divider` / `--design-divider-on-canvas` | `colors.border.divider*` | 白底 `#efeff4` 与灰底自适应 `rgba(0,0,0,0.07)` 细线 |
| `--design-field-ring` | `shadows.fieldRing` | 无框输入框 `1px` 极微光学内环（`rgba(0,0,0,0.04)`） |
| `--design-selected` / `--design-accent-soft-ink` | `colors.brand.accentSoft*` | 导航与命令项无框冰蓝激活块（`#e8f2ff` / `#0051a8`） |
| `--design-accent` | `colors.brand.accent` | 全视口唯一实心主 CTA 与开启态 Switch 行动蓝（`#0071e3`） |
| `--design-text-primary` / `--design-text-secondary` | `colors.text.*` | 近黑主墨（`#1d1d1f`）与双底 AA 次级灰（`#6e6e73`） |
| `--design-radius-panel` / `inner` / `control` / `segment-thumb` / `xs` | `radius.*` | `20px → 14px → 10px → 7px（同心滑块）→ 6px` |
| `--design-shadow-overlay` | `shadows.overlay` | 浮层专属 Shadow-as-Border 空气微影 |

## 可访问性

- `#6e6e73` 次级文字在白底（`5.07:1`）与 `#f5f5f7` 灰槽（`4.66:1`）上双底通过 WCAG AA；自适应 `--_divider-color` 解决浅灰线在 `#f5f5f7` 容器内隐形的问题。
- 分段控制器支持 `role="tablist"` + `role="tab"` + `aria-selected`（内滑块 `outline-offset: -2px; z-index: 2` 防焦点环被外轨裁切）；拨杆开关使用 `role="switch"` + `aria-checked`。
- 所有 `:hover` 均包裹在 `@media (hover: hover) and (pointer: fine)` 内防止触屏点击粘滞；移动端（`<=768px`）输入框自动升至 `16px` 字号防止 iOS Safari 聚焦强行放大视口。
- `prefers-reduced-motion: reduce` 关闭过渡与浮层缩放；预设的 `border: 1px solid transparent` 在 `forced-colors: active` 下自动显形为 `CanvasText` 物理边界。

## 参考实现

- [tonal-panel.css](tonal-panel.css)：`[data-surface]` 变量级联、同心 `10px/7px` 分段器、Field/Switch/Kbd、`cmdk` 命令浮层与静音表格样式。
- [tonal-panel.html](tonal-panel.html)：零内联样式的独立评测工作台与命令浮层预览。

最小结构：

```html
<section class="ft-tonal-stage" data-surface="surface">
  <div class="ft-tonal-well" data-surface="recessed">
    <input class="ft-tonal-input" type="text" placeholder="灰槽内自动反色为纯白">
  </div>
  <span class="ft-tonal-status">已完成</span>
  <span class="ft-tonal-status" data-status="running">进行中</span>
</section>
```

来源：`Cupertino Tonal v2.5`（`themes/cupertino-tonal.md`）无框色阶级联与静音表格沉淀模块。
