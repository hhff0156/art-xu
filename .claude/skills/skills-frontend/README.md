---
date: 2026-05-27
type: poc
status: team skill · generalized(user/IP 自适应)
parent: "[[文案工作台-A骨架B语言-总体设计-草稿-20260527]]"
tags:
  - PoC
  - 工作台
  - 前端
---

# 文案工作台 · 前端 PoC

## 这是什么

一个**本机网页 dry-run 面板**,让你在把 9 个 skill 真正 Move 进 `.claude/skills/` 之前,**直观验证调度逻辑**:
- 选 IP + 故事 → 看 vault 里它的真实状态(产物、已用大师、.work/)
- 点触发语按钮 → **dry-run**:显示这个 skill 会加载哪些 STANDARDS / NOVEL / MANUSCRIPTS 文件、L-011 / canon-lint 会不会拦、写入目标在哪
- 实测 `ip-canon-lint`(就是 [[skills/ip-canon-lint/lint.py]] 那个 Python)对任意路径会不会 BLOCK

**关键边界**:
- ✅ 真读 vault 文件状态
- ✅ 真跑 canon-lint
- ❌ **不实际调 Claude 跑 skill**——dry-run 只输出"会怎么做",不动笔
- ❌ 不写任何 vault 文件

## 怎么跑

```bash
# 在 vault 根目录,设好 WORKSTATION_USER = 你在 20_Members 下的目录名
WORKSTATION_USER=<你的目录名> python ".claude/skills/skills-frontend/server.py"
# (vault 里只有一个成员目录时,WORKSTATION_USER 可省略,会自动取那个)

# 终端会打:
#   👉 在浏览器打开: http://localhost:8731/
```

打开 `http://localhost:8731/` 即可。Ctrl-C 停。

**依赖**:Python 3.9+,**0 第三方包**(纯标准库)。符合 CLAUDE.md §5.x 跨平台脚本基线。

## 怎么用(推荐流程)

### 1. 看你 vault 现状
- IP 选任意一个(下拉框是**自动发现**的 `2-领域 Areas/*-IP/`)
- 故事选任意一个
- 左侧"当前状态"会列出:故事目录、state/ 是否已建、各产物 md(树状图 / 鱼骨图 / 写执 / 小说 / 责编)、.work/ 暂存

### 2. 试 P1 审稿调度
- 点 `[故事]结构稿提交审稿`
- 右下出 dry-run:
  - ✓ L-011 校验(因为 used-experts.md 还不存在,默认未用过)
  - ✓ MANUSCRIPTS 前置:树状图 / 鱼骨图 都在
  - ✓ canon-lint(写入目标在 .work/,不命中 canon)
  - 列出会加载的 STANDARDS(评论审稿大师 / 审稿标准 v1 / 审稿方法)
  - 列出会加载的 NOVEL(**动态列出**该 IP 的 canon/超canon 目录文件)
  - 写入目标 `.work/{故事}-审稿-时间戳.md`

### 3. 试 P2 写执调度(应该被拦)
- 点 `[故事]开始写作执行`
- dry-run 出:
  - ✗ MANUSCRIPTS 前置缺 `{故事}审稿.md`(因为还没跑过 P1)
  - 这就是 16STAGE / gate 1 的纪律——前置没过,不让推进

### 4. 试 canon-lint
- 下方"ip-canon-lint 实测"
- 点快速样本里的"canon/...(应 BLOCK)"
- 应该看到 `[BLOCK] code=2 · canon 路径(路径段名 'canon' 命中)`
- 再试"`.work/...`(应 OK)" → `[OK] code=0`

## 设计取舍(为什么和超模态长得像但用法不一样)

| 维度 | 超模态 transmodal-workstation | 这个 PoC |
|---|---|---|
| 形态 | Next.js + npm 安装 | Python 3 标准库,0 依赖 |
| UI | 聊天 | 调度面板 |
| 后端 | spawn `claude` CLI | dry-run + Python 工具调用 |
| 写 vault | 通过 Claude 工具会写 | **不写**任何 vault 文件 |
| 启动 | `bash setup.sh` + npm install | `python server.py` |
| 配色 | Mercury warm minimal | **同款 warm minimal**(移植 globals.css 调色) |

## 下一步

1. 确认依赖的 ip-* skill(canon-lint / experts-roster / expert-reviewer 等)在 `.claude/skills/`(团队优先;没有则回退当前成员 `Drafts/skills/`)
2. 选你的 IP + 故事真跑一次 P1
3. 跑通后,可参考超模态把面板的 dry-run 改成真调 Claude(已内置 `/api/chat-stream` spawn `claude`)

## 风险 / 已知坑

- ⚠ Port 默认 8731,被占自动顺延到 8740(见 `pick_port`);要改范围改 `server.py` 顶部 `PORT_BASE`/`PORT_RANGE`
- ⚠ IP 自动发现靠"`2-领域 Areas/` 下目录以 `-IP` 结尾";项目目录靠归一化匹配,**不规则命名**用同目录 `ip-map.json` 覆盖(`{"<IP key>":"<项目目录名>"}`)
- ⚠ Dry-run 的"会加载哪些文件"是从 EXPERT_LOAD_PLAN 硬编码读的,与 SKILL.md 的 §1 同步是**人工维护**——后续如果 SKILL.md 改动了加载顺序,要记得同步 server.py
- ⚠ `read_story_state` 默认假设 state/current.md 用 YAML frontmatter on .md(O3=A 的决定);如果之后改成 JSON,要重写解析

## Changelog
- v0.1 · 2026-05-27 · 起草
- v0.2 · 2026-05-28 · generalize:去掉所有 marx / IDB / Mnemosyne 硬编码,改成按 WORKSTATION_USER + 自动发现 IP;进 `.claude/skills/` 成为团队 skill
- v0.2.1 · 2026-05-30 · server 显式 `allow_reuse_address`;PORT-REGISTRY 描述修正为团队 SSOT(`20_Members/marx/skills-board/PORT-REGISTRY.md`,team-wide)
