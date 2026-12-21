# Spatial Panel · 清透科研空间与寻优工作台组件套件

本目录提供 `spatial-studio`（`--theme studio` / `spatial` / `bohrium`）主题的**静态样式样张**与可复用 CSS 原语，服务「指令舱提约束 → 显式规则确认重排 → 成组方案对比放行 → 实测回填核对」闭环。

## 使用场景

- AI4S 与工业研发日常寻优工作台、实验参数对照与实测回填核对面板。
- 已有原语：`.ft-spatial-app` 可折叠冰雾侧栏、`.ft-omnibox` 零阴影指令舱、`.ft-confirm-strip` 显式规则确认条、`.ft-halo-card` 三层同心光晕卡、`.ft-spatial-table-wrap` 对齐矩阵。
- 新增 4 项叙事与证据原语：
  1. **`.ft-spatial-drawer`**：原生 `<details>` 含氧软槽折叠舱。紧跟在 `.ft-halo-card` 或 `.ft-spatial-table-wrap` 后时自动衔接底部 `12px` 圆角；独立使用时添加 `data-standalone="true"`。内部包含 `.ft-spatial-drawer__title`、`.ft-spatial-drawer__meta`（`JetBrains Mono` 等宽微签与 `▴/▾` 指示符）和 `.ft-spatial-drawer__body`。
  2. **`.ft-spatial-pill[data-state="fact | assumption | unknown"]`**：三态科研边界认知微签，以 `2.5px` 左侧指示脊区分湿实验实测（`fact`）、内插假设（`assumption`）与外推盲区（`unknown`）。
  3. **`.ft-spatial-ab`**：纯 CSS 科研靛蓝基线增益对比条。包含 `.ft-spatial-ab__row`（优胜行 `data-winner="true"`）、`.ft-spatial-ab__head`、`.ft-spatial-ab__badge`、`.ft-spatial-ab__track` 与 `.ft-spatial-ab__fill`。通过 `data-pct`（`28`/`40`/`52`/`60`/`68`/`76`/`84`/`92`/`96`）或 `--ab-pct` 控制宽度，无需内联 `style=""`。
  4. **`.ft-spatial-timeline`**：多轮寻优与实测回填演进轴。以 `1.5px` `#E2E7FF` 垂直导轨串联 `.ft-spatial-timeline__step`，通过 `data-step="kill | pivot | lock"` 区分越界剔除、约束收紧重排与实测放行锁定节点。

## 设计 Tokens

- 表面色阶：`#F7FAFE`（侧栏外壳）、`#FFFFFF`（纯白浮岛/内卡）、`#F8F9FA`（参数软槽）、`#F8F9FF`（折叠舱展开态/快捷胶囊）。
- 边框与光晕：`#E5E6EB`（`1px` 细边）、`#E2E7FF`（确认条/演进轴导轨）、`#EAEEFF`（选中同心光晕环）、`#F2F3F5`（悬停光晕环）。
- 强调与状态墨色：`#3C49DD`（科研靛蓝）、`#008022`（湿实验实测）、`#B54E00`（内插假设/边界提示）、`#C41C13`（外推盲区）。
- 圆角与字重：`18px / 12px / 8px / 6px / 4px` 同心圆角层级；正文与控件保持 `400 / 500`，全量无衬线 `lining-nums tabular-nums`。

## 可访问性

- 全域零投影（`box-shadow: none`）且严禁 `translateY` 悬浮跳动。
- 三态 `.ft-spatial-pill` 与 `.ft-spatial-ab__badge` 均满足 WCAG AA `>= 4.5:1` 文本对比度。
- 所有 `:hover` 规则包裹在 `@media (hover: hover) and (pointer: fine)` 内。
- `.ft-spatial-drawer > summary:focus-visible`、`.ft-spatial-ab__row:focus-visible` 与 `.ft-spatial-timeline__step:focus-visible` 提供 `2px solid #3C49DD` 键盘焦点环。
- 完整支持 `@media (prefers-reduced-motion: reduce)` 与 `@media (forced-colors: active)`。

## 参考实现

- `components/spatial-panel/spatial-panel.html`：脱敏烧结压密（`L2-048` / 方案 01 / 方案 02）静态样式样张，零 `<script>`、零内联 `style=""`。
- `components/spatial-panel/spatial-panel.css`：完整样式表与新增 4 原语规则。
- `themes/spatial-studio.md`：主题设计规范全文。
