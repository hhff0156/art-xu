---
tags: [proposal, governance, transmodal-workstation, skill]
created: 2026-05-29
scope: project
status: executed-2026-05-29
execution_notes:
  - 本体(本地图渲染)已 cp 进 source 并推:commit d648e37(GOVERNANCE_PUSH_OK 放行,连带 9 个 obsidian-git backup commit)
  - §11 后续 1+2 已实现并推:HTTP Range(route.ts 流式 206/416)+ mp3/音频内联播放器(MessageBody/MediaLightbox,MediaItem 加 audio kind);route MIME 补 m4a/aac/flac;~/work 实测 206/416/audio(m4a 200)全过
  - 待办1(收紧 obsidian-git 自动备份)结论:维持现状(方案A)——pre-push 闸已在 push 层兜住治理改动,本地 auto-commit 噪音无害
target_files:
  - .claude/skills/transmodal-workstation/source/app/api/vault-file/route.ts  # 新增
  - .claude/skills/transmodal-workstation/source/app/components/MessageBody.tsx  # 改写 preprocessWikilinks
  - .claude/skills/transmodal-workstation/SKILL.md  # 可选:加一行说明
source_of_truth: ~/work/transmodal-workstation/(marx 本机已验证 200/404/traversal)
placeholder_links: true
---

# transmodal-workstation:让本地附件图在网页里渲染,同步到 source/(提案)

> 治理类,AI 起草,marx review 后人工执行。

---

## 1. 背景

聊天面板用 react-markdown 渲染,只能显示**浏览器能用 HTTP(S) 拉到的图**(也就是 vault-media 生成的 COS 公网图)。笔记里用 `![[素材/xxx.png]]` 嵌入的**本地附件**全部裂图——根因是:

1. `preprocessWikilinks()` 把 `![[x.png]]` 改写时保留了前导 `!`,结果变成 markdown 图片 `![x](obsidian://open?...)`;
2. 浏览器**无法**把 `obsidian://`(唤起 app 的协议,不返回字节)当 `<img>` 源加载 → 空白;
3. 而且这些 PNG 在磁盘上,Next.js 没把 vault 目录通过 HTTP 暴露,即使路径对也拉不到。

`~/work/` 已修好并验证;**`source/` 还是裂图版**——队友 setup.sh 装出来看不了任何本地图。

要做的:把"本地附件经 HTTP 服务 + 嵌入改写"这一套同步到 `source/`,新装即用。

**单一可信源**:marx 本机 `~/work/transmodal-workstation/`(Next 16.2.6 dev,已实测 200 / 404 / 路径穿越拦截)。

---

## 2. 改动范围

| 文件 | 操作 | 主要变更 |
|---|---|---|
| `source/app/api/vault-file/route.ts` | **新增** | 把 vault 内文件经 HTTP 流式返回;Obsidian 式部分路径解析(精确→后缀→basename)+ 60s 索引缓存 + 路径穿越拦截 + MIME 白名单 |
| `source/app/components/MessageBody.tsx` | 改写 | `preprocessWikilinks`:`![[图.png]]`→`/api/vault-file`、`![[x.mp4]]`→`<video>`;笔记嵌入 / 普通双链仍走 `obsidian://` |
| `SKILL.md` | 可选 | "几个坑"表加一行:本地图怎么渲染 / 仍裂图怎么排查 |

两个文件**都能 `cp` 干净同步**:已 `diff` 确认 `~/work/MessageBody.tsx` 与 `source/` 仅差这一处 `preprocessWikilinks`(无其他本机污染);route.ts 是纯新增。

---

## 3. 新文件:`source/app/api/vault-file/route.ts`(全文,安全关键,请逐行 review)

> 重点看 `resolveVaultPath()` 的容器化:① 候选只来自从 `VAULT_ROOT` 起步的遍历(`listVaultFiles`),天然不会出 vault;② 精确路径分支有 `direct.startsWith(root + sep)` 守卫;③ 末尾再加一道 `abs.startsWith(root + sep)` 兜底;④ MIME 白名单只放图/视频/音频/pdf,其余 415。

