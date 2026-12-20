---
name: frontend-taste-inject
description: Load the user's personal frontend aesthetic taste and choose among four visual themes — Comic (playful tactile flat-ink), Cupertino Tonal (refined clean white for briefings & quantitative leaderboards), Scholarly Atlas (warm archival paper for knowledge graphs & source traceability), or Spatial Studio (airy ice-mist & indigo workspace for AI4S/R&D optimization) — before creating, changing, or reviewing UI, frontend, web pages, components, or dashboards.
---
# Frontend Taste Inject

在编写、修改或审查前端界面前，从四套视觉主题中选定最匹配的一套并通过 `inject.py` 注入上下文（宿主项目已有成熟视觉规范且未要求换肤时，仅遵循第一层通用审美底座）。

## 步骤

1. **按「受众场合 × 屏幕主角」直选一套主题**（跨界场景直接拍板并用半句话说明考量，不抛选择题打断工作流）：

   | 主题参数 | 适用主场 | 配套按需组件 |
   | --- | --- | --- |
   | 默认（`comic`） | 个人效率小工具、对话/灵感流、任务闯关、硬核机制互动科普游乐场 | `comic-panel`、`bubble` |
   | `--theme clean`（`cupertino-tonal`） | FDE 交付阶段汇报、高管评审投屏、分步定盘看板、消融实验定量大榜 | `tonal-panel` |
   | `--theme atlas`（`scholarly-atlas`） | 知识图谱、本体树与多支谱系血缘、标准/文献/台账逐条引注慢读 | `tree-card`、`evidence-card` |
   | `--theme studio`（`spatial-studio`） | AI4S 与工程研发日常空间、约束指令舱、多方案筛选重排与实测核对 | `spatial-panel` |

2. **执行注入并校验标记**（将 `<skill-dir>` 解析为本 `SKILL.md` 所在目录，或回退至 `${FRONTEND_TASTE_DIR:-$HOME/Projects/frontend-taste}/skills/frontend-taste-inject`）：

   ```bash
   python3 "<skill-dir>/scripts/inject.py" --theme <comic|clean|atlas|studio>
   ```

   确认输出包含 `[frontend-taste]`、`content_sha256=` 与 `<!-- frontend-taste:v1 -->`；若 `source_status` 为 `offline_cache` 或 `local_workspace`，顺带告知用户当前使用本地副本。

3. **按需读取匹配组件或 DTCG 令牌**（只读当前主题所需模块，不全量加载）：

   ```bash
   python3 "<skill-dir>/scripts/inject.py" --path components/<module>/<module>.css
   python3 "<skill-dir>/scripts/inject.py" --path tokens/<comic|cupertino-tonal|scholarly-atlas|spatial-studio>.dtcg.json
   ```

4. **落代码前自检**：严格按本次注入规范中的 YAML Tokens、表面层级、等高无衬线数字（`lining-nums tabular-nums` + `400` 轻字单位）与验收清单核对实现，不混入未选主题特征或业务规则说明横幅。
