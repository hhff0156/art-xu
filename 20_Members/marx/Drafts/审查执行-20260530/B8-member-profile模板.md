---
type: governance-template-draft
batch: Phase-3-决议3
target_path: _templates/member-profile.md.template
created: 2026-05-30
status: draft-for-marx-review
blocks: 决议-3-12名空profile建立
placeholder_links: true
---

# B8 · `_templates/member-profile.md.template` 草稿（决议 3 阻断点）

> Phase 0 阻断发现：`_templates/` 没有现成 member-profile 模板。决议 3 选择"用现有 _templates/ 下 member 模板"无基准，必须先建。
>
> 本文是新模板的起草，**未执行写入**。`_templates/` 属红区，必须 marx review。

## 0. 设计依据

- 参考 `20_Members/marx/README.md`（既有结构，最贴近 owner 自己定义）
- 参考 `20_Members/ff4551987/README.md`（已经走过一次"模板复制+填字段"流程，更接近"空 profile"形态）
- 兼容 `20_Members/_Index.md` 的 dataview（如有）—— frontmatter 字段名稳定

## 1. 模板正文（建议版）

```yaml
---
type: member-profile
name: {{GitHub handle}}            # 例:zhangcy109(必填,与 20_Members/ 目录名一致)
chinese_name: {{中文名}}            # 选填(待本人确认)
role: {{角色}}                      # 编剧 / 责编 / 导演 / 美术 / 兼任 / 待补
phase: {{当前阶段}}                 # production / pre-prod / post-prod / 待补
joined: {{YYYY-MM-DD}}              # 第一次出现在 GitHub org 的日期
status: pending-confirmation        # active 一旦本人确认即可改
aliases: []                         # 中文别名 / 昵称(选填)
github_url: https://github.com/{{GitHub handle}}
---

# {{中文名 or GitHub handle}}

> [!info] 占位提示
> 这是按团队花名册自动建的占位 profile。本人首次进 vault 时,请按下方注释逐项补完,然后:
> 1. 把 frontmatter `status:` 改为 `active`
> 2. 删除本提示框
> 3. 在团队群报一句「我已认领 {{GitHub handle}} profile」

## 自我介绍

(待本人补充:角色 / 做什么 / 擅长什么 / 找你聊什么主题)

## 我在做的项目

- 1-项目 Projects/{IP}/{故事}/                # 替换为你实际参与的项目
- (删掉不参与的,补上你的项目)

## 个人空间入口

- `Lessons/` — 个人 lesson 收集(私有,不进 Git)
- `Memory/` — 个人创作直觉 / 灵感卡片(私有,不进 Git)
- `Drafts/` — 草稿区(AI 默认把生成内容放这里)

## 联系方式

- IM:
- 邮箱:
- GitHub: {{GitHub handle}}
- 时区:

## 备注

(选填:你希望团队知道的其他事情)
```

## 2. 配套子目录骨架

每个 `20_Members/{user}/` 标准至少有 4 个子目录 + 4 个 README：

```
20_Members/{user}/
├── README.md         (按本模板填)
├── Drafts/
│   └── README.md     (固定内容:"AI 默认把生成内容放这里;治理类提案先放这,review 后 Move 到目标位置")
├── Lessons/
│   └── README.md     (固定内容:"个人 lesson 收集,可推团队评审")
└── Memory/
    └── README.md     (固定内容:"个人创作直觉 / 灵感卡片,不入 git 是默认")
```

3 个子 README 内容简单固定，可由建仓脚本一键生成。

## 3. 建仓脚本（决议 3 落地工具）

> marx 拍板批量授权后，由 Claude Code 跑一次。先放草稿位置，确认后再写到 `scripts/`。

落点建议：`scripts/init-member-profile.py`（cross-platform Python 3 标准库，符合 §5.x 跨平台基线）

