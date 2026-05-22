---
文档编号: 平台-档-2026-LES-DAN
文档类型: 平台层 lessons · PARA / 大重构后 dangling references
版本: v1.0
状态: 活跃 · 提层自 IDB lessons.md L-003 v2 子模式 5
最后更新: 2026-05-21
maintainer: ["@marx"]
ACCESS LEVEL: PLATFORM
aliases: [LES-DAN, PARA-dangling]
---

# 平台-档-2026-LES-DAN · PARA / 大重构后 dangling references

> 文档编号:平台-档-2026-LES-DAN
> 文档类型:平台层 lessons · vault 重构后 dangling references 治理(跨 IP 共享)
> ACCESS LEVEL:PLATFORM

---

## 0. 这份文档是什么

整合 vault 中关于 **PARA / 大重构后旧路径引用仍存活但目标文件已消失** 的 lessons。

源条目(IDB lessons.md):

| 编号 | 描述 | 状态 |
|------|------|------|
| **L-003 v2 子模式 5** | vault 迁移后 ground truth 出现 gap · 旧路径引用仍存活但目标文件已消失 | 完整内容仍在 [[lessons\|IDB lessons]] · 本文为提层索引 + key takeaway + 自动化扫描 util |

提层目的:作为 vault 治理基础设施 · 任何 IP 在做大重构(PARA / 提层 / IP 拆分 / 重命名)时**必读 + 必跑**。

---

## 1. 核心结论

**vault 在迁移后,以下 3 类 references 不会自动报错 / 自动失效提示,导致 dangling 静默累积**:

| 类别 | 失效形式 | 后果 |
|------|---------|------|
| (i) `.claude/settings.md` permissions.allow 路径 | dangling 不报错但权限失效 | Claude Code 静默退化为"每次问" · 用户感受到"被反复确认" 但不知道原因 |
| (ii) `.claude/commands/*.md` !Read 路径 | !Read 失败时会提示但仍继续 | 用户看到 "file not found" 但 commands 仍跑 · 易被忽略 |
| (iii) 散文 / inline code 中的 `../X/Y.md` 路径 | 用户读 spec 时看似有 ground truth · 实际指空 | 后续 Claude / 新成员误以为文件存在 · 浪费 token + decision |

---

## 2. 实例(2026-05-21 Phase 2 B4 发现)

- **实例 1**:`_admin/_claude/settings.md` permissions.allow **13 条中 3 条 dangling**(`IDB 故事核心树状图` / `IDB 故事鱼骨图` / `工具+思维结构+方法论`)
- **实例 2**:`_admin/_claude/commands/*.md` !Read 路径**含 3 条 gap**(同上)
- **实例 3**:[[剧本-README-IDB]] §3 / §6.2 等 **21 条 `../` 引用**中 **3 条 gap + 2 条 gap-extra**(`../角色关系图.md` / `../故事线（时间线）.md` IDB 通用模板,B4 实测发现,未在接力卡点名范围内)
- **实例 4**:[[CLAUDE-IDB]] §Conventions L149-172 file tree code block 完整展示 `idb-流程/` 伪根布局,与 vault 现行 PARA 物理布局**整段不一致**(B4 用 "callout 引导 + 文末对照表" 双层保留语义不冲突)

---

## 3. 应对 · 3 类 dangling 扫描 SOP

任何 PARA / 大重构后,**必须立即跑** 3 类实测:

### 3.1 settings.md permissions.allow 扫描

