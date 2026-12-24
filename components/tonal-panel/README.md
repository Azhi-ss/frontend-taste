# Tonal Panel · 精修银白汇报与定量大榜套件

本目录提供 `cupertino-tonal`（`--theme clean`）主题的**静态样式样张**与核心组件参考实现，严格遵循 90/5/5 白底压舱与控件/信号分离配比、组件级 `strong, b, th { font-weight: 600; }` 字重熔断、`22 / 16 / 13.5 / 12.5 / 11px` 严格 5 阶模数字号、置于 L1 白卡内的 `#f1f4f8` 零四边框投影级凹槽、`{12, 9, 8, 6, 5, 2}px` 工程同心递减圆角与 `[data-surface]` 上下文变量级联。

## 使用场景

- FDE 交付阶段汇报、高管评审投屏、工艺包络校准简报与消融实验定量大榜。
- L1 白卡配 `1px` 光学微边，内嵌 KPI 槽与检视栏置于 L1 白卡内部，采用 `#f1f4f8`（`ΔL* = 3.93`）零四边框、零阴影纯色阶下沉，消除卡片套娃。
- `#18181b` 深炭黑承担控件激活态（分段滑块、顶栏阶段签、`#01` 冠军秩块与遥测顶栏），`#0071e3` 专用于唯一主 CTA 与焦点数据曲线/标尺信号。
- 使用**无框单通道三形正交光学微标**（`.ft-tonal-pill`）替代圆角左粗边马卡龙糖果胶囊，区分实测事实（`●` `#047857` 实心圆）、模型外推（`○` `#b45309` 真实边框空心环）与贴红线风险（`◆` `#b91c1c` `45°` 菱形与暗红字）。
- 在主定量对比台账下方无缝挂接可折叠硬证据与安全口径抽屉（`<details class="ft-tonal-drawer">`）、纯 CSS A/B 收益对比条（`.ft-tonal-ab`）与自适应底色光晕的定盘演进轴（`.ft-tonal-timeline`）。

## 设计 Tokens

直接对齐 `themes/cupertino-tonal.md` 与 `tokens/cupertino-tonal.dtcg.json`（三端单源零漂移）：

- 画布与面层：`#f4f6f9` 画布、`#ffffff` 主白卡（`1px rgba(15, 23, 42, 0.095)` 光学微边）、`#f1f4f8` 投影级无边框凹槽（`ΔL* = 3.93`）、`#f5f7fb` 按需置顶基线行、`#e6ebf2` 分段轨底。
- 控件态与数据信号分离：`2%–5%` `#18181b` 深炭黑控件激活/压舱锚点；`#0071e3` 焦点数据信号与唯一主行动蓝；`#64748b` 未高亮标尺填充与中性节点（对 `#e6ebf2` 轨底达 `3.91:1 >= 3.0:1`）。
- 无框单通道三形正交光学微标（`.ft-tonal-pill[data-state]`）：
  - `data-state="fact"`（实测事实 / 全项宽裕）：`6px` `#047857` 实心圆点（白底 `5.48:1`、凹槽 `4.97:1`）+ 冷静中性墨色（`#1d1d1f` / `#475467`）。
  - `data-state="assumption"`（模型外推 / 临界注意）：`6.5px` `#b45309` `1.5px border` 空心圆环（白底 `5.02:1`、凹槽 `4.55:1`）+ 冷静中性墨色。
  - `data-state="unknown"` / `risk`（贴红线零余量 / 待测盲区）：`5.5px` `#b91c1c` `45°` 旋转实心菱形 + `#b91c1c` 暗红字（白底 `6.47:1`、凹槽 `5.86:1`）。
- 核心组件类名清单：
  - `.ft-tonal-stage` / `.ft-tonal-panel` / `.ft-tonal-kpi-card` / `.ft-tonal-well` / `.ft-tonal-sec-meta` / `.ft-tonal-segmented`
  - `.ft-tonal-drawer` / `.ft-tonal-drawer__meta` / `.ft-tonal-drawer__body`（支持 `data-standalone="true"`）
  - `.ft-tonal-pill-group` / `.ft-tonal-pill[data-state="fact | assumption | unknown"]`
  - `.ft-tonal-ab` / `.ft-tonal-ab__row[data-winner="true"]` / `.ft-tonal-ab__fill[data-pct="..."]`
  - `.ft-tonal-timeline` / `.ft-tonal-timeline__step[data-step="kill | pivot | lock"]`

## 可访问性

- 全量使用无衬线等高数字（`lining-nums tabular-nums`），次级文本 `#475467`（凹槽 `6.84:1`）与辅助灰 `#525f71`（白底 `6.48:1`、凹槽 `5.87:1`、`#e6ebf2` 轨底 `5.40:1`）在所有浅色面层上全面超越 `>=5.37:1` AA+ 门禁。
- 实心圆（`fact`）、真实 CSS 边框空心环（`assumption`）与 `45°` 旋转菱形（`unknown`/`risk`）提供色彩 + 三种正交几何图形双编码，全部满足 WCAG 2.1 SC 1.4.11 `>=3.0:1` 非文本对比度并在 `forced-colors: active` 高对比模式下原生保持三形区分。
- 所有 `:hover` 包裹在 `@media (hover: hover) and (pointer: fine)` 内；提供 `:focus-visible` `2px solid #0071e3` 键盘焦点环与 `prefers-reduced-motion: reduce` 完整回退。
- `tonal-panel.html` 保留 `role="note"`，不含 `<script>` 标签，不含任何 `style=""` 内联样式属性。

## 参考实现

- `tonal-panel.css`：单源令牌对齐、独立组件字重熔断与 `--_surface-bg` 光晕自适应的完整样式实现。
- `tonal-panel.html`：独立可预览的**静态样式样张**，演示产线粒径与热工包络校准场景（已完全脱敏）。
