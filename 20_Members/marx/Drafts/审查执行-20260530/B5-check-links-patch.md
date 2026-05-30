---
type: governance-patch
batch: Batch-2
target_files:
  - scripts/check-links.py
  - .github/workflows/link-check.yml
created: 2026-05-30
status: draft-for-marx-review
placeholder_links: true
---

# B5 · `scripts/check-links.py` + workflow patch 草稿

> 起草草稿，**未执行**。`scripts/` 与 `.github/` 都是治理类红区，必须 marx review。

## 0. 三个改进点

| # | 文件 | 改什么 | 严重度 |
|---|---|---|---|
| 1 | `scripts/check-links.py:23` | docstring 中 `[[xxx\]]` 反斜杠在 Python 3.14 触发 `SyntaxWarning: invalid escape sequence \]` | P2（静音 warning） |
| 2 | `scripts/check-links.py:80-93` | LINKS 文档承诺 inline comment 豁免 `<!-- placeholder: ... -->`，但脚本只实现 frontmatter 豁免；要么补实现要么删承诺 | P1 |
| 3 | `.github/workflows/link-check.yml:42-56` | `git stash` + `git checkout origin/main -- .` 写法在 PR 触发时脆弱（会污染 PR 工作区），改用 `git worktree` | P2（稳定性） |

## 1. Patch 1：docstring raw string

```diff
--- a/scripts/check-links.py
+++ b/scripts/check-links.py
@@ -1,5 +1,5 @@
 #!/usr/bin/env python3
-"""
+r"""
 company-brain vault 链接完整性巡检 v1.2

 检查所有 markdown 文件中的 [[wikilink]] 是否能解析到实际存在的笔记。
```

把 docstring 改成 raw string（`r"""..."""`），避免 `\]` 触发 `SyntaxWarning`。

## 2. Patch 2：inline comment 豁免

LINKS §3.2 写："在那行旁注释 `<!-- placeholder: 计划在 IDB-002 项目结束时建 -->`"——目前**未实现**。

### 2A 方案 A：补实现（推荐）

在 `extract_wikilinks` 处加：扫描每一行，若同行包含 `<!-- placeholder:` 则该行所有 wikilink 标 `inline_placeholder` 豁免。

```diff
--- a/scripts/check-links.py
+++ b/scripts/check-links.py
@@ -68,6 +68,9 @@
 # 代码块识别
 FENCE_RE = re.compile(r"^(?:```|~~~)")
 INLINE_CODE_RE = re.compile(r"`[^`\n]+`")

