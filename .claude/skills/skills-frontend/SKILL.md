---
name: skills-frontend
description: 本机网页版「文案工作台 / IP 创作 dry-run 面板」(Python3 标准库,0 依赖,localhost:8731)。选 IP×故事 → 看 vault 真实状态(产物 / 已用大师 / .work) → 点 P1/P2/P3 触发语做 dry-run(显示这次会加载哪些 STANDARDS/NOVEL/MANUSCRIPTS、L-011 与 canon-lint 会不会拦、写入目标在哪),也能实测 ip-canon-lint、或直接接 live claude 跑 ip-expert-* skill。IP 与成员**全自动发现**(扫 2-领域 Areas/*-IP/ + WORKSTATION_USER),对任意团队成员、任意 IP 自适应,不写死任何人名或 IP。触发词:"文案工作台 / IP 创作操作台 / 起文案工作台 / dry-run 面板 / 看故事调度 / 跑审稿大师面板 / 写作执行 dry-run / 责编 dry-run". 不适用:服务器/远程部署(只为单机 localhost,无 auth);不替代真正在 .claude/skills/ 里的 ip-expert-* skill(本面板是它们的前端 / dry-run 壳)。Platform: 跨平台(Python 3.9+)。
owner: marx
version: 0.2.1
cross-tool: false
---

# 文案工作台 (skills-frontend) — 本机 IP 创作 dry-run 面板

> 跑在 `localhost:8731` 的纯 Python(标准库,0 依赖)小站。选 IP × 故事 → dry-run 调度 IP 创作管线(审稿 / 写执 / 责编),先"看会怎么做"再真跑。
> 视觉:warm minimal,与 [[transmodal-workstation]] / [[video-studio-web]] 同源。
> **user / IP 全自动发现** —— 不写死任何成员名或 IP,扫 `2-领域 Areas/*-IP/` + `WORKSTATION_USER`,对全队任何人、任何 IP 自适应。

## 适用 / 不适用

✅ 适合:
- 你在用本 vault 的 IP 创作管线(ip-expert-reviewer / writer / editor + gate + lessons)
- 想在真调 Claude 跑 skill 之前,先 dry-run 看清"会加载什么 / 会不会被 gate 拦 / 写到哪"
- 想要一个 GUI 看某个 IP×故事 的产物状态、已用大师、`.work/` 暂存

❌ 不适合:
- 远程 / 多人共享实例(纯 localhost 单机,无 auth)
- 当作 ip-expert-* skill 的替代(它是这些 skill 的前端壳,真逻辑在 `.claude/skills/` 里)

## 启动

```bash
# 在 vault 根目录;WORKSTATION_USER = 你在 20_Members 下的目录名
WORKSTATION_USER=<你的目录名> python .claude/skills/skills-frontend/server.py
# vault 里只有一个成员目录时可省略 WORKSTATION_USER(会自动取那个)
# → 浏览器开 http://localhost:8731/   (8731 被占自动顺延到 8740)
```

依赖:Python 3.9+,0 第三方包。要真接 Claude(`/api/chat-stream`)还需本机 `claude` CLI + vault `.claude/mcp.json`(vault-media 等)。

## 自动发现规则(让它对任何人 / 任何 IP 都成立)

- **IP**:扫 `2-领域 Areas/` 下所有以 `-IP` 结尾的目录;每个 IP 自动判 canon 模式(`canon/`=模式A / `超canon/`=模式B)。
- **项目目录**:把 IP key 对到 `1-项目 Projects/` 下目录,顺序:同目录 `ip-map.json` 覆盖 > 精确同名 > 去分隔符归一化相等 > 归一化包含;都不中回退 `1-项目 Projects/<IP key>`。命名不规则时,在本 skill 目录放 `ip-map.json`:`{"<IP key>": "<项目目录名>"}`。
- **成员**:`WORKSTATION_USER` 环境变量;未设且 `20_Members/` 下只有一个目录时自动取它(否则成员相关功能受限,启动日志会提示)。

## 端口

默认 `8731`(PORT-REGISTRY SSOT 见 `20_Members/marx/skills-board/PORT-REGISTRY.md`),被占自动顺延到 `8740`(见 `pick_port`)。**只绑 `127.0.0.1`**(无外网暴露,无 auth)。改范围:`server.py` 顶部 `PORT_BASE` / `PORT_RANGE`。

> PORT-REGISTRY 是**单一数据源**,放在 marx 的成员区,但是**所有团队成员都引用同一份**(不要 fork 出自己版本)。改端口请走治理类 review。

## 边界(PoC 设计原则)

- ✅ 真读 vault 文件状态、真跑 `ip-canon-lint`
- ❌ dry-run 模式**不实际调 Claude、不写任何 vault 文件**(只输出"会怎么做")
- 真调 Claude 走 `/api/chat-stream`(spawn `claude` CLI,YOLO/acceptEdits 可选),受 vault `CLAUDE.md` 全部写盘边界约束

## 相关

- 依赖的真 skill:`.claude/skills/` 下的 `ip-expert-reviewer` / `ip-expert-writer` / `ip-expert-editor` / `ip-canon-lint`(团队优先,回退当前成员 `Drafts/skills/`)。
- 同源本机工作台:[[transmodal-workstation]](:3000)、[[poster-studio-web]](:3010)、[[video-studio-web]](:3020)。
- 端口台账(SSOT):`20_Members/marx/skills-board/PORT-REGISTRY.md`(team-wide,所有人引用同一份)。

## 更新日志

- v0.2.1 (2026-05-30) — server 显式 `allow_reuse_address`(LoopbackOnlyServer 子类);PORT-REGISTRY 描述修正为 team-wide SSOT(不是 per-member);文档明确"只绑 127.0.0.1"。
- v0.2 (2026-05-28) — generalize:去掉 marx / IDB / Mnemosyne 硬编码,按 WORKSTATION_USER + 自动发现 IP。
- v0.1 (2026-05-27) — 起草。
