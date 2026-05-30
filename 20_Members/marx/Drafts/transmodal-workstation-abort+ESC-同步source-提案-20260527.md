---
tags: [proposal, governance, transmodal-workstation, skill]
created: 2026-05-27
scope: project
status: executed-2026-05-27
execution_notes:
  - 已 cp ChatView.tsx 和 route.ts 从 ~/work/ → source/(diff 0)
  - 选项 c 采纳:FAST PATH 7 行 system prompt nudge 一并搬进 source/
  - SKILL.md 加"## 中断当前 turn"小节 + "几个坑"表加 image_to_video FAST PATH 行 + idle watchdog 行
  - stash@{0}(feat/links-v1.2-cleanup-and-shell-rule 上的 WIP)已诊断为冗余并 drop
target_files:
  - .claude/skills/transmodal-workstation/source/app/components/ChatView.tsx
  - .claude/skills/transmodal-workstation/source/app/api/chat/route.ts
  - .claude/skills/transmodal-workstation/SKILL.md
source_of_truth: ~/work/transmodal-workstation/(marx 本机验证已稳)
placeholder_links: true
---

# transmodal-workstation:把 abort + ESC 全套同步到 source/(提案)

> 治理类,AI 起草,marx review 后人工执行。

---

## 1. 背景

`~/work/` 已有完整的"中断 in-flight 请求"能力(客户端 + 服务端),且今天又加了 ESC 键盘快捷键。**`source/` 完全没有**——队友 setup.sh 装出来的是不能停的版本:长输出只能干等,后台 claude 子进程一直烧 API token。

要做的:把整套 abort 能力(客户端 6 处 + 服务端 4 处 + 文档 1 处)同步到 `source/`,让队友新装即用。

**单一可信源**:marx 本机 `~/work/transmodal-workstation/` —— 已在 Next.js 16.2.6 Turbopack 下验证。

---

## 2. 改动范围

| 文件 | 主要变更 |
|---|---|
| `source/app/components/ChatView.tsx` | 6 处客户端 abort(ref / AbortController / signal / AbortError / 按钮切换 / stop fn)+ 1 处 ESC useEffect + 1 处 TS 类型注解修复 |
| `source/app/api/chat/route.ts` | 服务端 `killChild` + SIGTERM→SIGKILL 2s 升级 + `req.signal` 监听 + 180s idle watchdog + `proc.on("close")` cleanup |
| `SKILL.md` | 新增"## 中断当前 turn(停止 / ESC)"小节 + "几个坑"表加一行解释 idle watchdog |

---

## 3. 客户端改动(ChatView.tsx)

**精确差异**已在 marx 本机:执行 `diff -u source/.../ChatView.tsx ~/work/.../ChatView.tsx` 拿到 8 个 hunk(本提案不重复贴 200 行 diff)。**最稳的同步方式**:

```bash
cp ~/work/transmodal-workstation/app/components/ChatView.tsx \
   .claude/skills/transmodal-workstation/source/app/components/ChatView.tsx
```

**cp 前再 `diff` 确认只有这 8 个 hunk,无其他意外改动**。

8 个 hunk 摘要(都是新增,无删除核心逻辑):

| # | 位置 | 内容 |
|---|---|---|
| 1 | 行 67 附近 | 加 `const abortRef = useRef<AbortController \| null>(null);` |
| 2 | 行 177-190 | 新增 ESC useEffect(只在 `pending` 时挂监听,带 `isComposing` 防 IME 误判) |
| 3 | `send()` 内 fetch 前 | `const ac = new AbortController(); abortRef.current = ac;` |
| 4 | `send()` 内 fetch 选项 | `signal: ac.signal` |
| 5 | `send()` catch 块 | `err.name === "AbortError"` → 显示 `⏹ 已停止` 而非 `❌` |
| 6 | `send()` finally 块 | `abortRef.current = null;` |
| 7 | 行 384 附近 | 新增 `const stop = () => abortRef.current?.abort();` |
| 8 | header 发送按钮 | 三元:`pending ? <停止按钮 (红)> : <发送按钮>` |

附带一处 TS 兼容性修复(`AssistantBubble` 里 `const blocks: Block[] = allBlocks.filter(...)` 加显式注解,防 TS 5.5+ inferred type predicate 把 `blocks` 收窄成 `TextBlock[]`)。