```python
#!/usr/bin/env python3
"""
init-member-profile.py · 按花名册批量建空 profile

usage:
    python3 scripts/init-member-profile.py <handle1> <handle2> ...
    python3 scripts/init-member-profile.py --from-roster 00_Team/团队联系人.md

行为:
1. 对每个 handle:若 20_Members/{handle}/ 已存在则跳过(不覆盖)
2. 否则按 _templates/member-profile.md.template 渲染 README.md
3. 创建 Drafts/Lessons/Memory 三子目录 + 各自 README.md
4. 输出: 新建 N 个,跳过 M 个(已存在),失败 K 个

不写 git,不 commit,只创建文件 + 打印 summary。
marx 看完后人工 git add 决定纳入哪些。
"""
import sys, pathlib, re

VAULT_ROOT = pathlib.Path(__file__).parent.parent
TEMPLATE = VAULT_ROOT / "_templates/member-profile.md.template"
MEMBERS_DIR = VAULT_ROOT / "20_Members"

SUB_README = {
    "Drafts": "# Drafts\n\nAI 默认把生成内容放这里;治理类提案先放这,review 后 Move 到目标位置。\n",
    "Lessons": "# Lessons\n\n个人 lesson 收集。可推团队评审(走 vault CLAUDE.md \"推进评审队列\"指令)。\n",
    "Memory": "# Memory\n\n个人创作直觉 / 灵感卡片。默认不入 git(`.gitignore` 已豁免)。\n",
}

def init_one(handle: str) -> str:
    target = MEMBERS_DIR / handle
    if target.exists():
        return "skipped (exists)"
    target.mkdir(parents=True)
    # README.md
    tpl = TEMPLATE.read_text(encoding="utf-8")
    tpl = tpl.replace("{{GitHub handle}}", handle)
    tpl = tpl.replace("{{中文名}}", "")  # 留空
    tpl = tpl.replace("{{角色}}", "")
    tpl = tpl.replace("{{当前阶段}}", "")
    tpl = tpl.replace("{{YYYY-MM-DD}}", "")
    tpl = tpl.replace("{{中文名 or GitHub handle}}", handle)
    (target / "README.md").write_text(tpl, encoding="utf-8")
    # sub-dirs
    for sub, content in SUB_README.items():
        (target / sub).mkdir()
        (target / sub / "README.md").write_text(content, encoding="utf-8")
    return "created"

def main():
    handles = [h for h in sys.argv[1:] if not h.startswith("--")]
    if not handles:
        print("usage: python3 scripts/init-member-profile.py <handle1> <handle2> ...")
        sys.exit(1)
    summary = {"created": [], "skipped (exists)": [], "failed": []}
    for h in handles:
        try:
            r = init_one(h)
            summary[r].append(h)
        except Exception as e:
            summary["failed"].append(f"{h}: {e}")
    for k, v in summary.items():
        print(f"[{k}] {len(v)}")
        for h in v: print(f"  - {h}")

if __name__ == "__main__":
    main()
```

跨平台 ✓（pathlib + 标准库）、不写 git ✓、人审 friendly ✓（先看 summary 再 add）。

## 4. 决议 3 的 12 名成员清单

按 [[00_Team/团队联系人.md]] §"待补"：

```
1826570420-gif
1876039390djdhen-ctrl
DALU0914
damiao181210-cmyk
lcq24802023-art        (中文名:miao)
lu-june
q283hc
wht666-for
xinxin052088-cpu
yangshuhan61           (中文名:杨舒涵)
yujiexu081-lab
zhy1216
```

待 marx 拍板批量授权后，命令是：

```bash
python3 scripts/init-member-profile.py \
  1826570420-gif 1876039390djdhen-ctrl DALU0914 damiao181210-cmyk \
  lcq24802023-art lu-june q283hc wht666-for \
  xinxin052088-cpu yangshuhan61 yujiexu081-lab zhy1216
```

执行后 Claude Code 报告：12 个新建（如有 `?= zhangxiang` 的边界情况需 marx 单独决定）。

## 5. 待 marx 拍板

| Q | 选项 |
|---|---|
| Q1 | 模板字段 `status: pending-confirmation`（待本人确认）/ `active`（默认放行）哪个合理 |
| Q2 | 是否在每个新建的 profile 顶部加"占位提示"callout（本草稿已加）？还是干净起步 |
| Q3 | 占位符语法 `{{xxx}}`（双花括号，与 Hugo/Jekyll 模板风格一致）/ `[xxx]`（与现有故事模板风格一致）|
| Q4 | 是否同时把 `_templates/member-profile.md.template` 注册进 B6 模板地图 §1.1 |
| Q5 | 批量建完后是否 commit 一个独立 commit（"chore(members): init 12 placeholder profiles"）/ 等本人首次进 vault 时各自 commit |

## 6. 影响范围 + 回滚

| 维度 | 评估 |
|---|---|
| Obsidian 反链 | 多建出 12 个新文件，无外部引用——零反链冲击 |
| dataview 索引 | `20_Members/_Index.md` 若有 dataview，会多出 12 条 `pending-confirmation` 行 |
| 治理 | 是治理写盘（写他人区），但已被决议 3 批量授权 |
| 回滚 | 单 commit revert 即可清理 |

## 7. 执行触发语

> "执行 B8-模板"（先把模板写到 `_templates/`）
> "执行 B8-脚本"（写 `scripts/init-member-profile.py`）
> "执行 B8-批量建仓"（跑脚本建 12 个）

独立 commit：

```
feat(templates): add member-profile template
feat(scripts): add init-member-profile cross-platform helper
chore(members): init 12 placeholder profiles for org members
```
