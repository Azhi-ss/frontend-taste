---
name: frontend-taste-inject
description: Load the user's personal frontend aesthetic taste and choose among five visual themes — Comic (warm mineral gouache, kiss-cut stickers & ticket-stub drawers), Cupertino Tonal (clean silver-white briefings with borderless #f1f4f8 wells, frameless optical beacons & #18181b/#0071e3 state-signal split), Scholarly Atlas (warm archival paper for knowledge graphs & source traceability), Spatial Studio (airy ice-mist workspace for AI4S/R&D), or Atelier Blanc Kinetic (white sci-fi light-table with zero-drift labels, 1:1 Retina canvases & 3-band charts) — emit a standalone google-labs-code/design.md compliant DESIGN.md before creating, changing, or reviewing UI, or distill refined taste back into the local repo when requested.
---
# Frontend Taste Inject

在编写、修改或审查前端界面前，优先检查目标项目根目录是否已有 `DESIGN.md`；若无，则从五套视觉主题中直选最匹配的一套，按需落盘为**单文件 `DESIGN.md`**（遵循官方 `google-labs-code/design.md` 规范）或注入当前上下文。

## 步骤

1. **先看目标项目状态，保持单独且干净**：
   - **项目根目录已有 `DESIGN.md`（且未要求换肤）**：直接读取并服从现有 `DESIGN.md`，不覆盖。
   - **老项目已有成熟视觉系统（且未要求换肤）**：仅遵循通用排版与无衬线等高数字底线。
   - **新建/初始化独立前端工程（或用户要求写入 `DESIGN.md`）**：选定主题后往项目根目录落一份**独立自包含的 `DESIGN.md`**。
   - **随手写单文件 HTML / 交互看板**：不落文件，直接读入当前对话上下文。

2. **按「受众场合 × 屏幕主角」直选一套主题**（五套主题均内置对位的**折叠硬证据 `<details>` 抽屉、三态认知签 `fact|assumption|unknown`、纯 CSS A/B 增益对比条与 `kill|pivot|lock` 演进时间轴**，零跨主题串味）：

   | 主题参数 | 适用主场 | 配套组件（含四件套对位类名） |
   | --- | --- | --- |
   | 默认（`comic`） | 机制科普白板、个人效率工具、对话/灵感流 | `comic-panel`（`.ft-comic-drawer/pill/delta/timeline`）、`bubble` |
   | `--theme clean`（`cupertino-tonal`） | FDE 交付汇报、高管投屏、校准与消融大榜 | `tonal-panel`（`.ft-tonal-drawer/pill/ab/timeline`） |
   | `--theme atlas`（`scholarly-atlas`） | 知识图谱、本体树谱系血缘、文献引注慢读 | `tree-card`、`evidence-card`（`.ft-atlas-drawer/pill/ab/timeline`） |
   | `--theme studio`（`spatial-studio`） | AI4S 研发空间、约束指令舱、多方案筛选核对 | `spatial-panel`（`.ft-spatial-drawer/pill/ab/timeline`） |
   | `--theme blanc`（`atelier-blanc`） | 旗舰发布页、分子/材料展台、高定科幻光桌 | `blanc-panel`（`.ft-blanc-drawer/pill/ab/timeline`） |

3. **执行注入或落盘**（`<skill-dir>` 为本 `SKILL.md` 所在目录，或回退至 `${FRONTEND_TASTE_DIR:-$HOME/Projects/frontend-taste}/skills/frontend-taste-inject`）：

   ```bash
   # 方式 A：新前端工程 -> 生成单文件 DESIGN.md（换肤加 --force）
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

4. **落代码前自检**：遵循 `DESIGN.md` 令牌与无衬线等高数字（`lining-nums tabular-nums` + `400` 轻字单位）；`cupertino-tonal` 守住 `#f1f4f8` 零边框凹槽、无框几何微标（禁左粗边糖果胶囊）、`#18181b` 控件态与 `#0071e3` 数据信号分离、5 阶字号（`600` 熔断）与 `>=5.37:1` 对比度；`atelier-blanc` 死守零文字漂移、实白卡片跨幕淡出、`<canvas>` `devicePixelRatio` + `setTransform` `1:1` 防拉伸及三段式顶部均值图例带。

5. **审美回流归档（仅当用户明确要求存回审美库时执行）**：剥离项目私有数据，更新 `${FRONTEND_TASTE_DIR:-$HOME/Projects/frontend-taste}` 后运行 `python3 "${FRONTEND_TASTE_DIR:-$HOME/Projects/frontend-taste}/scripts/publish.py" check` 与 `unittest` 通过再提交。
