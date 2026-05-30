---
tags: [skills, songwriting, draft, proposal, governance]
created: 2026-05-27
author: marx
status: 起草中-待 marx 执行
related: "[[songwriting-skills-shortlist]]"
placeholder_links: true
---

# 接入 `music-composition` skill — 执行提案(方案 A)

> 上一步:[[songwriting-skills-shortlist]] 选定方案 A
> 本文档作用:AI 起草接入步骤 + 给精确 diff;**最终由 marx 执行 Move file + git commit**
> 治理边界:本文档**不写入** `.claude/skills/`,只在 Drafts 起草

---

## 一、二次扫描结果(已完成,通过)

| 检查项 | 结果 |
|---|---|
| **跨平台基线(§5.x)** | ✅ 通过。`scripts/music_theory_sanity_check.py` 618 行,只依赖 `os / re / sys / pathlib` stdlib,无 `subprocess` / `sips` / `pbcopy` / `osascript` 等 mac-only 命令,无硬编码路径 |
| **License** | ✅ 文档 CC BY 4.0(允许商用 + 二改)+ 脚本 MIT。比一般 skill 还干净 |
| **依赖外部服务** | ✅ 无。不绑 Suno、不绑 SuperCollider、不绑 MCP server |
| **upstream 活跃度** | ✅ 48 star,最后 push `2026-04-28`,v1.0 正式版 |
| **仓库大小** | ⚠️ 1036 KB(~1MB)。比现有任何 skill 都大,但完全在可接受范围 |
| **Skill 形态** | ✅ 标准 `SKILL.md`(13.5K)+ `references/`(子目录 20+ 个)+ `assets/`(16 个 cheatsheet)+ `scripts/`(1 个 maintainer 工具)→ Claude Code 触发后按需读取 references,符合官方 skill 规范 |

---

## 二、推荐接入策略:**精简快照**(非 git subtree)

### 为什么不用 git subtree
- 团队 vault 不需要跟踪上游全部历史
- subtree 改起来重,后续手动 pull 上游更新反而更直接
- 上游含较多 maintainer-only 文件(release notes / validation reports / Korean README),不希望污染本 vault

### 推荐:**快照导入 + 留 upstream 指针**
1. clone 上游到临时目录
2. **只搬运运行时必要文件**(skill 触发后真正用到的)
3. **丢弃 maintainer-only 文件**(贡献者才看的)
4. 加一个 `UPSTREAM.md`,记录上游 commit hash,后续要更新时人工 diff

### 文件取舍清单

| 文件 / 目录 | 大小 | 取舍 | 理由 |
|---|---|---|---|
| `SKILL.md` | 13.5K | ✅ **保留** | skill 核心,Claude Code 加载入口 |
| `references/` | ~300K | ✅ **保留** | SKILL.md 明确按需引用 |
| `assets/` | ~? | ✅ **保留** | SKILL.md 中"快速查表"路径 |
| `scripts/music_theory_sanity_check.py` | 25K | ✅ **保留** | 跨平台合规,且体积小 |
| `README.md` | 13K | ✅ **保留** | 用户文档,便于队友理解 |
| `LICENSE.md` | 3.4K | ✅ **必留** | CC BY 4.0 要求署名,license 文件不能丢 |
| `KNOWN-LIMITATIONS.md` | 6K | ✅ **保留** | 使用前应知 |
| `MAINTENANCE.md` | 25K | ❌ **丢** | 仅 fork 维护者用 |
| `RELEASE-NOTES-RC1.md` / `RELEASE-NOTES-v1.0.md` | 7K | ❌ **丢** | 上游版本史,不影响运行 |
| `RC1-v1.0-decision-memo-2026-04-27.md` | 4K | ❌ **丢** | 上游决策备忘 |
| `RELEASE-ROADMAP.md` | 10K | ❌ **丢** | 上游路线图 |
| `VALIDATION-RC1.md` / `VALIDATION-v1.0.md` | 7K | ❌ **丢** | 上游验证报告 |
| `README.ko.md` | 14K | ❌ **丢** | 韩语版,团队无人需要 |
| `.gitignore` | 0.3K | ❌ **丢** | 上游仓库级,vault 已有自己的 |
| `benchmarks/` | ? | ❌ **丢** | maintainer 基准测试 |
| **新增 `UPSTREAM.md`** | — | ➕ **新建** | 记录上游 commit + 取舍说明 |

**预期最终体积**:约 350~400KB(从 1036KB 瘦身约 60%)。

---

## 三、给 marx 的精确执行步骤

> 全部命令在 vault 根目录执行(`/Users/marx13738460375/Documents/Obsidian Vault`)。
> ⚠️ 这是治理类改动,marx 亲自执行。AI 不代跑。