---

## 4. 服务端改动(route.ts)

**精确差异**:`source/route.ts` 缺整段"abort + idle watchdog"基础设施(7 处)。**同样最稳的同步方式**:

```bash
cp ~/work/transmodal-workstation/app/api/chat/route.ts \
   .claude/skills/transmodal-workstation/source/app/api/chat/route.ts
```

> ⚠️ **不能直接 cp**,因为 `~/work/route.ts` 有一段 marx 本机独有的 `[image_to_video FAST PATH]` system prompt nudge(7 行),不在 source/ 里。先 cp,然后**手动删掉那段**(grep `image_to_video FAST PATH` 找到位置)再保存。或:用 patch 工具只取 abort 相关 hunks。

7 个 hunk 摘要:

| # | 位置 | 内容 |
|---|---|---|
| 1 | spawn 之后 | `let killed = false; const child = proc;` |
| 2 | spawn 后接着 | `killChild(reason)` 函数:SIGTERM → 2s → SIGKILL,emit error,设 killed flag |
| 3 | killChild 后 | `const onAbort = () => killChild("client disconnected"); req.signal.addEventListener("abort", onAbort);` |
| 4 | onAbort 后 | `IDLE_MS = 180_000`(可调) + `resetIdle()` + 首次 `resetIdle()` |
| 5 | `proc.stdout.on("data")` 内首行 | `resetIdle();`(每收到 chunk 重置 idle) |
| 6 | `proc.on("close")` 内 | `if (idleTimer) clearTimeout(idleTimer); req.signal.removeEventListener("abort", onAbort);` |
| 7 | 同 close 处 | `if (code !== 0 && !killed)` 防 abort 时双重报错(killChild 已 emit) |

---

## 5. SKILL.md 文档新增

在"## 跨会话引用"和"## 几个坑 & 工程笔记"之间,加新小节:

```markdown
## 中断当前 turn(停止 / ESC)

模型回得太慢、跑歪了、或你只是想换个问法,不想等它写完整段:

| 操作 | 效果 |
|---|---|
| 点输入框旁边的 **停止** 按钮(红色,只在 pending 时出现) | 客户端 `AbortController` abort fetch → 后端 `req.signal` 监听到 → SIGTERM 杀 claude 子进程 → 2s 后 SIGKILL 兜底 |
| 按 **ESC** 键(等价于点停止) | 同上,只在 `pending` 时挂键盘监听,IME 输入法的 ESC 取消候选词不会被误判 |

中断后会在助手气泡尾部追加一行 `⏹ 已停止`(非 `❌` 错误);该 turn 的会话上下文已落在 claude `--resume` session 里,下条消息继续会沿用。

**idle watchdog**(180 秒无输出自动 kill):防 claude 或下游 MCP 卡死成"17 分钟僵尸进程"。命中时报 `aborted: no output for 180s`,直接换条消息再来。
```

并在"## 几个坑 & 工程笔记"表加一行:

| 现象 | 原因 | 处理 |
|---|---|---|
| 长时间没有任何输出后忽然报 `aborted: no output for 180s` | idle watchdog 触发(claude / MCP 卡死),不是网络或你的问题 | 直接发新消息;频繁出现 → 检查 vault-media MCP 服务器健康 |

---

## 6. 风险 & 兼容

| 维度 | 评估 |
|---|---|
| 与最近 6 个 commit (`f1e67df..ddb32d7`) | 完全兼容,均新增非破坏 |
| 与 q283hc `feat/workstation-star-cwx` PR | 零交叉(star 改 Lightbox/MessageBody/mediaStore,不动 ChatView 的 send/stop;route.ts 不被 PR 触及) |
| 老用户 `.env.local` / localStorage | 不动 |
| 跨平台合规(§5.x) | 全 TS / Node,无 mac-only;`child.kill("SIGTERM")` 在 Windows Node.js 上的语义是直接终止进程(无 graceful),效果一致 |
| `[image_to_video FAST PATH]` 本机独有改动 | **不在本提案** —— 该改动还没走治理流程,marx 单独决定要不要进 source/(看了再说) |

---

