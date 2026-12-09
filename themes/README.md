# Visual Themes

`frontend-taste` 采用**「共享第一层个人审美底座 + 并列第二层视觉主题」**架构。所有主题共享同一套 `--design-*` 语义 CSS 变量契约与无障碍底线，按场景按需加载单一主题，不把多套色板同时塞进上下文。

## 主题索引

| 主题标识 | 规范文件 | DTCG Tokens | 适用场景 | 推荐配套组件 |
| --- | --- | --- | --- | --- |
| `comic`（默认） | [DESIGN.md](../DESIGN.md) | YAML front matter | 个人效率工具、创意应用、轻量看板、对话产品 | [Bubble](../components/bubble/) |
| `scholarly-atlas`（别名 `atlas`） | [scholarly-atlas.md](scholarly-atlas.md) | [scholarly-atlas.dtcg.json](../tokens/scholarly-atlas.dtcg.json) | 知识图谱、工业本体工作台、AI4S 科研平台、严肃政企 B 端交付 | [Tree Card](../components/tree-card/) · [Evidence Card](../components/evidence-card/) |

## 按需注入命令

```bash
# 默认加载 Comic 主题（DESIGN.md）
python3 skills/frontend-taste-inject/scripts/inject.py

# 切换加载 Scholarly Atlas 温润博物图谱主题
python3 skills/frontend-taste-inject/scripts/inject.py --theme scholarly-atlas
# 或简写：
python3 skills/frontend-taste-inject/scripts/inject.py --theme atlas
```
