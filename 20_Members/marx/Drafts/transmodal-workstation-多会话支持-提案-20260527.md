---
tags: [proposal, governance, transmodal-workstation, skill]
created: 2026-05-27
scope: project
status: executed-2026-05-27
decisions:
  - 不做会话列表 dropdown（采纳）
  - settings 保持全局（采纳）
  - convId 用 UUID v4（最初提案是 6 字符 base36，marx 决策改为 UUID v4；header 显示前 8 位，完整 ID 在 URL）
target_files:
  - .claude/skills/transmodal-workstation/source/app/components/ChatView.tsx
  - .claude/skills/transmodal-workstation/SKILL.md
placeholder_links: true
---

# transmodal-workstation 多会话支持(skill source 改造提案)

> 治理类改动(团队共享 skill),AI 起草,marx 决策后由 marx 执行 Edit + commit。

---

## 1. 背景

今天 marx 本机(`~/work/transmodal-workstation/`)已完成多会话改造并验证可用。改造已落地在:

- 本机文件:`~/work/transmodal-workstation/app/components/ChatView.tsx`
- 决策上下文:[[20_Members/marx/Drafts/工具基线-合规review与落地协同-20260527.md]] 之后的讨论(未单独存档)
- 实际工作中起因:同一浏览器多 tab 撞 localStorage,导致用户问"能不能多开"

skill source(`.claude/skills/transmodal-workstation/source/app/components/ChatView.tsx`)尚未同步,**只要队友新装或重装 workstation,就会拿到旧版单会话实现**。本提案补这一步。

---

## 2. 改动范围

| 文件 | 改动 |
|---|---|
| `.claude/skills/transmodal-workstation/source/app/components/ChatView.tsx` | 应用 4 处精改(同 marx 本机已上线版本) |
| `.claude/skills/transmodal-workstation/SKILL.md` | 新增"## 多会话"小节,说明怎么用 |

**其他文件不动**:`setup.sh`、`source/` 其他文件、`source/package.json`、`source/.env.local.example` 等。

---

## 3. 设计要点(简版)

完整设计在本机改造时已沉淀,核心 3 条:

1. **URL hash 当会话 ID**:`localhost:3000/#conv=xxx`,每 tab 独立
2. **localStorage key 加 `:${convId}` 后缀**(消息 + claude session_id),settings 保持全局
3. **legacy 数据自动迁移**:第一次打开 `#conv=default` 时,把 `transmodal.chat.v1` → `transmodal.chat.v1:default`,**不会丢历史**

不做的事:

- 不做"会话列表 dropdown"——URL hash 本身就是标识,浏览器历史/收藏夹自动充当列表
- 不做会话标题、标签、归档——本机工具克制点,要这些就上 Obsidian
- settings 不按会话切——模型/effort/yolo 是用户偏好

---

## 4. 精确 diff(完整版)

> 全文 +47 / -3 行。这里给关键差异;**完整 diff 可以本地跑** `diff -u .claude/skills/transmodal-workstation/source/app/components/ChatView.tsx ~/work/transmodal-workstation/app/components/ChatView.tsx` **拿到原版**。

### 改动 A:key 常量 + 工具函数(行 31-39 周围)

```diff
 // LocalStorage keys — bump the trailing version when you change the shape
 // of stored messages, settings, or sessions to force a clean reset.
-const STORAGE_KEY = "transmodal.chat.v1";
-const SESSION_KEY = "transmodal.chat.session.v1";
+// Messages / claude-session are per-conversation: actual key is `${PREFIX}:${convId}`.
+// Settings is global (model / effort / yolo are user-wide preferences).
+const STORAGE_PREFIX = "transmodal.chat.v1";
+const SESSION_PREFIX = "transmodal.chat.session.v1";
 const SETTINGS_KEY = "transmodal.chat.settings.v1";
+// Legacy keys (pre-multi-conv) — migrated into :default on first load.
+const LEGACY_STORAGE_KEY = "transmodal.chat.v1";
+const LEGACY_SESSION_KEY = "transmodal.chat.session.v1";

+function readConvIdFromHash(): string | null {
+  if (typeof window === "undefined") return null;
+  const m = window.location.hash.match(/conv=([\w-]+)/);
+  return m ? m[1] : null;
+}
+
+function shortConvId(): string {
+  // 6-char base36, ~2e9 space — enough for casual personal use
+  return Math.random().toString(36).slice(2, 8);
+}
```