+# v1.3:行内豁免注释:同行含 <!-- placeholder: ... --> 则该行 wikilink 全部豁免
+INLINE_PLACEHOLDER_RE = re.compile(r"<!--\s*placeholder:")
+
 # v1.2:豁免 target 模式
 EXEMPT_TARGET_PATTERNS = [
@@ -130,7 +133,7 @@
-def extract_wikilinks(content: str) -> List[Tuple[int, str]]:
-    """从 markdown 内容里提取 wikilink,跳过代码块。返回 [(line_no, target), ...]"""
+def extract_wikilinks(content: str) -> List[Tuple[int, str, bool]]:
+    """从 markdown 内容里提取 wikilink,跳过代码块。返回 [(line_no, target, inline_exempt), ...]"""
     results = []
     in_fenced = False
     for i, line in enumerate(content.splitlines(), start=1):
@@ -141,6 +144,7 @@
             continue
+        inline_exempt = bool(INLINE_PLACEHOLDER_RE.search(line))
         cleaned = INLINE_CODE_RE.sub("", line)
         for m in WIKILINK_RE.finditer(cleaned):
             ... 略 ...
-            results.append((i, target))
+            results.append((i, target, inline_exempt))
     return results
```

调用方 `scan()` 里：

```diff
-        for line_no, target in extract_wikilinks(content):
+        for line_no, target, inline_exempt in extract_wikilinks(content):
             total_wikilinks += 1
             if resolve_wikilink(target, all_basenames, by_basename):
                 continue
             rel_file = md.relative_to(VAULT_ROOT).as_posix()
             entry = {"file": rel_file, "line": line_no, "target": target}
             if file_exempt:
                 entry["reason"] = "file_frontmatter_placeholder_links"
                 exempted.append(entry)
+            elif inline_exempt:
+                entry["reason"] = "inline_placeholder_comment"
+                exempted.append(entry)
             elif is_pattern_exempt(target):
```

### 2B 方案 B：删 LINKS 文档对应承诺

如果不想加复杂度，把 LINKS §3.2 "在那行旁注释 `<!-- placeholder: ... -->`" 一行删掉。

### 推荐：方案 A

理由：成本极低（≈ 10 行），但给治理多一个细粒度逃生口（针对单行而不是整文件）。AI Digest 区已有 frontmatter 豁免兜底；这是给活动区"我故意留这条 placeholder"的合法出口。

## 3. Patch 3：workflow git stash → git worktree

```diff
--- a/.github/workflows/link-check.yml
+++ b/.github/workflows/link-check.yml
@@ -42,18 +42,12 @@
       - name: Compare with main baseline
         id: main_check
         run: |
-          git stash --include-untracked || true
-          git checkout origin/main -- scripts/check-links.py 2>/dev/null || cp scripts/check-links.py /tmp/check-links-pr.py
-          # 切到 main 跑同一个脚本(用 PR 分支版本以保持脚本逻辑一致)
-          git checkout origin/main -- . 2>/dev/null || true
-          if [ -f /tmp/check-links-pr.py ]; then
-            cp /tmp/check-links-pr.py scripts/check-links.py
-          fi
-          python3 scripts/check-links.py --json > /tmp/main-report.json 2>/dev/null || echo '{"summary":{"dangling_count":0,"total_wikilinks":0,"health_pct":100}}' > /tmp/main-report.json
+          # 用 worktree 把 main 检出到独立目录,不动 PR 工作区
+          git fetch origin main --depth=1 || true
+          git worktree add /tmp/main-baseline origin/main || true
+          # 用 PR 版本的脚本(保持逻辑一致),针对 main 的内容跑
+          ( cd /tmp/main-baseline && python3 "$GITHUB_WORKSPACE/scripts/check-links.py" --json > /tmp/main-report.json ) || echo '{"summary":{"dangling_count":0,"total_wikilinks":0,"health_pct":100}}' > /tmp/main-report.json
+          git worktree remove /tmp/main-baseline --force || true
           MAIN_DANGLING=$(python3 -c "import json; print(json.load(open('/tmp/main-report.json'))['summary']['dangling_count'])")
           echo "main_dangling=$MAIN_DANGLING" >> $GITHUB_OUTPUT
-          git stash pop || true
```

worktree 优势：
- 不污染 PR 工作区（stash + 反复 checkout 有风险）
- 错误隔离更干净
- `--force` remove 兜底

注意：`actions/checkout@v4` 默认 `fetch-depth: 0`（本 workflow 已开），worktree 可用。

## 4. 验证

本地小验证（marx review 后由 Claude Code 执行）：

```bash
# Patch 1 验证
python3 -W error::SyntaxWarning scripts/check-links.py --json > /dev/null && echo "no SyntaxWarning"

# Patch 2 验证(造一个文件)
echo '[[不存在的笔记]] <!-- placeholder: 计划下周建 -->' >> /tmp/test.md
# (在 vault 里临时建一个测试笔记,跑后查 exempted 数组里有 inline_placeholder_comment)
```

## 5. 影响范围 + 回滚

| 维度 | 评估 |
|---|---|
| Patch 1 | 纯 docstring 改 raw，零行为变化 |
| Patch 2 | 行为新增（exempted 多一种 reason），不影响现有 dangling 判断 |
| Patch 3 | CI 行为变更（更稳健），不影响判定结果 |
| 回滚 | `git revert <commit>`；worktree 改回 stash 是一行 |

## 6. 待 marx 拍板

| Q | 选项 |
|---|---|
| Q1 | inline placeholder 豁免：(a) 方案 A 实现 / (b) 方案 B 删承诺 |
| Q2 | 是否同 PR 把 LINKS 文档同步更新（与 B2 合并）？还是 B5/B2 分两个 commit 同一个 PR |
| Q3 | workflow 是否同时切到 strict 模式（与 B2 §7 Q3 联动）？本 patch 仅修稳定性，不改门槛 |

## 7. 执行触发语

> "执行 B5"

独立 commit：

```
fix(check-links): raw docstring + inline placeholder exemption + worktree-based CI baseline
```
