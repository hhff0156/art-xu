---
name: ip-canon-lint
description: 在任何 ip-* skill 准备 Write/Edit 文件之前必须先跑,校验目标路径是否触碰 canon / 超canon / _canon-X特定 路径。命中即拒绝写入。跨平台 Python 3 实现(符合 CLAUDE.md §5.x 跨平台脚本基线)。
Platform: cross-platform
version: 0.1-draft
upstream:
  - "[[CLAUDE]] · Canon 路径的特殊保护一节"
parent_proposal: "[[文案工作台-A骨架B语言-总体设计-草稿-20260527]]"
placeholder_links: true
---

# ip-canon-lint · canon 路径强保护 skill

## 0. 用途

CLAUDE.md "Canon 路径的特殊保护" 给出了三条规则:
- 路径段名等于 `canon`
- 路径段名等于 `超canon`
- 路径段名以 `_canon-` 开头(含 `_canon-XX特定` 这种)

本 skill 把这三条规则**强制化为可调用的 lint**,所有 ip-* skill 在 Write/Edit 之前必须先跑,非 0 退出直接阻断。

## 1. 调用约定

```bash
python .claude/skills/ip-canon-lint/lint.py <绝对或相对路径>
```

返回码:
- `0` → OK,可以写
- `2` → BLOCK,目标命中 canon 规则,**不允许写**
- `1` → 调用错误(参数缺失等)

## 2. 实现(见 lint.py)

详见同目录 `lint.py`,核心算法:

```python
def is_canon_path(p: pathlib.Path) -> str | None:
    parts = p.parts
    for seg in parts:
        if seg == "canon": return f"路径段 'canon' 命中"
        if seg == "超canon": return f"路径段 '超canon' 命中"
        if seg.startswith("_canon-"): return f"路径段 '{seg}' 以 '_canon-' 开头"
    return None
```

## 3. 集成方式

每个 ip-expert-* skill 在 Write 前**必须**:
```python
import subprocess
r = subprocess.run(["python", ".claude/skills/ip-canon-lint/lint.py", target_path],
                   capture_output=True, text=True)
if r.returncode != 0:
    raise RuntimeError(f"canon-lint BLOCK: {r.stdout}")
```

Claudian 在 Claude.ai project 模式下没有 subprocess,**等价行为**:每次 Write 前对目标路径逐段比对上述三条规则,任意命中即停。

## 4. 例外清单(目前为空)

本 skill 默认**没有例外**——即使是 marx 本人,也只能通过 CLAUDE.md 例外授权流程("发起人本人在当次会话明确说执行/改/写")来绕过,而不是改 lint 本身。

如果未来需要长期例外,需走治理类提案,在本 SKILL.md 加 `allowlist:` 字段。

## 5. 同步约束

CLAUDE.md "Canon 路径的特殊保护" 是本 lint 的 single source of truth。CLAUDE.md 改动了规则,本 lint **必须同步**——否则视为治理类违规。建议:CLAUDE.md 该节加一句"修改此节后必须同步 `.claude/skills/ip-canon-lint/lint.py`"。

## Changelog
- v0.1-draft · 2026-05-27 · 起草
