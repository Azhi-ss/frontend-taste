<div align="center">

<img src="assets/hero-desk.jpg" alt="Taste Zine Desk Moodboard" width="100%" />

# 📒 Taste Zine · 我的前端审美私货

**喂给 Agent 的个人视觉手账 —— 专治默认蓝紫霓虹、毛玻璃套娃与“一眼 AI 味”**

`5 套常驻皮肤` · `兼容 Google DESIGN.md 规范` · `内置 AI 八维科幻动态母法` · `Claude / Codex / Cursor / Gemini 通用`

<br/>

<img src="assets/status-card.svg" alt="个人审美当前状态" width="100%" />

</div>

## 🎨 衣柜里的五套常驻皮肤

不用背色号和圆角参数，按手头干的活直接看图挑：

<table>
<tr>
<td width="50%" valign="top">
<img src="assets/theme-comic.svg" alt="Comic 电影水粉与清线漫画" width="100%" />
<br/><b>🖍️ Comic · 电影水粉与清线漫画</b> <sub><a href="DESIGN.md">规范</a> · <a href="components/comic-panel/">样张</a></sub>
<br/><sub>同色温矿物水粉 + 双层画册墨影 + 白边模切贴纸 + 贴顶旁白分镜格。写机制科普白板、对话气泡与效率小工具时既有张力又有作品感。</sub>
</td>
<td width="50%" valign="top">
<img src="assets/theme-clean.svg" alt="Cupertino Tonal 精修银白" width="100%" />
<br/><b>🧊 Cupertino Tonal · 精修银白</b> <sub><a href="themes/cupertino-tonal.md">规范</a> · <a href="components/tonal-panel/">样张</a></sub>
<br/><sub>冷银白底 + `#f1f4f8` 零边框凹槽 + `#18181b` 炭黑控件压舱与 `#0071e3` 数据信号分离 + 无框单通道几何光学微标（禁糖果胶囊）+ 5 阶字号与 `>=5.37:1` 对比度门禁。给客户/老板投屏做阶段汇报、摆校准与消融定量大榜时镇场用。</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<img src="assets/theme-atlas.svg" alt="Scholarly Atlas 温润宣纸" width="100%" />
<br/><b>📜 Scholarly Atlas · 温润宣纸</b> <sub><a href="themes/scholarly-atlas.md">规范</a> · <a href="components/tree-card/">样张</a> · <a href="components/evidence-card/">引注慢读</a></sub>
<br/><sub>亚麻宣纸 + 青瓷古铜 + 正下方紧凑浮层下拉与 `30×30px` 无框矢量图标 + `761–1180px` 视口内停靠抽屉 + 先立支撑结论再摆完整句引注 + 慢读页眉去重与碎片表重组 + 次级轨迹默认单行收起且芯片书名化。啃知识图谱、画本体谱系树、逐条核对文献时慢读不累眼。</sub>
</td>
<td width="50%" valign="top">
<img src="assets/theme-studio.svg" alt="Spatial Studio 冰雾空间" width="100%" />
<br/><b>🧪 Spatial Studio · 冰雾空间</b> <sub><a href="themes/spatial-studio.md">规范</a> · <a href="components/spatial-panel/">样张</a></sub>
<br/><sub>浅雾冰白 + 零阴影指令舱 + 6px 光晕卡。跑 AI4S 实验寻优、提约束筛配方日常干活用。</sub>
</td>
</tr>
<tr>
<td colspan="2" valign="top">
<img src="assets/theme-blanc.svg" alt="Atelier Blanc Kinetic 高定白瓷科幻光桌" width="100%" />
<br/><b>💎 Atelier Blanc Kinetic · 高定白瓷科幻光桌</b> <sub><a href="themes/atelier-blanc.md">规范</a> · <a href="components/blanc-panel/">样张</a></sub>
<br/><sub>巴黎高定净白瓷釉 + 湿白漆推脊 MatCap + 三维轨道拆解 + 纯几何陀螺对焦环 + 欠阻尼弹簧光学游标尺 + 零偏转平面水光棱镜砖 + 三段式防重叠 `1:1` Retina 耦合音叉光谱。专为模型官宣门面页、分子/材料微观感官展台与 Keynote 高定科幻原型打造，死守零文字漂移与实心白瓷跨幕防重叠纪律。</sub>
</td>
</tr>
</table>

## ⚡ 怎么装、怎么用

一行装进全局 Agent 技能目录：

```bash
npx skills add Azhi-ss/frontend-taste -g -y
```

装完不用记脚本参数，平时写前端直接跟 Agent 说人话就行：

- **开新项目（单独且干净）**：Agent 会从上面五套里挑最贴的一套，直接在你项目根目录落**唯一一份**符合 `google-labs-code/design.md` 规范的 `DESIGN.md`，跨会话、换工具都能接着读；临时写单页小脚本则只在内存里参考，不留多余文件。
- **想钦定口味**：随口带一句 `“用漫画风”`、`“用干净汇报风”`、`“用宣纸图谱风”`、`“用冰雾空间风”` 或 `“用高定白瓷科幻光桌风”`。
- **攒出了新审美**：项目里调出顺眼的新细节后说一句 `“把这个风格存回我的审美库”`，自动校验归档。

<div align="center">
<br/>
<img src="assets/stickers-strip.jpg" alt="Taste Zine Die-Cut Stickers" width="92%" />
<br/><br/>
<sub>翻底稿 → <a href="DESIGN.md">审美底座 (DESIGN.md)</a> · <a href="themes/README.md">五主题速查</a> · <a href="components/README.md">7 组纯 CSS 静态样张</a> · <a href="tokens/">W3C DTCG 令牌</a></sub>
</div>
