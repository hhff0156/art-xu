---
title: 鼓 3 · skill 台账收口 + README 索引漂移修正 · 提案
type: proposal-draft
author: claude（claudian）
owner: marx
created: 2026-05-28
status: draft
治理类: true
scope: 平台层 / skill 治理
aliases: [skill台账收口, 台账漂移修正]
tags:
  - draft
  - proposal
  - 治理类
  - skill
  - 台账
  - 跨平台脚本基线
placeholder_links: true
---

# 鼓 3 · skill 台账收口 + README 索引漂移修正

> [!info] 鼓 3（独立债务清理，不依赖 P1）
> 把"skill 现在有几套台账、各自漂了多少、怎么不再漂"理清。证据为 2026-05-28 实测枚举。
> 上游：[[Claudian全栈方案适配度评估-20260528]] §四 P4。

---

## 一、现状：三套台账 + 一份索引，两套在烂

| 台账 | 在哪 | 跟踪什么 | 来源 | 新鲜度 |
|---|---|---|---|---|
| **端口看板** | `20_Members/marx/skills-board/` | 端口分配 + 串台检测 | **扫盘自动派生**（`build_board.py` 扫 `.claude/skills/*/SKILL.md`） | 🟢 总是 40/40 最新 |
| **版本台账** | `20_Members/marx/项目开发管理/skills/` | version/status/owner/next | **手工逐个 .md** | 🔴 停 05-26，**21/40，漏 19** |
| **README 索引** | `.claude/skills/README.md` | 人读目录 | **手工** | 🟡 38/40，**漏 2** |

> [!important] 根因一句话
> **扫盘派生的（端口看板）永远不漂；手工维护的（版本台账、README）必然漂。** 收口方向 = 能扫盘派生的就别手维护。

---

## 二、漂移实测（精确清单）

**disk 真值**：团队共享 `.claude/skills/` = **40 个**；个人 host `~/.claude/skills/` = 9 个。

### 2.1 版本台账漏登的 19 个（disk 有、台账无）
```
concept-designer
ip-canon-lint        ip-cross-ip-broadcast   ip-expert-editor
ip-expert-reviewer   ip-expert-writer        ip-experts-roster
ip-lessons-bifurcate ip-pipeline-router      ip-stage-planner   ← 9 个 ip-*（核心业务，全漏）
lyric-writing        movie-poster-maker      music-composition
poster-studio-web    skills-frontend         transmodal-workstation
video-prompt-craft   video-storyboard-helper video-studio-web
```
**讽刺点**：漏掉的正是**最该被跟踪的核心**（9 个 ip-* 流水线 skill）+ 全部新媒体/视频 skill。台账还停留在 an 那批早期 12 个 + base 集。

### 2.2 README 漏登的 2 个
- `skill-board`、`skills-frontend`（其余 38 个都在）。

### 2.3 host ↔ team 重复的 7 个（潜在版本偏移）
`excalidraw-diagram` / `mermaid-visualizer` / `obsidian-canvas-creator` / `obsidian-md-to-html` / `obsidian-md-to-revealjs` / `tutor` / `tutor-setup` —— host 与 team 各一份，改一边不同步会偏。host-only 的 `follow-builders`/`scholar-skill` 是有意留 host（README 已注明），不算漂。

---

## 三、收口方案：一个看板，扫盘派生 + 版本数据层

不是"合并成一个文件"，而是**确立单一真值 + 让手工面消失**：

```
       .claude/skills/*/SKILL.md   ← 唯一真值(清单 + 用途 + 端口)
                │ 扫盘
                ▼
        build_board.py  ──┬── 端口分配/串台(已有)
                          ├── join 版本台账 frontmatter(version/status/owner) → 一张总看板
                          │      台账缺的 skill 自动标「未登记」(漂移当场可见)
                          └── (可选)输出 README 索引 → README 不再手维护
                ▲ join
                │
   项目开发管理/skills/*.md   ← 只当「版本数据层」,清单由 sync 脚本自动补全,人只填 version/status
```

**三条原则**：
1. **清单单一真值 = disk**（`build_board.py` 已经在扫，永远 40/40）。
2. **版本台账降级为「数据层」**：不再手维护"有哪些 skill"，只填 version/status/owner；缺的由脚本自动补 stub。
3. **README 改自动生成**（或至少补 2 个），消灭手工索引漂移。

---

## 四、具体落地（三个动作）