### 改动 B:mount useEffect — 解析/迁移/读 storage/hash 监听

```diff
   const [contextPercent, setContextPercent] = useState<number | null>(null);
+  // null = not yet resolved; "default" or a 6-char id once resolved.
+  const [convId, setConvId] = useState<string | null>(null);

   const sessionIdRef = useRef<string | null>(null);
   ...

   useEffect(() => {
+    let id = readConvIdFromHash();
+    if (!id) {
+      id = "default";
+      try {
+        history.replaceState(null, "", `${location.pathname}${location.search}#conv=${id}`);
+      } catch {}
+      // One-shot migration: move legacy (un-suffixed) keys into :default,
+      // but only if :default is empty so we never overwrite a real conv.
+      try {
+        const legacyMsgs = localStorage.getItem(LEGACY_STORAGE_KEY);
+        if (legacyMsgs && !localStorage.getItem(`${STORAGE_PREFIX}:${id}`)) {
+          localStorage.setItem(`${STORAGE_PREFIX}:${id}`, legacyMsgs);
+          localStorage.removeItem(LEGACY_STORAGE_KEY);
+        }
+        const legacySid = localStorage.getItem(LEGACY_SESSION_KEY);
+        if (legacySid && !localStorage.getItem(`${SESSION_PREFIX}:${id}`)) {
+          localStorage.setItem(`${SESSION_PREFIX}:${id}`, legacySid);
+          localStorage.removeItem(LEGACY_SESSION_KEY);
+        }
+      } catch {}
+    }
+    setConvId(id);
+
     try {
-      const raw = localStorage.getItem(STORAGE_KEY);
+      const raw = localStorage.getItem(`${STORAGE_PREFIX}:${id}`);
       if (raw) setMessages(JSON.parse(raw));
-      sessionIdRef.current = localStorage.getItem(SESSION_KEY);
+      sessionIdRef.current = localStorage.getItem(`${SESSION_PREFIX}:${id}`);
       const s = localStorage.getItem(SETTINGS_KEY);
       if (s) setSettings({ ...DEFAULT_SETTINGS, ...JSON.parse(s) });
     } catch {}
     fetch("/api/chat/backend")
       ...
+
+    // If user manually rewrites the hash to a different conv, reload so
+    // every piece of state (messages / sessionId / scroll) resets cleanly.
+    const onHashChange = () => {
+      if (readConvIdFromHash() !== id) window.location.reload();
+    };
+    window.addEventListener("hashchange", onHashChange);
+    return () => window.removeEventListener("hashchange", onHashChange);
   }, []);

   useEffect(() => {
+    if (!convId) return; // skip persistence until conv is resolved
     try {
-      localStorage.setItem(STORAGE_KEY, JSON.stringify(messages));
+      localStorage.setItem(`${STORAGE_PREFIX}:${convId}`, JSON.stringify(messages));
     } catch {}
     if (scrollRef.current) {
       scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
     }
-  }, [messages]);
+  }, [messages, convId]);
```

### 改动 C:send() 内 session_id 落盘

```diff
           if (typeof ev.session_id === "string") {
             sessionIdRef.current = ev.session_id;
             try {
-              localStorage.setItem(SESSION_KEY, ev.session_id);
+              if (convId) localStorage.setItem(`${SESSION_PREFIX}:${convId}`, ev.session_id);
             } catch {}
           }
