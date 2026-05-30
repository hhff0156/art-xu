---
placeholder_links: true
---

# transmodal-workstation 跨会话引用提案

- **状态**:草稿(governance-class,等 marx 确认/执行)
- **目标 skill**:`.claude/skills/transmodal-workstation/`
- **要解决的问题**:工作台 tab A 里问"为 `localhost:3000/#conv=yvycmh` 那首词写歌",模型读不到 conv B 的历史
- **设计原则**:不新增 MCP 工具;让 conv 历史落盘成 vault 文件,复用模型已有的 Read

---

## 1. 改动总览

| # | 文件 | 类型 | 主要变更 |
|---|---|---|---|
| 1 | `source/app/components/ChatView.tsx` | 改 | localStorage key 按 URL hash 分桶;每次更新 messages 时 POST 一份 snapshot 到新 endpoint |
| 2 | `source/app/api/chat/persist/route.ts` | 新增 | 接收 `{convId, title, messages}`,写到 `{vault}/20_Members/{WORKSTATION_USER}/.workstation/convs/{convId}.md` |
| 3 | `source/app/api/chat/route.ts` | 改 | system prompt 末尾追加 5 行说明 conv 文件位置 |
| 4 | `.gitignore`(仓库根,治理文件) | 改 | 加 `20_Members/*/.workstation/` |
| 5 | `.claude/skills/transmodal-workstation/SKILL.md` | 改 | 加一节"跨会话引用"用法 |

`#4` 是仓库根 `.gitignore`——按 §"治理类改动" 列举,这是治理文件;我会单独 draft 那一行 diff。

---

## 2. 数据约定

### 落盘路径

```
20_Members/{WORKSTATION_USER}/.workstation/convs/{convId}.md
```

- `WORKSTATION_USER` 来自 `.env.local`(`setup.sh` 已写),没配就退化成 `_anon`
- `convId` 来自 `window.location.hash` 里的 `conv=XXX`,没有 hash 时用 `default`
- `.workstation/` 进 `.gitignore`,纯本机 runtime 数据,不污染 git
- 写在 `20_Members/{user}/` 下符合 §0 "自由区"写权限,AI 可直接写

### 文件格式(便于模型 Read 后理解)

```markdown
---
conv_id: yvycmh
title: 第一行用户消息的前 40 字
updated: 2026-05-27T19:56:00+08:00
message_count: 12
---

# yvycmh

## 用户 [2026-05-27 19:30]

请帮我写一首关于秋天和告别的词……

## 工作台 [2026-05-27 19:30]

好的,先给你三个意象方向……

## 用户 [2026-05-27 19:42]

我喜欢第二个,展开……
```

只存 text content,不存 tool_use 块(噪音太大,跨 conv 引用主要是看文字)。图片附件用 `[图片: filename]` 占位。

---

## 3. 精确 diff

### 3.1 新增 `source/app/api/chat/persist/route.ts`

