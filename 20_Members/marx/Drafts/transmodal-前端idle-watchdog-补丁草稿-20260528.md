---
tags: [draft, proposal, transmodal-workstation, bugfix, 治理类]
created: 2026-05-28
status: 起草中(待 review)
owner: marx
治理类: true
影响: .claude/skills/transmodal-workstation/source/app/components/ChatView.tsx
placeholder_links: true
---

# 提案 · transmodal 前端 idle watchdog

> **治理类改动**:本文件改动的是团队共享 skill `transmodal-workstation`。按 [[CLAUDE.md]] §"治理类改动的执行边界",AI **只起草**,人 review + 人改 source + 人 commit。本草稿给出精确到字符的 diff、影响范围、回滚方案。

## 1. 问题(2026-05-28 实测复现)

marx 的工作台 `localhost:3000/#conv=default` UI 卡在"停止"按钮可见状态约 8 小时,但:

- `localhost:3000` HTTP 200,next dev 进程健康
- **没有任何 transmodal spawn 的 claude 子进程在跑**(后端早退了)
- conv 持久化文件 `default.md` 1m+ 没写新内容,停在"先检查 python-docx 是否可用"
- 即页面"假装在思考",实际后端已死

## 2. 根因

`ChatView.tsx` 的流式读取循环(当前约 338-340 行):

```ts
while (true) {
  const { value, done } = await reader.read();
  if (done) break;
  ...
}
```

`await reader.read()` 在 **SSE 半开**(TCP 连接活着、但服务端永远不再来数据、也不发 FIN/RST)时:

- 不 resolve(没有新 chunk)
- 不 reject(连接没"错误",只是静默)

于是 `while(true)` 永久 hang → `finally{ setPending(false) }`(当前约 380 行)永不执行 → UI 永远 `pending=true` → "停止"按钮永远在,SparkleIcon 永远转。

**为什么后端 watchdog 救不了**:后端 `route.ts` 有 180s idle watchdog(`IDLE_MS`),但它只能 SIGTERM 后端的 claude 子进程,然后 `emit({done})`。如果断的是**浏览器↔Next 之间那段 SSE**,后端 emit 的 `done` 根本到不了浏览器。前端没有自己的兜底,就只能干等。

**触发场景**(任一即可):笔记本休眠→唤醒、Wi-Fi 切换、浏览器后台标签被冻结、代理/VPN 抖动、Next dev HMR 重启把旧连接挂起。

## 3. 修复思路

给前端加一个**对称的 idle watchdog**:每收到一个 chunk 就重置计时;`FRONTEND_IDLE_MS` 内零数据就 `ac.abort()` —— abort 会让 `reader.read()` reject(AbortError),打破循环、跑 `finally`、`setPending(false)`,UI 恢复可用。

**阈值取 240s**:后端 watchdog 是 180s,健康连接下后端永远先 kill→emit done/error,这些经健康 SSE 先到前端;前端 240s 只在"SSE 本身断了、后端消息到不了"时才作为安全网触发。留 60s 缓冲确保不与后端抢跑、不误杀慢但正常的 turn(如 vault-media 视频生成最长被后端限到 180s)。

## 4. 精确补丁(6 个 hunk,against 当前 ChatView.tsx)

> 行号以当前 `~/work/transmodal-workstation/app/components/ChatView.tsx`(= source 同版)为准。review 时以"锚点字符串"为准,不要只认行号。

### Hunk 1 — 加模块常量(在 `LEGACY_SESSION_KEY` 那行之后)

锚点:
```ts
const LEGACY_SESSION_KEY = "transmodal.chat.session.v1";
```
其后新增:
```ts

// 前端 idle watchdog 上限。后端 idle watchdog 是 180s(见 app/api/chat/route.ts
// IDLE_MS):正常情况下后端先 kill claude 并经 SSE emit done/error。本前端 watchdog
// 是「SSE 本身静默断裂」的安全网 —— 当 TCP 半开 / 浏览器被冻结 / 网络切换导致
// reader.read() 永久 hang 时,N 秒无数据就主动 abort,避免 UI 永远卡在 pending。
// 240s = 后端 180s + 60s 缓冲:确保健康连接下后端的 done/error 先到,不误杀慢 turn。
const FRONTEND_IDLE_MS = 240_000;
```

### Hunk 2 — 加两个 ref(在 `abortRef` 那行之后)

锚点:
```ts
  const abortRef = useRef<AbortController | null>(null);
```
其后新增:
```ts
  // 见 FRONTEND_IDLE_MS:静默超时自动 abort 的计时器 + 标记本次 abort 是否由它触发
  const watchdogRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  const watchdogTrippedRef = useRef(false);
```

