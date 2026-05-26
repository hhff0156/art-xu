---
name: skill-board
description: 管理个人 skills 的台账与版本看板。当用户提到「登记 / 扫描 skills」「给某 skill 升版」「改某 skill 状态」「记优化项」「刷新看板 / 刷新仪表盘」时使用。维护单一数据源(20_Members/an/项目开发管理/skills/ 下打 #skill-registry 标签的笔记),并按需重新生成 HTML 仪表盘。Dataview / Bases 视图自动读取,无需本 skill 维护。
---

# skill-board

管理个人 skills / agents 的台账 + 版本看板。**核心原则:只维护一份数据**——`skills/` 下每个 skill 一个笔记,所有视图自动读取。

## 数据约定（单一数据源）

- 位置:`20_Members/an/项目开发管理/skills/<name>.md`(项目若在别处,用标签 `#skill-registry` 定位)
- frontmatter 规范:

```yaml
---
type: skill
skill: <名字>
version: <x.y>
status: 想法 | 开发中 | 已上线 | 待优化 | 已弃用
location: <skill 实际路径，如 .claude/skills/xxx>
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
next: "<下一步优化>"
tags: [skill-registry]
---
```

正文:`**用途**:…` + `## 版本日志`(每行 `- **vX.Y** (日期) 改了什么`,最新在上)。

## Operations

执行任意写操作前先复述意图,只改单个 skill 笔记,改完报告 frontmatter diff。

1. **扫描登记**:遍历 `.claude/skills/*/`,对未登记的 skill 在 `skills/` 下建笔记(status 默认「开发中」,version 0.1),已登记的跳过;报告新增了哪些。
2. **升版**:`<skill> 升到 vX.Y,改了<说明>` → 更新 `version`、`updated`;在「## 版本日志」顶部插入 `- **vX.Y** (今天) <说明>`。
3. **改状态**:`<skill> 状态改为 <…>` → 更新 `status`、`updated`。
4. **记优化项**:`<skill> 下一步做<事>` → 更新 `next`。
5. **刷新仪表盘**:读全部 `#skill-registry` 笔记 → 重新生成 `exports/skill-dashboard.html`。用下面的脚本:

```bash
# 在项目根目录(含 skills/ 与 exports/)执行
python3 - <<'PY'
import os,glob,re,json
notes=glob.glob("skills/*.md")
items=[]
for p in notes:
    t=open(p,encoding="utf-8").read()
    fm=dict(re.findall(r'^(\w+):\s*"?([^"\n]+)"?$', t.split("---")[1], re.M)) if "---" in t else {}
    items.append({"name":fm.get("skill",os.path.basename(p)[:-3]),"ver":fm.get("version","?"),
                  "status":fm.get("status","开发中"),"next":fm.get("next",""),
                  "desc":(re.search(r'\*\*用途\*\*[:：](.+)',t) or [None,""])[1].strip()})
cols=[("想法","💡"),("开发中","🔨"),("已上线","✅"),("待优化","🔧"),("已弃用","🗄️")]
os.makedirs("exports",exist_ok=True)
html=['<!DOCTYPE html><html lang="zh-CN"><head><meta charset="UTF-8"><title>Skills 看板</title>',
 '<style>body{background:#0f1420;color:#e8edf5;font-family:-apple-system,"PingFang SC",sans-serif;padding:32px}',
 '.board{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}',
 '.col{background:rgba(255,255,255,.02);border:1px solid #2a3447;border-radius:12px;padding:14px}',
 '.card{background:#1a2233;border:1px solid #2a3447;border-radius:10px;padding:12px;margin-bottom:10px}',
 '.ver{font-size:11px;background:#4a9eff;color:#fff;padding:1px 7px;border-radius:6px;margin-left:6px}',
 '.desc{color:#94a3b8;font-size:12px;margin:6px 0}.next{font-size:11px;color:#e8b84b}</style></head><body>',
 '<h1>🗂️ Skills 看板</h1><div class="board">']
for st,em in cols:
    its=[i for i in items if i["status"]==st]
    html.append(f'<div class="col"><h2>{em} {st} ({len(its)})</h2>')
    for i in its:
        html.append(f'<div class="card"><b>{i["name"]}</b><span class="ver">v{i["ver"]}</span>'
                     f'<div class="desc">{i["desc"]}</div><div class="next">→ {i["next"]}</div></div>')
    html.append('</div>')
html.append('</div></body></html>')
open("exports/skill-dashboard.html","w",encoding="utf-8").write("".join(html))
print("refreshed exports/skill-dashboard.html with",len(items),"skills")
PY
```

## 约束

- 不动 `skills/` 与 `exports/` 之外的内容。
- Dataview(`视图/Dataview-skills看板.md`)与 Bases(`视图/skills看板.base`)视图**自动读 frontmatter,本 skill 不维护它们**。
- 项目位于 `20_Members/an/项目开发管理/`(个人成员区),写入遵守 vault 的写权限规则。
