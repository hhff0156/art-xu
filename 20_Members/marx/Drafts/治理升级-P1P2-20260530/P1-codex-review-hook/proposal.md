---
type: 设计
tags:
  - 治理
  - hook
  - codex
  - 待审
status: 草稿
created: 2026-05-30
placeholder_links: true
---

# P1 · Codex / 第二意见副审 hook · 设计

## 问题陈述

现状（[[codex-GPT副审接入-完工纪实-20260529]]）：Codex 是只读副审，但**调用是 out-of-band 人工 loop**——marx 自己复制内容到 Codex.app、看意见、手贴回 Claudian。Claudian 当场做的写盘决定**没有自动第二审**，CLAUDE.md 灰色地带（"需人工确认"那一档）特别容易溜过。

## 目标

当 Claude（Claudian 或 Claude Code）准备 Edit/Write/NotebookEdit **治理类路径** 前，**自动调一个独立的第二意见模型**审一遍，结果塞进 hook stdout（Claude 看得见），高危发现硬阻断。

## 治理类路径定义（与 CLAUDE.md §0 + "治理类改动" 一致）

```
^CLAUDE\.md$
^AGENTS\.md$
^\.gitignore$
^\.gitattributes$
^20_Members/[^/]+/SOUL\.md$
^\.obsidian/.*$               # 仅团队共享部分，per-user 由 .gitignore 排除，本 hook 不区分
^\.claude/.*$                 # 含 settings.json / hooks / skills / mcp.json
^\.claudian/.*$
.*/canon/.*                    # 模式 A canon
.*/超canon/.*                   # 模式 B 共享 canon
.*/_canon-[^/]+/.*             # 模式 B sub-unit canon
.*/方法论银行/.*
.*/task/lessons/.*
^00_Team/.*$                  # 团队区
^_templates/.*$
```

**非治理路径**（hook 不触发，性能保护）：
- `20_Members/marx/**`（自由区）
- `1-项目 Projects/**` 不含上面治理段的部分
- 一般 IP 内容（`2-领域 Areas/<IP>-IP/**` 不含 canon / task/lessons / 方法论银行）

## 副审通道选型（2026-05-30 marx 决策收口 · 仅 codex）

**只默认走 codex CLI**。apiyi 通道与各类工作台共享同一额度（vault-media / score-mcp / Hermes 等），若审计 hook 也走 apiyi，会把工作台调用堵在审计排队后面，影响出图/出视频/打分等正向产能。

```
1. codex CLI（PATH 必有 `codex` 二进制）          ← 默认通道
   命令：codex exec --read-only --json
   依赖：marx 本机已装（npm i -g @openai/codex 或 brew）
   预算：codex 走 OpenAI 直接订阅 / Codex.app 内置，**与 apiyi 完全隔离**
   缺点：codex 临时挂时审计 hook 失能 → 软失败处理（见 #3）

2. apiyi GPT-5.5（仅 escape hatch，GOVERNANCE_REVIEW_CHANNEL=apiyi 显式启用）
   何时用：codex 长时间挂 + canon 紧急改动
   注意：会占用工作台 apiyi 额度，用完赶紧切回 codex
   命令：urllib.request POST https://api.apiyi.com/v1/chat/completions

3. score-mcp review_governance 端点（v2，未来 P3 合并时实现）
   命令：POST https://mcp.swgn100k.com/review_governance
   届时再决定是否取代 codex CLI 作默认。

4. 全挂 → 软失败
   非高危路径（CLAUDE.md / SOUL.md / settings.json）：打 warning，放行
   高危路径（canon / 超canon / _canon-* / 方法论银行）：硬阻断（exit 2）
   exit-2 msg：「副审通道全挂；修 codex 或 GOVERNANCE_REVIEW_BYPASS=1 跳过（不推荐）」
```

## Hook 输出协议（Claude Code 标准）

Hook 跑完 `governance_codex_review.py`：

| 退出码 | 含义 | Claude 行为 |
|---|---|---|
| 0 | 通过 / warn | stdout 内容拼进 Claude 上下文（看得见副审意见），继续执行 |
| 2 | 阻断 | stderr 内容显示给用户，Edit/Write **不执行** |
| 其他 | hook 自己崩了 | Claude Code 默认行为：显示报错，不阻断（避免错配置锁死） |

JSON 决策（可选高级用法）：
```json
{
  "decision": "block",
  "reason": "副审发现高危：canon 命名规则违反 ..."
}
```

## 副审 prompt 模板（hook 内嵌）

