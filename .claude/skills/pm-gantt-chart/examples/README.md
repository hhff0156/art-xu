# 示例输出复现

`assets/tasks_template.csv` 是一份"剧情长片完整 12 个月排期"样例。想看脚本输出什么样的横道图，跑：

```bash
# 在 vault 根目录执行（推荐）
python3 .claude/skills/pm-gantt-chart/scripts/render_gantt.py \
  .claude/skills/pm-gantt-chart/assets/tasks_template.csv \
  --out-dir .claude/skills/pm-gantt-chart/examples \
  --basename example-gantt
```

会生成：

- `example-gantt.html` ~20KB（plotly 走 CDN，不内嵌） — 浏览器打开看交互
- `example-gantt.png` ~150KB（需要 `pip install kaleido`）

试一下色盲安全配色：

```bash
python3 .claude/skills/pm-gantt-chart/scripts/render_gantt.py \
  .claude/skills/pm-gantt-chart/assets/tasks_template.csv \
  --out-dir .claude/skills/pm-gantt-chart/examples \
  --basename example-gantt-cb \
  --palette colorblind
```

按负责人聚合：

```bash
python3 .claude/skills/pm-gantt-chart/scripts/render_gantt.py \
  .claude/skills/pm-gantt-chart/assets/tasks_template.csv \
  --out-dir .claude/skills/pm-gantt-chart/examples \
  --basename example-gantt-by-owner \
  --group-by owner
```

## 为什么 examples/ 不直接放生成产物

生成产物会随脚本升级而变化（颜色、布局、字体），把它们 commit 进 git 会让 PR diff 充满无意义的二进制变更（PNG）或巨型 HTML diff（Plotly 嵌入数据）。

**脚本是 source of truth，示例是按需复现的**。本文件给出复现命令；想看效果跑一次即可，跑完的产物不要 commit。
