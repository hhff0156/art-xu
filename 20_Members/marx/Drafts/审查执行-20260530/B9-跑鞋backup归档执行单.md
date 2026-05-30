---
type: governance-migration-plan
batch: Batch-4
target_action: 归档 1-项目 Projects/IDB/跑鞋/_v*_backup 至 4-归档 Archives/
created: 2026-05-30
status: draft-for-marx-review
placeholder_links: true
---

# B9 · 跑鞋 `_v*_backup` 归档执行单

> marx 决议 8：决定归档；执行前必须先查反链/嵌入/Canvas 引用。本文是执行前的反链审计 + 精确动作清单。**未执行**。

## 0. 4 个 backup 目录概览

| 目录 | 文件数 | 大小 | 时期 |
|---|---:|---:|---|
| `_v1.1_backup` | 12 | 284K | 最旧（v1 / v1.1） |
| `_v2.0_backup` | 12 | 196K | v2.0 |
| `_v3.1_backup` | 12 | 204K | v3.1 |
| `_v3.2_backup` | 12 | 212K | v3.2 |
| **合计** | 48 | 896K | |

每个 backup 含 12 份故事文件（与当前 active 12 份一一对应）。

## 1. Phase 0 反链审计

### 1.1 跨目录引用（实测 grep `_v[0-9.]+_backup`）

**真实跨文件引用**（排除 backup 自引、marx Drafts、.claudian sessions、tool 源码）：

| 引用方 | 性质 | 处理 |
|---|---|---|
| `1-项目 Projects/IDB/跑鞋/跑鞋-索引.md` | 索引文件 §六 整段链 `[[_v1.1_backup/...]]` × 12 + `[[_v2.0_backup/...]]` × 12 + `[[_v3.1_backup/...]]` × 12 + `[[_v3.2_backup/...]]` × 12 = **48 处 wikilink** | **必须改写**：归档后路径变 `[[4-归档 Archives/IDB-跑鞋-历史版本-2026-05-30/_v1.1_backup/...]]`；或改写为只保留段落+移除 wikilink，留一行历史说明指向归档目录 |
| `1-项目 Projects/IDB/跑鞋/跑鞋树状图.md` | 文档头描述 "v1（自评 8.9·真实 7.1 退回·归档 _v1.1_backup/）"等 | 文字提及，无 wikilink；改文字 "归档 `_v1.1_backup/`" → "归档 `4-归档 Archives/IDB-跑鞋-历史版本-2026-05-30/_v1.1_backup/`" |
| `00_Team/Guidelines/故事成稿提交 SOP.md:105` | 自检表内提"没有 `_v1.1_backup`、`_v3.2_backup` 这类历史副本残留（如有，移到 `4-归档 Archives/{IP}-旧打包副本-{YYYY-MM}/`）" | **不动**：这是规则示例文字，跟具体 backup 无引用关系；甚至执行后这条规则就是被严格落实的例证 |
| `.claude/skills/poster-studio-web/source/lib/vault.ts` + `20_Members/marx/Drafts/poster-studio-双件套.../source/lib/vault.ts` | 代码内是 regex pattern `_v\d` 不是具体引用 | 不动 |
| `.claudian/sessions/*.meta.json` | 会话元数据 | 不动（自动生成） |

### 1.2 Obsidian Canvas / Bases 引用

```bash
grep -l "_v1.1_backup\|_v2.0_backup\|_v3.1_backup\|_v3.2_backup" \
  $(find . -name "*.canvas" -o -name "*.base") 2>/dev/null
```

预期结果：**无**（vault 内 .canvas/.base 数量极少，主要在 marx/Drafts）。marx review 后由 Claude Code 复跑确认。

### 1.3 嵌入 `![[...]]`

48 处 wikilink 全是 `[[_v1.1_backup/xxx|xxx]]` 普通链接形式，**无嵌入** `![[...]]`（已扫 跑鞋-索引.md §六 内容确认）。

