---
name: frontend-taste-inject
description: Load the user's personal frontend aesthetic taste and heuristically choose among three visual themes — Comic (playful tactile flat-ink), Cupertino Tonal (refined clean white for FDE briefings & modern engineering/SaaS), or Scholarly Atlas (de-AI warm archival paper for knowledge graphs & source traceability) — before creating, changing, or reviewing UI, frontend, web pages, React/Vue components, dashboards, or visual styles. Read DESIGN.md or themes/*.md before writing UI code.
---
# Frontend Taste Inject

在创建、修改或审查前端界面前，加载个人审美底座，并在三套视觉主题（`comic` / `cupertino-tonal` / `scholarly-atlas`）之间做**启发式审美选型**，落代码前完成反套路自检。

## 步骤

1. **启发式主题选型空间（CLI 缺省 ≠ 万能默认，按「受众场合 × 屏幕主角 × 情绪温度」自主决断）**：

   `inject.py` 未传参时输出 `comic` 仅代表命令行缺省参数；当用户未显式点名风格时，**不要不假思索退回 `comic`，也不要按死板行业名词机械对号入座**，而是从以下三个引力场做有审美判断力的选择：

   - **`comic`（手作温度 · 轻快消阻 · 灵动交互）**
     - **受众与温度**：自己高频把玩、同伴与小团队内部共创，或希望**消解枯燥工具阻力与陌生门槛**的轻松场景。
     - **屏幕主角**：高频点击交互、对话气泡、灵感卡片、任务闯关、日常效率小挂件。
     - **破格启发**：哪怕底层是硬核算法或复杂机制，只要目标是做**「交互式科普拆解、新手引导游乐场、黑客松创意原型」**，主动选 `comic` 往往比严肃后台更有记忆点。
   - **`cupertino-tonal`（现代工程 · 高信噪比 · 汇报镇场，`--theme clean`）**
     - **受众与温度**：工业界客户现场（FDE 驻场交付）、高管评审与会议室投屏、外部售前演示，或追求**冷静可信、精密克制**的生产级软件。
     - **屏幕主角**：北极星 ROI 指标、收敛趋势曲线、批次对比台账、实时遥测状态与现代 SaaS 工作流。
     - **破格启发**：即便是 AI4S 科研或个人项目，只要界面核心是**「消融实验榜单、训练吞吐监控、定量对比一页纸汇报」**，主动切 `cupertino-tonal` 比古籍宣纸风更利落有说服力。
   - **`scholarly-atlas`（纸墨典籍 · 拓扑溯源 · 沉静慢读，`--theme atlas`）**
     - **受众与温度**：领域专家、科研审稿、标准核验，或需要**连续数小时深度阅读、严谨推演与长周期知识沉淀**的慢思考场景。
     - **屏幕主角**：概念继承树、本体/知识图谱拓扑连接、标准条款与文献逐字引注、结构化公理对照核验。
     - **破格启发**：不局限于材料本体——凡是以**「证据链逐条溯源、长文精读批注、法规合同条款核对、学术谱系编目」**为核心、希望摆脱浮躁互联网后台感的产品，均可主动采用 `scholarly-atlas`。

   **灰度地带的决断准则**：当任务横跨两套气质（如「内部研发实验追踪台」或「交互式论文看板」），**不要停下来抛选择题打断用户**——综合「谁看得多（自用把玩 vs 对外交付）」与「看什么为主（动作交互 vs 曲线数字 vs 文本拓扑）」果断选定一套交付首版，并在回复中用**半句话自然点明你的选型考量**（顺带提一句可随时切另一套）。若修改已有成熟视觉系统的宿主项目且未要求换肤，仅遵循第一层通用审美底座，不强行覆盖宿主色板。

   选定后仅加载**单一匹配主题**（将 `<skill-dir>` 解析为本 `SKILL.md` 所在目录；若仅托管单文件 `SKILL.md`，回退至 `${FRONTEND_TASTE_DIR:-$HOME/Projects/frontend-taste}/skills/frontend-taste-inject`）：

   ```bash
   # 手作温度、轻快交互、创意工具与科普游乐场 -> Comic 主题（DESIGN.md）
   python3 "<skill-dir>/scripts/inject.py"

   # FDE 工业交付汇报、定量实验看板、现代 AI / SaaS 生产级界面 -> Cupertino Tonal 主题
   python3 "<skill-dir>/scripts/inject.py" --theme cupertino-tonal
   # 简写：--theme clean 或 --theme cupertino

   # 知识图谱、本体拓扑、文献/法规条款溯源与深度慢读工作台 -> Scholarly Atlas 主题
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
     - **`comic`（v2.5）**：奶油纸 `#fff5df`、深紫矢量墨线 `#29243d`、外重内轻（外框 `2px + 6px` 硬阴影，内层 `1px #dfd8ec` 零阴影）、单黄防撞（实心 `#ffd166` 全屏最多 1 处主 CTA，Segmented Tab 激活项用 `#ffe998` 预留透明边零抖动）、底座锚定按压物理（$\vec{T} + \vec{S} = (2\text{px}, 2\text{px})$）与 `2px #6c5ce7` 正交焦点环。
     - **`cupertino-tonal`（v2.6）**：冷银白 `#f4f6f9` + 纯白 `#ffffff` 配 `1px rgba(15,23,42,0.075)` 光学微描边与贴地微影（防投屏泛白）、`12/9/8/6/5px` 干练工程同心圆角、`[data-surface]` 变量级联反色、KPI 淡彩 SVG 图标座 + 等比 Sparkline + 进度细轨 + 表内微型进度条、`5%` `#18181b` 深炭黑压舱锚点（阶段胶囊/激活筛选/边缘遥测终端窗）、主图表 `1:1` 高清 `<canvas>` 渲染（严禁 `<svg preserveAspectRatio="none">` 压扁圆点与拉扯刻度）以及全屏唯一 `#0071e3` 主 CTA。
     - **`scholarly-atlas`（v2.7）**：亚麻宣纸 `#f4f1ea`、象牙面板 `#fffcf6`、保留温润 `17/15/12/9/4px` 纸本圆角层级与暖铜选中框（`2px #b18a51`）、青瓷矿物绿 `#296b68` + 深红铜 `#965c39`、`Noto Serif SC` + `Georgia tabular-nums` 衬线混排、**四形正交**本体双编码（圆/菱/方/空心环）与跨界 `.ft-port` 端口句柄；**深度去 AI 味三铁律**：① 顶栏禁用全大写英文假眉标与彩虹三色数字（改用中文学科面包屑 + 统一松烟深墨 `#263b3a` 竖线分隔数字）；② 弃用满屏 `999px` 圆胶囊与 `✓/⚠/↳` 符号雨（改用青瓷书刊底线 Tab，常规已归档行平实留白，仅异常/推导行用 `4px` 档案方签）；③ 核验面板禁用假聊天气泡、豆绿底『』块与散乱胶囊标签云（改用条款定位顶栏 + 纯纸本左铜线引注 + 三列对齐字段核验表）。