```ts
import { NextRequest, NextResponse } from "next/server";
import { readFile, readdir, stat } from "node:fs/promises";
import { resolve, join, extname, sep } from "node:path";
import { config, assertVaultRoot } from "@/lib/config";

/**
 * Serves a file from inside the Obsidian vault over HTTP so the browser can
 * render it (the chat panel rewrites `![[local.png]]` embeds to point here).
 *
 * Why this exists: an `<img src="obsidian://open?...">` can't be loaded by a
 * browser — `obsidian://` is a protocol that launches the Obsidian app, not an
 * HTTP resource. Local vault attachments therefore showed up blank. This route
 * streams the actual bytes from VAULT_ROOT with a correct Content-Type.
 *
 * Obsidian-aware resolution: wikilink embeds use the *shortest path that
 * uniquely identifies a file*, so an embed like `![[素材/logo-assets/x.png]]`
 * is NOT rooted at the vault root. We resolve it the way Obsidian does —
 * exact path first, then a path-suffix / basename match against a cached file
 * index of the vault.
 *
 * Security: every candidate is read from a walk that starts at VAULT_ROOT, and
 * a final containment check refuses anything resolving outside the vault.
 */

export const dynamic = "force-dynamic";
export const runtime = "nodejs";

const MIME: Record<string, string> = {
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".gif": "image/gif",
  ".webp": "image/webp",
  ".svg": "image/svg+xml",
  ".avif": "image/avif",
  ".bmp": "image/bmp",
  ".ico": "image/x-icon",
  ".mp4": "video/mp4",
  ".webm": "video/webm",
  ".mov": "video/quicktime",
  ".m4v": "video/x-m4v",
  ".mp3": "audio/mpeg",
  ".wav": "audio/wav",
  ".ogg": "audio/ogg",
  ".pdf": "application/pdf",
};

// Skip heavy / irrelevant trees when indexing the vault.
const skipDir = (name: string) => name.startsWith(".") || name === "node_modules";

// Cached flat list of every file under the vault root (vault-relative paths
// are derived on demand). Rebuilt at most once per TTL.
let fileCache: { at: number; files: string[] } | null = null;
const TTL_MS = 60_000;

async function listVaultFiles(root: string): Promise<string[]> {
  const out: string[] = [];
  async function walk(dir: string) {
    let entries;
    try {
      entries = await readdir(dir, { withFileTypes: true });
    } catch {
      return;
    }
    for (const e of entries) {
      if (e.isDirectory()) {
        if (!skipDir(e.name)) await walk(join(dir, e.name));
      } else if (e.isFile()) {
        out.push(join(dir, e.name));
      }
    }
  }
  await walk(root);
  return out;
}

async function vaultIndex(root: string): Promise<string[]> {
  const now = Date.now();
  if (fileCache && now - fileCache.at < TTL_MS) return fileCache.files;
  const files = await listVaultFiles(root);
  fileCache = { at: now, files };
  return files;
}

const toPosix = (p: string) => p.split(sep).join("/");

async function resolveVaultPath(
  root: string,
  target: string,
): Promise<string | null> {
  const clean = toPosix(target).replace(/^\/+/, "");

  // 1) Exact path under the vault root (covers fully-rooted links).
  const direct = resolve(root, clean);
  if (direct === root || direct.startsWith(root + sep)) {
    try {
      if ((await stat(direct)).isFile()) return direct;
    } catch {
      /* not a direct hit — fall through to index lookup */
    }
  }

  // 2) Obsidian-style suffix / basename match.
  const files = await vaultIndex(root);
  const targetLc = clean.toLowerCase();
  const baseLc = clean.split("/").pop()!.toLowerCase();
  const suffixHits: string[] = [];
  const baseHits: string[] = [];
  for (const abs of files) {
    const relLc = toPosix(abs.slice(root.length + 1)).toLowerCase();
    if (relLc === targetLc || relLc.endsWith("/" + targetLc)) suffixHits.push(abs);
    else if (relLc.split("/").pop() === baseLc) baseHits.push(abs);
  }
  // Prefer a path-suffix match; among ties, the shortest path (closest to
  // Obsidian's "shortest unique path" behaviour).
  const pick = (arr: string[]) =>
    arr.length ? [...arr].sort((a, b) => a.length - b.length)[0] : null;
  return pick(suffixHits) ?? pick(baseHits);
}

