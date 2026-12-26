# Visual Themes

`frontend-taste` 采用「共享第一层通用审美底座 + 并列五套视觉主题」架构，全部共享 `--design-*` 语义变量契约、无衬线等高基线数字（`lining-nums tabular-nums`）与无障碍底线。

## 五主题选型矩阵

| 主题标识 | 气质定位 | 典型主场 | 跨界与让位边界 | 规范与组件 |
| --- | --- | --- | --- | --- |
| `comic` | **电影水粉 · 清线分镜** | 机制科普白板、个人效率工具、对话/灵感流、任务闯关 | **破格选用**：两格分镜技术原理拆解与互动游乐场；**让位**：外部客户正式商务汇报或重度科研筛选 | [DESIGN.md](../DESIGN.md) · [comic.dtcg.json](../tokens/comic.dtcg.json) · `comic-panel` · `bubble` |
| `cupertino-tonal` (`clean`) | **精修银白 · 汇报镇场** | FDE 阶段评审投屏、工艺校准简报、分步定盘对比与消融定量大榜（无框几何微标 + `#f1f4f8` 零边框凹槽 + `#18181b` 控件态/`#0071e3` 数据信号分离） | **破格选用**：一页纸定量进展与双视图放大示波；**让位**：多轮约束输入筛选切 `spatial-studio` | [cupertino-tonal.md](cupertino-tonal.md) · [cupertino-tonal.dtcg.json](../tokens/cupertino-tonal.dtcg.json) · `tonal-panel` |
| `scholarly-atlas` (`atlas`) | **温润宣纸 · 谱系溯源** | 知识图谱、本体树与多支汇合谱系、标准/文献慢读核验（`.ft-atlas-select` 正下方浮层 + `30×30px` 无框矢量图标 + `761–1180px` 视口内右停靠抽屉 + 先结论后完整句引注 + 慢读页眉去重与碎片表重组 + 次级轨迹单行收起且芯片书名化） | **破格选用**：证据链与法规条款逐条核对；**让位**：参数寻优作业或商业 KPI 投屏 | [scholarly-atlas.md](scholarly-atlas.md) · [scholarly-atlas.dtcg.json](../tokens/scholarly-atlas.dtcg.json) · `tree-card` · `evidence-card` |
| `spatial-studio` (`studio`) | **清透冰雾 · 空间协作** | AI4S 与工程研发工作台、约束指令舱、多方案重排审核与实测核对 | **破格选用**：人机多轮协同筛选空间；**让位**：纯静态汇报切 `clean`，长文慢读切 `atlas` | [spatial-studio.md](spatial-studio.md) · [spatial-studio.dtcg.json](../tokens/spatial-studio.dtcg.json) · `spatial-panel` |
| `atelier-blanc` (`blanc`) | **高定白瓷 · 科幻光桌** | 旗舰模型/开源官宣门面页、三维分子与材料微观机理展台、Keynote 高动态交互原型（内置 AI 八维物理动态母法） | **破格选用**：需要强科幻感官张力与多维动态编排的舞台式 Demo；**让位**：日常高频多筛选项盯盘切 `spatial-studio` | [atelier-blanc.md](atelier-blanc.md) · [atelier-blanc.dtcg.json](../tokens/atelier-blanc.dtcg.json) · `blanc-panel` |

## 按需注入

```bash
python3 skills/frontend-taste-inject/scripts/inject.py                # comic（CLI 缺省）
python3 skills/frontend-taste-inject/scripts/inject.py --theme clean  # cupertino-tonal
python3 skills/frontend-taste-inject/scripts/inject.py --theme atlas  # scholarly-atlas
python3 skills/frontend-taste-inject/scripts/inject.py --theme studio # spatial-studio
python3 skills/frontend-taste-inject/scripts/inject.py --theme blanc  # atelier-blanc (couture / kinetic)
```