### 动作 1 · 版本台账：跑一次 sync，永不再漏 19
新增 `20_Members/marx/项目开发管理/sync_registry.py`（纯标准库 · 跨平台 · 非破坏：已登记的不动）。**就绪可跑**：

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""sync_registry.py · 让版本台账清单自动跟上 disk,不再漏登(非破坏,只补缺)。
用法: python sync_registry.py [--dry-run]   纯标准库,跨平台(CLAUDE.md §5.x)"""
import re, sys, datetime
from pathlib import Path

def find_vault_root(start):
    p = start
    for _ in range(8):
        if (p / ".claude" / "skills").is_dir(): return p
        if p.parent == p: break
        p = p.parent
    return start

HERE = Path(__file__).resolve().parent
VAULT = find_vault_root(HERE)
SKILLS = VAULT / ".claude" / "skills"
REG = VAULT / "20_Members" / "marx" / "项目开发管理" / "skills"
TODAY = datetime.date.today().isoformat()
DRY = "--dry-run" in sys.argv

def desc_of(skill_dir):
    smd = skill_dir / "SKILL.md"
    if smd.exists():
        m = re.search(r'^description:\s*(.+)$', smd.read_text(encoding="utf-8", errors="replace"), re.M)
        if m: return m.group(1).strip().strip('"')[:120]
    return "(待补:SKILL.md 无 description)"

def main():
    if not REG.exists(): print(f"registry 不存在: {REG}"); return
    existing = {p.stem for p in REG.glob("*.md")}
    disk = sorted(d.name for d in SKILLS.glob("*/") if (d / "SKILL.md").exists())
    missing = [s for s in disk if s not in existing]
    print(f"disk={len(disk)} 已登记={len(existing & set(disk))} 缺登记={len(missing)}")
    for name in missing:
        body = (f"---\ntype: skill\nskill: {name}\nversion: \"?\"\nstatus: 待登记\n"
                f"location: .claude/skills/{name}\nowner: \"?\"\nsource: 团队共享\n"
                f"cross-tool: true\nupdated: {TODAY}\n"
                f"next: \"stub 自动生成,待人工补 version/status/owner\"\ntags: [skill-registry]\n---\n\n"
                f"# {name}\n\n**用途**:{desc_of(SKILLS / name)}\n\n"
                f"- 版本 `?` · 状态 待登记 · owner ?\n- 位置:`.claude/skills/{name}`\n\n"
                f"## 版本日志\n\n- ({TODAY}) sync_registry.py 自动建 stub 入册\n")
        out = REG / f"{name}.md"
        if DRY: print(f"[DRY] 会建 {out.name}")
        else: out.write_text(body, encoding="utf-8"); print(f"建 {out.name}")

if __name__ == "__main__":
    main()
```
> 跑完台账 = 40/40（19 个 stub 待你/owner 填 version/status）。以后任何人加 skill，跑一次 sync 就不漏。
> **写盘提示**：本脚本写 `项目开发管理/skills/`（你的自由区），但它喂 an 的 `skill-board` skill。建议你先 `--dry-run` 看清单，再实跑；19 个 stub 属批量，确认后再落。

### 动作 2 · 端口看板升级为「总看板」
`build_board.py`（你的自由区工具）`scan_skills()` 里，给每个 skill join 版本台账 frontmatter：

```python
# 新增:读版本台账 frontmatter(version/status/owner),按 skill 名 join
REG_DIR = VAULT / "20_Members" / "marx" / "项目开发管理" / "skills"
def reg_meta(name):
    f = REG_DIR / f"{name}.md"
    if not f.exists(): return {"version": "—", "status": "未登记", "owner": "—"}
    t = f.read_text(encoding="utf-8", errors="replace")
    g = lambda k: (re.search(rf'^{k}:\s*"?(.+?)"?\s*$', t, re.M) or [None, "—"])[1]
    return {"version": g("version"), "status": g("status"), "owner": g("owner")}
```
→ HTML 表加 version/status/owner 列，「未登记」标红。**漂移从此当场可见**，不用人去比对。（可应用，给你过目后我改）

### 动作 3 · README 索引：补 2 个（短期）/ 自动生成（长期）
**短期** · `.claude/skills/README.md`（团队共享 = 治理类，**你 push**）加两行：
```diff
+| `skill-board` | 个人 skills 版本台账与看板（#skill-registry 数据源） | an |
+| `skills-frontend` | 本机网页版 IP 创作 dry-run 面板（:8731） | marx |
```
**长期**：让 `build_board.py`（或 `readme-updater` skill）扫盘**自动生成** README 索引段，手工索引漂移结构性消失。

---

## 五、附带发现：贡献者 skill 缺 review gate（治理）
版本台账里 `git-commit-helper.md` 自己记着：**「通过 PR #26 进入 `.claude/skills/`（admin merge，未走 review）」**。an 那批 ~12 个 skill 是 force-merge、无 LICENSE、未评审入团队共享区——和你们自己那套严格治理规则不自洽。
**建议**：给 contributor skill 立一道轻量 review gate（最少：一个 reviewer 过 SKILL.md 的触发词/不适用场景/跨平台基线 + 补 LICENSE），写进 `.claude/skills/README.md` 的「贡献规范」。这条属治理类，我可起草规范草稿。

---

## 六、动作清单（给 @marx）
- [ ] 动作 1：`sync_registry.py` 先 `--dry-run` → 确认 19 → 实跑（台账 40/40）
- [ ] 动作 2：要我把 `build_board.py` 的 version join 改上去吗？（你的自由区工具，应用即可）
- [ ] 动作 3：README 补 2 行（你 push）；要不要顺手做「自动生成索引」？
- [ ] 附带：要不要我起草 contributor skill 的 review gate 规范？
- [ ] host↔team 重复 7 个：定 canonical = team-shared，host 副本删/软链（防版本偏移）——低优，列着

---

## 相关笔记
- 上游：[[Claudian全栈方案适配度评估-20260528]] §四 P4
- 工具：`20_Members/marx/skills-board/build_board.py` · `20_Members/marx/项目开发管理/skills/`
- 法规：[[CLAUDE.md]]（§2.1 .claude/skills 团队共享 · §5.x 跨平台基线 · 治理类边界）