## 7. 测试清单(review 后跑)

- [ ] 发一句长 prompt(比如"写 2000 字介绍"),pending 期间点 **停止** → 看到 `⏹ 已停止`,后端日志看到 `aborted: client disconnected` 和 claude 进程 close
- [ ] 同上,改为按 **ESC** 键 → 效果一致
- [ ] pending 期间按 ESC 但同时正在输入中文(IME 候选词浮起) → ESC 只关候选词,不中止请求
- [ ] 中断完后立即发下一条消息,确认 claude session 用 `--resume` 接得上、不丢上下文
- [ ] 模拟 idle watchdog:跑一条会触发 vault-media 长视频(>3 分钟),等 180s 看是否自动 kill 报 `no output for 180s`

---

## 8. 建议的 commit message

```
feat(transmodal-workstation): 客户端 + 服务端中断支持(停止按钮 / ESC / SIGTERM / idle watchdog)

把 marx 本机 (~/work/) 已稳的 abort 能力同步到 source/,让队友新装即用:

客户端(ChatView.tsx):
- 加 abortRef + AbortController 包 fetch
- send/停止 按钮切换(pending 时显示红色"停止")
- ESC 键盘快捷键(只在 pending 时挂监听,IME 友好)
- AbortError 静默化为 "⏹ 已停止" 而非 "❌"

服务端(api/chat/route.ts):
- req.signal 监听 → SIGTERM → 2s → SIGKILL 兜底
- 180s idle watchdog(防 claude / MCP 卡死成僵尸)
- proc close 时清理 timer + listener,防 abort 时双重报错

SKILL.md 加"## 中断当前 turn"小节 + "几个坑"表加 idle watchdog 解释。

起源决策:20_Members/marx/Drafts/transmodal-workstation-abort+ESC-同步source-提案-20260527.md
单一可信源:marx 本机 ~/work/(已在 Next.js 16.2.6 Turbopack 验证)
```

---

## 9. 回滚

单 commit revert 即可。

- 客户端 revert 后:fetch 失去 signal,服务端没了 abort/idle/cleanup —— 行为退回到 commit 前(请求只能等完成)
- 文档同 revert
- 老用户本机 `~/work/` 不受影响(那是独立副本)

---

## 10. 执行步骤(给 marx)

```bash
# 1. 客户端 cp(8 hunk 全部跟 ~/work/ 对齐)
cp ~/work/transmodal-workstation/app/components/ChatView.tsx \
   .claude/skills/transmodal-workstation/source/app/components/ChatView.tsx

# 2. 服务端 cp,然后手动删掉 [image_to_video FAST PATH] 那 7 行(grep 找)
cp ~/work/transmodal-workstation/app/api/chat/route.ts \
   .claude/skills/transmodal-workstation/source/app/api/chat/route.ts

#    在编辑器里搜 "image_to_video FAST PATH" → 删掉那个 if 块(约 7 行 + 周边空行)
#    或者(更稳):用 git apply 一份只含 abort hunks 的 patch

# 3. 编辑 SKILL.md,按 §5 加新小节 + 表行

# 4. 校验:三个文件 git diff 看一眼,无意外
git diff .claude/skills/transmodal-workstation/

# 5. 暂存 + commit + push
git add .claude/skills/transmodal-workstation/
git add 20_Members/marx/Drafts/transmodal-workstation-abort+ESC-同步source-提案-20260527.md
git commit  # 用 §8 commit message
git pull --rebase
git push origin main

# 6. 团队广播一句:
#    "workstation 加了 中断当前 turn 能力(红色 停止 按钮 + ESC 键)。
#     新装队友:setup.sh 自动带。
#     已装队友:单文件 cp ChatView.tsx + route.ts,或 rm -rf ~/work/transmodal-workstation && setup.sh"
```

---

## 11. 不在本提案内(后续可单独提)

- `[image_to_video FAST PATH]` 是否进 source/(本机独有的 system prompt nudge,等 marx 决定)
- ESC 之外更多快捷键(Shift+ESC 撤回上条 / Cmd+K 清当前 / Cmd+Enter 发送等)—— 暂不做,够用就好
- idle watchdog 阈值(180s)是否做成 settings 可调 —— 实际跑出问题再说
