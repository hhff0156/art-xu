---
type: lessons
date: 2026-05-22
tags:
  - vault治理
  - lessons
  - wikilink
  - 死链
  - obsidian
status: active
related:
  - "[[团队-Obsidian-Git-接入SOP]]"
  - "[[Obsidian-Pipeline-Methodology]]"
updated: 2026-05-22
---

# Vault 治理 · 教训库(L-VLT-xxx)

> 文档类型:**长期教训记录** · 防止同类错误再发生
> 创建:@marx + @claude · 2026-05-22
> 触发事件:Inbox 87 个失效 wikilink 修复批次

---

## 0. 用法

每条教训以 `L-VLT-xxx` 编号,记录:
- **问题**:具体踩了什么坑
- **根因**:为什么会发生
- **治理动作**:防再发的具体规则 / 代码 / 工具改进

在新 Claudian 会话开始时,可以把本文件作为 `<persistentExternalContextPaths>` 之一,让 AI 在每次操作前自动避免这些坑。

---

## L-VLT-001 · 点击死 wikilink 会在 vault 根创空文件

### 问题

Obsidian 在 wikilink 解析不到目标时,**点击就在 vault 根目录自动建立 0 字节空文件**作为占位。

**踩坑实例**(2026-05-22):用户点 `[[概念_T_shape]]`,Obsidian 在 vault 根建了 `概念_T_shape.md`(0 字节)。删了之后再点又建。

### 根因

`.obsidian/app.json` 没显式设置 `newFileLocation`,默认值是 `"vault root"` —— 死链点击行为继承这个默认。

### 治理动作

1. **不要手动点死链** — 死链应该先通过 Claudian 修复(建 stub 或去链)再点
2. **建议**(待用户授权):修改 `.obsidian/app.json` 加上:
   ```json
   {
     "newFileLocation": "folder",
     "newFileFolderPath": "9-Inbox"
   }
   ```
   这样未来误点死链至少落在 9-Inbox(看得到、能清理),不再污染根目录
3. **每次大批量改动后**:跑死链扫描脚本(见 §附录 A)

---

## L-VLT-002 · Digest pipeline 引用规范要先于内容产出锁定

### 问题

`follow-builders` skill 输出的 Digest item 引用了大量 `[[人物_X]]` / `[[公司_X]]` / `[[产品_X]]` 等 entity wikilink,但 entity 本身**还没建** —— 直接产生 53 个死链。

### 根因

Digest pipeline 假设 entity 页"应该存在"或"以后会有",但**没有同步建 stub** 的步骤。

### 治理动作

1. 升级 `~/.claude/skills/follow-builders/scripts/deliver-obsidian.cjs`,投递时:
   - 解析 frontmatter 的 `people / companies / products / models / concepts` 字段
   - 对每个目标 entity,如果 `LLMWiki-Release-v1.0/wiki/entities/<name>.md` 不存在 → **自动建最简 stub**(只放 YAML + 一句话 `summary: 待补充`)
   - 这样 Digest 投递完成后,vault 里所有 wikilink 立刻可解析,不再"先产出后建"
2. stub 模板见 `LLMWiki-Release-v1.0/wiki/entities/人物_Sam_Altman.md`(2026-05-22 修复批次产出)

---

## L-VLT-003 · 设计阶段命名直接 `[[]]` 会立刻死链

### 问题

接力卡 / followup 文档里描述"将来要建的文件",经常写成 `[[Mnemosyne银河遗纪-IP/README|Mnemosyne README]]` / `[[平台-档-2026-5DIM 五维评估|平台-档-2026-5DIM]]` / `[[L-002]]` —— **写的那一刻就成死链**,Obsidian 反链面板红点。

### 根因

写文档的人(@claude 也犯过)把 `[[]]` 当成"标记"用,而 `[[]]` 在 Obsidian 里是**有副作用的解析操作**。

### 治理动作

**约定**:文档里指代"尚未建的目标文件"时,**不能用 `[[]]`**。

