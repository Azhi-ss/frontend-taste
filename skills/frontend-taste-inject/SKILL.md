---
name: frontend-taste-inject
description: Load the user's personal frontend aesthetic taste and choose among five visual themes — Comic (cinema-grade warm mineral gouache, kiss-cut stickers & ticket-stub drawers), Cupertino Tonal (refined clean white for briefings & quantitative leaderboards), Scholarly Atlas (warm archival paper for knowledge graphs & source traceability), Spatial Studio (airy ice-mist & indigo workspace for AI4S/R&D optimization), or Atelier Blanc Kinetic (haute-couture white sci-fi light-table with 8-axis procedural 3D/HUD/spring motion) — emit a standalone google-labs-code/design.md compliant DESIGN.md into a project before creating, changing, or reviewing UI, or distill refined taste back into the local frontend-taste repo when explicitly requested.
---
# Frontend Taste Inject

在编写、修改或审查前端界面前，优先检查目标项目根目录是否已有 `DESIGN.md`；若无，则从五套视觉主题中直选最匹配的一套，按需落盘为**单文件 `DESIGN.md`**（遵循官方 `google-labs-code/design.md` 规范）或注入当前上下文。

## 步骤

1. **先看目标项目状态，保持单独且干净**：
   - **项目根目录已有 `DESIGN.md`（且未要求换肤）**：直接读取并服从现有 `DESIGN.md`，不覆盖。
   - **老项目已有成熟视觉系统（且未要求换肤）**：仅遵循通用排版与无衬线等高数字底线。
   - **新建/初始化独立前端工程（或用户要求写入 `DESIGN.md`）**：选定主题后直接往项目根目录落一份**独立自包含的 `DESIGN.md`**。
   - **随手写单文件 HTML / 交互看板**：不落文件，直接读入当前对话上下文。

2. **按「受众场合 × 屏幕主角」直选一套主题**（五套主题均内置对位的**折叠硬证据 `<details>` 抽屉、三态左脊认知签 `fact|assumption|unknown`、纯 CSS A/B 增益对比条与 `kill|pivot|lock` 演进时间轴**，零跨主题串味）：

   | 主题参数 | 适用主场 | 配套组件（含四件套对位类名） |
   | --- | --- | --- |
   | 默认（`comic`） | 机制科普白板、个人效率工具、对话/灵感流 | `comic-panel`（`.ft-comic-drawer/pill/delta/timeline`）、`bubble` |
   | `--theme clean`（`cupertino-tonal`） | FDE 交付汇报、高管评审投屏、消融定量大榜 | `tonal-panel`（`.ft-tonal-drawer/pill/ab/timeline`） |
   | `--theme atlas`（`scholarly-atlas`） | 知识图谱、本体树谱系血缘、文献逐条引注慢读 | `tree-card`、`evidence-card`（`.ft-atlas-drawer/pill/ab/timeline`） |
   | `--theme studio`（`spatial-studio`） | AI4S 研发空间、约束指令舱、多方案筛选核对 | `spatial-panel`（`.ft-spatial-drawer/pill/ab/timeline`） |
   | `--theme blanc`（`atelier-blanc`） | 旗舰发布门面页、分子/材料感官展台、高动态科幻光桌原型（含八维物理动态母法） | `blanc-panel`（`.ft-blanc-drawer/pill/ab/timeline`） |

3. **执行注入或落盘**（`<skill-dir>` 解析为本 `SKILL.md` 所在目录，或回退至 `${FRONTEND_TASTE_DIR:-$HOME/Projects/frontend-taste}/skills/frontend-taste-inject`）：

   ```bash
   # 方式 A：新前端工程 -> 生成单文件 DESIGN.md（换肤才加 --force）
   python3 "<skill-dir>/scripts/inject.py" --theme <comic|clean|atlas|studio|blanc> \
     --write-design-md "<project-root>/DESIGN.md" --project-name "<项目名称>"

   # 方式 B：单页脚本或仅内存参考
   python3 "<skill-dir>/scripts/inject.py" --theme <comic|clean|atlas|studio|blanc>
   ```

   按需读取参考组件或 W3C DTCG 令牌：

   ```bash
   python3 "<skill-dir>/scripts/inject.py" --path components/<module>/<module>.css
   python3 "<skill-dir>/scripts/inject.py" --path tokens/<comic|cupertino-tonal|scholarly-atlas|spatial-studio|atelier-blanc>.dtcg.json
   ```

4. **落代码前自检**：严格遵循 `DESIGN.md` 中的 YAML 令牌、无衬线等高数字（`lining-nums tabular-nums` + `400` 轻字单位）与 `Do's and Don'ts`；选用 `atelier-blanc` 构建交互 Demo 时必须按其 `Motion & Micro-interaction` 实装多维物理与 HUD 动态引擎且保持文字零折射畸变。

5. **审美回流归档（仅当用户明确要求存回审美库时执行）**：彻底剥离具体项目名、客户名与私有数据，更新 `${FRONTEND_TASTE_DIR:-$HOME/Projects/frontend-taste}` 后运行 `python3 "${FRONTEND_TASTE_DIR:-$HOME/Projects/frontend-taste}/scripts/publish.py" check` 与 `unittest` 校验通过再提交。
