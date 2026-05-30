---
文档类型: skill-field-report
skill: "transmodal-workstation"
reporter: "claudian (基于本周 7 个 feat commit 序列分析)"
date: "2026-05-28"
severity: "难受"
status: queued
tags: [skill进化, field-report, hotfix-pattern]
placeholder_links: true
---

# Field Report · transmodal-workstation · 2026-05-28

> **基于 commit 模式分析的 field-report** —— skill 加入团队 vault 仅 2-3 天,但已产生 7 个 feat commit 修各种 P1 边角问题。这意味着 SKILL.md "一键部署" 的承诺与首次使用真实体验**有显著 gap**。把这周修过的 7 项一次性写成 caveats / 已知坑章节,新用户不必再踩一遍。

> 来源 commit 序列(自 2026-05-26 引入起):
> - `c1b4d6b` add transmodal-workstation skill (team-shared)
> - `71cb8e5` per-user identity warm-up
> - `d6d8eeb` support multiple isolated conversations per browser
> - `4c4001b` persist per-conv chat history to vault for cross-tab Read
> - `ddb32d7` SKILL.md 加跨会话引用章节 + system prompt 引导
> - `4d6e6c2` abort + ESC + image_to_video FAST PATH 同步到 source/
> - `0d2ff9d` SparkleIcon 在思考中持续闪烁
> - `482ee5a` SparkleIcon 思考时金色 + 慢转 + 淡入淡出

## 1. 真实输入 / 场景

新员工跟着 SKILL.md "一键部署" 章节装完后,首次使用预期"打开浏览器即可"。

```bash
# SKILL.md §一键部署:
bash .claude/skills/transmodal-workstation/setup.sh
# 然后浏览器打开 localhost:3000 开聊
```

但在 marx 本人的首周连续使用中,实际出现 7 个 P1 体验问题(对应上述 7 个 hotfix commit)。

## 2. skill 实际产出(SKILL.md 截至 2026-05-28 的 caveats / 限制章节)

```
## 适用 / 不适用
✅ 已装好 Claude Code …
❌ 远程访问 / 多人共用一个实例(没做 auth,纯 localhost 单机)
❌ 没装过 Claude Code (...)
❌ 想绕开 Claude Code 直接调 Anthropic API 省钱 (...)
```

**注意**:caveats 完全是"准入条件"——告诉用户什么人不该装。**没有任何关于"首次使用会遇到什么"的提醒**。

## 3. 哪里不对

本周 7 个 feat 暴露的"上线后才发现"的边角(下次新用户首次部署都会再踩一遍):

| # | commit 修了什么 | 用户首次会困惑什么 |
|---|---|---|
| 1 | per-user identity warm-up | 多用户场景下第一次不知道身份是哪个 |
| 2 | multiple isolated conversations per browser | 一开始可能不知道"开新 tab = 新对话" |
| 3 | persist per-conv chat history to vault for cross-tab Read | 历史哪里、跨 tab 引用怎么用,没说 |
| 4 | SKILL.md 加跨会话引用章节 | 间接承认了 #3 之前 SKILL.md 没写 |
| 5 | abort + ESC + image_to_video FAST PATH 同步到 source/ | 之前用户按 ESC 不一定 abort,期望 vs 实际 |
| 6+7 | SparkleIcon 思考态视觉反馈 | 之前思考态没视觉反馈,用户疑惑系统是不是卡了 |

**核心问题**:SKILL.md 缺一个 "## 首次使用须知" 章节,把这 7 项的**最终态**讲清。
- 用户身份是 per-user 的
- 多 tab = 多对话,history 跨 tab 可引用
- 思考态有 sparkle 视觉,看到金色慢转即是在工作,不要点第二次
- ESC 可 abort
- 等等

## 4. 我期望的结果

SKILL.md 加一节 `## 首次使用须知(Read Before First Open)`,内容举例:

> 1. **每个浏览器 tab = 独立对话**。需要并行多个上下文(策划 / 写作 / 调试),直接开新 tab,各 tab 互不干扰。
> 2. **历史持久化**。当前对话历史会写到 vault `.claudian/sessions/`,在另一个 tab/Claudian 里能 Read 引用。
> 3. **思考态有视觉反馈**。看到右上 sparkle 图标慢转(金色)即在工作,无需点第二次;按 ESC 可 abort。
> 4. **per-user 身份**。Claude 默认知道你是谁,如要切换,看 setup.sh 输出。
> 5. **就这 4 条 + 一键部署做完后**,你应该能直接用了。

## 5. 可固化为断言?

- [x] 可以(对 SKILL.md 本身的结构性断言):
  - assert: `SKILL.md 含 H2 标题 "首次使用须知" 或 "Read Before First Open"`
  - assert: `SKILL.md 该节 提到 "ESC"`
  - assert: `SKILL.md 该节 提到 "tab"`
  - assert: `SKILL.md 该节 提到 "per-user" 或 "身份"`
  - assert: `SKILL.md 该节 字数 ≥ 200`(保证不是空 stub)

- [x] 半语义(LLM-judge):
  - 该节内容能否让一个全新员工在不阅读 source/ 代码的情况下,理解本周 7 个 feat 修复后的功能?

## 6. 归类

- [x] skill 的锅(SKILL.md 文档时效性问题——上线后 hotfix 节奏快,SKILL.md 没跟上最终态)
- [ ] 用户输入问题
- [ ] 模型能力天花板
