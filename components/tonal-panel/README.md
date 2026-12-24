# Tonal Panel · 精修银白汇报与定量大榜套件

本目录提供 `cupertino-tonal`（`--theme clean`）主题的**静态样式样张**与核心组件参考实现，严格遵循 90/5/5 白底压舱与控件/信号分离配比、`strong, b, th { font-weight: 600; }` 全局字重熔断、`22 / 16 / 13.5 / 12.5 / 11px` 严格 5 阶模数字号、`#f1f4f8` 零四边框投影级凹槽、`{12, 9, 8, 6, 5}px` 工程同心递减圆角与 `[data-surface]` 上下文变量级联。

## 使用场景

- FDE 交付阶段汇报、高管评审投屏、工艺包络校准简报与消融实验定量大榜。
- L1 白卡配 `1px` 光学微边，内嵌 KPI 槽与检视栏采用 `#f1f4f8` 零四边框、零阴影纯色阶下沉，消除卡片套娃。
- `#18181b` 深炭黑承担控件激活态（分段滑块、顶栏阶段签、`#01` 冠军秩块与遥测顶栏），`#0071e3` 专用于唯一主 CTA 与焦点数据曲线/标尺信号。
- 使用**无框单通道几何光学微标**（`.ft-tonal-pill`）替代圆角左粗边马卡龙糖果胶囊，区分实测事实（`●` 实心绿点）、模型外推（`○` 空心琥珀环）与贴红线风险（暗红圆点与红字）。
- 在主定量对比台账下方无缝挂接可折叠硬证据与安全口径抽屉（`<details class="ft-tonal-drawer">`）、纯 CSS A/B 收益对比条（`.ft-tonal-ab`）与定盘演进轴（`.ft-tonal-timeline`）。

## 设计 Tokens

直接对齐 `themes/cupertino-tonal.md` 与 `tokens/cupertino-tonal.dtcg.json`：

- 画布与面层：`#f4f6f9` 画布、`#ffffff` 主白卡（`1px rgba(15, 23, 42, 0.095)` 光学微边）、`#f1f4f8` 投影级无边框凹槽（`ΔL* >= 3.9`）、`#f5f7fb` 按需置顶基线行。
- 控件态与数据信号分离：`2%–5%` `#18181b` 深炭黑控件激活/压舱锚点；`#0071e3` 焦点数据信号与唯一主行动蓝。
- 无框单通道几何光学微标（`.ft-tonal-pill[data-state]`）：
  - `data-state="fact"`（实测事实 / 全项宽裕）：`6px` `#059669` 实心圆点 + 冷静中性墨色（`#1d1d1f` / `#475467`），零底色零边框。
  - `data-state="assumption"`（模型外推 / 临界注意）：`6px` `#d97706` `1.5px` 空心圆环 + 冷静中性墨色，零底色零边框。
  - `data-state="unknown"` / `risk`（贴红线零余量 / 待测盲区）：`6px` `#dc2626` 实心圆点 + `#b91c1c` 暗红字（`6.47:1` AA+）。
- 核心组件类名清单：
  - `.ft-tonal-stage` / `.ft-tonal-panel` / `.ft-tonal-kpi-card` / `.ft-tonal-well` / `.ft-tonal-sec-meta` / `.ft-tonal-segmented`
  - `.ft-tonal-drawer` / `.ft-tonal-drawer__meta` / `.ft-tonal-drawer__body`（支持 `data-standalone="true"`）
  - `.ft-tonal-pill-group` / `.ft-tonal-pill[data-state="fact | assumption | unknown"]`
  - `.ft-tonal-ab` / `.ft-tonal-ab__row[data-winner="true"]` / `.ft-tonal-ab__fill[data-pct="..."]`
  - `.ft-tonal-timeline` / `.ft-tonal-timeline__step[data-step="kill | pivot | lock"]`

## 可访问性

- 全量使用无衬线等高数字（`lining-nums tabular-nums`），次级文本 `#475467`（`6.97:1`）与辅助灰 `#586577`（`5.37:1`）在 `#f1f4f8` 凹槽底上全部大幅超越 WCAG AA `4.5:1` 门禁。
- 实心圆点（`fact`）与空心圆环（`assumption`）提供色彩 + 几何形状正交双编码，色觉障碍与黑白打印下均可辨识。
- 所有 `:hover` 包裹在 `@media (hover: hover) and (pointer: fine)` 内；提供 `:focus-visible` `2px solid #0071e3` 键盘焦点环、`prefers-reduced-motion: reduce` 与 `forced-colors: active` 完整回退。
- `tonal-panel.html` 保留 `role="note"`，不含 `<script>` 标签，不含任何 `style=""` 内联样式属性。

## 参考实现

- `tonal-panel.css`：去重精修后的完整舞台、无边框凹槽、炭黑分段滑块、无框光学微标及 4 项叙事原语样式。
- `tonal-panel.html`：独立可预览的**静态样式样张**，演示产线粒径与热工包络校准场景（已完全脱敏）。