## 2. 归档动作清单

### 步骤 A · 目标目录命名

按 marx 决议+00_Team SOP 示例口径：

```
4-归档 Archives/IDB-跑鞋-历史版本-2026-05-30/
├── _v1.1_backup/   (12 文件)
├── _v2.0_backup/   (12 文件)
├── _v3.1_backup/   (12 文件)
└── _v3.2_backup/   (12 文件)
```

命名理由：与 SOP §4.1 "`4-归档 Archives/{IP}-旧打包副本-{YYYY-MM}/`"基本一致；用"历史版本"代替"旧打包副本"更贴跑鞋实际语义（不是打包，是定稿迭代）。

> ⚠️ marx Q：用 "历史版本" / "旧打包副本" / "v1-v3历史" 哪个，请定。

### 步骤 B · Move（必须用 Obsidian 的 fileManager API）

> ❌ **严禁** `mv` / `git mv` —— 会断反向链接。
> ✅ **必须** Obsidian 内 Move file，让 Obsidian 自动重写所有 `[[_v1.1_backup/xxx]]` 为 `[[4-归档 Archives/IDB-跑鞋-历史版本-2026-05-30/_v1.1_backup/xxx]]`。

由于 Claude Code 不能直接调 Obsidian fileManager API，**这一步必须 marx 在 Obsidian 内操作**，或借助 obsidian-cli skill：

```
# obsidian-cli 等效操作（Claudian 可调）
mv "1-项目 Projects/IDB/跑鞋/_v1.1_backup" → "4-归档 Archives/IDB-跑鞋-历史版本-2026-05-30/_v1.1_backup"
mv "1-项目 Projects/IDB/跑鞋/_v2.0_backup" → "4-归档 Archives/IDB-跑鞋-历史版本-2026-05-30/_v2.0_backup"
mv "1-项目 Projects/IDB/跑鞋/_v3.1_backup" → "4-归档 Archives/IDB-跑鞋-历史版本-2026-05-30/_v3.1_backup"
mv "1-项目 Projects/IDB/跑鞋/_v3.2_backup" → "4-归档 Archives/IDB-跑鞋-历史版本-2026-05-30/_v3.2_backup"
```

Obsidian "Automatically update internal links" 必须开启（默认开）。

### 步骤 C · 校验反链已被 Obsidian 重写

```bash
# Move 后跑：
grep -rn "_v1.1_backup\|_v2.0_backup\|_v3.1_backup\|_v3.2_backup" \
  "1-项目 Projects/IDB/跑鞋/" --include="*.md"
```

预期：
- ✅ `跑鞋-索引.md §六` 的 48 处 wikilink 全部已被 Obsidian 重写为新路径
- ✅ `跑鞋树状图.md` 文档头描述中的"归档 `_v1.1_backup/`"等文字提及**不会自动改**（不是 wikilink）→ 由 Claude Code 文本替换

### 步骤 D · 跑鞋索引 §六 改写为简化指针

48 行长清单 → 一段说明 + 一条指针：

```diff
--- a/1-项目 Projects/IDB/跑鞋/跑鞋-索引.md
+++ b/1-项目 Projects/IDB/跑鞋/跑鞋-索引.md
@@ -53,113 +53,11 @@

-## 六、历史版本快照(待 dedup / 归档)
-
-> [!warning] 待人工决定
-> 跑鞋目录下有 4 个 `_vX.X_backup/` 子目录共 48 个历史版本文件。已显式列出救入图谱,**建议**整体迁入 `4-归档 Archives/IDB-跑鞋-历史版本/` 后从本节移除。
-
-### _v1.1_backup/
-(12 行 wikilink ...)
-### _v2.0_backup/
-(12 行 wikilink ...)
-### _v3.1_backup/
-(12 行 wikilink ...)
-### _v3.2_backup/
-(12 行 wikilink ...)
+## 六、历史版本归档
+
+v1 ~ v3.2 的 4 个迭代版本(共 48 份历史快照)已于 2026-05-30 整体迁入归档:
+
+`4-归档 Archives/IDB-跑鞋-历史版本-2026-05-30/`
+
+- `_v1.1_backup/` — v1 / v1.1 历史版本(自评 8.9 → 真实 7.1 退回)
+- `_v2.0_backup/` — v2.0(真实 7.7 退回)
+- `_v3.1_backup/` — v3.1
+- `_v3.2_backup/` — v3.2
+
+当前定稿:v4.0(2026-05-17,见上述各文件)。详见 [[跑鞋树状图]] 的"重启说明"段。
```

