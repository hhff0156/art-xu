# OpenClaw Workspace · Skills 迁移清单

> [!info] 用途
> 把 `~/.claude/skills/` 已有的 Claude Code skills,按可迁移性分层,标好"装好 OpenClaw 后哪些直接 copy、哪些要装依赖、哪些不用迁"。
>
> 来源:`~/.claude/skills/` · 扫描日期:2026-05-25

## 一句话结论

**9 个 skills 里有 5 个可以直接复用(无脚本或纯标准库 Python),覆盖你日常 80% 的视觉化/导出需求。** 剩下 4 个需要装 pip 依赖或评估工具集兼容性。

---

## 分层迁移表

### 层 1 · 零依赖 · 直接复制即用(3 个)

纯指令模板 + JSON 生成,OpenClaw 4 工具(Read/Write/Edit/Bash)即可跑。

| Skill | 用途 | 复制路径 |
|---|---|---|
| `mermaid-visualizer` | 文本 → Mermaid 图(流程图/思维导图等) | `~/.claude/skills/mermaid-visualizer/` → `<openclaw-workspace>/skills/mermaid-visualizer/` |
| `obsidian-canvas-creator` | 文本 → Obsidian Canvas JSON(.canvas) | 同上 |
| `excalidraw-diagram` | 文本 → Excalidraw 图(Obsidian/Standard/Animated) | 同上 |

**迁移命令**(等 OpenClaw 容器跑起来后):

```bash
# host 视角,workspace 已挂载到容器内 /workspace
WS="/Users/marx13738460375/Documents/Obsidian Vault/20_Members/marx/openclaw-workspace"
for s in mermaid-visualizer obsidian-canvas-creator excalidraw-diagram; do
  cp -r "$HOME/.claude/skills/$s" "$WS/skills/"
done
```

---

### 层 2 · 纯 Python 标准库 · 容器有 Python 即可(2 个)

| Skill | 依赖 | 备注 |
|---|---|---|
| `obsidian-md-to-html` | `convert.py` 用 Python 3 标准库 | OpenClaw 官方 image 自带 Python 3,直接复制 |
| `obsidian-md-to-revealjs` | 依赖上一项的 parser | 必须和 `obsidian-md-to-html` 一起复制(不能拆) |

**迁移命令**:

```bash
for s in obsidian-md-to-html obsidian-md-to-revealjs; do
  cp -r "$HOME/.claude/skills/$s" "$WS/skills/"
done
```

**验证**:复制后在 Telegram 发"做成幻灯片",看是否触发。

---

### 层 3 · 有 pip 依赖 · 需在容器内装(1 个)

| Skill | 依赖 | 备注 |
|---|---|---|
| `scholar-skill` | `requirements.txt`(en + zh-CN 双版本) | 在容器里 `pip install -r /workspace/skills/scholar-skill/requirements.txt`,或者跳过 |

**判断**:scholar-skill 是学术研究类,你日常没怎么用过 → **建议跳过**,等真需要再迁。

---

### 层 4 · 工具集合依赖 · 评估后再迁(3 个)

OpenClaw 默认 4 工具(Read/Write/Edit/Bash)是 Claude Code 工具子集,**没有** `Glob`、`Grep`、`WebFetch`。这些 skill 用了那些工具:

| Skill | 用了哪些 Claude Code 专属工具 | OpenClaw 替代 | 是否迁 |
|---|---|---|---|
| `tutor-setup` | `Glob, Grep, WebFetch` | Bash 替代 Glob/Grep,WebFetch 看 OpenClaw 是否提供 web toolset | ⏳ 装好后实测 |
| `tutor` | 同上 | 同上 | ⏳ 装好后实测 |
| `follow-builders` | 中央 feed,需要网络 | OpenClaw 默认会有 HTTP 能力(不然 IM 通信不了) | ✅ 可迁,但意义不大(`/ai` 在 Telegram 不如在 Claudian 用) |

---

### 不迁 / 不适用(4 个)

| Skill | 不迁原因 |
|---|---|
| `pm-gantt-chart` | 制片排期,你目前剧本阶段没到这步;真到时再单独迁 |
| `update-config`、`keybindings-help` 等 | 这是 Claude Code 自身的元 skill,OpenClaw 不需要 |
| 各 obsidian:* 系列(`obsidian:json-canvas`、`obsidian:obsidian-cli` 等) | Claudian 专属,涉及 vault 写盘,**不允许**迁到 OpenClaw(SOUL.md 限制) |
| 各内置工具 skill(`verify`、`code-review`、`run` 等) | Claude Code 内部流程,OpenClaw 走桥接调用 Claude Code 即可,不需要本地副本 |

---

## 迁移顺序建议

| 阶段 | 时机 | 迁哪些 |
|---|---|---|
| **第 0 步** | OpenClaw 容器跑起来 + SOUL.md 加载完 | (不迁,先空跑测试 SOUL 边界) |
| **第 1 步** | 空跑 OK 后 | 层 1 三个 + 层 2 两个(共 5 个)|
| **第 2 步** | 用一周观察 | 看 marx 在 IM 触发哪些 skill 不够用,补充 |
| **第 3 步** | 装好 `openclaw-claude-code-skill` 桥接后 | 复杂任务直接走桥接,本地 OpenClaw skill 库就稳定在 5-7 个 |

---

## 迁移完成后的目录结构

```
20_Members/marx/openclaw-workspace/
├── SOUL.md                      ← 不可变人格(已写)
├── config/
│   └── openclaw.json            ← 等你发现成 config
├── skills/
│   ├── README.md                ← 本文件
│   ├── mermaid-visualizer/      ← 层 1
│   ├── obsidian-canvas-creator/ ← 层 1
│   ├── excalidraw-diagram/      ← 层 1
│   ├── obsidian-md-to-html/     ← 层 2
│   └── obsidian-md-to-revealjs/ ← 层 2
├── logs/                        ← 每日日志(OpenClaw 自动 append)
└── scratch/                     ← 草稿暂存(reveal.js 输出 / 生图等)
```

---

## 待办

- [ ] 等 Docker 装好
- [ ] 等 marx 发以前的 OpenClaw config(关键文件:`openclaw.json` / `docker-compose.yml`)
- [ ] 调整 config 适配本机路径(vault 挂载点 / API key 来源 / Telegram bot token)
- [ ] OpenClaw 容器跑起来 → 空跑测试 SOUL 边界(发"删 X.md" 应该拒绝)
- [ ] 按"迁移顺序建议"分阶段迁 5 个 skills
- [ ] 在 Telegram 触发每个 skill,验证 OpenClaw 能识别并跑通

---

## 关联

- 上游:[[20_Members/marx/工具栈 README]]
- SOUL 配套:[[20_Members/marx/openclaw-workspace/SOUL.md]]
- 部署 checklist:[[20_Members/marx/Drafts/OpenClaw 部署 checklist-20260525]]
- 标准:[[3-资源 Resources/LLMWiki/wiki/concepts/概念_agentskills_io]]