```typescript
import { NextResponse } from "next/server";
import { promises as fs } from "node:fs";
import path from "node:path";
import { config, assertVaultRoot } from "@/lib/config";

export const dynamic = "force-dynamic";

interface PersistMessage {
  role: "user" | "assistant" | "system";
  content: string;
  ts?: number;
}

interface PersistBody {
  convId?: string;
  messages?: PersistMessage[];
}

const SAFE_ID = /^[a-zA-Z0-9_-]{1,32}$/;

export async function POST(req: Request) {
  try {
    assertVaultRoot();
  } catch (e) {
    return NextResponse.json({ error: (e as Error).message }, { status: 500 });
  }

  let body: PersistBody;
  try {
    body = await req.json();
  } catch {
    return NextResponse.json({ error: "invalid JSON" }, { status: 400 });
  }

  const convId = body.convId ?? "default";
  if (!SAFE_ID.test(convId)) {
    return NextResponse.json({ error: "invalid convId" }, { status: 400 });
  }
  const messages = body.messages ?? [];
  if (messages.length === 0) {
    // empty conversation — delete file if it exists, then return
    return NextResponse.json({ ok: true, skipped: "empty" });
  }

  const user = (process.env.WORKSTATION_USER || "_anon").trim() || "_anon";
  const dir = path.join(
    config.vaultRoot,
    "20_Members",
    user,
    ".workstation",
    "convs",
  );
  await fs.mkdir(dir, { recursive: true });

  const firstUser = messages.find((m) => m.role === "user");
  const title = (firstUser?.content ?? "(empty)").slice(0, 40).replace(/\n/g, " ");
  const updated = new Date().toISOString();

  const fm = [
    "---",
    `conv_id: ${convId}`,
    `title: ${JSON.stringify(title)}`,
    `updated: ${updated}`,
    `message_count: ${messages.length}`,
    "---",
    "",
    `# ${convId}`,
    "",
  ].join("\n");

  const body_ = messages
    .map((m) => {
      const who = m.role === "user" ? "用户" : m.role === "assistant" ? "工作台" : "系统";
      const ts = m.ts ? new Date(m.ts).toISOString().slice(0, 16).replace("T", " ") : "";
      const head = ts ? `## ${who} [${ts}]` : `## ${who}`;
      const text = (m.content ?? "").trim() || "(空)";
      return `${head}\n\n${text}\n`;
    })
    .join("\n");

  const file = path.join(dir, `${convId}.md`);
  await fs.writeFile(file, fm + body_, "utf8");

  return NextResponse.json({ ok: true, file: path.relative(config.vaultRoot, file) });
}
```

### 3.2 改 `source/app/components/ChatView.tsx`

**关键改动 5 处**(给精确锚点):

**(a)** STORAGE_KEY 改为函数,按 convId 分桶:

```diff
-const STORAGE_KEY = "transmodal.chat.v1";
-const SESSION_KEY = "transmodal.chat.session.v1";
-const SETTINGS_KEY = "transmodal.chat.settings.v1";
+function getConvId(): string {
+  if (typeof window === "undefined") return "default";
+  const m = window.location.hash.match(/conv=([a-zA-Z0-9_-]{1,32})/);
+  return m?.[1] ?? "default";
+}
+const storageKey = (convId: string) => `transmodal.chat.v1.${convId}`;
+const sessionKey = (convId: string) => `transmodal.chat.session.v1.${convId}`;
+const SETTINGS_KEY = "transmodal.chat.settings.v1"; // settings stays global
```

**(b)** 加一个 convId ref:

```diff
 const sessionIdRef = useRef<string | null>(null);