### Hunk 3 — send() 里建 watchdog(在 `abortRef.current = ac;` 之后)

锚点:
```ts
    const ac = new AbortController();
    abortRef.current = ac;
```
其后新增:
```ts
    watchdogTrippedRef.current = false;
    const armWatchdog = () => {
      if (watchdogRef.current) clearTimeout(watchdogRef.current);
      watchdogRef.current = setTimeout(() => {
        watchdogTrippedRef.current = true;
        ac.abort(); // 让 reader.read() reject(AbortError),打破死循环
      }, FRONTEND_IDLE_MS);
    };
    armWatchdog();
```

### Hunk 4 — 收到数据就重置(在 `if (done) break;` 之后)

锚点:
```ts
        const { value, done } = await reader.read();
        if (done) break;
```
其后新增一行:
```ts
        armWatchdog(); // 收到 chunk,重置静默计时
```

### Hunk 5 — catch 区分两种 AbortError(替换现有 catch 头部)

把当前的:
```ts
    } catch (e) {
      const err = e as Error;
      // AbortError from user-initiated 停止 — show a quieter notice instead of ❌.
      const note = err.name === "AbortError" ? "\n\n⏹ 已停止" : `\n\n❌ ${err.message}`;
      appendTextDelta(assistantId, note);
```
替换为:
```ts
    } catch (e) {
      const err = e as Error;
      // AbortError 有两种来源:用户点停止/ESC,或前端 idle watchdog 静默超时。
      let note: string;
      if (err.name === "AbortError") {
        note = watchdogTrippedRef.current
          ? `\n\n⚠️ 连接静默超过 ${FRONTEND_IDLE_MS / 1000}s 无数据,已自动停止。后端可能已完成(刷新页面看 conv 历史),或直接发新消息继续。`
          : "\n\n⏹ 已停止";
      } else {
        note = `\n\n❌ ${err.message}`;
      }
      appendTextDelta(assistantId, note);
```

### Hunk 6 — finally 清计时器(在 `abortRef.current = null;` 之后)

锚点:
```ts
    } finally {
      abortRef.current = null;
```
其后新增:
```ts
      if (watchdogRef.current) {
        clearTimeout(watchdogRef.current);
        watchdogRef.current = null;
      }
```

## 5. 完整 unified diff(可 `git apply`)

> 注:行号是基于当前版本的估算,`git apply` 若 offset 不匹配可用 `patch -p1 --fuzz=3` 或手动按 §4 锚点改。

```diff
--- a/app/components/ChatView.tsx
+++ b/app/components/ChatView.tsx
@@ const LEGACY_SESSION_KEY
 const LEGACY_SESSION_KEY = "transmodal.chat.session.v1";
+
+// 前端 idle watchdog 上限。后端 idle watchdog 是 180s(见 app/api/chat/route.ts
+// IDLE_MS):正常情况下后端先 kill claude 并经 SSE emit done/error。本前端 watchdog
+// 是「SSE 本身静默断裂」的安全网 —— 当 TCP 半开 / 浏览器被冻结 / 网络切换导致
+// reader.read() 永久 hang 时,N 秒无数据就主动 abort,避免 UI 永远卡在 pending。
+// 240s = 后端 180s + 60s 缓冲:确保健康连接下后端的 done/error 先到,不误杀慢 turn。
+const FRONTEND_IDLE_MS = 240_000;

@@ refs
   const abortRef = useRef<AbortController | null>(null);
+  // 见 FRONTEND_IDLE_MS:静默超时自动 abort 的计时器 + 标记本次 abort 是否由它触发
+  const watchdogRef = useRef<ReturnType<typeof setTimeout> | null>(null);
+  const watchdogTrippedRef = useRef(false);

@@ send() AbortController
     const ac = new AbortController();
     abortRef.current = ac;
+    watchdogTrippedRef.current = false;
+    const armWatchdog = () => {
+      if (watchdogRef.current) clearTimeout(watchdogRef.current);
+      watchdogRef.current = setTimeout(() => {
+        watchdogTrippedRef.current = true;
+        ac.abort(); // 让 reader.read() reject(AbortError),打破死循环
+      }, FRONTEND_IDLE_MS);
+    };
+    armWatchdog();

@@ stream loop
         const { value, done } = await reader.read();
         if (done) break;
+        armWatchdog(); // 收到 chunk,重置静默计时

@@ catch
     } catch (e) {
       const err = e as Error;
-      // AbortError from user-initiated 停止 — show a quieter notice instead of ❌.
-      const note = err.name === "AbortError" ? "\n\n⏹ 已停止" : `\n\n❌ ${err.message}`;
+      // AbortError 有两种来源:用户点停止/ESC,或前端 idle watchdog 静默超时。
+      let note: string;
+      if (err.name === "AbortError") {
+        note = watchdogTrippedRef.current
+          ? `\n\n⚠️ 连接静默超过 ${FRONTEND_IDLE_MS / 1000}s 无数据,已自动停止。后端可能已完成(刷新页面看 conv 历史),或直接发新消息继续。`
+          : "\n\n⏹ 已停止";
+      } else {
+        note = `\n\n❌ ${err.message}`;
+      }
       appendTextDelta(assistantId, note);
     } finally {
       abortRef.current = null;
+      if (watchdogRef.current) {
+        clearTimeout(watchdogRef.current);
+        watchdogRef.current = null;
+      }
```