| 场景 | 错误写法 | 正确写法 |
|---|---|---|
| 将来要建的文件 | `[[Mnemosyne银河遗纪-IP/README|Mnemosyne README]]` | `**Mnemosyne README**` *(待建)* |
| 模板里的占位符 | `[[文件名]]` | `` `[[文件名]]` ``(inline code) | <!-- placeholder: 本行为反例 + 正确写法对照,wikilink 字面量是有意保留 -->
| 标准里的变量名 | `[[X]]` | `` `[[X]]` `` |
| 设计阶段编号 | `[[L-002]]` | `**L-002**` *(待建)* |

**只在确认目标文件存在或已计划立即创建时**,才使用 `[[]]`。

---

## L-VLT-004 · Obsidian wikilink 大小写敏感

### 问题

`[[人物_Swyx]]` 与 `[[人物_Swyx]]` 是**两个不同的 wikilink**,Obsidian 不会自动合并。

**踩坑实例**:2026-05-21 的 Digest 写 `[[人物_Swyx]]`(小写),2026-05-22 的 Digest 改成了 `[[人物_Swyx]]`(大写),结果两个都是死链。

### 根因

LLM 在自动生成 wikilink 时大小写不一致,加上 `follow-builders` 没有命名规范字典。

### 治理动作

1. **建立 vault 命名字典**:`LLMWiki-Release-v1.0/wiki/_naming-dict.md`(待建,作为 follow-up)
   - 列所有已建 entity 的"正名"
   - LLM 在生成新 wikilink 前先查这个字典
2. 投递脚本(L-VLT-002 同步处理)在建 stub 时同时**更新字典**
3. 命名规范(收录在 `LLMWiki-Release-v1.0/wiki/TheSchema.md`):
   - 人名:`人物_FirstName_LastName`(首字母大写,下划线分隔)
   - 公司:`公司_Name_With_Underscores`
   - 产品:`产品_Name_With_Underscores`
   - 模型:`模型_Name_Major.Minor`(版本号用点)
   - 概念:`概念_Concept_Name`

---

## L-VLT-005 · 路径式 wikilink 无意义但不会报错

### 问题

写 `[[2-领域 Areas/AI 工作流治理/Lore Master 岗位手册]]` 或 `[[Mnemosyne-银河遗纪/README]]` —— Obsidian wikilink **是 filename-based 的**,带路径只会让目标变成"匹配整个字符串的笔记名",几乎肯定是死链。

### 根因

写文档时受 Markdown 链接 `[xx](path)` 习惯影响,误以为 wikilink 也能带路径。

### 治理动作

1. **wikilink 只用 filename**:`[[Lore Master 岗位手册]]` 而非带路径
2. 当 vault 内有同名文件冲突时,在 wikilink 前加**最少量**路径:`[[AI 工作流治理/Lore Master 岗位手册]]`
3. 用 Markdown 链接的场景(需要精确路径):`[Lore Master 岗位手册](2-领域 Areas/AI 工作流治理/Lore Master 岗位手册.md)`

---

## L-VLT-006 · 同步副本会引入"反链漂移"

### 问题

同一份 methodology doc 同时存在于 `3-资源 Resources/` 和 `4-归档 Archives/方法论/`(不同 inode),修改其中一份后另一份不会同步更新。

### 根因

历史复制操作没追踪 → 两份独立演化。

### 治理动作

1. **不要做物理复制**:用 `[[]]` 引用 + 反链已经构成"逻辑双向连接",物理双份反而是负担
2. **如果非要保留归档快照**:加 YAML `status: archived-snapshot` + `mirror_of: "[[<active path>]]"`,从机器可读层面标注关系
3. 已发现的双份建议合并(留 active 删 archive),2026-05-22 已处理 `Obsidian-Pipeline-Methodology.md` 一例

---

## L-VLT-007 · "Inline code 包裹"是死链的标准转义

### 问题

文档里展示"wikilink 语法长什么样"时,直接写 `[[X]]` 会被 Obsidian 解析。

### 根因

Markdown 标准里反斜杠转义不完全适用于 Obsidian,inline code 是更稳的方案。

### 治理动作

**展示 wikilink 字面量**:用 `` `[[X]]` ``(反引号包裹) → 显示成代码,不被解析。

例:`` `[[文件名]]` `` 渲染后:`[[文件名]]`(代码字面量,无副作用)。 <!-- placeholder: 本行展示 wikilink 字面量示例,有意保留 -->

