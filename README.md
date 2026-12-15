# frontend-taste

个人前端审美底座与三套并列视觉主题（`comic` + `cupertino-tonal` + `scholarly-atlas`）的单一事实来源（single source of truth），供不同 Agent 在设计和实现界面前按需加载。

- **共享底座与默认主题：** [DESIGN.md](DESIGN.md)，包含全局常驻的「通用个人审美底座」与默认的「Comic 风格主题」（奶油纸、深紫墨线、外重内轻与单黄防撞）。
- **并列主题库：** [themes/](themes/README.md)
  - **[Cupertino Tonal v1.0](themes/cupertino-tonal.md)**（别名 `clean` / `cupertino`）：融合 Apple `#f5f5f7 + #ffffff + #1d1d1f` 精密留白、Google M3 无框色阶容器与 `Surface/Overlay` 分层的现代纯净白底系统，配套 [tokens/cupertino-tonal.dtcg.json](tokens/cupertino-tonal.dtcg.json)。
  - **[Scholarly Atlas v1.0](themes/scholarly-atlas.md)**（别名 `atlas`）：亚麻宣纸、松烟深墨、青瓷矿物绿、双阶古铜、中英古典衬线混排与几何语义双编码的温润博物图谱系统，配套 [tokens/scholarly-atlas.dtcg.json](tokens/scholarly-atlas.dtcg.json)。
- **组件模块：** [components/](components/README.md)，按需读取的轻量 HTML/CSS 参考实现，当前包含 `bubble`（漫画气泡）、`tonal-panel`（无框色阶舞台、反色输入框与静音状态表）、`tree-card`（双编码本体结构树卡片）与 `evidence-card`（AI 抽取溯源卡片与低噪知识表格）。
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

# 切换加载 Cupertino Tonal 纯净白底主题（现代 AI 产品、通用 SaaS 控制台、苹果/谷歌极简白底风）
python3 skills/frontend-taste-inject/scripts/inject.py --theme cupertino-tonal
# 或简写：
python3 skills/frontend-taste-inject/scripts/inject.py --theme clean

# 切换加载 Scholarly Atlas 温润博物图谱主题（知识图谱、本体工作台、AI4S 科研与严肃 B 端）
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
python3 skills/frontend-taste-inject/scripts/inject.py --path components/bubble/bubble.css
python3 skills/frontend-taste-inject/scripts/inject.py --path components/tonal-panel/tonal-panel.css
python3 skills/frontend-taste-inject/scripts/inject.py --path components/tree-card/tree-card.css
python3 skills/frontend-taste-inject/scripts/inject.py --path components/evidence-card/evidence-card.css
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
