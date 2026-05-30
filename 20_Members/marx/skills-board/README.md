---
date: 2026-05-28
type: tool
status: active
tags: [skill-registry, port-registry, 看板]
---

# skills-board · skills 台账 + 端口隔离看板

针对「skills 过度 + 各 skill localhost 互相串台」两个问题做的本机看板。

## 三个文件

| 文件 | 作用 |
|------|------|
| `PORT-REGISTRY.md` | **单一数据源**:每个会起本机服务的 skill 固定一个互不重叠的端口。改端口先改这里。 |
| `build_board.py` | 扫 `.claude/skills/` 全量 skill + 读端口表 + socket 探测占用 → 生成 `skills-board.html`。0 依赖。 |
| `serve.py` | 可选 live server（:3030），每次请求重新探测，实时状态。不起也行。 |

## 怎么用

```bash
# 刷新看板(静态快照,推荐)
python build_board.py
# 然后直接双击 / file:// 打开 skills-board.html

# 漂移检测(端口重号 / 源码端口飘 / SKILL.md version 占位)
python build_board.py --check
# 干净时 exit 0 + "OK: no port drift",有问题 exit 1 + 打印清单

# 或实时版
python serve.py        # → http://127.0.0.1:3030  (只绑 loopback,无 auth)
```

## 看板能看到什么

1. **串台检测**(顶部告警区):
   - `[DUP]` 端口表里两个 skill 占同一端口 → 必须改表
   - `[DRIFT]` skill 源码引用的端口 ≠ 分配端口 → 队友 clone 跑 `npm run dev` 会撞,需同步源码
   - `[BUSY]` 端口当前被占(状态,非错误)
2. **本机端口分配**(权威表 + 实时占用红绿点)
3. **全量 skill 清单**(按类别分组,媒体/IP流程/文档/部署/学习/音乐/工具…)

## 端口分配速查(权威见 PORT-REGISTRY.md)

| 端口 | skill |
|------|-------|
| 3000 | transmodal-workstation(锚点) |
| 3010 | poster-studio-web |
| 3020 | video-studio-web |
| 3030 | skill-board(本看板可选 server,脚本在 `20_Members/marx/skills-board/`) |
| 7878 | concept-designer |
| 8731 | skills-frontend(文案 dry-run) |

## 变更记录

- 2026-05-29:skills-board 自身的可选 live server 从 **8740 → 3030**(固定端口,挪进工作台家族 30xx 段,跟 transmodal 3000 / poster 3010 / video 3020 同段好记)。`serve.py` / `PORT-REGISTRY.md` / 本 README 已同步。顺带腾空 8740(原是 skills-frontend 8731 顺延范围的顶端,现彻底无重叠)。
- 2026-05-28:poster→3010 / video→3020 / transmodal→3000 已写进各自 `package.json`(`next dev/start -p`)+ SKILL.md/README/setup 文档同步。串台 DRIFT 清零。
  - 注:`~/work/` 下已有的安装副本(如 video-studio-test:3002)是本机旧实例,重新 `setup` 后会跟新端口;要立刻生效就重启对应 app。
