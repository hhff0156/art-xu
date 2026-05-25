---
name: pm-gantt-chart
description: 为电影/剧集项目生成横道图（甘特图），用于排期、进度跟踪、资源调度可视化。支持从结构化输入（CSV、JSON、用户口述）生成可交互的 HTML 横道图和静态 PNG 输出，按阶段（开发/前期/拍摄/后期/宣发）和负责人着色，标注关键里程碑（开机/杀青/DCP 交付等）。用户提到横道图、甘特图、Gantt、项目排期、进度表、制片计划表、拍摄日历、后期进度、希望把任务时间线可视化、想看每个阶段谁在做什么、或者需要把项目进度做成一张图给投资方/导演看 等任一情况都应使用此 skill。不处理详细的逐日通告单（用 prod-call-sheet skill），也不处理人员档期冲突检测（用 pm-resource-conflict skill）。
version: 1.0
owner: 团队公共
cross-tool: true
---

# pm-gantt-chart

生成电影项目横道图的 skill。核心流程：识别输入形式 → 整理成统一任务结构 → 调用 `scripts/render_gantt.py` 渲染 → 默认落到当前用户的 `attachments/`。

## 依赖（首次使用前装一次）

包含 `pandas`、`plotly`、`kaleido`（PNG 用）。前两个必须；kaleido 缺失只影响 PNG 输出，HTML 仍能生成。

**macOS + Homebrew Python**（团队默认环境）：

```bash
pip3 install --user --break-system-packages -r .claude/skills/pm-gantt-chart/scripts/requirements.txt
```

`--user` 把包装到 `~/Library/Python/3.x/`，不动 Homebrew；`--break-system-packages` 是 PEP 668 要求的显式开关，单加 `--user` 也会被拒。

**Linux / 其他 Python**：

```bash
pip3 install -r .claude/skills/pm-gantt-chart/scripts/requirements.txt
```

**洁癖派 / 不想动全局**：

```bash
python3 -m venv .claude/skills/pm-gantt-chart/.venv
source .claude/skills/pm-gantt-chart/.venv/bin/activate
pip install -r .claude/skills/pm-gantt-chart/scripts/requirements.txt
# 之后每次跑脚本前都要先 source 这个 venv,或者用 .venv/bin/python3 显式调
```

> 团队里多数成员选第一条 `--user --break-system-packages`，因为后续可以直接 `python3 ...` 不必激活 venv。

## 输入识别

用户的输入会是下面三种之一，按这个顺序判断：

1. **结构化文件**：用户上传 CSV / JSON / Excel。脚本直接吃 CSV 和 JSON；Excel 用 pandas 转一下即可。
2. **半结构化文本**：用户在对话里列了一堆任务和日期。先整理成"标准任务格式"JSON 再交给脚本。
3. **零结构化请求**："我要拍一部 90 分钟剧情长片，给我做个进度表"——从 `references/film_phase_presets.md` 顶部的判断树挑模板，填上预估时长后**先给用户确认**，再渲染。不要凭空编 task list，预设打底能保证不漏阶段。

## 标准任务格式

不管输入什么形式，最终都整理成下面这个结构再交给脚本：

```json
{
  "project": "项目名",
  "tasks": [
    {
      "id": "T1",
      "name": "剧本第三稿",
      "phase": "开发",
      "owner": "编剧组",
      "start": "2026-06-01",
      "end": "2026-07-15",
      "depends_on": [],
      "is_milestone": false
    }
  ]
}
```

字段说明：

- `phase` 必须用团队标准阶段名：**开发 / 前期 / 拍摄 / 后期 / 宣发**。脚本按此自动着色，写别的名字会归到"其他"用灰色画
- `is_milestone: true` 时该任务渲染为菱形节点，不画条形——用于"开机"、"杀青"、"DCP 交付"、"首映"等节点。里程碑的 `start` 和 `end` 写同一天即可
- `depends_on` 列出前置任务的 id（脚本目前不画依赖箭头，但保留字段供后续扩展，且能帮助你在排时间时验证逻辑）
- **日期格式**：标准 ISO `YYYY-MM-DD`。脚本能容忍 `2026年6月1日`、`2026/6/1`、`2026.6.1`，但写 JSON 时建议先归一化

## 渲染

最简形式：

```bash
python3 .claude/skills/pm-gantt-chart/scripts/render_gantt.py tasks.json
```

