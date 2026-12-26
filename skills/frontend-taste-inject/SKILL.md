---
name: frontend-taste-inject
description: "Load the user's personal frontend aesthetic taste across five themes — Comic (warm mineral gouache, kiss-cut stickers & ticket-stub drawers), Cupertino Tonal (clean silver-white briefings with borderless #f1f4f8 wells, 3-shape frameless optical beacons >=3:1 & #18181b/#0071e3 state-signal split), Scholarly Atlas (warm archival paper for knowledge graphs & source traceability), Spatial Studio (airy ice-mist workspace for AI4S/R&D), or Atelier Blanc Kinetic (white sci-fi light-table with zero-drift labels, 1:1 Retina canvases & 3-band charts) — emit a standalone google-labs-code/design.md DESIGN.md before creating, changing, or reviewing UI, or distill refined taste back into the local repo when requested."
---
# Frontend Taste Inject

编写、修改或审查前端前，先查根目录有无 `DESIGN.md`；若无，直选一套主题落盘为单文件 `DESIGN.md`（`google-labs-code/design.md`）或注入上下文。

## 步骤

1. **先看项目状态**：
   - **已有 `DESIGN.md`（未要求换肤）**：直接服从，不覆盖。
   - **老项目已有视觉系统（未要求换肤）**：仅守通用排版与等高数字底线。
   - **新建前端工程（或要求写 `DESIGN.md`）**：往根目录落独立 `DESIGN.md`。
   - **单文件 HTML / 看板**：直接读入上下文，不落文件。

2. **按「受众 × 主角」直选主题**（五套均内置对位 `<details>` 抽屉、三态签 `fact|assumption|unknown`、纯 CSS A/B 条与 `kill|pivot|lock` 时间轴，零串味）：

   | 主题参数 | 适用主场 | 配套组件（四件套对位类名） |
   | --- | --- | --- |
   | 默认（`comic`） | 机制科普白板、效率工具、对话/灵感流 | `comic-panel`（`.ft-comic-drawer/pill/delta/timeline`）、`bubble` |
   | `--theme clean`（`cupertino-tonal`） | FDE 交付汇报、高管投屏、校准与消融大榜 | `tonal-panel`（`.ft-tonal-drawer/pill/ab/timeline`） |
   | `--theme atlas`（`scholarly-atlas`） | 知识图谱、本体谱系血缘、文献引注慢读 | `tree-card`、`evidence-card`（`.ft-atlas-drawer/pill/ab/timeline`） |
   | `--theme studio`（`spatial-studio`） | AI4S 研发空间、约束指令舱、多方案筛选 | `spatial-panel`（`.ft-spatial-drawer/pill/ab/timeline`） |
   | `--theme blanc`（`atelier-blanc`） | 旗舰发布页、分子/材料展台、科幻光桌 | `blanc-panel`（`.ft-blanc-drawer/pill/ab/timeline`） |

3. **执行注入或落盘**（`<skill-dir>` 为本目录或 `${FRONTEND_TASTE_DIR:-$HOME/Projects/frontend-taste}/skills/frontend-taste-inject`）：

   ```bash
   # 新工程 -> 写单文件 DESIGN.md（换肤加 --force）
   python3 "<skill-dir>/scripts/inject.py" --theme <comic|clean|atlas|studio|blanc> \
     --write-design-md "<project-root>/DESIGN.md" --project-name "<项目名称>"

   # 单页 / 按需读组件与 DTCG 令牌
   python3 "<skill-dir>/scripts/inject.py" --theme <comic|clean|atlas|studio|blanc>
   python3 "<skill-dir>/scripts/inject.py" --path components/<module>/<module>.css
   python3 "<skill-dir>/scripts/inject.py" --path tokens/<comic|cupertino-tonal|scholarly-atlas|spatial-studio|atelier-blanc>.dtcg.json
   ```

4. **落代码前自检**：遵循 `DESIGN.md` 令牌与无衬线等高数字（`lining-nums tabular-nums` + `400` 轻字单位）；`comic` 证据卡保持白色正文面，颜色只进入左上叙事条、状态签和右下排线阴影（`data-tone="coral|gold|mint"`），长文本不使用整块彩色底；`cupertino-tonal` 守住 `#f1f4f8` 零边框凹槽、三形正交无框微标（`●` `#047857` / `○` `#b45309` 边框环 / `◆` `#b91c1c` 菱形，`>=3:1`，禁左粗边胶囊）、`#18181b` 控件态与 `#0071e3` 数据信号分离、5 阶字号（`600` 熔断）与 `#525f71` `>=5.37:1` 对比度；`scholarly-atlas` 工具栏禁原生 `<select>` 改用 `.ft-atlas-select` 正下方浮层、配 `30×30px` 无框矢量图标与 `761–1180px` 视口内右停靠抽屉，证据卡先立支撑结论再摆完整句摘录，慢读抽屉页眉去重并重组碎片表，次级轨迹默认单行收起且芯片书名化；`atelier-blanc` 死守零文字漂移、实白卡片跨幕淡出、`<canvas>` `devicePixelRatio` + `setTransform` `1:1` 防拉伸及三段式均值图例带。

5. **审美回流归档（仅用户要求时执行）**：剥离私有词，更新 `${FRONTEND_TASTE_DIR:-$HOME/Projects/frontend-taste}` 后过 `python3 "${FRONTEND_TASTE_DIR:-$HOME/Projects/frontend-taste}/scripts/publish.py" check` 与 `unittest` 再提交。
