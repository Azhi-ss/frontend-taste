# Tonal Panel · 无框色阶容器与静音状态表模块

面向现代极简白底应用的双向无框色阶（`#f5f5f7 ↔ #ffffff`）嵌套容器、`isOnSurface` 自动反色输入框、统一 `10px` 分段控制器，以及「正常态静音、异常态着色」降噪数据表。

## 使用场景

- 应用外壳（`L0 #f5f5f7`）+ 纯白主工作区（`L1 #ffffff, 20px`）+ 内嵌 KPI 指标槽与详情抽屉（`L2 #f5f5f7, 14px`）+ 槽内备注卡片与分段滑块（`L3 #ffffff, 10px`）的四层无边框嵌套布局。
- 置于白底与灰槽中可自动切换底色（无需 `1px` 线框描边）的搜索输入框与分段切换器。
- 评测批次、部署任务与日志列表：常规完成行仅显示 `6px` 绿点与次级灰字（无胶囊底色噪音），仅 `running`、`review`、`failed` 行展示 `6px` 圆角软底色标签。

## 设计 Tokens

组件统一消费 `--design-*` 语义变量；色值由 [cupertino-tonal.md](../../themes/cupertino-tonal.md) 提供。

| 组件变量 | Theme 来源 | 用途 |
| --- | --- | --- |
| `--design-canvas` | `colors.background.canvas` | 外层应用壳与 L2 内嵌指标槽（`#f5f5f7`） |
| `--design-surface` | `colors.background.surface` | L1 纯白主舞台与 L3 槽内反色卡片（`#ffffff`） |
| `--design-recessed` | `colors.background.recessed` | 灰底上的深一阶控件轨（`#eaeaef`） |
| `--design-selected` / `--design-accent-soft-ink` | `colors.brand.accentSoft*` | 导航与筛选无框冰蓝激活块（`#e8f2ff` / `#0051a8`） |
| `--design-accent` | `colors.brand.accent` | 全视口唯一实心主 CTA 行动蓝（`#0071e3`） |
| `--design-text-primary` | `colors.text.primary` | 近黑主墨（`#1d1d1f`，`16.8:1` AAA） |
| `--design-text-secondary` | `colors.text.secondary` | 双底过线次级灰（`#6e6e73`，`4.66:1–5.07:1` AA） |
| `--design-divider` | `colors.border.divider` | 列表水平细分割线（`#efeff4`） |
| `--design-radius-panel` / `inner` / `control` / `xs` | `radius.*` | `20px → 14px → 10px → 6px` 递减圆角 |

## 可访问性

- `#6e6e73` 次级文字在 `#ffffff` 与 `#f5f5f7` 两种底面上均通过 WCAG 1.4.3 AA（`>=4.5:1`），`#0071e3` 主按钮配白字达 `4.70:1` AA。
- 分段控制器使用原生 `button[aria-pressed]`，焦点态展示 `1px solid #0071e3` 边界与 `3px rgba(0, 113, 227, 0.24)` 外环；报错输入框关联 `aria-invalid="true"`。
- 窄屏（`<768px`）下侧栏与多列自动转为单列流式堆叠，表格外包局部横滚容器，超长参数开启 `overflow-wrap: anywhere`。
- `prefers-reduced-motion: reduce` 关闭过渡；`forced-colors: active` 自动为无框 `Surface` 容器、分段滑块、输入框与按钮补回 `1px solid CanvasText` 物理边界（选中态 `2px solid Highlight`）。

## 参考实现

- [tonal-panel.css](tonal-panel.css)：四层无框色阶嵌套、`isOnSurface` 反色输入、`10px` 精密控件与静音状态表样式。
- [tonal-panel.html](tonal-panel.html)：独立可打开的评测工作台切片预览。

最小结构：

```html
<section class="ft-tonal-stage">
  <div class="ft-tonal-well">
    <span class="ft-tonal-kpi__label">平均 Top-1 召回率</span>
    <strong class="ft-tonal-kpi__value">94.8%</strong>
  </div>
  <span class="ft-tonal-status">已完成</span>
  <span class="ft-tonal-status" data-status="running">进行中</span>
</section>
```

来源：`Cupertino Tonal v1.0`（`themes/cupertino-tonal.md`）无框色阶与静音表格沉淀模块。