```bash
# 提取 permissions.allow 中所有 Read() / Edit() / Bash() 等动作路径
# v1.1 改进:跳过 glob 模式(`Read(path/**/*.md)` 合法语法)+ IFS 防空格分词
grep -E "(Read|Edit|Bash|Glob|Write)\(" path/to/settings.md | \
  sed -E 's/.*\((.*)\).*/\1/' | \
  while IFS= read -r p; do
    [[ "$p" == *"*"* ]] && continue  # 跳过 glob 模式(`**/*.md` 等通配)
    if [ ! -e "$p" ] && [ ! -e "$(dirname "$p")" ]; then
      echo "DANGLING: $p"
    fi
  done
```

### 3.2 commands/*.md !Read 路径扫描

```bash
# 提取所有 !Read 指令路径
# v1.1 改进:IFS 防空格分词
grep -rE "^!Read " path/to/commands/ | \
  sed -E 's/.*!Read //' | \
  while IFS= read -r p; do
    if [ ! -e "$p" ] && [[ "$p" != *"[故事名]"* ]]; then
      echo "DANGLING: $p"
    fi
  done
```

(注:含 `[故事名]` 等动态拼接的路径不在静态扫描范围 · 需 Claudian 人工 review)

### 3.3 散文 / inline code `../` 引用扫描

```bash
# 提取所有 inline code 包裹的 ../ 路径
# v1.1 改进:IFS 防空格分词 + 空字段过滤 + 占位符过滤(与 §3.2 对齐)
grep -rE '`\.\./[^`]+`' path/to/IP-IP/ | \
  awk -F'`' '{print $2}' | \
  sort -u | \
  while IFS= read -r p; do
    [ -z "$p" ] && continue                      # 跳过 awk 切空字段
    [[ "$p" == *"[故事名]"* ]] && continue        # 跳过 IDB 故事占位符
    [[ "$p" == *"[名]"* ]] && continue           # 跳过平台模板占位符
    echo "REVIEW: $p · 需对照表回填 wikilink"
  done
```

---

## 4. 应对 · 3 类 dangling 处理选项

| 类别 | g-α 删除引用 + TODO 注释 | g-β 拷回 vault | g-γ 加 placeholder |
|------|-----|-----|-----|
| settings.md allow | ✅ Phase 2 B4 采纳(3 条) | 需 marx 决定文件实际位置 | 简单但占位空 |
| commands !Read | ✅ Phase 2 B4 采纳(3 条 + `<!-- TODO -->` 注释) | 同上 | 同上 |
| 散文 / inline code | ✅ Phase 2 B4 采纳(残留壳哲学 + 文末对照表) | 同上 | 同上 |

**Phase 2 B4 决策**:统一 g-α 路径 · TODO 注释保留 anchor · 等 marx 补 vault 后回填。

**关联子模式 4 false positive**:**散文 / inline code 内的 wikilink 字符串本来就不被 Obsidian 解析** · 改 wikilink 形式风险大;**保留 inline code 形式 + 加文末对照表是 L-002 严选 最稳路径**。

---

## 5. 关联其他子模式

L-003 v2 共 6 子模式:

| 子模式 | 性质 | 应对 |
|------|------|------|
| 1 · 接力卡 snapshot 演化 | dual-Claude 协同 | [[平台-档-2026-LES-DUO dual-Claude 协同工作法|LES-DUO]] §2 |
| 2 · marx 不同会话口径偏差 | dual-Claude 协同 | LES-DUO §3 |
| 3 · 接力卡红链白名单漏列 | dual-Claude 协同 | LES-DUO §4 |
| 4 · 接力卡红链含 false positive | Obsidian 静态行为 | [[平台-档-2026-LES-OBS Obsidian wikilink + DOM probe|LES-OBS]] §2 |
| **5 · PARA 重构 dangling references** | **vault 治理 + 重构** | **本文 LES-DAN(完整)** |
| 6 · Obsidian wikilink filename-based 不 fallback | Obsidian 静态行为 | LES-OBS §3 |

**复用触发器**(本子模式 5 / LES-DAN 专属):

- 当下次"vault 做 PARA 大重构 / 文件 mv 提层"时
- 我应该立即跑 3 类 dangling reference 实测(§3.1-3.3)
- 把发现的 dangling 列入"残留壳改写清单 + gap 待补清单 + 对照表覆盖"三层处理
- 而不是"反正源文件还在归档 · 文档 spec 暂时不改也无所谓"(等到下次 Claude 跑流程会撞墙)

---

## 关联文档

- 源(完整内容):[[lessons|IDB lessons]] L-003 v2 子模式 5
- 同平台 lessons:[[平台-档-2026-LES-OBS Obsidian wikilink + DOM probe|LES-OBS]] / [[平台-档-2026-LES-DUO dual-Claude 协同工作法|LES-DUO]]
- 应用样本:[[CLAUDE-IDB]] §路径对照表 / [[剧本-README-IDB]] §8 路径对照表 / [[settings|_admin/_claude/settings]] permissions.allow(3 类 dangling 改写实战)
- 入口:[[平台层-lessons-全局]]

## Changelog

- **v1.1** · 2026-05-22 · @marx + @claudian · Phase 3 任务 B-3 实测发现 4 缺陷 · §3.1-3.3 bash util 修复
  - §3.1 加 `[[ "$p" == *"*"* ]] && continue` 跳过 glob 模式(原版 3 条 false positive:`Read(path/**/*.md)` 合法 glob 被误判 dangling)
  - §3.1/§3.2/§3.3 三处 `while read p` → `while IFS= read -r p`(防含空格路径默认 IFS 分词隐患 · 中文路径本身 OK · 但路径段含英文空格如 `2-领域 Areas/` 时理论可丢失部分)
  - §3.3 加 `[ -z "$p" ] && continue` 过滤 awk -F'`' 切出的空字段(原版第一行 `REVIEW:  · 需对照表回填 wikilink` 空输出)
  - §3.3 加 `[[ "$p" == *"[故事名]"* ]] && continue` + `[[ "$p" == *"[名]"* ]] && continue` 占位符过滤(与 §3.2 对齐 · 原版误报 `[故事名]故事线（时间线）.md` 等模板占位)
  - 中文路径 + UTF-8 + 全角括号 + `+`/`·` 等特殊符全部实测 work · grep/sed/awk 默认即可 · 不需要 `LC_ALL` 调整
- **v1.0** · 2026-05-21 · @marx + @claude · Phase 2 收尾段 follow-up 3 · 提层自 IDB lessons.md(L-003 v2 子模式 5)· 新增 §3 3 类 dangling 扫描 SOP(bash util)+ §4 3 类处理选项对照表

---

> 平台。