4. **动笔前两步自检（Two-Pass Critique）**：
   - 本次主题选型是否契合受众温度与屏幕主角（而非机械套用 CLI 默认）？本页唯一的视觉主舞台与单个主行动按钮是什么？
   - 若用 `comic`：是否守住外层 `2px + 6px` 矢量硬阴影（禁用 `filter: drop-shadow`）、内层 `1px #dfd8ec` 零阴影、亮色填充锁死深紫字、实心 `#ffd166` 全屏仅 1 处且按钮符合底座锚定按压？
   - 若用 `cupertino-tonal`：是否给白卡配齐 `1px` 光学微描边与贴地微影、圆角收紧至 `12/9/8/6px`、KPI 卡与台账表补齐微视觉锚点、引入 `<=5%` `#18181b` 炭黑压舱锚点，且主图表采用 `1:1` 高清渲染零拉伸变形（严禁 `preserveAspectRatio="none"`）？
   - 若用 `scholarly-atlas`：是否保留 `17/15/12px` 温润圆角与四形正交微标（指标空心环），同时清除了全大写英文假眉标、彩虹三色数字、满屏 `999px` 圆胶囊/`✓/⚠` 符号雨、假聊天气泡与散乱标签云？
   - 是否排除了毛玻璃炫光、廉价渐变、标题单词斜体变色、假 `01/02/03` 编号、按钮尾随 `→` 与空洞黑话？

5. **组件与 DTCG Tokens 按需读取**：先查 `--path components/README.md`，再按需读取 `comic-panel` / `bubble`（Comic）、`tonal-panel`（Cupertino Tonal）或 `tree-card` / `evidence-card`（Scholarly Atlas）；跨工具构建可读取 `--path tokens/comic.dtcg.json`、`tokens/cupertino-tonal.dtcg.json` 或 `tokens/scholarly-atlas.dtcg.json`。
