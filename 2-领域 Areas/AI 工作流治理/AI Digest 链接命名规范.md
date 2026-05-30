---
文档类型: 流程规范
领域: AI 工作流治理
适用流程: follow-builders skill / AI Builders Digest 生成
版本: v1.1
状态: 活跃
创建: 2026-05-23
最后更新: 2026-05-23
maintainer: ["@marx", "@claude"]
tags:
  - 规范
  - AI-Digest
  - wikilink
  - 链接治理
placeholder_links: true
---

# AI Digest 链接命名规范

> [!info] 目的
> 防止 `follow-builders` skill 自动生成的 AI Builders Digest 出现 **失效链接**(包含两种形态:dangling wikilink 与 0 字节空壳),提升 Obsidian 内部反链 / 双链图谱的连通质量。

---

## 1. 背景:为什么需要这份规范

`follow-builders` skill 会在 `Inbox/AI Digest/` 下生成日度 digest,文中大量使用 `[[实体名]]` 风格的 wikilink,指向 `LLMWiki-Release-v1.0/wiki/{entities,concepts}/` 下的条目。

**历史事件**:

| 日期 | 事件 | 失效数 | 处理 |
|---|---|---|---|
| 2026-05-22 | (死链修复批次) | n | 给若干模型 / 实体补 stub |
| 2026-05-23 | `2026-05-23 AI Builders Digest` 系统盘查 | **21 处** | A 类 5 处改写 + B 类 1 处补 stub + C 类 18 处暂留 dangling |
| 2026-05-23(同日) | 0 字节空壳事件(`./概念_RL.md`、`./产品_ChatGPT.md`) | **2 处** | 迁移到 wiki/{concepts,entities}/ 标准目录 + 填充 stub + 删根目录空壳 |

**根因(2026-05-23 系统盘查)**:

1. **大小写不一致**:生成器写 `swyx`,wiki 文件名是 `Swyx`(Obsidian wikilink **大小写敏感**)。
2. **前缀分类错误**:生成器按"直觉"写 `公司_Notion`,wiki 实际归类为 `产品_Notion`。
3. **wiki 收录滞后**:生成器为新人 / 新公司 / 新概念写 wikilink,但 wiki 尚未建条目。
4. **模型版本超前**:博客原文写 `Claude Sonnet 4.6`,wiki 此前只到 4.5 / 4.7。

**根因(2026-05-23 同日 0 字节空壳事件)**:

5. **0 字节空壳**:`./概念_RL.md` 和 `./产品_ChatGPT.md` 是更早某次"建占位"动作中,被创建在 vault **根目录**的 **0 字节空文件**。Obsidian wikilink 解析按文件名走(不依赖路径),所以 `[[概念_RL]]` 跳转成功、显示**正常色**;但跳过去是**一片空白**。这种失效**视觉上完全隐蔽** —— 既不像 dangling 那样显示浅色,也不触发任何 UI 提示,只有真的点进去才能发现。属于"看起来一切正常,实际坏掉"的隐性故障,危害比 dangling 更高。

---

## 2. 命名规则(权威来源:wiki 实际文件名)

### 2.1 前缀约定

| 前缀 | 含义 | 例 |
|---|---|---|
| `人物_` | 个人 | `人物_Sam_Altman`、`人物_Swyx` |
| `公司_` | 公司 / 组织 / 基金 | `公司_Anthropic`、`公司_Y_Combinator` |
| `产品_` | 软件产品 / 工具 / 平台(**含部分 SaaS 公司**) | `产品_Notion`、`产品_Cursor`、`产品_Claude_Code` |
| `模型_` | 具体模型版本 | `模型_Claude_Sonnet_4.6` |
| `概念_` | 抽象概念 / 方法论 | `概念_RL`、`概念_Harness` |

### 2.2 大小写约定

