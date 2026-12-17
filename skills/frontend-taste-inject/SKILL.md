---
name: frontend-taste-inject
description: Load the user's personal frontend aesthetic taste and visual themes (default Comic style, Cupertino Tonal refined clean white style for FDE industrial briefings & modern SaaS, or Scholarly Atlas de-AI archival ontology style) before creating, changing, or reviewing UI, frontend, web pages, React/Vue components, CSS, FDE deployment briefings, SaaS dashboards, knowledge-graph workbenches, or visual styles (前端、页面、界面、组件、样式、审美、漫画风、FDE汇报、苹果风、精修白底、博物图谱风). Read DESIGN.md or themes/*.md tokens and layout rules before writing UI code.
---
# Frontend Taste Inject

在创建、修改或审查前端界面前，按场景加载个人前端审美底座与对应视觉主题（默认 `comic`、精修光学白底风 `cupertino-tonal` 或去 AI 味温润博物图谱风 `scholarly-atlas`），并在落代码前完成反套路自检。

## 步骤

1. **按任务场景选择单一匹配主题并运行脚本**（将 `<skill-dir>` 解析为本 `SKILL.md` 所在目录；若当前环境仅托管单文件 `SKILL.md`，则回退至 `${FRONTEND_TASTE_DIR:-$HOME/Projects/frontend-taste}/skills/frontend-taste-inject`）：

   ```bash
   # 默认：个人效率工具、创意产品、轻量应用 -> 加载 Comic 主题（DESIGN.md）
   python3 "<skill-dir>/scripts/inject.py"

   # FDE 工业驻场交付与高管评审汇报、现代 AI 产品、通用 SaaS 控制台、精修白底界面 -> 加载 Cupertino Tonal 主题
   python3 "<skill-dir>/scripts/inject.py" --theme cupertino-tonal
   # 简写：--theme clean 或 --theme cupertino

   # 知识图谱、本体档案工作台、AI4S 文献与标准溯源平台 -> 加载 Scholarly Atlas 主题
   python3 "<skill-dir>/scripts/inject.py" --theme scholarly-atlas
   # 简写：--theme atlas
   ```

2. **核对读取状态与标记**：确认输出包含 `[frontend-taste]`、`content_sha256=` 与 `<!-- frontend-taste:v1 -->`。
   - `source_status=live`：使用最新远端版本。
   - `source_status=offline_cache` 或 `source_status=local_workspace`：可用，同时告知用户当前使用的是本地校验缓存或本地仓库副本。
   - 若脚本退出码非零且无法读取本地规范，明确说明风格未加载，再按项目既有约束工作。

3. **按两层结构确定作用范围**（用户当前明确指令与宿主既有产品规范优先）：
   - **第一层 · 个人审美底座（始终生效）**：单一视觉焦点、连续表面与层级克制、`65ch` 阅读行宽与圆角严格递减、反 AI 暗号禁令、平实文案与无障碍底线。
   - **第二层 · 并列视觉主题（共用 `--design-*` 语义变量）**：
     - **`comic`（默认皮肤，v2.5）**：奶油纸 `#fff5df`、深紫矢量墨线 `#29243d`、外重内轻（外框 `2px + 6px` 硬阴影，内层 `1px #dfd8ec` 零阴影）、单黄防撞（实心 `#ffd166` 全屏最多 1 处主 CTA，Segmented Tab 激活项用 `#ffe998` 预留透明边零抖动）、底座锚定按压物理（$\vec{T} + \vec{S} = (2\text{px}, 2\text{px})$）与 `2px #6c5ce7` 正交焦点环。
     - **`cupertino-tonal`（精修光学白底皮肤，v2.6，FDE 工业汇报与现代 SaaS 首选）**：冷银白 `#f4f6f9` + 纯白 `#ffffff` 配 `1px rgba(15,23,42,0.075)` 光学微描边与贴地微影（防投屏泛白）、`12/9/8/6/5px` 干练工程同心圆角、`[data-surface]` 变量级联反色、KPI 淡彩 SVG 图标座 + 等比 Sparkline + 进度细轨 + 表内微型进度条、`5%` `#18181b` 深炭黑压舱锚点（阶段胶囊/激活筛选/边缘遥测终端窗）、主图表 `1:1` 高清 `<canvas>` 渲染（严禁 `<svg preserveAspectRatio="none">` 压扁圆点与拉扯刻度）以及全屏唯一 `#0071e3` 主 CTA。
     - **`scholarly-atlas`（温润博物图谱去 AI 味皮肤，v2.7）**：亚麻宣纸 `#f4f1ea`、象牙面板 `#fffcf6`、保留温润 `17/15/12/9/4px` 纸本圆角层级与暖铜选中框（`2px #b18a51`）、青瓷矿物绿 `#296b68` + 深红铜 `#965c39`、`Noto Serif SC` + `Georgia tabular-nums` 衬线混排、**四形正交**本体双编码（圆/菱/方/空心环）与跨界 `.ft-port` 端口句柄；**深度去 AI 味三铁律**：① 顶栏禁用全大写英文假眉标与彩虹三色数字（改用中文学科面包屑 + 统一松烟深墨 `#263b3a` 竖线分隔数字）；② 弃用满屏 `999px` 圆胶囊与 `✓/⚠/↳` 符号雨（改用青瓷书刊底线 Tab，常规已归档行平实留白，仅异常/推导行用 `4px` 档案方签）；③ 核验面板禁用假聊天气泡、豆绿底『』块与散乱胶囊标签云（改用条款定位顶栏 + 纯纸本左铜线引注 + 三列对齐字段核验表）。

4. **动笔前两步自检（Two-Pass Critique）**：
   - 本页唯一的视觉主舞台与单个主行动按钮是什么？
   - 若用 `comic`：是否守住外层 `2px + 6px` 矢量硬阴影（禁用 `filter: drop-shadow`）、内层 `1px #dfd8ec` 零阴影、亮色填充锁死深紫字、实心 `#ffd166` 全屏仅 1 处且按钮符合底座锚定按压？
   - 若用 `cupertino-tonal`：是否给白卡配齐 `1px` 光学微描边与贴地微影、圆角收紧至 `12/9/8/6px`、KPI 卡与台账表补齐微视觉锚点、引入 `<=5%` `#18181b` 炭黑压舱锚点，且主图表采用 `1:1` 高清渲染零拉伸变形（严禁 `preserveAspectRatio="none"`）？
   - 若用 `scholarly-atlas`：是否保留 `17/15/12px` 温润圆角与四形正交微标（指标空心环），同时清除了全大写英文假眉标、彩虹三色数字、满屏 `999px` 圆胶囊/`✓/⚠` 符号雨、假聊天气泡与散乱标签云（改用书刊底线 Tab、纯纸本引注与三列对齐核验表）？
   - 是否排除了毛玻璃炫光、廉价渐变、标题单词斜体变色、假 `01/02/03` 编号、按钮尾随 `→` 与空洞黑话？

5. **组件与 DTCG Tokens 按需读取**：先查 `--path components/README.md`，再按需读取 `comic-panel` / `bubble`（Comic）、`tonal-panel`（Cupertino Tonal）或 `tree-card` / `evidence-card`（Scholarly Atlas）；跨工具构建可读取 `--path tokens/comic.dtcg.json`、`tokens/cupertino-tonal.dtcg.json` 或 `tokens/scholarly-atlas.dtcg.json`。
