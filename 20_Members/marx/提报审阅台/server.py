#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
提报审阅台 (Submission Review Console) · 零依赖 Python 3 标准库

痛点
----
团队成员通过 GitHub PR 提报「工作技能沉淀 / IP lessons」，文件挂在各自 PR 分支上、
还没 merge 到 main，marx 本机 vault 看不到，没法在 Obsidian 里逐篇审阅。

本工作台
--------
  · 自动列出「技能沉淀类」open PR（标题 / 分支名含 沉淀 / lessons / 技能 / 技法 / 方法论）
  · 选中 PR → 按 A 沉淀卡 / B IP-lessons(入库) / C Drafts 源 / D 提报清单 / E 其他 分组列文件
  · 点文件 → 右侧渲染该文件 markdown 全文
      —— 从 PR 分支【只读】拉：git fetch + git show，绝不 checkout、不切 HEAD、不动你的工作树
         （vault 是多 session 共用工作树，安全第一）
  · 审阅操作（全功能）：Approve / 评论 / Request changes / Merge 入库
      —— 后端调 gh，决策仍由你点按钮做；Merge 前二次确认

运行
----
    python3 server.py            # http://127.0.0.1:8766
    PORT=8767 python3 server.py  # 换端口

依赖：Python 3 标准库 + gh CLI(已登录) + git。
前端 markdown 渲染用 jsdelivr CDN(marked + DOMPurify)；审阅 PR 本就要联网(gh API)，
故不新增联网前提。跨平台：纯标准库 + gh/git，无 mac-only 命令（符合 CLAUDE.md §5.x）。
"""

import json
import os
import re
import subprocess
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qs

# ---------------------------------------------------------------------------
# vault 根定位：server.py 在 20_Members/marx/提报审阅台/ 下
# ---------------------------------------------------------------------------
def find_vault_root() -> Path:
    env = os.environ.get("VAULT_ROOT")
    if env and (Path(env) / "20_Members").exists():
        return Path(env).resolve()
    here = Path(__file__).resolve()
    for parent in here.parents:
        if (parent / "20_Members").exists() and (parent / "CLAUDE.md").exists():
            return parent
    return here.parents[3]

VAULT_ROOT = find_vault_root()
PORT = int(os.environ.get("PORT", "8766"))

# 「技能沉淀类」识别关键词（命中 title 或分支名即纳入；前端可切「全部 PR」）
SEDIMENT_KEYWORDS = ["沉淀", "lesson", "lessons", "技能", "技法", "方法论", "skill", "提报"]

_lock = threading.Lock()
_fetch_at = {}           # 分支 -> 上次 git fetch 的单调时刻（TTL 去抖：不每点一个文件都 fetch，又能看到新 commit）
_pr_branch = {}          # pr number -> headRefName 缓存
_repo_slug = None        # owner/repo，用于拼 GitHub blob 链接
FETCH_TTL = 8.0          # 秒：同分支 N 秒内复用上次 fetch；超过则重拉，故成员审阅期间推的新 commit 也能看到


# ---------------------------------------------------------------------------
# 子进程封装（gh / git）
# ---------------------------------------------------------------------------
def _run(args, timeout=60):
    return subprocess.run(
        args, cwd=str(VAULT_ROOT), capture_output=True,
        encoding="utf-8", errors="replace", timeout=timeout,
    )

def gh_json(args, timeout=40):
    p = _run(["gh"] + args, timeout=timeout)
    if p.returncode != 0:
        raise RuntimeError((p.stderr or p.stdout or "gh 调用失败").strip())
    out = (p.stdout or "").strip()
    return json.loads(out) if out else None

def repo_slug():
    global _repo_slug
    if _repo_slug is not None:
        return _repo_slug
    try:
        _repo_slug = (gh_json(["repo", "view", "--json", "nameWithOwner"]) or {}).get("nameWithOwner", "")
    except Exception:
        _repo_slug = ""
    return _repo_slug


# ---------------------------------------------------------------------------
# PR 列表 / 元信息 / 文件
# ---------------------------------------------------------------------------
LIST_FIELDS = ("number,title,author,headRefName,baseRefName,createdAt,"
               "additions,deletions,changedFiles,reviewDecision,mergeable,isDraft,state")
META_FIELDS = ("number,title,body,author,headRefName,baseRefName,reviewDecision,"
               "mergeable,mergeStateStatus,state,url,additions,deletions,changedFiles")

def _is_sediment(pr):
    hay = ((pr.get("title") or "") + " " + (pr.get("headRefName") or "")).lower()
    return any(k.lower() in hay for k in SEDIMENT_KEYWORDS)

def _author_name(pr):
    a = pr.get("author") or {}
    return a.get("name") or a.get("login") or "?"

def list_prs():
    prs = gh_json(["pr", "list", "--state", "open", "--limit", "60", "--json", LIST_FIELDS]) or []
    for pr in prs:
        pr["sediment"] = _is_sediment(pr)
        pr["author_name"] = _author_name(pr)
        if pr.get("headRefName"):
            _pr_branch[pr["number"]] = pr["headRefName"]
    return prs

def pr_meta(n):
    m = gh_json(["pr", "view", str(n), "--json", META_FIELDS])
    if m:
        m["author_name"] = _author_name(m)
        if m.get("headRefName"):
            _pr_branch[n] = m["headRefName"]
    return m

def classify(path):
    """A 沉淀卡 / B IP-lessons(入库) / C Drafts 源 / D 提报清单 / E 其他。顺序敏感。"""
    name = path.rsplit("/", 1)[-1]
    low = path.lower()
    if "工作技能沉淀" in path or "技能沉淀" in name:
        return "A", "工作技能沉淀卡（核心）"
    if "提报清单" in name or name.startswith("提报") or name.lower() in ("readme.md", "index.md", "_index.md"):
        return "D", "提报清单 / 索引"
    if "/task/lessons/" in path or path.startswith("00_Team/Lessons"):
        return "B", "IP 层 lessons（入库目标）"
    if "/drafts/" in low:
        return "C", "Drafts 源文件"
    return "E", "其他（项目内容）"

def pr_files(n):
    data = gh_json(["pr", "view", str(n), "--json", "files,headRefName"]) or {}
    branch = data.get("headRefName", "")
    if branch:
        _pr_branch[n] = branch
    files = data.get("files") or []
    groups = {}
    for f in files:
        path = f.get("path", "")
        code, label = classify(path)
        g = groups.setdefault(code, {"code": code, "label": label, "files": []})
        g["files"].append({
            "path": path,
            "name": path.rsplit("/", 1)[-1],
            "additions": f.get("additions", 0),
            "deletions": f.get("deletions", 0),
        })
    order = ["A", "B", "C", "D", "E"]
    out = [groups[c] for c in order if c in groups]
    for g in out:
        g["files"].sort(key=lambda x: x["path"])
    return {"branch": branch, "groups": out, "total": len(files)}


# ---------------------------------------------------------------------------
# 只读拉取 PR 分支文件全文：git fetch + git show（不切 HEAD、不动工作树）
# ---------------------------------------------------------------------------
def ensure_fetched(branch):
    with _lock:
        now = time.monotonic()
        if now - _fetch_at.get(branch, float("-inf")) < FETCH_TTL:
            return
        p = _run(["git", "fetch", "origin",
                  f"+refs/heads/{branch}:refs/remotes/origin/{branch}"], timeout=180)
        if p.returncode != 0:
            # 之前成功拉过就容忍这次失败（用上次内容兜底），否则才报错
            if branch in _fetch_at:
                return
            raise RuntimeError("git fetch 失败：" + (p.stderr or "").strip())
        _fetch_at[branch] = now

def file_content(n, path):
    branch = _pr_branch.get(n)
    if not branch:
        pr_meta(n)
        branch = _pr_branch.get(n)
    if not branch:
        raise RuntimeError("找不到该 PR 的分支名")
    ensure_fetched(branch)
    p = _run(["git", "show", f"origin/{branch}:{path}"], timeout=30)
    if p.returncode != 0:
        raise RuntimeError((p.stderr or "git show 失败").strip())
    slug = repo_slug()
    gh_url = f"https://github.com/{slug}/blob/{branch}/{path}" if slug else ""
    return {"branch": branch, "path": path, "content": p.stdout, "github_url": gh_url}


# ---------------------------------------------------------------------------
# 审阅动作：approve / request_changes / comment / merge（后端调 gh）
# ---------------------------------------------------------------------------
def do_review(n, event, body):
    body = (body or "").strip()
    if event == "approve":
        args = ["gh", "pr", "review", str(n), "--approve"]
        if body:
            args += ["--body", body]
    elif event == "request_changes":
        if not body:
            raise RuntimeError("Request changes 必须填写修改意见")
        args = ["gh", "pr", "review", str(n), "--request-changes", "--body", body]
    elif event == "comment":
        if not body:
            raise RuntimeError("评论内容不能为空")
        args = ["gh", "pr", "comment", str(n), "--body", body]
    else:
        raise RuntimeError("未知审阅动作：" + str(event))
    p = _run(args, timeout=40)
    if p.returncode != 0:
        raise RuntimeError((p.stderr or p.stdout or "操作失败").strip())
    return {"message": (p.stdout or p.stderr or "已提交").strip(), "meta": pr_meta(n)}

def do_merge(n, method, delete_branch):
    flag = {"merge": "--merge", "squash": "--squash", "rebase": "--rebase"}.get(method, "--merge")
    args = ["gh", "pr", "merge", str(n), flag]
    if delete_branch:
        args.append("--delete-branch")
    p = _run(args, timeout=120)
    if p.returncode != 0:
        raise RuntimeError((p.stderr or p.stdout or "merge 失败").strip())
    return {"message": (p.stdout or "已合并到 main").strip(), "meta": pr_meta(n)}


# ---------------------------------------------------------------------------
# HTTP handler
# ---------------------------------------------------------------------------
def api_ok(data):
    return {"ok": True, "data": data}

def api_err(msg):
    return {"ok": False, "error": str(msg)}

RE_PR = re.compile(r"^/api/pr/(\d+)/(\w+)$")


class Handler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def _send(self, code, ctype, body_bytes):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body_bytes)))
        self.end_headers()
        self.wfile.write(body_bytes)

    def _json(self, obj, code=200):
        self._send(code, "application/json; charset=utf-8",
                   json.dumps(obj, ensure_ascii=False).encode("utf-8"))

    def _read_body(self):
        length = int(self.headers.get("Content-Length", 0) or 0)
        raw = self.rfile.read(length) if length else b""
        return json.loads(raw.decode("utf-8")) if raw else {}

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path
        try:
            if path == "/":
                self._send(200, "text/html; charset=utf-8", HTML_PAGE.encode("utf-8"))
                return
            if path == "/api/prs":
                self._json(api_ok({"prs": list_prs(), "repo": repo_slug()}))
                return
            m = RE_PR.match(path)
            if m:
                n, action = int(m.group(1)), m.group(2)
                if action == "meta":
                    self._json(api_ok(pr_meta(n)))
                    return
                if action == "files":
                    self._json(api_ok(pr_files(n)))
                    return
                if action == "file":
                    q = parse_qs(parsed.query)
                    fp = (q.get("path") or [""])[0]
                    if not fp:
                        self._json(api_err("缺少 path 参数"))
                        return
                    self._json(api_ok(file_content(n, fp)))
                    return
            self._json(api_err("未知路由：" + path), code=404)
        except Exception as e:
            self._json(api_err(e))

    def do_POST(self):
        parsed = urlparse(self.path)
        m = RE_PR.match(parsed.path)
        try:
            if not m:
                self._json(api_err("未知路由：" + parsed.path), code=404)
                return
            n, action = int(m.group(1)), m.group(2)
            data = self._read_body()
            if action == "review":
                self._json(api_ok(do_review(n, data.get("event"), data.get("body"))))
                return
            if action == "merge":
                self._json(api_ok(do_merge(n, data.get("method", "merge"),
                                           bool(data.get("delete_branch", False)))))
                return
            self._json(api_err("未知动作：" + action), code=404)
        except Exception as e:
            self._json(api_err(e))


# ---------------------------------------------------------------------------
# 前端（常量；数据走 /api/*）
# ---------------------------------------------------------------------------
HTML_PAGE = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>提报审阅台</title>
<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/dompurify@3/dist/purify.min.js"></script>
<style>
  :root{
    --bg:#faf7f0; --panel:#fffdf8; --ink:#2b2722; --muted:#8a8175;
    --line:#e7dfce; --accent:#b07d3f; --accent2:#7a6a52;
    --ok:#4f8a52; --warn:#c98a2b; --bad:#b85c5c; --info:#3b6ea5;
    --shadow:0 1px 2px rgba(80,60,30,.06),0 6px 18px rgba(80,60,30,.05);
  }
  *{box-sizing:border-box}
  html,body{height:100%}
  body{margin:0;display:flex;flex-direction:column;height:100vh;overflow:hidden;
    background:var(--bg);color:var(--ink);
    font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",system-ui,sans-serif;
    font-size:13.5px;line-height:1.5}
  h1,h2,h3{font-family:Georgia,"Songti SC","STSong",serif;font-weight:600;margin:0}
  a{color:var(--accent);text-decoration:none} a:hover{text-decoration:underline}
  button{font:inherit;cursor:pointer;border:1px solid var(--line);background:var(--panel);
    color:var(--ink);padding:6px 12px;border-radius:8px;box-shadow:var(--shadow)}
  button:hover{border-color:var(--accent)}
  button:disabled{opacity:.4;cursor:not-allowed}
  button.primary{background:var(--accent);color:#fff;border-color:var(--accent)}
  button.ok{background:var(--ok);color:#fff;border-color:var(--ok)}
  button.bad{background:var(--bad);color:#fff;border-color:var(--bad)}
  button.ghost{background:transparent}
  header{flex:0 0 auto;padding:13px 20px;border-bottom:1px solid var(--line);
    display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap;background:var(--panel)}
  header h1{font-size:18px;letter-spacing:.4px}
  header .sub{color:var(--muted);font-size:11.5px;margin-top:2px}
  header .actions{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
  .app{flex:1 1 auto;display:grid;grid-template-columns:300px 372px 1fr;min-height:0}
  .col{overflow:auto;min-height:0;border-right:1px solid var(--line);padding:12px}
  .col:last-child{border-right:none;background:var(--panel)}
  .col h2{font-size:13px;color:var(--accent2);margin-bottom:10px;display:flex;justify-content:space-between;align-items:center}
  /* PR 列表 */
  .pr{border:1px solid var(--line);border-radius:10px;padding:10px 11px;margin-bottom:9px;background:var(--panel);cursor:pointer}
  .pr:hover{border-color:var(--accent)}
  .pr.sel{border-color:var(--accent);box-shadow:0 0 0 2px rgba(176,125,63,.15)}
  .pr .n{font-weight:600;font-size:13px}
  .pr .t{font-size:12px;margin:3px 0 6px;color:var(--ink)}
  .pr .meta{font-size:11px;color:var(--muted);display:flex;gap:8px;flex-wrap:wrap;align-items:center}
  .badge{display:inline-block;padding:1px 7px;border-radius:20px;font-size:10.5px;border:1px solid var(--line);white-space:nowrap}
  .badge.req{background:#fbf1de;color:var(--warn);border-color:#f0dcb4}
  .badge.appr{background:#eaf3ea;color:var(--ok);border-color:#cfe4cf}
  .badge.chg{background:#f7e7e7;color:var(--bad);border-color:#eccccc}
  .badge.draft{background:#f1ede3;color:var(--muted)}
  .badge.conf{background:#f7e7e7;color:var(--bad);border-color:#eccccc}
  .badge.sed{background:#eef2f8;color:var(--info);border-color:#cfdbeb}
  /* 文件分组 */
  .grp{margin-bottom:12px}
  .grp .gh{font-size:11.5px;font-weight:600;color:var(--accent2);margin:0 0 5px;padding:3px 7px;background:#f1ede3;border-radius:6px}
  .grp.A .gh{background:#f3ead9;color:#8a6320}
  .file{display:flex;align-items:center;gap:7px;padding:5px 8px;border-radius:7px;cursor:pointer;font-size:12px}
  .file:hover{background:#f5f0e6}
  .file.sel{background:#f3ead9}
  .file .fn{flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .file .ad{color:var(--ok);font-size:10.5px} .file .de{color:var(--bad);font-size:10.5px}
  .pathrow{font-size:11px;color:var(--muted);font-family:ui-monospace,Menlo,monospace;word-break:break-all;margin-bottom:8px}
  /* 操作区 */
  .opbox{border:1px solid var(--line);border-radius:10px;padding:11px;margin-bottom:12px;background:var(--panel)}
  .opbox .st{display:flex;gap:7px;flex-wrap:wrap;align-items:center;margin-bottom:9px}
  textarea{width:100%;font:inherit;padding:7px 9px;border:1px solid var(--line);border-radius:8px;background:#fff;color:var(--ink);resize:vertical;line-height:1.5}
  textarea:focus{outline:none;border-color:var(--accent)}
  .opbtns{display:flex;gap:7px;flex-wrap:wrap;margin-top:8px}
  .mergebox{margin-top:10px;border-top:1px dashed var(--line);padding-top:10px;display:none}
  .mergebox.show{display:block}
  .mergebox label{font-size:12px;margin-right:12px}
  /* 渲染区 */
  .md{max-width:860px}
  .md h1{font-size:22px;margin:6px 0 12px} .md h2{font-size:18px;margin:20px 0 9px;border-bottom:1px solid var(--line);padding-bottom:4px}
  .md h3{font-size:15px;margin:16px 0 7px} .md p{margin:8px 0}
  .md ul,.md ol{margin:8px 0;padding-left:22px} .md li{margin:3px 0}
  .md code{background:#f1ede3;border-radius:4px;padding:1px 5px;font-size:12.5px;font-family:ui-monospace,Menlo,monospace}
  .md pre{background:#2b2722;color:#f5efe3;border-radius:9px;padding:13px 15px;overflow:auto;font-size:12.5px}
  .md pre code{background:transparent;color:inherit;padding:0}
  .md blockquote{border-left:3px solid var(--accent);background:#fbf6ec;margin:10px 0;padding:8px 14px;border-radius:0 8px 8px 0;color:var(--accent2)}
  .md table{border-collapse:collapse;margin:10px 0;font-size:12.5px;width:100%}
  .md th,.md td{border:1px solid var(--line);padding:6px 9px;text-align:left}
  .md th{background:#f1ede3}
  .md img{max-width:100%;border-radius:8px}
  .md a{word-break:break-all}
  details.fm{border:1px solid var(--line);border-radius:9px;background:#f8f4ea;margin-bottom:14px}
  details.fm summary{cursor:pointer;padding:7px 12px;font-size:12px;color:var(--accent2);font-weight:600}
  details.fm pre{margin:0;padding:10px 14px;font-size:11.5px;background:transparent;color:var(--ink);white-space:pre-wrap;word-break:break-word}
  .empty{padding:34px 14px;text-align:center;color:var(--muted);font-size:12.5px}
  /* toast */
  #toast{position:fixed;left:50%;bottom:26px;transform:translateX(-50%);max-width:70vw;
    background:#2b2722;color:#fff;padding:10px 16px;border-radius:10px;font-size:12.5px;
    box-shadow:0 8px 26px rgba(0,0,0,.25);opacity:0;transition:opacity .2s;pointer-events:none;z-index:50;white-space:pre-wrap}
  #toast.show{opacity:1}
  #toast.err{background:#7a2e2e}
  #toast.ok{background:#2f5a32}
  .spin{display:inline-block;color:var(--muted);font-size:12px}
</style>
</head>
<body>
<header>
  <div>
    <h1>📥 提报审阅台</h1>
    <div class="sub" id="sub">加载中…</div>
  </div>
  <div class="actions">
    <label style="font-size:12px;color:var(--muted)" title="默认显示全部 open PR；勾上只看标题/分支命中沉淀类关键词的 PR"><input type="checkbox" id="onlySed"> 只看沉淀类</label>
    <button class="primary" id="refresh">↻ 刷新</button>
  </div>
</header>

<div class="app">
  <!-- 左：PR 列表 -->
  <div class="col" id="colPR">
    <h2>提报 PR <span id="prCount" class="badge"></span></h2>
    <div id="prList"><div class="spin">加载中…</div></div>
  </div>

  <!-- 中：文件 + 操作 -->
  <div class="col" id="colFiles">
    <div id="prHead"><div class="empty">← 左侧选一个 PR</div></div>
    <div id="opArea"></div>
    <div id="fileTree"></div>
  </div>

  <!-- 右：渲染 -->
  <div class="col" id="colDoc">
    <div class="empty">选一个文件查看全文。<br>内容从 PR 分支只读拉取，不会改动你本机的工作树。</div>
  </div>
</div>

<div id="toast"></div>

<script>
const S = {prs:[], repo:"", curPR:null, meta:null, files:null, curFile:null};

function esc(s){return (s==null?"":String(s)).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));}
function toast(msg, kind){const t=document.getElementById("toast");t.textContent=msg;t.className="show "+(kind||"");setTimeout(()=>t.className=t.className.replace("show","").trim(),kind==="err"?4200:2600);}

async function api(url, opts){
  try{ const r=await fetch(url,opts); return await r.json(); }
  catch(e){ return {ok:false, error:String(e)}; }
}

function reviewBadge(d){
  if(d==="APPROVED") return '<span class="badge appr">✓ 已 Approve</span>';
  if(d==="CHANGES_REQUESTED") return '<span class="badge chg">✗ 待修改</span>';
  if(d==="REVIEW_REQUIRED") return '<span class="badge req">待 review</span>';
  return '<span class="badge">'+esc(d||"—")+'</span>';
}
function mergeableBadge(m){
  if(m==="MERGEABLE") return '<span class="badge appr">可合并</span>';
  if(m==="CONFLICTING") return '<span class="badge conf">有冲突</span>';
  return '<span class="badge">'+esc(m||"?")+'</span>';
}

/* ---------- 左栏 PR 列表 ---------- */
async function loadPRs(){
  document.getElementById("prList").innerHTML='<div class="spin">扫描 open PR…</div>';
  const j=await api("/api/prs");
  if(!j.ok){ document.getElementById("prList").innerHTML='<div class="empty">'+esc(j.error)+'</div>'; toast(j.error,"err"); return; }
  S.prs=j.data.prs; S.repo=j.data.repo;
  document.getElementById("sub").textContent="仓库 "+S.repo+" · 共 "+S.prs.length+" 个 open PR · 只读拉取，不动工作树";
  renderPRs();
}
function renderPRs(){
  const only=document.getElementById("onlySed").checked;
  const list=S.prs.filter(p=>!only||p.sediment);
  const sedN=S.prs.filter(p=>p.sediment).length;
  document.getElementById("prCount").textContent=only?(list.length+" 沉淀类"):(S.prs.length+" 全部 · "+sedN+" 沉淀");
  if(!list.length){ document.getElementById("prList").innerHTML='<div class="empty">'+(only?'没有命中沉淀类关键词的 PR。<br>取消「只看沉淀类」看全部 open PR。':'当前没有 open PR。')+'</div>'; return; }
  document.getElementById("prList").innerHTML=list.map(p=>{
    const sel=S.curPR===p.number?" sel":"";
    const d=new Date(p.createdAt); const ds=isNaN(d)?"":(d.getMonth()+1)+"/"+d.getDate();
    return `<div class="pr${sel}" data-n="${p.number}">
      <div class="n">#${p.number} <span style="color:var(--muted);font-weight:400">· ${esc(p.author_name)}</span>
        ${p.sediment?'<span class="badge sed">沉淀</span>':''}${p.isDraft?'<span class="badge draft">draft</span>':''}</div>
      <div class="t">${esc(p.title)}</div>
      <div class="meta">${reviewBadge(p.reviewDecision)} <span>${p.changedFiles} 文件</span>
        <span style="color:var(--ok)">+${p.additions}</span><span style="color:var(--bad)">−${p.deletions}</span><span>${ds}</span></div>
    </div>`;
  }).join("");
  document.querySelectorAll(".pr").forEach(el=>el.onclick=()=>selectPR(+el.dataset.n));
}

/* ---------- 中栏 PR 详情 + 文件 + 操作 ---------- */
async function selectPR(n){
  S.curPR=n; S.curFile=null; renderPRs();
  document.getElementById("prHead").innerHTML='<div class="spin">加载 PR #'+n+'…</div>';
  document.getElementById("opArea").innerHTML="";
  document.getElementById("fileTree").innerHTML="";
  document.getElementById("colDoc").innerHTML='<div class="empty">加载文件清单…</div>';
  const [mj,fj]=await Promise.all([api(`/api/pr/${n}/meta`), api(`/api/pr/${n}/files`)]);
  if(!mj.ok){ document.getElementById("prHead").innerHTML='<div class="empty">'+esc(mj.error)+'</div>'; return; }
  S.meta=mj.data; S.files=fj.ok?fj.data:{groups:[],total:0};
  renderHead(); renderOps(); renderFiles();
  // 自动打开第一个文件（优先 A 组沉淀卡）
  const first=(S.files.groups[0]&&S.files.groups[0].files[0]);
  if(first) selectFile(first.path);
  else document.getElementById("colDoc").innerHTML='<div class="empty">此 PR 没有文件</div>';
}
function renderHead(){
  const m=S.meta;
  document.getElementById("prHead").innerHTML=`
    <h2 style="display:block">#${m.number} ${esc(m.title)}</h2>
    <div class="meta" style="font-size:11.5px;color:var(--muted);margin:6px 0 4px;display:flex;gap:8px;flex-wrap:wrap;align-items:center">
      ${reviewBadge(m.reviewDecision)} ${mergeableBadge(m.mergeable)}
      <span>${esc(m.author_name)}</span><span>${esc(m.headRefName)} → ${esc(m.baseRefName)}</span>
      <span style="color:var(--ok)">+${m.additions}</span><span style="color:var(--bad)">−${m.deletions}</span>
      <a href="${esc(m.url)}" target="_blank">GitHub ↗</a>
    </div>`;
}
function renderOps(){
  const m=S.meta;
  const merged=m.state!=="OPEN";
  document.getElementById("opArea").innerHTML=`
    <div class="opbox">
      ${merged?`<div class="st"><span class="badge appr">该 PR 已 ${esc(m.state)}</span></div>`:`
      <textarea id="rvBody" rows="2" placeholder="审阅意见（Approve 可留空；评论 / Request changes 必填）"></textarea>
      <div class="opbtns">
        <button class="ok" id="bApprove">✓ Approve</button>
        <button id="bComment">💬 评论</button>
        <button class="bad ghost" id="bChanges">✗ Request changes</button>
        <button class="primary" id="bMergeToggle">⤵ Merge 入库…</button>
      </div>
      <div class="mergebox" id="mergeBox">
        <div style="margin-bottom:7px">
          <label><input type="radio" name="mm" value="merge" checked> Merge commit（保留语义 commit）</label>
          <label><input type="radio" name="mm" value="squash"> Squash</label>
        </div>
        <label style="display:block;margin-bottom:8px"><input type="checkbox" id="delBranch"> 合并后删除来源分支</label>
        <button class="bad" id="bMergeConfirm">⚠ 确认合并到 main（不可逆）</button>
        <button class="ghost" id="bMergeCancel">取消</button>
      </div>`}
    </div>`;
  if(merged) return;
  document.getElementById("bApprove").onclick=()=>doReview("approve");
  document.getElementById("bComment").onclick=()=>doReview("comment");
  document.getElementById("bChanges").onclick=()=>doReview("request_changes");
  document.getElementById("bMergeToggle").onclick=()=>document.getElementById("mergeBox").classList.toggle("show");
  document.getElementById("bMergeCancel").onclick=()=>document.getElementById("mergeBox").classList.remove("show");
  document.getElementById("bMergeConfirm").onclick=doMerge;
}
function renderFiles(){
  const f=S.files;
  if(!f.groups.length){ document.getElementById("fileTree").innerHTML='<div class="empty">无文件</div>'; return; }
  document.getElementById("fileTree").innerHTML=f.groups.map(g=>`
    <div class="grp ${g.code}">
      <div class="gh">${g.code} · ${esc(g.label)}（${g.files.length}）</div>
      ${g.files.map(x=>`<div class="file" data-path="${esc(x.path)}" title="${esc(x.path)}">
        <span class="fn">${esc(x.name)}</span>
        ${x.additions?`<span class="ad">+${x.additions}</span>`:''}${x.deletions?`<span class="de">−${x.deletions}</span>`:''}
      </div>`).join("")}
    </div>`).join("");
  document.querySelectorAll(".file").forEach(el=>el.onclick=()=>selectFile(el.dataset.path));
}

/* ---------- 右栏 文件渲染 ---------- */
function preprocess(md){
  // 把 [[wikilink]] / ![[embed]] 包成行内 code，避免 marked 误解析成图片/链接
  return md.replace(/!?\[\[[^\]\n]+\]\]/g, m=>"`"+m+"`");
}
function splitFrontmatter(md){
  if(md.startsWith("---")){
    const end=md.indexOf("\n---", 3);
    if(end!==-1){ return {fm:md.slice(3,end).replace(/^\n/,""), body:md.slice(end+4).replace(/^\n/,"")}; }
  }
  return {fm:null, body:md};
}
async function selectFile(path){
  S.curFile=path;
  document.querySelectorAll(".file").forEach(el=>el.classList.toggle("sel", el.dataset.path===path));
  document.getElementById("colDoc").innerHTML='<div class="spin" style="padding:20px">拉取 '+esc(path.split("/").pop())+'…</div>';
  const j=await api(`/api/pr/${S.curPR}/file?path=`+encodeURIComponent(path));
  if(!j.ok){ document.getElementById("colDoc").innerHTML='<div class="empty">'+esc(j.error)+'</div>'; return; }
  const {fm, body}=splitFrontmatter(j.data.content);
  let html="";
  try{ html=DOMPurify.sanitize(marked.parse(preprocess(body))); }
  catch(e){ html="<pre>"+esc(body)+"</pre>"; }
  document.getElementById("colDoc").innerHTML=`
    <div class="pathrow">${esc(j.data.path)} &nbsp;·&nbsp; <a href="${esc(j.data.github_url)}" target="_blank">在 GitHub 看 ↗</a></div>
    ${fm?`<details class="fm"><summary>frontmatter（元数据）</summary><pre>${esc(fm)}</pre></details>`:""}
    <div class="md">${html}</div>`;
  document.getElementById("colDoc").scrollTop=0;
}

/* ---------- 审阅动作 ---------- */
async function doReview(event){
  const body=(document.getElementById("rvBody")||{}).value||"";
  if((event==="comment"||event==="request_changes") && !body.trim()){ toast("请先填写意见","err"); return; }
  const label={approve:"Approve",comment:"评论",request_changes:"Request changes"}[event];
  toast(label+"中…");
  const j=await api(`/api/pr/${S.curPR}/review`,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({event,body})});
  if(!j.ok){ toast(j.error,"err"); return; }
  toast(label+" 成功 ✓","ok");
  document.getElementById("rvBody").value="";
  S.meta=j.data.meta; renderHead(); renderOps();
  // 同步左栏徽章
  const p=S.prs.find(x=>x.number===S.curPR); if(p&&j.data.meta){ p.reviewDecision=j.data.meta.reviewDecision; renderPRs(); }
}
async function doMerge(){
  const method=(document.querySelector('input[name="mm"]:checked')||{}).value||"merge";
  const delBranch=document.getElementById("delBranch").checked;
  toast("合并中…（调 gh pr merge）");
  const j=await api(`/api/pr/${S.curPR}/merge`,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({method,delete_branch:delBranch})});
  if(!j.ok){ toast("Merge 失败：\n"+j.error+"\n（branch protection 通常要求先 Approve）","err"); return; }
  toast("已合并到 main ✓ 本机 git pull 后入库可见","ok");
  S.meta=j.data.meta; renderHead(); renderOps();
  setTimeout(loadPRs, 800);
}

document.getElementById("refresh").onclick=loadPRs;
document.getElementById("onlySed").onchange=renderPRs;
loadPRs();
</script>
</body>
</html>
"""


def main():
    print(f"提报审阅台 → http://127.0.0.1:{PORT}")
    print(f"vault: {VAULT_ROOT}")
    print("只读拉取 PR 分支(git fetch+show)，不切 HEAD、不动工作树。Ctrl+C 退出。")
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()


if __name__ == "__main__":
    main()