export async function GET(req: NextRequest) {
  try {
    assertVaultRoot();
  } catch (e) {
    return NextResponse.json({ error: String(e) }, { status: 500 });
  }

  const target = req.nextUrl.searchParams.get("path");
  if (!target) {
    return NextResponse.json({ error: "missing path" }, { status: 400 });
  }

  const root = resolve(config.vaultRoot);
  const abs = await resolveVaultPath(root, target);
  if (!abs) {
    return NextResponse.json({ error: "not found" }, { status: 404 });
  }

  // Defense in depth: never serve anything outside the vault.
  if (abs !== root && !abs.startsWith(root + sep)) {
    return NextResponse.json({ error: "forbidden" }, { status: 403 });
  }

  const type = MIME[extname(abs).toLowerCase()];
  if (!type) {
    return NextResponse.json({ error: "unsupported file type" }, { status: 415 });
  }

  try {
    const buf = await readFile(abs);
    const body = new Uint8Array(buf.buffer, buf.byteOffset, buf.byteLength);
    return new NextResponse(body, {
      status: 200,
      headers: {
        "Content-Type": type,
        "Content-Length": String(buf.byteLength),
        "Cache-Control": "private, max-age=3600",
      },
    });
  } catch {
    return NextResponse.json({ error: "read failed" }, { status: 500 });
  }
}
```

---

## 4. `MessageBody.tsx` 改动(精确 diff)

源是改前版本,`~/work/` 是改后版本,**diff 唯一**:

```diff
@@ -28,15 +28,34 @@
   | { kind: "text"; text: string }
   | { kind: "media"; item: MediaItem };
 
+// Local-attachment extensions we can render in the browser by streaming the
+// bytes through /api/vault-file. (obsidian:// URLs can't be loaded by <img>.)
+const IMG_EXT = /\.(png|jpe?g|gif|webp|svg|avif|bmp|ico)$/i;
+const VID_EXT = /\.(mp4|webm|mov|m4v)$/i;
+
 function preprocessWikilinks(md: string): string {
-  return md.replace(/\[\[([^\]|]+)(?:\|([^\]]+))?\]\]/g, (_full, target, label) => {
-    const file = String(target).trim();
-    const display = String(label ?? file.split("/").pop()).trim();
-    const url = `obsidian://open?vault=${encodeURIComponent(
-      VAULT_NAME,
-    )}&file=${encodeURIComponent(file.replace(/\.md$/, ""))}`;
-    return `[${display}](${url})`;
-  });
+  // The leading `!` (bang) distinguishes an embed `![[x]]` from a link `[[x]]`.
+  return md.replace(
+    /(!?)\[\[([^\]|]+)(?:\|([^\]]+))?\]\]/g,
+    (_full, bang, target, label) => {
+      const file = String(target).trim();
+      const display = String(label ?? file.split("/").pop()).trim();
+
+      // Embedded local media → serve through the app so the browser can fetch
+      // the actual bytes (these become an image/video card downstream).
+      if (bang === "!") {
+        const url = `/api/vault-file?path=${encodeURIComponent(file)}`;
+        if (IMG_EXT.test(file)) return `![${display}](${url})`;
+        if (VID_EXT.test(file)) return `<video controls src="${url}" width="640"></video>`;
+      }
+
+      // Everything else (note embeds, plain wikilinks) → open-in-Obsidian link.
+      const url = `obsidian://open?vault=${encodeURIComponent(
+        VAULT_NAME,
+      )}&file=${encodeURIComponent(file.replace(/\.md$/, ""))}`;
+      return `[${display}](${url})`;
+    },
+  );
 }