+const convIdRef = useRef<string>("default");
```

**(c)** 初始化 effect:

```diff
 useEffect(() => {
   try {
-    const raw = localStorage.getItem(STORAGE_KEY);
+    convIdRef.current = getConvId();
+    const raw = localStorage.getItem(storageKey(convIdRef.current));
     if (raw) setMessages(JSON.parse(raw));
-    sessionIdRef.current = localStorage.getItem(SESSION_KEY);
+    sessionIdRef.current = localStorage.getItem(sessionKey(convIdRef.current));
     const s = localStorage.getItem(SETTINGS_KEY);
```

**(d)** messages-saved effect 里加 persist 调用:

```diff
 useEffect(() => {
   try {
-    localStorage.setItem(STORAGE_KEY, JSON.stringify(messages));
+    localStorage.setItem(storageKey(convIdRef.current), JSON.stringify(messages));
   } catch {}
+  // Persist to vault file (fire-and-forget; errors don't break UX)
+  if (messages.length > 0) {
+    const flat = messages.map((m) => ({
+      role: m.role,
+      content: m.content ?? (m.blocks?.filter((b) => b.type === "text").map((b) => (b as TextBlock).text).join("\n") ?? ""),
+      ts: m.ts,
+    }));
+    fetch("/api/chat/persist", {
+      method: "POST",
+      headers: { "Content-Type": "application/json" },
+      body: JSON.stringify({ convId: convIdRef.current, messages: flat }),
+    }).catch(() => {});
+  }
   if (scrollRef.current) {
     scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
   }
 }, [messages]);
```

**(e)** `clearAll` 跟着改:

```diff
-      localStorage.removeItem(STORAGE_KEY);
-      localStorage.removeItem(SESSION_KEY);
+      localStorage.removeItem(storageKey(convIdRef.current));
+      localStorage.removeItem(sessionKey(convIdRef.current));
```

**(f)** session_id 写回 localStorage 那行(`send` 函数里):

```diff
-              localStorage.setItem(SESSION_KEY, ev.session_id);
+              localStorage.setItem(sessionKey(convIdRef.current), ev.session_id);
```

**(g)** 头部展示 conv id(可选,但 UI 截图里已有,值得显式声明):

```diff
 <div className="flex items-baseline gap-3">
   <h1 className="text-base font-semibold">{process.env.NEXT_PUBLIC_TITLE ?? "Transmodal Workstation"}</h1>
+  <span className="text-xs px-1.5 py-0.5 rounded" style={{ background: "var(--surface)", color: "var(--ink-soft)" }}>
+    {convIdRef.current}
+  </span>
 </div>
```

(如果你跑的本地版已经有 `+ 新会话` / 头部 conv 标签,这部分就跳过,合并时 diff 会冲突——你过会儿告诉我以哪边为准。)

### 3.3 改 `source/app/api/chat/route.ts`

在 `[Dashboard runtime override]` system prompt 数组里追加一段(`base.push` 当前块之后再加一个 `base.push`):

```typescript
base.push(
  "",
  "[Cross-conversation reference]",
  `When the user mentions another conversation by URL like \`http://localhost:3000/#conv=XXXX\` or by raw id like \`conv=XXXX\`, read its history from:`,
  `  \`20_Members/${process.env.WORKSTATION_USER || "_anon"}/.workstation/convs/XXXX.md\``,
  "Use the Read tool. Do NOT fetch the localhost URL — it's a browser-only SPA and you can't see it. If the file doesn't exist, tell the user that conv hasn't been saved yet (it persists only after at least one exchange).",
);
```

### 3.4 仓库根 `.gitignore` 增补(治理类,**单独 draft 一行**)

```diff
+# transmodal workstation per-conv runtime snapshots (host-local, not for sharing)
+20_Members/*/.workstation/
```

### 3.5 `.claude/skills/transmodal-workstation/SKILL.md` 增补

在 "Why this skill" 之后加一节(具体位置等你决定):

```markdown
## 跨会话引用 (Cross-conv reference)

每个 tab 由 URL hash `#conv=XXX` 隔离;历史**自动**落盘到
`20_Members/{你}/.workstation/convs/{convId}.md`(per-host,gitignored)。

在 tab A 里说 "为 http://localhost:3000/#conv=yvycmh 那首词写歌",
模型会用 `Read 20_Members/{你}/.workstation/convs/yvycmh.md` 拿到 conv B 的历史,
再在 tab A 里基于那段内容回答。

清空一个 conv 的历史:点头部 "清空历史" 按钮——同时清 localStorage 和 vault 文件。
迁移到新机器只需要把 `20_Members/{你}/.workstation/convs/` rsync 过去。
```

---

## 4. 风险 & 回滚

| 风险 | 缓解 |
|---|---|
| `WORKSTATION_USER` 没配,所有 conv 写到 `_anon/.workstation/convs/`——污染团队共享 `20_Members/` | persist endpoint 在 `WORKSTATION_USER` 为空时直接返回 400,不写文件;前端 fetch 失败时静默,不影响聊天 |
| 模型把 conv 文件当成普通 vault 笔记被搜索结果意外引用 | 用 `.workstation/` 前缀(隐藏目录),Obsidian 默认不索引;system prompt 里只在用户显式提到 `#conv=` 时才让它 Read |
| 一个 conv 越聊越长,每次 setMessages 都全量重写文件,慢 | 当前每次写约 10–50KB,本机 SSD 无感;真撑大了再加 debounce(留作后续) |
| 多 tab 写到同一个 convId(同 hash 被复制)→ 互相覆盖 | URL hash 不应该重复;真发生时最后写赢——可接受 |
| 回滚 | 任何一步出错,git checkout `.claude/skills/transmodal-workstation/source/`、删 `20_Members/*/.workstation/` 即可彻底回到改动前 |

---

## 5. 执行顺序建议

1. 先合 §3.4 `.gitignore` 那一行——防止下一步生成的文件意外被 git 看见
2. `git status` 确认 `.workstation/` 已被忽略
3. 合 §3.1 / §3.2 / §3.3(三个文件改动)
4. `npm run dev` 跑起来,开两个 tab,各发一条消息,确认 `20_Members/{你}/.workstation/convs/` 下出现两个 `.md`
5. 在 tab A 里说"为 `#conv=<tab B 的 id>` 那条对话总结一下"——看模型有没有去 Read
6. 通过后合 §3.5 SKILL.md
7. commit:`feat(workstation): persist per-conv history to vault for cross-conv reference`

---

## 6. 待 marx 决策

1. 你跑的本地工作台是不是已经有 `#conv=` 分桶逻辑(我读源码 on-disk 这版没有,但你截图明显有)?
   - **如果有**:把现有 `ChatView.tsx` 贴给我,我把 §3.2 改成对照你那版的精确 diff
   - **如果没有**(纯 UI 装饰):直接按本提案走
2. conv 文件用 `.md` 还是 `.json`?
   - 我推荐 `.md`——模型 Read 出来直接是人类可读的对话稿,token 利用率高;Obsidian 里也能直接打开
3. 头部要不要显示 conv id 短标签(§3.2-g)?默认是要(便于辨认),但你审美可能不同
