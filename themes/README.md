# Visual Themes & Heuristic Selection Space

`frontend-taste` 采用**「共享第一层个人审美底座 + 并列第二层视觉主题」**架构。三套主题全部具备完整的规范文档、W3C DTCG 2025.10 令牌文件与零依赖核心组件套件，共享 `--design-*` 语义 CSS 变量契约与无障碍底线。

## 给 Agent 的启发式选型罗盘（CLI 缺省 ≠ 万能默认）

`inject.py` 未传 `--theme` 时加载 `comic` 仅作为 CLI 参数缺省值。当用户未显式指定风格时，Agent **不应盲目退回 `comic`，也不应按刻板行业标签死板匹配**，而应沿着 **「受众与场合温度 × 屏幕核心主角 × 跨界巧思」** 自主判断：

| 主题标识 | 气质与情绪温度 | 典型主场（屏幕主角） | 跨界启发（何时主动破格选用 / 何时主动让位） | 规范与组件 |
| --- | --- | --- | --- | --- |
| `comic` | **手作纸墨 · 轻快消阻**<br>有按压物理与呼吸感，消解工具枯燥与畏难情绪 | 高频点击小工具、对话与灵感流、任务闯关、个人与同伴共创面板 | **破格选用**：把硬核算法或复杂机制做成「交互式科普拆解 / 新手引导游乐场」时极出彩。<br>**主动让位**：一旦面向外部工业客户、正式评审投屏或长文献精读，主动让位给后两者。 | [DESIGN.md](../DESIGN.md)<br>[comic.dtcg.json](../tokens/comic.dtcg.json)<br>`comic-panel` · `bubble` |
| `cupertino-tonal`（`clean` / `cupertino`） | **精修工程白底 · 冷静镇场**<br>高信噪比、光学微描边与 `5%` 炭黑压舱，投屏清晰可信 | FDE 工业驻场交付与评审汇报、ROI 指标与 `1:1` 趋势曲线、批次台账、现代 AI / SaaS 控制台 | **破格选用**：即便是 AI4S 科研或个人项目，只要重心是「消融实验榜单、吞吐延迟监控、一页纸定量进展汇报」，选它最利落。<br>**主动让位**：重心转向长段落原文精读与复杂概念继承拓扑时让位给 `scholarly-atlas`。 | [cupertino-tonal.md](cupertino-tonal.md)<br>[cupertino-tonal.dtcg.json](../tokens/cupertino-tonal.dtcg.json)<br>`tonal-panel` |
| `scholarly-atlas`（`atlas`） | **温润典籍宣纸 · 沉静慢读**<br>低眩光暖纸与衬线混排，适合数小时深度阅读与推演 | 知识图谱、本体继承树、标准/文献逐字溯源、三列公理与字段核验表 | **破格选用**：任何强调「证据链逐条核对、法规合同比对、学术编目与深度长文批注」的产品，用它能立刻摆脱廉价互联网后台感。<br>**主动让位**：需要强冲击力商业 KPI 投屏或轻松娱乐化互动时让位。 | [scholarly-atlas.md](scholarly-atlas.md)<br>[scholarly-atlas.dtcg.json](../tokens/scholarly-atlas.dtcg.json)<br>`tree-card` · `evidence-card` |

### 灰度地带决断原则

- **果断选型 + 半句透明说明**：遇到横跨两套气质的任务（如「团队内部实验看板」或「交互式技术报告」），不必停下来反问打断工作流——按「对外汇报/定量优先 `cupertino-tonal`、深度溯源优先 `scholarly-atlas`、自用消阻/科普优先 `comic`」果断拍板交付首版，并在回复中用半句话自然带出选型理由（提示可一键切换另一套）。
- **宿主既有规范优先**：在已有成熟设计系统的项目里仅做局部功能迭代且未要求换肤时，只应用第一层通用审美底座，不强行覆盖宿主色板。

## 按需注入命令

```bash
# 手作温度、轻快交互与科普游乐场 -> Comic 主题（DESIGN.md）
python3 skills/frontend-taste-inject/scripts/inject.py

# FDE 工业交付汇报、定量实验看板与现代 AI / SaaS -> Cupertino Tonal 精修白底主题
python3 skills/frontend-taste-inject/scripts/inject.py --theme cupertino-tonal
# 或简写：
python3 skills/frontend-taste-inject/scripts/inject.py --theme clean

# 知识图谱、本体拓扑、文献条款溯源与沉静慢读系统 -> Scholarly Atlas 温润博物图谱主题
python3 skills/frontend-taste-inject/scripts/inject.py --theme scholarly-atlas
# 或简写：
python3 skills/frontend-taste-inject/scripts/inject.py --theme atlas
```