### 步骤 1 — clone 到临时目录,锁定 commit

```bash
TMPDIR=$(mktemp -d)
git clone --depth 1 https://github.com/SJY051/music-composition.git "$TMPDIR/music-composition"
cd "$TMPDIR/music-composition" && UPSTREAM_SHA=$(git rev-parse HEAD) && cd -
echo "Upstream commit: $UPSTREAM_SHA"
```

### 步骤 2 — 在 Drafts 区先组装(不直接进 `.claude/skills/`)

> 按 CLAUDE.md §2.2,先在自由区组装,再人工 Move。

```bash
STAGE="20_Members/marx/Drafts/_staging-music-composition"
mkdir -p "$STAGE"
# 保留项
cp "$TMPDIR/music-composition/SKILL.md"            "$STAGE/"
cp "$TMPDIR/music-composition/README.md"           "$STAGE/"
cp "$TMPDIR/music-composition/LICENSE.md"          "$STAGE/"
cp "$TMPDIR/music-composition/KNOWN-LIMITATIONS.md" "$STAGE/"
cp -R "$TMPDIR/music-composition/references"       "$STAGE/"
cp -R "$TMPDIR/music-composition/assets"           "$STAGE/"
cp -R "$TMPDIR/music-composition/scripts"          "$STAGE/"
# 不复制 MAINTENANCE.md / RELEASE-* / VALIDATION-* / README.ko.md / RC1-* / RELEASE-ROADMAP.md / benchmarks/ / .gitignore
```

### 步骤 3 — 写 UPSTREAM.md(本提案预先写好,见附录 A,直接复制)

```bash
# 把附录 A 的内容写入
$EDITOR "$STAGE/UPSTREAM.md"
```

### 步骤 4 — marx 人工 review(关键)

肉眼快速过一遍 staging 目录,确认:
- [ ] 没有可执行二进制
- [ ] 没有 `.env` / 凭据类文件
- [ ] LICENSE.md 还在
- [ ] SKILL.md 顶部 frontmatter 完整(`name: music-composition` + `description:`)

```bash
ls -la "$STAGE"
head -5 "$STAGE/SKILL.md"
du -sh "$STAGE"   # 应该在 350~400KB
```

### 步骤 5 — Move 到 `.claude/skills/`

**用 Obsidian Move file 或 mv,二者等价(整个文件夹层级,不破坏 backlink)**:

```bash
mv "$STAGE" ".claude/skills/music-composition"
```

### 步骤 6 — 更新 `.claude/skills/README.md`(diff 见下节)

### 步骤 7 — 验证 + 提交

```bash
# 验证 SKILL.md 能被 Claude Code 识别
ls .claude/skills/music-composition/SKILL.md && head -3 .claude/skills/music-composition/SKILL.md

git add .claude/skills/music-composition/ .claude/skills/README.md
git status
# review staged 内容后:
git commit -m "feat(skills): add music-composition skill (CC BY 4.0 + MIT)

Imported snapshot from github.com/SJY051/music-composition @ $UPSTREAM_SHA.
Covers harmony / melody / counterpoint / form / orchestration / 24+ genres.
Stripped maintainer-only files (release notes, validation, ko README).
Cross-platform compliant (Python stdlib only).
"
```

### 步骤 8 — 清理

```bash
rm -rf "$TMPDIR"
```

---

## 四、`.claude/skills/README.md` 更新 diff(精确到字符)

在 marx 批次表格的最后一行(`transmodal-workstation` 那行下面)**新增一行**:

```diff
 | `transmodal-workstation` | marx 自写(2026-05-27 新增) | MIT | "搭一个我自己的工作台" / "本机 dashboard" / "网页版 claudian" / "浏览器里跑 claude code" | 132K | ✅ bash `setup.sh` 一键部署 + 完整 Next.js 源码(~3K LOC) |
+| `music-composition` | 引入 `SJY051/music-composition` v1.0(2026-05-27 接入) | CC BY 4.0 + 脚本 MIT | "写歌" / "作曲" / "和弦进行" / "chord progression" / "songwriting" / "音乐理论" / "harmony" / "melody" | ~380K | ✅ Python stdlib `music_theory_sanity_check.py`(maintainer 用,可选) |
```

并在该表格上方说明区(`### marx 批次` 标题下、表头之前)**追加一行注释**:

```diff
 ### marx 批次（首次共享 2026-05-26）
+
+> 2026-05-27 新增 `music-composition`:引入自 [SJY051/music-composition](https://github.com/SJY051/music-composition) v1.0,CC BY 4.0 文档 + MIT 脚本,无外部依赖。覆盖作曲/和声/旋律/对位/编曲/24+ genre。中文歌词方向暂未接(候选 `jay-chou-skill` 因 CC BY-NC-SA 商用受限,留观察)。详见 [[songwriting-skill-integration-proposal]]。
```

---

## 五、署名义务(CC BY 4.0 强制)

CC BY 4.0 要求**任何使用必须注明出处**。落地动作:

1. ✅ 保留原 LICENSE.md(已在步骤 2)
2. ✅ 在 `.claude/skills/README.md` 表格内"来源"列写明上游(已在步骤 4)
3. ✅ 在 `UPSTREAM.md` 写明 commit hash 和 attribution 文本(附录 A)
4. 若团队后续把 skill 产出物对外发布(歌曲、文章、视频),建议在元数据里加一行:
   > Composition guidance based on "Music Composition Agent Skill v1.0" by SJY051 and contributors, licensed under CC BY 4.0.

---

## 六、已知风险 / 未解决项

1. **未实测触发**:本接入只做了静态扫描 + 文件搬运。第一次 Claude Code 加载时,如果 SKILL.md 的 `description` 在本 vault 触发关键词上和现有 skill 冲突(比如和 `pm-gantt-chart` 的"项目"二字之类),可能误触发。**对策**:接入后,marx 自己跑一次 `/skill list` 或在新会话里说"写一段 C 大调的悲伤和弦进行",看是否正常触发 `music-composition`。
2. **`description` 偏英文**:SKILL.md 的触发文案以英文为主。中文触发词依赖 description 里能覆盖到的程度。如果团队主要用中文提问,后续可能要 fork 后改 description 加中文触发词(届时单独走治理类提案)。
3. **没接中文歌词层**:方案 A 仅接作曲底座,中文歌词需求需要队友人工写或走 Claudian 内置能力。后续如要接 `jay-chou-skill`,要先解决 CC BY-NC-SA 商用问题。

---

## 七、回滚方案

如果接入后发现问题:

```bash
git revert <commit-sha-from-step-7>
# 或
rm -rf .claude/skills/music-composition
# 同时撤销 .claude/skills/README.md 的 diff
git add -A && git commit -m "revert: remove music-composition skill"
```

无副作用 — skill 是孤立的,不依赖也不被其他 skill 依赖。

---

## 附录 A — `UPSTREAM.md` 内容(直接复制到 `$STAGE/UPSTREAM.md`)

```markdown
# Upstream Tracking — music-composition

This skill is a **snapshot import** from upstream, not a git subtree.

## Source

- **Upstream repo**: https://github.com/SJY051/music-composition
- **Imported at commit**: `<UPSTREAM_SHA>`  <!-- 步骤 1 里那个 echo 出来的 hash -->
- **Imported on**: 2026-05-27
- **Imported by**: marx (Obsidian Vault `00_Team` shared skills batch)

## Attribution (CC BY 4.0 requirement)

Based on "Music Composition Agent Skill v1.0" by SJY051 and contributors,
licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

## What was kept

- `SKILL.md`, `README.md`, `LICENSE.md`, `KNOWN-LIMITATIONS.md`
- `references/` (full directory)
- `assets/` (full directory)
- `scripts/music_theory_sanity_check.py` (cross-platform Python stdlib only)

## What was dropped (maintainer-only, not needed at runtime)

- `MAINTENANCE.md`, `RELEASE-NOTES-*.md`, `VALIDATION-*.md`,
  `RELEASE-ROADMAP.md`, `RC1-*-decision-memo-*.md`
- `README.ko.md` (Korean version, team has no Korean speakers)
- `benchmarks/` (maintainer-only)
- `.gitignore` (repo-level, not needed inside vault)

## Updating from upstream

This is a one-time snapshot. To pull upstream updates later:

1. `git clone --depth 1 https://github.com/SJY051/music-composition.git /tmp/mc-new`
2. `diff -r .claude/skills/music-composition/ /tmp/mc-new/ | less`
3. Manually merge relevant changes (skip the dropped files above)
4. Update the `Imported at commit` line above to the new SHA
5. Commit with a message like `chore(skills): sync music-composition to upstream <new-sha>`
```

---

## 八、marx 的下一步

- [ ] **review 本提案**(尤其文件取舍清单 + README diff)
- [ ] 决定是否调整取舍(比如要不要保留 `README.ko.md`)
- [ ] 执行**步骤 1-8**(全部命令在本文档里,可直接复制)
- [ ] 接入后跑一次触发测试,确认 skill 能被识别
- [ ] git push,通知队友 pull
