---
name: frontend-taste-inject
description: Load the user's personal frontend aesthetic taste and visual themes (default Comic style, Cupertino Tonal clean Apple/Google white style, or Scholarly Atlas archival ontology style) before creating, changing, or reviewing UI, frontend, web pages, React/Vue components, CSS, SaaS dashboards, knowledge-graph workbenches, or visual styles (前端、页面、界面、组件、样式、审美、漫画风、苹果风、极简白底、博物图谱风). Read DESIGN.md or themes/*.md tokens and layout rules before writing UI code.
---

# Frontend Taste Inject

在创建、修改或审查前端界面前，按场景加载个人前端审美底座与对应视觉主题（默认 `comic`、纯净无框白底风 `cupertino-tonal` 或温润博物图谱风 `scholarly-atlas`），并在落代码前完成反套路自检。

## 步骤

1. **按任务场景选择单一匹配主题并运行脚本**（将 `<skill-dir>` 解析为本 `SKILL.md` 所在目录；若当前环境仅托管单文件 `SKILL.md`，则回退至 `${FRONTEND_TASTE_DIR:-$HOME/Projects/frontend-taste}/skills/frontend-taste-inject`）：

   ```bash
   # 默认：个人效率工具、创意产品、轻量应用 -> 加载 Comic 主题（DESIGN.md）
   python3 "<skill-dir>/scripts/inject.py"

   # 现代 AI 产品、通用 SaaS 控制台、苹果/谷歌式简洁白底界面 -> 加载 Cupertino Tonal 主题
   python3 "<skill-dir>/scripts/inject.py" --theme cupertino-tonal
   # 简写：--theme clean 或 --theme cupertino

   # 学术/工业知识图谱、本体工作台、AI4S 科研平台、严肃政企 B 端 -> 加载 Scholarly Atlas 主题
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
     - **`comic`（默认皮肤）**：奶油纸 `#fff5df`、深紫墨线 `#29243d`、外重内轻硬阴影、`85/10/5` 色彩配额与单黄防撞（实心 `#ffd166` 全屏最多 1 处主 CTA）。
     - **`cupertino-tonal`（纯净无框白底皮肤）**：冷银灰 `#f5f5f7` ↔ 纯白 `#ffffff` 双向无框色阶嵌套（`Surface` 页内零阴影 vs `Overlay` 浮层微影）、`isOnSurface` 输入框自动反色、近黑 `#1d1d1f` + 双底达标次级灰 `#6e6e73`、全屏唯一 `#0071e3` 行动蓝主按钮 + `#e8f2ff` 冰蓝激活块、字重封顶 `600`（中英负字距解耦）、按钮/输入框统一 `10px` 精密圆角，以及列表「正常态静音、异常态着色」。
     - **`scholarly-atlas`（温润博物图谱皮肤）**：亚麻宣纸 `#f4f1ea`、象牙面板 `#fffcf6`、`1px #dddcd2` 暖石细线零厚重阴影、青瓷矿物绿 `#296b68` + 双阶古铜（大字/框线 `#b57750`、小字 `#965c39`）、`Noto Serif SC` + `Georgia tabular-nums` 古典衬线混排、圆/菱/方几何语义双编码与矿物四色状态胶囊。

4. **动笔前两步自检（Two-Pass Critique）**：
   - 本页唯一的视觉主舞台与单个主行动按钮是什么？
   - 若用 `comic`：是否守住外层 `2px + 6px` 硬阴影、内层 `1px #dfd8ec` 零阴影，以及实心 `#ffd166` 全屏仅 1 处？
   - 若用 `cupertino-tonal`：是否做到了 `#f5f5f7 ↔ #ffffff` 无框色阶嵌套（不画 `1px` 方框套娃、页内零悬浮阴影）、控件统一 `10px` 圆角、字重 `<=600` 且表格常规完成行去胶囊降噪？
   - 若用 `scholarly-atlas`：是否守住 `1px #dddcd2` 细线、小字古铜 `#965c39` 与次级墨 `#5c6b66` 的 `>=4.5:1` 对比度、`Noto Serif SC` 防退化，以及微点阵仅限中央画布？
   - 是否排除了毛玻璃炫光、廉价渐变、标题单词斜体变色、普通卡片机械 `SECTION 01 //` 眉标、假 `01/02/03` 编号、按钮尾随 `→` 与空洞黑话？

5. **组件与 DTCG Tokens 按需读取**：先查 `--path components/README.md`，再按需读取 `bubble`（Comic 气泡）、`tonal-panel`（无框色阶面板与静音状态表）、`tree-card`（双编码本体树节点）或 `evidence-card`（AI 抽取溯源卡片与知识表格）；跨工具构建可读取 `--path tokens/cupertino-tonal.dtcg.json` 或 `--path tokens/scholarly-atlas.dtcg.json`。
