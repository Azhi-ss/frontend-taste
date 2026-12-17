# frontend-taste

个人前端审美底座与三套并列视觉主题（`comic` + `cupertino-tonal` + `scholarly-atlas`，v2.8）的单一事实来源（single source of truth），赋予不同 Agent 既有严格反 AI 套路底线、又有启发式审美判断力的前端设计能力。

- **共享底座与 Comic 主题：** [DESIGN.md](DESIGN.md)，包含全局常驻的「第一层 · 通用个人审美底座」与「Comic v2.5 风格主题」（奶油纸、深紫矢量墨线、外重内轻、单黄防撞与底座锚定按压物理），配套 [tokens/comic.dtcg.json](tokens/comic.dtcg.json)。
- **并列主题库与启发式选型罗盘：** [themes/](themes/README.md)（按**「受众场合温度 × 屏幕主角 × 跨界巧思」**自主选型，不把 CLI 缺省 `comic` 当成无脑一刀切默认）
  - **`comic`（手作温度 · 轻快消阻）**：适合自己高频把玩的效率利器、对话与灵感流、任务闯关，以及把硬核技术化繁为简的**交互式科普/新手游乐场**。
  - **[Cupertino Tonal v2.6](themes/cupertino-tonal.md)**（别名 `clean` / `cupertino`，**现代工程 · 汇报镇场**）：适合 **FDE 工业驻场交付、高管评审投屏**、AI4S 消融实验定量榜单与现代 AI/SaaS 生产级工作台（`1px` 光学微描边与贴地微影、`12/9/8/6px` 工程同心圆角、KPI 微视觉锚点、`5%` `#18181b` 炭黑压舱与 `1:1` 高清图表反拉伸铁律），配套 [tokens/cupertino-tonal.dtcg.json](tokens/cupertino-tonal.dtcg.json)。
  - **[Scholarly Atlas v2.7](themes/scholarly-atlas.md)**（别名 `atlas`，**纸墨典籍 · 拓扑溯源**）：适合知识图谱、本体继承树、标准法规/学术文献逐字溯源与长时沉静慢读工作台（温润 `17/15/12px` 纸本圆角、四形正交本体双编码、书刊底线 Tab、纯纸本引注与三列对齐字段核验表），配套 [tokens/scholarly-atlas.dtcg.json](tokens/scholarly-atlas.dtcg.json)。
- **组件模块：** [components/](components/README.md)，按需读取的零依赖 HTML/CSS 参考实现：
  - `comic`：`bubble`、`comic-panel`
  - `cupertino-tonal`：`tonal-panel`
  - `scholarly-atlas`：`tree-card`、`evidence-card`
- **两个 Skills：** `frontend-taste-inject`（启发式选型并注入单一匹配主题与组件）与 `frontend-taste-publish`（校验并发布设计资产）。

## 安装

需要 Python 3、Git 和已登录的 GitHub CLI (`gh auth login`)。

```bash
npx skills add Azhi-ss/frontend-taste -g \
  --skill frontend-taste-inject --skill frontend-taste-publish -y
```

## 两个 Skills

### 1. frontend-taste-inject

Agent 先按「受众场合 × 屏幕主角 × 情绪温度」做启发式决断（灰度地带果断选定一套并在回复中用半句话点明理由，不盲目走 CLI 默认，也不抛选择题打断工作流），再注入单一匹配主题：

```bash
# 手作温度、日常把玩、轻快交互或硬核技术的趣味科普拆解 -> Comic 主题
python3 skills/frontend-taste-inject/scripts/inject.py

# FDE 工业交付汇报、定量实验对比看板、现代 AI / SaaS 生产级界面 -> Cupertino Tonal 精修白底主题
python3 skills/frontend-taste-inject/scripts/inject.py --theme cupertino-tonal
# 或简写：
python3 skills/frontend-taste-inject/scripts/inject.py --theme clean

# 知识图谱、本体拓扑、文献/法规逐条溯源与长时慢读工作台 -> Scholarly Atlas 温润博物图谱主题
python3 skills/frontend-taste-inject/scripts/inject.py --theme scholarly-atlas
# 或简写：
python3 skills/frontend-taste-inject/scripts/inject.py --theme atlas
```

严格要求在线版本时添加 `--require-live`。

### 2. frontend-taste-publish

当明确需要沉淀新打磨出的主题偏好或组件时使用：同步仓库 → 按底座 / 主题 / DTCG Tokens / 组件归档 → 自动化校验与 diff 审查 → 提交并推送到 `main`。

```bash
python3 skills/frontend-taste-publish/scripts/publish.py sync
python3 skills/frontend-taste-publish/scripts/publish.py check
git diff -- DESIGN.md themes tokens components
python3 skills/frontend-taste-publish/scripts/publish.py publish \
  --reviewed --message "Update frontend taste: <变化>"
```

## 组件与令牌按需读取

```bash
python3 skills/frontend-taste-inject/scripts/inject.py --path components/comic-panel/comic-panel.css
python3 skills/frontend-taste-inject/scripts/inject.py --path components/bubble/bubble.css
python3 skills/frontend-taste-inject/scripts/inject.py --path components/tonal-panel/tonal-panel.css
python3 skills/frontend-taste-inject/scripts/inject.py --path components/tree-card/tree-card.css
python3 skills/frontend-taste-inject/scripts/inject.py --path components/evidence-card/evidence-card.css
python3 skills/frontend-taste-inject/scripts/inject.py --path tokens/comic.dtcg.json
python3 skills/frontend-taste-inject/scripts/inject.py --path tokens/cupertino-tonal.dtcg.json
python3 skills/frontend-taste-inject/scripts/inject.py --path tokens/scholarly-atlas.dtcg.json
```

## 配置

| 环境变量 | 默认值 | 用途 |
| --- | --- | --- |
| `FRONTEND_TASTE_REPO` | `Azhi-ss/frontend-taste` | 风格仓库 |
| `FRONTEND_TASTE_THEME` | 未设置（CLI 缺省 `comic`） | 预设主题（`comic` / `cupertino-tonal` (`clean`) / `scholarly-atlas` (`atlas`)） |
| `FRONTEND_TASTE_PATH` | `DESIGN.md` | 自定义注入文件路径 |
| `FRONTEND_TASTE_REF` | `main` | 注入分支、tag 或 commit |
| `FRONTEND_TASTE_DIR` | `~/Projects/frontend-taste` | 本地仓库路径 |
| `FRONTEND_TASTE_CACHE` | 系统 cache 下的 `frontend-taste` | 离线校验缓存位置 |

## 验证

```bash
python3 -m unittest discover -s tests -v
```
