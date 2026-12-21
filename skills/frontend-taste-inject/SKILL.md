---
name: frontend-taste-inject
description: Load the user's personal frontend aesthetic taste and choose among four visual themes — Comic (cinema-grade warm mineral gouache, kiss-cut stickers & ticket-stub evidence drawers), Cupertino Tonal (refined clean white for briefings & quantitative leaderboards), Scholarly Atlas (warm archival paper for knowledge graphs & source traceability), or Spatial Studio (airy ice-mist & indigo workspace for AI4S/R&D optimization) — emit a standalone google-labs-code/design.md compliant DESIGN.md into a project before creating, changing, or reviewing UI, or distill refined taste back into the local frontend-taste repo when explicitly requested.
---
# Frontend Taste Inject

在编写、修改或审查前端界面前，优先检查目标项目根目录是否已有 `DESIGN.md`；若无，则从四套视觉主题中直选最匹配的一套，按需落盘为**单文件 `DESIGN.md`**（遵循官方 `google-labs-code/design.md` 规范）或注入当前上下文。

## 步骤

1. **先看目标项目状态，保持单独且干净**：
   - **项目根目录已有 `DESIGN.md`（且用户未要求换肤）**：直接读取并服从该项目现有的 `DESIGN.md`，不覆盖、不额外塞文件。
   - **老项目已有成熟视觉系统（且未要求换肤）**：仅遵循通用排版与无衬线等高数字底线，不强行覆盖宿主既有色板。
   - **新建/初始化独立前端工程（含 `package.json` / `src/` 等多文件结构，或用户要求写入 `DESIGN.md`）**：选定主题后直接往项目根目录落一份**独立自包含的 `DESIGN.md`**（只落这一个文件，跨会话与多 Agent 永久共享）。
   - **随手写单文件 HTML / 临时看板**：不落文件，直接读入当前对话上下文。

2. **按「受众场合 × 屏幕主角」直选一套主题**（四套主题均内置对位的**折叠硬证据 `<details>` 抽屉、三态左脊认知签 `fact|assumption|unknown`、纯 CSS A/B 增益对比条与 `kill|pivot|lock` 演进时间轴**，零跨主题串味）：

   | 主题参数 | 适用主场 | 配套按需组件（含四件套对位类名） |
   | --- | --- | --- |
   | 默认（`comic`） | 机制科普白板、个人效率小工具、对话/灵感流 | `comic-panel`（`.ft-comic-drawer/pill/delta/timeline`）、`bubble` |
   | `--theme clean`（`cupertino-tonal`） | FDE 交付阶段汇报、高管评审投屏、消融定量大榜 | `tonal-panel`（`.ft-tonal-drawer/pill/ab/timeline`） |
   | `--theme atlas`（`scholarly-atlas`） | 知识图谱、本体树谱系血缘、标准/文献逐条引注慢读 | `tree-card`、`evidence-card`（`.ft-atlas-drawer/pill/ab/timeline`） |
   | `--theme studio`（`spatial-studio`） | AI4S 与工程研发空间、约束指令舱、多方案筛选与实测核对 | `spatial-panel`（`.ft-spatial-drawer/pill/ab/timeline`） |

3. **执行注入或落盘**（`<skill-dir>` 解析为本 `SKILL.md` 所在目录，或回退至 `${FRONTEND_TASTE_DIR:-$HOME/Projects/frontend-taste}/skills/frontend-taste-inject`）：

   ```bash
   # 方式 A：新前端工程 -> 在目标项目根目录生成单文件 DESIGN.md（若已存在且需换肤才加 --force）
   python3 "<skill-dir>/scripts/inject.py" --theme <comic|clean|atlas|studio> \
     --write-design-md "<project-root>/DESIGN.md" --project-name "<项目名称>"

   # 方式 B：单页脚本或仅内存参考 -> 不在业务目录写文件
   python3 "<skill-dir>/scripts/inject.py" --theme <comic|clean|atlas|studio>
   ```

   按需读取参考组件或 W3C DTCG 令牌（只读匹配模块，不全量加载）：

   ```bash
   python3 "<skill-dir>/scripts/inject.py" --path components/<module>/<module>.css
   python3 "<skill-dir>/scripts/inject.py" --path tokens/<comic|cupertino-tonal|scholarly-atlas|spatial-studio>.dtcg.json
   ```

4. **落代码前自检**：严格遵循 `DESIGN.md` 中的 YAML 令牌（`colors` / `typography` / `rounded` / `spacing` / `motion` / `components`）、无衬线等高数字（`lining-nums tabular-nums` + `400` 轻字单位）与 `Do's and Don'ts`，不混入未选主题特征或自证规则横幅。

5. **审美回流归档（仅当用户明确要求“把这个风格/组件存回审美库”时执行）**：先彻底剥离具体项目名、客户名与私有数据，更新本机 `${FRONTEND_TASTE_DIR:-$HOME/Projects/frontend-taste}` 内对应规范、令牌或静态组件样张，再运行 `python3 "${FRONTEND_TASTE_DIR:-$HOME/Projects/frontend-taste}/scripts/publish.py" check` 与 `unittest` 校验通过后提交。