- **英文人名 / 公司名**:严格遵循官方拼写(`Swyx`、`OpenAI`、`Y_Combinator`),**不要全小写**。
- **大写敏感**:`swyx` ≠ `Swyx`,wikilink 会失效。
- **空格 → 下划线**:`Y Combinator` → `Y_Combinator`、`South Park Commons` → `South_Park_Commons`。
- **句点保留**:`Claude Sonnet 4.6` → `模型_Claude_Sonnet_4.6`(版本号保留小数点)。

### 2.3 易混淆条目(已知坑点)

| 直觉写法 ❌ | 正确写法 ✅ | 原因 |
|---|---|---|
| `[[人物_Swyx]]` | `[[人物_Swyx]]` | 官方拼写首字母大写 |
| `[[公司_Notion]]` | `[[产品_Notion]]` | wiki 将 Notion 归为产品 |
| `[[公司_Cursor]]` | 两者都有,区分:`公司_Cursor` 指公司、`产品_Cursor` 指 IDE | 一词二指,按上下文 |

---

## 3. 生成 digest 时的强制核对流程

> [!important] 生成器 / 维护者每次写 wikilink 前必须先核对
> ```bash
> ls "LLMWiki-Release-v1.0/wiki/entities/" "LLMWiki-Release-v1.0/wiki/concepts/"
> ```
> 把目标实体名跟这两个目录的实际文件名 1:1 对照,**不要凭记忆 / 直觉拼写**。

如需快速判断某个名字是否已存在:

```bash
# 在 vault 根目录执行
find . -type f -name "*<关键词>*" -not -path "./.*"
```

---

## 4. 失效链接的处理策略

发现失效链接(dangling 或 0 字节空壳)时,**按以下决策树处理**:

```
跳转目标文件是否存在?
├─ 不存在(dangling · Obsidian 显示浅色)
│   └─ 是否拼写错误(大小写 / 前缀 / 下划线)?
│       ├─ 是 → 改写为正确链接,可加 alias 保留显示名: [[正确名|原文显示]]
│       └─ 否 → 是否值得入 wiki?
│               ├─ 是(出现 ≥ 2 次,或属于核心人 / 公司 / 概念)
│               │   └─ 在 wiki/entities 或 wiki/concepts 下建 stub
│               │       格式参考: LLMWiki-Release-v1.0/wiki/entities/模型_Claude_Sonnet_4.5.md
│               └─ 否(只出现一次的边缘实体)
│                   └─ 暂时保留 dangling,Obsidian 会显示浅色提示,
│                      作为"待补条目"的天然 TODO。不必降级为普通文本。
│
└─ 存在但是 0 字节空壳(显示正常色 · 跳进去空白 · 视觉隐蔽)
    └─ 文件是否在 wiki 标准目录(wiki/{entities,concepts}/)下?
        ├─ 是 → 直接在原文件上填充 stub 内容(参考 §4.1 模板)
        └─ 否(在 vault 根目录或其他非标准位置)
            └─ 1) 在标准目录新建有内容的 stub
               2) 删除原位置空壳
               (Obsidian 按文件名解析 wikilink,反链自动跟随,
                现有引用方文件无需修改)
```

### 4.1 Stub 模板(沿用 LLMWiki 现有惯例)

```yaml
---
type: entity
tags:
  - <类别: 人物|公司|产品|模型|概念>
  - stub
status: stub
created: <YYYY-MM-DD>
sources:
  - "[[<引用此实体的最早 digest>]]"
summary: <一句话概括>
---

# <类别> · <名称>

> [!warning] Stub · 待补充
> 创建于 **<YYYY-MM-DD> 死链修复批次**。本页是占位 stub,等待后续补充。
> **当前已知**:<一两句话>

## 来源

- [[<digest 名>]] · 引用此实体的最早 digest

## 关联

(自动反链,等待 Obsidian 重建索引)
```

### 4.2 失效扫描命令(运维)

**A. 扫 0 字节空壳**(视觉隐蔽,必须定期主动查):