默认输出到 `<vault>/20_Members/{当前用户}/attachments/`，文件名 `gantt-<project>-<YYYYMMDD>.{html,png}`。**这符合 CLAUDE.md §0 写权限边界，无需额外确认**。脚本会自动从 `.claudian/claudian-settings.json` 读 `userName`。

交付到项目目录（团队区）时——例如 `1-项目 Projects/IDB/化妆镜/排期/`——必须**先向用户确认**：

```bash
python3 .claude/skills/pm-gantt-chart/scripts/render_gantt.py tasks.json \
  --out-dir "1-项目 Projects/IDB/化妆镜/排期" \
  --basename "化妆镜-排期-v1"
```

### 主要参数

| 参数 | 默认 | 说明 |
|---|---|---|
| `--out-dir` | `<vault>/20_Members/{user}/attachments` | 输出目录；非默认值时需用户确认 |
| `--basename` | `gantt-<project>-<YYYYMMDD>` | 输出文件名前缀（不含扩展名） |
| `--group-by` | `phase` | 也可 `owner`——按负责人聚合，回答"每个人在做什么" |
| `--palette` | `default` | 也可 `colorblind`——读 `assets/colorblind_palette.json`，对色弱观众/投影友好 |
| `--week-or-month` | `auto` | 时间轴粒度。`auto`：跨度 > 180 天用月、否则用周；可强制 `week`/`month` |

CSV 输入直接传 `.csv` 文件即可。CSV 的 `depends_on` 字段用分号分隔多个 id，`is_milestone` 写 `true`/`false`。

## 风格约束

- 时间轴默认按周；跨度 > 6 个月切到月（脚本自动判断，可被 `--week-or-month` 覆盖）
- **关键节点必须是 milestone**——别把"开机"画成 1 天的条形，那样阅读体验差且不显眼
- 任务垂直顺序默认按 phase → 开始时间排，保持自上而下的时间感
- 用户明确要求按负责人聚合时用 `--group-by owner`
- 投影 / 给色弱观众用 `--palette colorblind`

## 交付时的话术

渲染完先告诉用户**两件事**：

1. HTML 和 PNG 文件路径（用 vault 相对路径报）
2. 一句话总结：项目从 X 到 Y 共 N 个月，关键节点是 ___、___、___

这样导演 / 制片不用打开文件就能拿到核心信息，需要细节再点开。

## 已知坑

| 坑 | 触发条件 | 处理 |
|---|---|---|
| PNG 输出失败 | 没装 kaleido | `pip install kaleido`；只用 HTML 也可以 |
| 中文日期里带"至"或"到" | 用户写 `2026年6月1日至7月15日` | 整理 JSON 时先用正则拆掉中文连接词，或拆成两个字段 |
| `depends_on` 不画依赖箭头 | 脚本设计就是不画 | 仅做时间排查辅助；未来扩展点之一 |
| 拍摄橙（#F76707）和宣发红（#F03E3E）色弱难分 | 默认调色板 | 给投资方/色弱观众 → `--palette colorblind` |
| 长项目（> 2 年、任务 > 80）PNG 模糊 | 任务密集 | 拆 phase 分多张图；或只交付 HTML 让对方放大 |
| 文件名含 `/` 或空格 | `project` 含特殊字符 | 脚本自动 sanitize 成 `_` |
| 脚本找不到 vault 根 | 在 vault 外运行 | 退回 CWD；记得显式传 `--out-dir` |

## 跨工具映射

| 场景 | 下游 skill / 工具 |
|---|---|
| 横道图嵌入团队展示 / 投屏 | `obsidian-md-to-revealjs`（已有），或未来 `slides-revealjs-deck` |
| 横道图打包进给投资方的阅读版报告 | `obsidian-md-to-html`（已有） |
| 横道图发现档期冲突 → 转人员档期分析 | `pm-resource-conflict`（未来） |
| 横道图细化到逐日通告 | `prod-call-sheet`（未来） |

## 触发测试样例

写完这个 skill 后用下面的 prompt 验证它能被触发并产出合理结果：

1. "帮我给《XX》项目做个横道图，从开发到上映，剧情长片"
2. "这是我们项目的任务清单（附 CSV），转成甘特图给我"
3. "我想看一下后期阶段每个人在做什么，可视化一下"
4. "把这个项目的进度做成一张图发给投资方"（隐性请求测试）