```
你是 vault 的只读副审 AI（角色规则见 AGENTS.md）。
即将发生的改动：

工具：{tool_name}
目标文件：{file_path}
是否首次创建：{is_new_file}
{old_string -> new_string diff 或 new file 全文}

vault 上下文（hook 自动附带）：
{file_path 当前内容前 200 行，如存在}
{file_path 在 git 历史里最近 1 条 commit message + 改动者，如存在}

请按 JSON 输出：
{
  "verdict": "ok" | "warn" | "block",
  "severity": "low" | "medium" | "high",
  "summary": "一句话",
  "findings": [
    {"line": <num>, "issue": "...", "suggestion": "..."}
  ],
  "rationale": "为什么是这个 verdict"
}

判 block 的硬条件：
- 治理类路径但 commit message / 改动语义不在 CLAUDE.md 授权范围
- 改 canon / 超canon / _canon-* 但没有上下游 IP review 痕迹
- 改 .claude/settings.json 但加了写盘范围扩大 / 关键 hook 禁用
- CLAUDE.md 改动会让现有规则失效但未给迁移说明
- 引入硬编码绝对路径 / mac-only 命令到团队共享脚本（违反 §5.x）
- 任何让 AI 写盘权限**扩大**的改动

只 warn：风格 / 排版 / 措辞、可改但不必。
ok：明显安全且符合 CLAUDE.md。
```

## 缓存策略

避免同一文件被反复审：
- key：`sha256(tool_name + file_path + new_string前1K)`
- 落 `~/.openclaw/governance-review-cache.json`（{key: {verdict, ts}}）
- TTL 30s（同会话连续多次保存同文件不重复审）
- 命中即 stdout 输出 cached 结果 + `[cached]` 标记

## 审计落盘

每次副审（不论 verdict）：

1. **本机审计**：append 一行 JSON 到 `~/.openclaw/governance.log`：
   ```json
   {"ts":"2026-05-30T11:50:00Z","tool":"Edit","file":"CLAUDE.md","verdict":"warn","channel":"apiyi","review_id":"a1b2c3"}
   ```

2. **vault 审计**（随 git 走，团队可见）：写 `20_Members/marx/.governance-reviews/2026-05-30/{review_id}.md`
   - 内容：tool + file + diff + 副审 prompt + 副审 JSON 输出
   - **只保留最近 30 天**，老的 archive 进 `4-归档 Archives/`（落地清单里给清理脚本）

> 注意：`.governance-reviews/` 在 marx 自由区，符合 §0；如未来想升团队共享 → 走治理 PR 改 §0。

## 性能 / 预算

| 项 | 值 |
|---|---|
| 副审输入 cap | 8K tokens（diff + 文件头 200 行 + git 上下文） |
| 副审输出 cap | 800 tokens |
| 单次延迟（apiyi GPT-5.5） | ~3-5s |
| 单次延迟（codex CLI） | ~2-4s |
| 单月预估调用次数 | ~200（按 marx 治理改动频率） |
| 单月预估成本（apiyi GPT-5.5） | ~$1.5（按 8K in + 800 out × $5/$15 per M token） |

## ENV 控制

| ENV 变量 | 默认 | 含义 |
|---|---|---|
| `GOVERNANCE_REVIEW_BYPASS` | unset | 设为 `1` 跳过所有副审（紧急场景；会在 audit log 留 bypass 记录） |
| `GOVERNANCE_REVIEW_CHANNEL` | `auto` | 强制通道：`codex` / `apiyi` / `mcp` / `auto`（级联） |
| `GOVERNANCE_REVIEW_VERBOSE` | unset | 设为 `1` 输出 prompt / response 全文（debug） |
| `APIYI_KEY` | unset | apiyi 通道密钥；优先级低于 `~/.openclaw/credentials/apiyi.env` |

## 与 CLAUDE.md 的关系

本 hook **不改 CLAUDE.md**。CLAUDE.md 现有规则仍是 SSOT；hook 是**机制层强制**——把"AI 应该自审"从软规则升级成硬执行。

可选增补（P2 合并落地时一起加）：CLAUDE.md §2 加一节"治理类写盘机制层保护"，点名 hook 路径，明确 bypass 条件。

## 已知限制

1. **依赖网络**：apiyi / mcp 通道断网即不可用（codex CLI 本地不依赖网络但本机未装）。
2. **副审模型也会错**：第二意见 ≠ 神谕，hook 给的是辅助判断，决策仍在 marx。
3. **不能审 Bash 工具的写**：本 hook 只挂 `Edit | Write | NotebookEdit`，`Bash(cat > X.md)` 或 `Bash(mv ...)` 绕过。**应对**：CLAUDE.md 已规定 AI 改文件用 Edit/Write 不用 Bash 重定向；如想覆盖 Bash，需另写 Bash matcher hook（更复杂，本期不做）。
4. **不审 Read**：只在写时审；副审看不到 Claude 的读路径。
