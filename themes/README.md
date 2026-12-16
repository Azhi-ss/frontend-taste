# Visual Themes

`frontend-taste` 采用**「共享第一层个人审美底座 + 并列第二层视觉主题」**架构。三套主题全部具备完整的规范文档、W3C DTCG 2025.10 令牌文件与零依赖核心组件套件，共享 `--design-*` 语义 CSS 变量契约与无障碍底线，按场景加载单一主题。

## 主题索引

| 主题标识 | 规范文件 | DTCG Tokens | 适用场景 | 推荐配套组件 |
| --- | --- | --- | --- | --- |
| `comic`（默认） | [DESIGN.md](../DESIGN.md) | [comic.dtcg.json](../tokens/comic.dtcg.json) | 个人效率工具、创意应用、轻量看板、对话产品 | [Comic Panel](../components/comic-panel/) · [Bubble](../components/bubble/) |
| `cupertino-tonal`（别名 `clean` / `cupertino`） | [cupertino-tonal.md](cupertino-tonal.md) | [cupertino-tonal.dtcg.json](../tokens/cupertino-tonal.dtcg.json) | **FDE 工业驻场交付与高管评审汇报**、现代 AI 原生产品、通用 SaaS 控制台、macOS 质感工具 | [Tonal Panel](../components/tonal-panel/) |
| `scholarly-atlas`（别名 `atlas`） | [scholarly-atlas.md](scholarly-atlas.md) | [scholarly-atlas.dtcg.json](../tokens/scholarly-atlas.dtcg.json) | 知识图谱、本体档案工作台、AI4S 文献与古典学术型平台 | [Tree Card](../components/tree-card/) · [Evidence Card](../components/evidence-card/) |

## 按需注入命令

```bash
# 默认加载 Comic 主题（DESIGN.md）
python3 skills/frontend-taste-inject/scripts/inject.py

# 切换加载 Cupertino Tonal 精修白底主题（FDE 工业交付汇报、现代 SaaS 与极简白底界面）
python3 skills/frontend-taste-inject/scripts/inject.py --theme cupertino-tonal
# 或简写：
python3 skills/frontend-taste-inject/scripts/inject.py --theme clean

# 切换加载 Scholarly Atlas 温润博物图谱主题
python3 skills/frontend-taste-inject/scripts/inject.py --theme scholarly-atlas
# 或简写：
python3 skills/frontend-taste-inject/scripts/inject.py --theme atlas
```