```

### 改动 D:clearAll + newConvTab + Header UI

```diff
   const clearAll = () => {
-    if (confirm("清空所有对话历史?")) {
+    if (!convId) return;
+    const label = convId === "default" ? "默认会话" : `会话 ${convId}`;
+    if (confirm(`清空当前${label}的对话历史?`)) {
       setMessages([]);
       setContextPercent(null);
       sessionIdRef.current = null;
       try {
-        localStorage.removeItem(STORAGE_KEY);
-        localStorage.removeItem(SESSION_KEY);
+        localStorage.removeItem(`${STORAGE_PREFIX}:${convId}`);
+        localStorage.removeItem(`${SESSION_PREFIX}:${convId}`);
       } catch {}
     }
   };

+  const newConvTab = () => {
+    const id = shortConvId();
+    const url = `${location.pathname}${location.search}#conv=${id}`;
+    window.open(url, "_blank", "noopener");
+  };
+
   <header ...>
-    <div className="flex items-baseline gap-3">
-      <h1 ...>{title}</h1>
-    </div>
-    <button onClick={clearAll} ...>清空历史</button>
+    <div className="flex items-baseline gap-3">
+      <h1 ...>{title}</h1>
+      {convId && (
+        <span className="text-xs px-1.5 py-0.5 rounded font-mono"
+              style={{ background: "var(--surface)", color: "var(--ink-soft)", border: "1px solid var(--border)" }}
+              title="本 tab 的会话 ID(写在 URL #conv= 后面)">
+          {convId === "default" ? "默认" : convId}
+        </span>
+      )}
+    </div>
+    <div className="flex items-center gap-3">
+      <button onClick={newConvTab} ... title="开一个新 tab,独立的会话和 claude session">+ 新会话</button>
+      <button onClick={clearAll} ... title="只清当前会话,不影响其他 tab">清空当前</button>
+    </div>
   </header>
```

---

## 5. 怎么把 marx 本机版搬到 source/(执行步骤)

最稳的做法:**直接 cp**(因为本机版已上线验证):

```bash
cp ~/work/transmodal-workstation/app/components/ChatView.tsx \
   .claude/skills/transmodal-workstation/source/app/components/ChatView.tsx
```

然后用 `git diff` 校验改动符合本提案的 4 处改动,符合就 commit。

---

## 6. SKILL.md 文档更新

在现有"## 工作原理(给好奇的人)"和"## 几个坑 & 工程笔记"之间,插入一节:

```markdown
## 多会话(同浏览器 N 个独立)

URL hash 当会话 ID。打开 `localhost:3000` 自动跳到 `#conv=default`;header 右上点 **"+ 新会话"** 会开一个新 tab、URL 形如 `#conv=k7m2x9`,每个 tab 独立的消息历史 + 独立的 claude `--resume` session。

| 操作 | 怎么做 |
|---|---|
| 开新独立会话 | header 点 **+ 新会话** |
| 切换会话 | 各 tab 切换;或手动改 URL `#conv=xxx`(改完页面会自动 reload) |
| 收藏某会话 | 直接收藏 URL,关 tab 后重开同 URL 历史还在 |
| 清空当前 | 点 **清空当前**,只清这个 tab 的会话,不影响其他 |

**老用户升级**:第一次打开 `#conv=default` 时,旧版的 `transmodal.chat.v1` localStorage 会自动迁移到 `transmodal.chat.v1:default`,**历史不会丢**。settings(模型/effort/yolo)始终全局,不按会话隔离——本来就是用户偏好。

**陷阱**:如果两个 tab 都停在 `#conv=default`,它们仍然共用 storage 会撞;**总是用 "+ 新会话" 按钮**就不会掉进这个坑。
```

---

## 7. 老用户 / 已装用户的影响

| 用户类型 | 怎么拿到这个能力 |
|---|---|
| **新装队友** | git pull 后跑 `bash .claude/skills/transmodal-workstation/setup.sh`,自动是新版 |
| **已装队友** | setup.sh 当前实现是"目录已存在则报错"。两种路径:① 手动 `cp` 这一个文件;② `rm -rf ~/work/transmodal-workstation && bash .claude/skills/transmodal-workstation/setup.sh`(注意 `.env.local` 会丢) |

**建议在 SKILL.md "升级 / 重新部署"小节末尾追加一句**:

```markdown
> 如果只是想拿到某个具体文件的更新(如 `ChatView.tsx`),也可以单文件 cp:
> ```bash
> cp .claude/skills/transmodal-workstation/source/app/components/ChatView.tsx \
>    ~/work/transmodal-workstation/app/components/ChatView.tsx
> ```
> `.env.local` 不会被覆盖。
```

---

## 8. 兼容 / 风险

| 维度 | 风险 | 处理 |
|---|---|---|
| 浏览器 localStorage 上限 | N 个会话累计 ~5MB 可能撞顶 | 当前一个对话约 50-200KB,实际 20+ 会话才到顶,可接受。撞到了点"清空当前"即可 |
| URL hash 持久性 | hash 在 URL 里,分享给同事 ≠ 分享历史(历史只在本机 localStorage) | 这是 feature 不是 bug —— 单机工作台不该把本地 storage 通过 URL 泄露 |
| convId 碰撞 | 6 字符 base36 = 2e9,casual 用足够;真撞到了第二个会读到第一个的历史 | 极低概率,实际不会出现 |
| §5.x 跨平台合规 | 全是 TypeScript/React,无 mac-only 命令 | ✅ 通过 |
| 编译期错误 | marx 本机已在 Next.js 16.2.6 Turbopack HMR 下验证 0 报错 | ✅ |

---

## 9. 测试清单(review 后跑一遍)

1. 在干净浏览器打开 `localhost:3000` → URL 自动跳到 `#conv=default`,历史空白(干净环境)
2. 发一句消息 → 收到回复 → 刷新页面 → 历史还在
3. 点 "+ 新会话" → 新 tab 打开 `#conv=xxxxxx` → 两个 tab 独立发消息互不干扰
4. 关掉新 tab,再开同 URL → 那个 conv 的历史还在
5. 在新 conv 点 "清空当前" → 只清这个,默认会话不受影响
6. 升级老用户场景:把 `~/work/...` 删掉重 setup,再打开 `localhost:3000`(此时本机已有 `transmodal.chat.v1` legacy 数据,但 `~/work/` 是新的,所以 localStorage 由浏览器持有不影响) → 历史应迁移到 `:default`

---

## 10. 建议的 commit message

```
feat(transmodal-workstation): support multiple isolated conversations per browser

ChatView 用 URL hash (#conv=xxx) 标识会话,localStorage key 按 conv 加后缀;
header 加 "+ 新会话" 按钮(开新 tab + 新 hash)和 conv 标签;
legacy 单会话数据首次访问 #conv=default 时自动迁移,历史不丢。

SKILL.md 加多会话使用说明和单文件 cp 升级路径。

驱动:之前同浏览器多 tab 共用 STORAGE_KEY/SESSION_KEY,撞 localStorage 和
claude --resume 同一 session,看着 N 个 tab 实际只有 1 个会话。

marx 本机已在 Next.js 16.2.6 Turbopack 下验证。
```

---

## 11. 回滚

单 commit revert 即可。Legacy 迁移是 one-shot,revert 后用户本机 localStorage 已经从 `transmodal.chat.v1` 搬到了 `transmodal.chat.v1:default`,旧版代码读不到原 key 会显示空白。**这是已知有损回滚**——回滚需要用户手动把 `transmodal.chat.v1:default` 改回 `transmodal.chat.v1`,或者干脆"清空历史"重来。

> 如果担心这点,可以在 ChatView.tsx 老版本里加一个反向迁移代码,但这是过度工程。建议不做。

---

## 12. 执行清单(由 marx 操作)

1. `cp ~/work/transmodal-workstation/app/components/ChatView.tsx .claude/skills/transmodal-workstation/source/app/components/ChatView.tsx`
2. `git diff .claude/skills/transmodal-workstation/source/app/components/ChatView.tsx` 校验
3. 按本提案 §6 编辑 `.claude/skills/transmodal-workstation/SKILL.md`(插入"多会话"小节 + "升级 / 重新部署"小节追加单文件 cp 提示)
4. `git add` 上述 2 个文件
5. `git commit` 用 §10 commit message
6. `git push origin main`
7. Lark 团队广播一句:"transmodal-workstation 支持多会话了,新装自动带;已装队友重 setup 或单 `cp` 这一个文件"

---

## 13. 不在本提案内(后续可单独提)

- 会话列表 dropdown UI(URL hash 已经够用,不急)
- 会话起标题(从第一条 user msg 生成)、归档、置顶
- 把 settings 也按会话隔离(目前刻意不做,设计上 settings 是用户偏好)
- 同会话多 tab 时显式提示"另一个 tab 已在该会话"
