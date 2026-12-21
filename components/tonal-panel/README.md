# Tonal Panel · 精修银白汇报与定量大榜套件

本目录提供 `cupertino-tonal`（`--theme clean`）主题的**静态样式样张**与核心组件参考实现，严格遵循 90/5/5 白底压舱配比、字重 `600` 封顶、`12px → 9px → 8px → 6px → 5px` 工程同心递减圆角与 `[data-surface]` 上下文变量级联。

## 使用场景

- FDE 交付阶段汇报、高管评审投屏与消融实验定量大榜。
- 在主定量对比台账下方无缝挂接可折叠硬证据抽屉（`<details class="ft-tonal-drawer">`）。
- 使用三态左脊认知微签（`.ft-tonal-pill`）显式区分实测事实、前置假设与待测盲区。
- 使用纯 CSS A/B 收益对比条（`.ft-tonal-ab`）呈现基线与定盘候选差距，零 JS 与零内联样式。
- 使用演进轴（`.ft-tonal-timeline`）沉淀“剪枝 → 重标定 → 定盘”决策脉络。

## 设计 Tokens

直接复用 `themes/cupertino-tonal.md` 既有 YAML tokens，不引入孤儿色值：

- 画布与面层：`#f4f6f9` 画布、`#ffffff` 主白卡（`1px rgba(15, 23, 42, 0.075)` 光学微边）、`#f8fafc` 浅槽、`#f5f7fb` 置顶基线行。
- 压舱与行动：`<=5%` `#18181b` 深炭黑锚点、唯一 `#0071e3` 行动蓝。
- 三态认知语义：
  - `data-state="fact"`（实测事实）：文字 `#047857`，浅底 `#ecfdf5`，左脊 `#047857`。
  - `data-state="assumption"`（前置假设）：文字 `#92400e`，浅底 `#fff5e5`，左脊 `#d97706`。
  - `data-state="unknown"`（待测盲区）：文字 `#b91c1c`，浅底 `#ffefee`，左脊 `#dc2626`。
- 新增组件类名清单：
  - `.ft-tonal-drawer` / `.ft-tonal-drawer__meta` / `.ft-tonal-drawer__body`（支持 `data-standalone="true"`）
  - `.ft-tonal-pill-group` / `.ft-tonal-pill[data-state="fact | assumption | unknown"]`
  - `.ft-tonal-ab` / `.ft-tonal-ab__row[data-winner="true"]` / `.ft-tonal-ab__head` / `.ft-tonal-ab__label` / `.ft-tonal-ab__value` / `.ft-tonal-ab__unit` / `.ft-tonal-ab__badge` / `.ft-tonal-ab__badge--charcoal` / `.ft-tonal-ab__track` / `.ft-tonal-ab__fill[data-pct="..."]`
  - `.ft-tonal-timeline` / `.ft-tonal-timeline__step[data-step="kill | pivot | lock"]` / `.ft-tonal-timeline__head` / `.ft-tonal-timeline__title` / `.ft-tonal-timeline__meta` / `.ft-tonal-timeline__desc`

## 可访问性

- 全量使用无衬线等高数字（`lining-nums tabular-nums`），次级文本 `#525e6f` 与三态微签均满足 WCAG AA `>=4.5:1` 对比度。
- 所有 `:hover` 交互包裹在 `@media (hover: hover) and (pointer: fine)` 内。
- `.ft-tonal-drawer > summary:focus-visible` 提供 `2px solid var(--design-accent, #0071e3)` 键盘焦点环。
- 完整覆盖 `@media (prefers-reduced-motion: reduce)` 动效降级与 `@media (forced-colors: active)` 高对比度物理边框回退。
- `tonal-panel.html` 保留 `role="note"`，不含 `<script>` 标签，不含任何 `style=""` 内联样式属性。

## 参考实现

- `tonal-panel.css`：包含原有卡片/台账/终端样式以及 4 项新原语样式区块。
- `tonal-panel.html`：独立可预览的**静态样式样张**，演示产线粒径与边缘推理校准场景（已完全脱敏）。
