# frontend-taste

个人前端审美底座与三套并列视觉主题（`comic` + `cupertino-tonal` + `scholarly-atlas`，v2.7）的单一事实来源（single source of truth），供不同 Agent 在设计和实现界面前按需加载。

- **共享底座与默认主题：** [DESIGN.md](DESIGN.md)，包含全局常驻的「通用个人审美底座」与默认的「Comic v2.5 风格主题」（奶油纸、深紫矢量墨线、外重内轻、单黄防撞与底座锚定按压物理），配套 [tokens/comic.dtcg.json](tokens/comic.dtcg.json)。
- **并列主题库：** [themes/](themes/README.md)
  - **[Cupertino Tonal v2.6](themes/cupertino-tonal.md)**（别名 `clean` / `cupertino`）：面向 **FDE 工业驻场交付、阶段评审汇报** 与现代 AI/SaaS 产品的精修白底系统——`#f4f6f9 + #ffffff` 清爽白底、`1px` 光学微描边与贴地微影、`12/9/8/6px` 工程同心圆角、KPI 淡彩图标座与迷你 Sparkline/表内进度轨、`5%` `#18181b` 炭黑遥测锚点及 `1:1` 高清图表反拉伸铁律，配套 [tokens/cupertino-tonal.dtcg.json](tokens/cupertino-tonal.dtcg.json)。
  - **[Scholarly Atlas v2.7](themes/scholarly-atlas.md)**（别名 `atlas`）：亚麻宣纸、松烟深墨、青瓷矿物绿、双阶古铜、温润 `17/15/12px` 纸本圆角层级与**四形正交**（圆/菱/方/空心环）本体双编码的博物图谱系统；深度剥离英文假眉标、彩虹数字、满屏圆胶囊雨与假聊天气泡等 AI 模板味，采用书刊底线 Tab、纯纸本引注与三列对齐字段核验表，配套 [tokens/scholarly-atlas.dtcg.json](tokens/scholarly-atlas.dtcg.json)。
- **组件模块：** [components/](components/README.md)，按需读取的零依赖 HTML/CSS 参考实现，包含：
  - `comic`：`bubble`（原生矢量硬阴影与真实边框拼接漫画气泡）、`comic-panel`（外重内轻面板、底座锚定按钮、零抖动分段 Tab 与弱线表格）
  - `cupertino-tonal`：`tonal-panel`（`1px` 光学微描边白卡、`[data-surface]` 级联、同心 `8px/6px` 分段器、KPI 微视觉锚点、`5%` 炭黑终端窗与内联进度表）
  - `scholarly-atlas`：`tree-card`（四形正交微标、跨界 `.ft-port` 端口句柄、温润 `12px` 可折叠结构树节点与书刊底线 Tab）、`evidence-card`（中文学科面包屑与统一松烟墨刊头、纯纸本左铜线溯源引注、三列对齐字段核验表与 Booktabs 知识表格）
- **两个 Skills：** `frontend-taste-inject`（按场景注入主题与组件）与 `frontend-taste-publish`（校验并发布设计资产）。

## 安装

需要 Python 3、Git 和已登录的 GitHub CLI (`gh auth login`)。

```bash
npx skills add Azhi-ss/frontend-taste -g \
  --skill frontend-taste-inject --skill frontend-taste-publish -y
```

## 两个 Skills

### 1. frontend-taste-inject

按任务形态从 GitHub（或离线校验缓存 / 本地仓库副本）注入单一匹配主题，不把多套色板同时塞进上下文：

```bash
# 默认加载 Comic 主题（个人工具、创意应用、轻量看板）
python3 skills/frontend-taste-inject/scripts/inject.py

# 切换加载 Cupertino Tonal 精修白底主题（FDE 工业交付汇报、现代 AI 产品、通用 SaaS 控制台）
python3 skills/frontend-taste-inject/scripts/inject.py --theme cupertino-tonal
# 或简写：
python3 skills/frontend-taste-inject/scripts/inject.py --theme clean

# 切换加载 Scholarly Atlas 温润博物图谱主题（知识图谱、本体工作台、AI4S 科研与文献溯源平台）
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
| `FRONTEND_TASTE_THEME` | 未设置（默认 `comic`） | 预设主题（`comic` / `cupertino-tonal` (`clean`) / `scholarly-atlas` (`atlas`)） |
| `FRONTEND_TASTE_PATH` | `DESIGN.md` | 自定义注入文件路径 |
| `FRONTEND_TASTE_REF` | `main` | 注入分支、tag 或 commit |
| `FRONTEND_TASTE_DIR` | `~/Projects/frontend-taste` | 本地仓库路径 |
| `FRONTEND_TASTE_CACHE` | 系统 cache 下的 `frontend-taste` | 离线校验缓存位置 |

## 验证

```bash
python3 -m unittest discover -s tests -v
```