```bash
# 在 vault 根目录执行,排除 .obsidian / .git / .claude 等隐藏目录
find . -name "*.md" -size 0 -not -path "./.*"
```

凡是命中的,都是"看起来能跳但跳进去空白"的隐性故障,按 §4 决策树第二条分支处理。

**B. 扫 dangling link**(用差集找 wiki 未收录但 digest 已引用的条目):

```bash
# 抓出 digest 里所有 wikilink 目标名
grep -rhoE '\[\[[^]|#]+' "Inbox/AI Digest/" --include="*.md" \
  | sed 's/^\[\[//' | sort -u > /tmp/digest_links.txt

# wiki 实际收录的文件名
ls LLMWiki-Release-v1.0/wiki/entities/ LLMWiki-Release-v1.0/wiki/concepts/ \
  | sed 's/\.md$//' | sort -u > /tmp/wiki_files.txt

# 差集 = digest 引用 ∖ wiki 已收录
comm -23 /tmp/digest_links.txt /tmp/wiki_files.txt
```

**建议节奏**:每月底跑一次 A + B,把结果作为 [[Lore Master 岗位手册|Lore Master]] 的 review 输入,或封装成 `/loop monthly` 自动化任务。

---

## 5. 已知 dangling list(2026-05-23 快照)

以下条目在 `2026-05-23 AI Builders Digest` 中被引用但 wiki 尚未收录,**保留 dangling 状态**,等待自然积累:

- 人物:`人物_Yann_Dubois`、`人物_Amjad_Masad`、`人物_Aditya_Agarwal`、`人物_Diana_Hu`、`人物_Anjney_Midha`
- 公司:`公司_Replit`、`公司_South_Park_Commons`、`公司_Dropbox`、`公司_Facebook`、`公司_Stripe`、`公司_Ramp`、`公司_Mercor`、`公司_Figma`
- 产品:`产品_Codex`、`产品_Replit`、`产品_Feishu`
- 概念:`概念_Continual_Learning`、`概念_Agent`

> [!tip] 触发升级条件
> 当任一条目在后续 digest 中**再次出现**,即视为"重复引用",应优先补 stub 入 wiki。

---

## 6. 反向治理:wiki 与 digest 的双向校验

建议在每个月底执行一次:

1. 用 `grep` 扫 `Inbox/AI Digest/*.md` 里所有 wikilink。
2. 与 `LLMWiki-Release-v1.0/wiki/{entities,concepts}/` 下文件名取差集。
3. 出现频次 ≥ 2 的 dangling 条目,批量补 stub。

可作为一个未来的 `/loop` 周月度任务,或 Lore Master 的常驻职责。

---

## 7. Changelog

- **v1.0** · 2026-05-23 · @claude + @marx · 初版 · 复盘 `2026-05-23 AI Builders Digest` 21 处失效链接事件,沉淀命名规则、易错点表、stub 模板、决策树。
- **v1.1** · 2026-05-23 · @claude · 增补「**0 字节空壳**」失效模式 · 触发事件:`./概念_RL.md` 和 `./产品_ChatGPT.md` 在 vault 根目录以 0 字节空壳存在,导致 `[[概念_RL]]` 跳转成功但内容空白(显示正常色、UI 无提示,危害比 dangling 更隐蔽) · 修订:文档目的扩展为"两种失效形态"、§1 历史事件表补录、§1 根因新增第 5 条、§4 标题改为"失效链接的处理策略"、决策树前置"文件是否存在 / 是否 0 字节"双分支、新增 §4.2 失效扫描命令(`find ... -size 0` 一行命令 + dangling 差集脚本 + 月度节奏建议)。

---

## 关联

- [[Lore Master 岗位手册]] · wiki 治理总入口
- [[反链待办工作法]] · 反链 review 流程
- [[_canon-YAML-schema]] · YAML 规范
- LLMWiki:[[3-资源 Resources/LLMWiki/README]] · [[TheSchema]]