```

附带修了个小 bug:`![[某笔记.md]]` 这种**笔记嵌入**以前也会变成裂图(同样的 `!` + obsidian:// 问题),现在落到 else 分支变成可点的「在 Obsidian 打开」链接。

---

## 5. SKILL.md 文档(可选,加一行)

在"## 几个坑 & 工程笔记"表里加:

| 现象 | 原因 | 处理 |
|---|---|---|
| 笔记里 `![[本地图.png]]` 在网页里裂图 / 空白 | 旧版本只能显示 COS 公网图;本地附件经 `/api/vault-file` 服务后才可渲染 | 升级到带 `vault-file` 路由的版本(本提案);仍裂图则查 `.env.local` 的 `VAULT_ROOT` 是否正确、文件是否真在 vault 内 |

---

## 6. 风险 & 兼容

| 维度 | 评估 |
|---|---|
| 破坏性 | 无。route.ts 纯新增;MessageBody 只动 `![[...]]` 嵌入分支,COS 图(`![](https://...)`)和普通双链路径不变 |
| 安全 | 只读、只服务 vault 内文件;三道容器化守卫 + MIME 白名单。实测 `../../etc/passwd`→404、vault 外文件→415、不泄漏任何 vault 外字节 |
| 性能 | 首次渲染触发一次全 vault 文件遍历(跳过 `.` 开头目录 + node_modules),缓存 60s;大 vault 也是几十毫秒级 |
| 跨平台(§5.x) | 全 TS / Node,无 mac-only 命令;路径用 `node:path`(`sep`/`resolve`),`toPosix()` 归一化后缀匹配,Windows(反斜杠)同样成立。**未触碰 setup.sh**(它仍是 bash,Windows 同学手动步骤不变) |
| 与现有功能 | 不动 ChatView 的 send/stop、不动 Lightbox/mediaStore、不动 chat route;与已落地的 abort/ESC 提案零交叉 |
| 老用户 `.env.local` | 复用已有的 `VAULT_ROOT`,无需新增任何配置 |

---

## 7. 测试清单(review 后跑)

- [ ] 发一条含 `![[<vault 里真实存在的图>.png]]` 的消息 → 渲染成图卡,点开 Lightbox 正常
- [ ] 用**部分路径**(如 `素材/logo-assets/xxx.png`,非 vault 根全路径)→ 仍能命中(Obsidian 式后缀解析)
- [ ] `curl "http://localhost:3000/api/vault-file?path=<不存在>"` → 404
- [ ] `curl "http://localhost:3000/api/vault-file?path=../../../../etc/passwd"` → 404(不泄漏)
- [ ] COS 公网图仍正常显示(回归)
- [ ] `![[某笔记.md]]` → 渲染成「在 Obsidian 打开」链接而非裂图

> marx 本机已过 1/2/3/4(200 + image/png + 386594 bytes;404;404;415),队友新装后建议回归 5/6。

---

## 8. 建议的 commit message

```
feat(transmodal-workstation): 本地附件图/视频在网页里可渲染(新增 /api/vault-file)

聊天面板此前只能显示 COS 公网图;笔记里 ![[本地图.png]] 嵌入会被改写成
<img src="obsidian://..."> 导致裂图(浏览器无法把 obsidian:// 当图片源加载)。

- 新增 app/api/vault-file/route.ts:把 vault 内文件经 HTTP 流式返回。
  Obsidian 式部分路径解析(精确→后缀→basename)+ 60s 索引缓存。
  安全:候选只来自 VAULT_ROOT 遍历 + 双重容器化守卫 + MIME 白名单。
- MessageBody.tsx:![[图.png]]→/api/vault-file、![[x.mp4]]→<video>;
  笔记嵌入 / 普通双链仍走 obsidian://(顺带修了笔记嵌入也裂图的旧 bug)。

起源决策:20_Members/marx/Drafts/transmodal-workstation-本地图渲染-同步source-提案-20260529.md
单一可信源:marx 本机 ~/work/(已实测 200/404/traversal)
```

---

## 9. 回滚

单 commit revert 即可。

- revert 后:`source/` 退回"本地图裂图"版,COS 图与其它功能不受影响。
- 老用户本机 `~/work/` 是独立副本,不受 source/ revert 影响。

---

## 10. 执行步骤(给 marx)

```bash
# 1. 同步两个文件(都已 diff 确认干净)
mkdir -p .claude/skills/transmodal-workstation/source/app/api/vault-file
cp ~/work/transmodal-workstation/app/api/vault-file/route.ts \
   .claude/skills/transmodal-workstation/source/app/api/vault-file/route.ts
cp ~/work/transmodal-workstation/app/components/MessageBody.tsx \
   .claude/skills/transmodal-workstation/source/app/components/MessageBody.tsx

# 2.（可选）按 §5 给 SKILL.md "几个坑"表加一行

# 3. 校验:看一眼 diff 无意外
git diff .claude/skills/transmodal-workstation/

# 4. 暂存 + commit + push（用 §8 的 message）
git add .claude/skills/transmodal-workstation/
git add "20_Members/marx/Drafts/transmodal-workstation-本地图渲染-同步source-提案-20260529.md"
git commit   # 用 §8 commit message
git pull --rebase
git push origin main

# 5. 团队广播一句:
#    "workstation 现在能显示笔记里的本地附件图(![[x.png]])了。
#     新装队友:setup.sh 自动带。
#     已装队友:把这两个文件 cp 进自己的 ~/work/transmodal-workstation/ 对应路径,
#       dev 模式热重载即生效(prod 跑的重启 npm run start)。
#       或 rm -rf ~/work/transmodal-workstation && 重跑 setup.sh(会重生成 .env.local)。"
```

---

## 11. 不在本提案内(后续可单独提)

- **HTTP Range 支持**:大视频本地播放时的拖动定位(当前整文件返回,小图无所谓,大 mp4 体验欠佳)。
- **音频内联播放器**:`.mp3` 目前仍走 obsidian:// 链接(MessageBody 没有 audio 分支)。
- **歧义提示**:同名图多处存在时按"最短路径"挑一个(同 Obsidian 行为);若需精确可让笔记写全路径,暂不做 UI 提示。
- **索引缓存失效**:新加的图最长 60s 后才被索引命中(精确全路径不受影响,立即可读)。