## 6. 影响范围

| 维度 | 评估 |
|---|---|
| 改动文件 | 仅 `ChatView.tsx` 一个 |
| 行为变化 | 只在"静默 240s"这一新路径上多一个 abort + 提示;其余路径零变化 |
| 误杀风险 | 极低。健康连接下后端 180s 必先 emit;前端 240s 永远等不到触发。唯一会触发的情况就是真断了 |
| 已有"停止"/ESC | 不受影响(watchdogTrippedRef 默认 false → 仍显示"⏹ 已停止") |
| 多会话 | 每个 send 独立 ac + 独立 armWatchdog 闭包,互不干扰 |
| 持久化 / session resume | 不动。abort 后 conv 历史照常在 localStorage + vault md;下条消息 `--resume` 接得上 |
| 依赖 | 零新依赖,纯 setTimeout |

## 7. 回滚

单文件、6 个 hunk,`git revert` 那一个 commit 即可。或手动删掉 §4 加的 6 段、还原 catch 头部。无 migration、无状态残留(watchdogRef 只在运行时存在)。

## 8. 测试计划

| 用例 | 预期 |
|---|---|
| 正常短 turn(问个问题) | 跟现在一样,正常出结果,watchdog 在 finally 被清,从不触发 |
| 正常长 turn(生成视频 ~120s) | 中途有 stream_event / tool_result,armWatchdog 不停重置,不误杀 |
| 用户点"停止" | 显示"⏹ 已停止"(不是 watchdog 文案) |
| 模拟 SSE 半开:turn 进行中 `pkill -STOP` next dev 的 claude,等 4 分钟 | UI 应在 240s 后自动出现"⚠️ 连接静默超过 240s…",pending 解除,可发新消息 |
| 笔记本睡 5 分钟再唤醒(turn 正进行) | 唤醒后 ≤240s 内 watchdog 触发恢复(macOS 下 setTimeout 在睡眠期间暂停,唤醒后继续计时) |

模拟"半开"最简单的复现:turn 进行中在终端 `kill -STOP <claude_pid>`(只暂停不杀,stdout 静默但连接不断),4 分钟后看 UI 是否自愈。

## 9. 落地步骤(给有 maintainer 权限的人)

1. review 本草稿
2. 改 `.claude/skills/transmodal-workstation/source/app/components/ChatView.tsx`(按 §4)
3. 同步到自己本机实例:`cp .claude/skills/transmodal-workstation/source/app/components/ChatView.tsx ~/work/transmodal-workstation/app/components/ChatView.tsx`(HMR 自动捕获)
4. 按 §8 跑测试(至少跑"点停止"+"半开模拟"两个)
5. commit:`fix(transmodal): 前端 idle watchdog 防 SSE 半开卡死 pending`
6. 在 skill SKILL.md 的"几个坑"表格加一行记录这个失败模式 + 自愈行为

## 10. 关联的"顺手可做但本提案不含"

> 不塞进本补丁,单列出来你决定:

1. **后端 180s 对 vault-media 视频生成偏紧**:`route.ts` 的 idle watchdog 在 claude 等 MCP tool_result 的静默期也计时,一个 >180s 的视频生成会被后端误杀。可考虑在 tool_use 进行中放宽 watchdog,或对 MCP 调用单独计时。属于另一个 bug,另开提案。
2. **可视化倒计时**:turn 进行中在"停止"旁显示"已等 Ns"(像 video-studio 那样),让用户对"是否卡了"有预期。纯 UX 增强,可选。

## 11. 当前那个卡住的页面怎么办(不依赖本补丁)

补丁修的是**以后**。眼下 `localhost:3000/#conv=default` 那个已经卡 8h 的页面:`Cmd+Shift+R` 刷新即恢复(pending 是 React state,刷新重置;conv 历史在 localStorage 不丢),然后发"继续把 word 文档生成完"接上。