---

## 附录 A · 死链扫描脚本

收工 / 大改动后跑一次:

```python
# 保存为 ~/scripts/scan-dead-links.py
import os, re, sys
from collections import defaultdict

VAULT = sys.argv[1] if len(sys.argv) > 1 else "."
SCOPES = ["Inbox", "9-Inbox"]  # 想扩范围就加进来

os.chdir(VAULT)
files = []
for s in SCOPES:
    for r,d,fs in os.walk(s):
        files += [os.path.join(r,f) for f in fs if f.endswith(".md")]

link_re = re.compile(r"\[\[([^\]|#]+?)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")
all_links = defaultdict(list)
for f in files:
    c = open(f, encoding="utf-8").read()
    c = re.sub(r"`[^`\n]*`", "", c)
    c = re.sub(r"```[\s\S]*?```", "", c)
    for m in link_re.finditer(c):
        all_links[m.group(1).strip()].append(f)

names = set()
for r,d,fs in os.walk("."):
    if any(s in r for s in [".obsidian",".claude",".claudian",".git"]): continue
    for f in fs:
        if f.endswith(".md"): names.add(f[:-3])

dead = {t:refs for t,refs in all_links.items() if t not in names}
print(f"扫描 {len(files)} 文件 / {len(all_links)} target / {len(dead)} 死链")
for t in sorted(dead.keys()):
    print(f"❌ [[{t}]] ({len(dead[t])} refs)")
    for r in dead[t][:2]:
        print(f"   ← {r}")
```

用法:
```bash
python3 ~/scripts/scan-dead-links.py "/Users/marx13738460375/Documents/Obsidian Vault"
```

---

## 附录 B · 2026-05-22 修复批次成果

| 阶段 | 动作 | 数量 |
|---|---|---|
| **Pass A** | 批量建 entity / concept stub | 55 个(53 + 后补 2) |
| **Pass B** | 改 2026-05-20 老格式 wikilink → 新前缀 | 39 处替换 |
| **Pass C-1** | 大小写统一(`Swyx` 不是 `swyx`) | 6 处替换 |
| **Pass C-2** | 9-Inbox 设计阶段 / 占位符死链处理 | 25 处替换 |
| **总计** | 死链从 87 → 0 | 100% 修复 |

---

## Changelog

- v1.0 · 2026-05-22 · 创建 · Inbox 死链修复批次后产出

---

## 相关笔记
- 上游:[[团队-Obsidian-Git-接入SOP]] · 接入手册一并需要遵循的治理规则
- 同级:(待补 vault 治理其他文档)
- 下游/衍生:(暂无)
- 引用术语:(无 IP 专属术语)

---

## 附录 C · 2026-05-24 链接治理产物索引

> [!info] 本次治理建的 stub 文件
> 链接治理 F 系列任务中,为消除"内容真断链"建立了以下 stub。这些文件原本来自 inline code / yaml 示例中的 wikilink(L-VLT-007 所述的 false positive),为追求"零断链"主动建实页 — 如不再需要可移入归档。

### F3/F4 阶段创建的 stub(2026-05-24)

**Wiki 实体类:**
- [[公司_Notion]]

**Lore Master 概念类:**
- [[回响会]]
- [[反链档案]]
- [[_canon-IDB]]
- [[_canon-MNM]]

**IDB canon 类:**
- [[共享角色档案]]

**Mnemosyne 类:**
- [[Mnemosyne 通用鱼骨图-长篇]]
- [[Mnemosyne 副轨晋升 gate]]

**LLMWiki 概念类(共 22 个,见 [[LLM学习路线]] 的 ⏳ 列表实化):**
- [[Anthropic Best Practices]] · [[概念_环境变量管理]] · [[概念_how-claude-code-works]]
- 其余 22 个见 [[3-资源 Resources/LLMWiki/README|LLMWiki]] 索引

**方法论 / 课程 / 规范类:**
- [[平台-档-2026-5DIM 五维评估]]
- [[第二课：大模型与生成式 AI 原理]]
- [[知识资产分层 L0-L3]]

**日记类(已删除):**
- `[[2026-05-23]]` · L-038 决议日索引(已删除)
