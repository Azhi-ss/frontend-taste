# frontend-taste

个人前端设计偏好的单一事实来源（single source of truth），供不同 Agent 在设计和实现界面前加载。

- **设计契约：** [DESIGN.md](DESIGN.md)，采用 YAML front matter 管理设计 tokens，正文描述布局、交互与验收。
- **组件模块：** [components/](components/)，保存可按需读取的小型参考实现；当前包含 Comic Bubble。
- **当前方向：** 可信的生产工具信息架构 + 奶油纸、深紫墨线、荧光黄与硬阴影的 Comic 皮肤。
- **两个 Skills：** 一个读取并注入最新风格；一个把新完成界面的偏好整理后发布回来。

## 安装

需要 Python 3、Git 和已登录的 GitHub CLI (`gh auth login`)。本仓库默认为私有，Skills CLI 也必须能读取该仓库。

```bash
npx skills add Azhi-ss/frontend-taste -g \
  --skill frontend-taste-inject --skill frontend-taste-publish -y
```

安装后新开 Agent 会话或刷新 Skill catalog。创建、修改或审查前端界面时，`frontend-taste-inject` 会自动进入候选并被触发；也可以显式说：

```text
用 frontend-taste-inject 加载我的前端风格，然后实现这个页面。
```

## 两个 Skills

### 1. frontend-taste-inject

从 GitHub 获取 `DESIGN.md`，把完整正文、来源和 SHA-256 注入当前上下文。成功获取后更新本地缓存；网络失败时可以回退到哈希校验通过的缓存，并明确标记 `offline_cache`。

直接运行：

```bash
python3 skills/frontend-taste-inject/scripts/inject.py
```

严格要求在线版本时添加 `--require-live`。

### 2. frontend-taste-publish

当用户明确要求“整理这次风格并上传”或“保存这个组件”时使用：同步仓库 → 读取旧偏好 → 区分全局规则与组件模块 → 校验和审查 diff → 仅提交 `DESIGN.md` 与 `components/` → push。

```bash
python3 skills/frontend-taste-publish/scripts/publish.py sync
# 阅读并编辑 DESIGN.md 后：
python3 skills/frontend-taste-publish/scripts/publish.py check
git diff -- DESIGN.md components
python3 skills/frontend-taste-publish/scripts/publish.py publish \
  --reviewed --message "Update frontend taste: <变化>"
```

## 组件参考

`DESIGN.md` 保持全局、简短；可复用代码放入 `components/<slug>/`。每个模块包含使用场景、tokens、无障碍说明与最小参考实现，并在 [组件索引](components/README.md) 登记。

需要某个模块时，不必注入整个组件库：

```bash
python3 skills/frontend-taste-inject/scripts/inject.py --path components/bubble/README.md
python3 skills/frontend-taste-inject/scripts/inject.py --path components/bubble/bubble.css
```

## 配置

| 环境变量 | 默认值 | 用途 |
| --- | --- | --- |
| `FRONTEND_TASTE_REPO` | `Azhi-ss/frontend-taste` | 风格仓库 |
| `FRONTEND_TASTE_PATH` | `DESIGN.md` | 注入文件路径 |
| `FRONTEND_TASTE_REF` | `main` | 注入分支、tag 或 commit |
| `FRONTEND_TASTE_DIR` | `~/Projects/frontend-taste` | 发布时使用的本地 clone |
| `FRONTEND_TASTE_CACHE` | 系统 cache 下的 `frontend-taste` | 注入缓存位置 |

## 维护原则

`DESIGN.md` 保持简短、可执行、跨项目；组件代码按模块放入 `components/`。项目专属字段留在项目内；机器路径、凭证和私有业务数据不进入风格仓库。全局规则只改 canonical 文件，组件只改所属模块与索引，避免互相漂移。

## 验证

```bash
python3 -m unittest discover -s tests -v
```