### 步骤 E · 跑鞋树状图文档头描述微调

```diff
--- a/1-项目 Projects/IDB/跑鞋/跑鞋树状图.md
+++ b/1-项目 Projects/IDB/跑鞋/跑鞋树状图.md
@@ -30,9 +30,9 @@
 > 废止文档:
-> · v1(自评 8.9·真实 7.1 退回·归档 _v1.1_backup/)
-> · v1.1(GPS 圆 fatal logic bug · 严苛 6.4 退回·归档 _v1.1_backup/)
-> · v2.0(真实 7.7 退回·归档 _v2.0_backup/ · 用户明确触发"继续重头开始"启动 v4.0)
+> · v1(自评 8.9·真实 7.1 退回·归档 4-归档 Archives/IDB-跑鞋-历史版本-2026-05-30/_v1.1_backup/)
+> · v1.1(GPS 圆 fatal logic bug · 严苛 6.4 退回·归档 4-归档 Archives/IDB-跑鞋-历史版本-2026-05-30/_v1.1_backup/)
+> · v2.0(真实 7.7 退回·归档 4-归档 Archives/IDB-跑鞋-历史版本-2026-05-30/_v2.0_backup/ · 用户明确触发"继续重头开始"启动 v4.0)
```

### 步骤 F · IDB §3.3 标记跑鞋已归档（可选）

`_admin/README-IDB.md §3.3 已完成故事索引` 跑鞋行可在备注追加"`_v*_backup/` 已归档 2026-05-30"。

## 3. 影响范围 + 回滚

| 维度 | 评估 |
|---|---|
| 反链 | Obsidian 内 Move file 自动改写 48 处 wikilink；执行后 Claude Code 跑 grep 复核 |
| Canvas / Bases | 预期无引用，执行前 grep 复核 |
| link checker | 归档区不参与 dangling 扫描（已在 SCAN_SKIP_DIRS）；不会增加 dangling 计数 |
| 故事产出 | 不影响 active v4.0 12 份产物 |
| 回滚 | (a) Obsidian 反向 Move file 回 `1-项目 Projects/IDB/跑鞋/` / (b) git revert 文档改动 |

## 4. 待 marx 拍板

| Q | 选项 | 推荐 |
|---|---|---|
| Q1 | 归档目录命名："历史版本" / "旧打包副本" / "v1-v3历史" / 其他 | "历史版本-2026-05-30" |
| Q2 | Move 由 marx 在 Obsidian 内操作 / 由 obsidian-cli skill 代操作 | obsidian-cli（如已装），更可重复 |
| Q3 | 步骤 D 跑鞋索引 §六 改写：(a) 按本草稿简化为指针 / (b) 完全删除 §六 / (c) 保留完整列表但路径改新归档 | (a) |
| Q4 | 是否本 batch 同时处理 IDB §3.3 备注（步骤 F）/ 推迟单独处理 | 同 batch |

## 5. 执行触发语

> "执行 B9-审计"（前置 grep 复核，再次确认无遗漏反链）
> "执行 B9-Move"（执行 4 个目录 Move file）
> "执行 B9-改写"（步骤 D + E + F 文档改动）

独立 commit：

```
chore(idb): archive 跑鞋 _v*_backup directories to 4-归档 Archives/
docs(idb): update 跑鞋 index and tree to point at archived versions
```
