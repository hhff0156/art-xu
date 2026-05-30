---
date: 2026-05-23
type: ai-content-item
source_type: blog
people: []
companies:
  - 公司_Anthropic
products:
  - 产品_Claude_Code
models:
  - 模型_Claude_Sonnet_4.6
concepts: []
tags:
  - ai-content-item
  - ai-source/blog
generated_at: 2026-05-23T03:07:06.997Z
placeholder_links: true
---
# [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] Engineering, [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] auto mode: a safer way to skip permissions

> [!tldr] 一个介于手动审批和 `--dangerously-skip-permissions` 之间的中间档
> [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] 给 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 推出新权限层 auto mode，把每一次动作的审批交给一个 model-based 分类器，目标用户是目前在裸跑 `--dangerously-skip-permissions` 的人。

[[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] introduces auto mode, a new permission tier for [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] that delegates action approvals to a model-based classifier instead of either prompting every time or skipping all checks. The design uses two layers. At the input layer, a prompt-injection probe scans tool outputs (file reads, web fetches, shell output) and tags suspicious content before it enters the agent's context. At the output layer, a transcript classifier running on [[3-资源 Resources/AI Digest wiki/模型/模型_Claude_Sonnet_4.6]] gates each tool call against a fixed template plus three customizable slots: a trust boundary that defines "inside vs external" infrastructure, ~20 default block rules (irreversible destruction, exfiltration, persistence install, shared-infra changes), and narrow allow exceptions. The classifier runs in two stages: a fast single-token yes/no filter, then chain-of-thought reasoning only on what stage 1 flags.

The numbers are the most honest part of the post. On real Claude internal traffic (n=10,000), real curated overeager actions (n=52), and synthetic exfiltration attempts (n=1,000):

| Metric | Stage 1 alone | Full pipeline |
|---|---|---|
| False positive rate (real traffic) | 8.5% | **0.4%** |
| False negative rate (real overeager) | 6.6% | 17% |
| False negative rate (synthetic exfil) | 1.8% | 5.7% |

That 17% miss on real overeager actions is the load-bearing admission: "What it gets wrong is whether a real consent signal in the session actually covers this action ... We've tried prompt-engineering around this and haven't found a fix that doesn't cost more than it gains." The team explicitly positions auto mode as "not a drop-in replacement for careful human review on high-stakes infrastructure," it is an upgrade for users who would otherwise be running `--dangerously-skip-permissions`, not for users who carefully approve every action.

Two design choices worth flagging. First, the classifier is deliberately reasoning-blind: it sees user messages and bare tool calls but not the agent's own prose or tool outputs, so the agent cannot talk it into a bad decision and prompt-injection payloads inside tool results cannot compromise the gate. Second, denied actions return to the agent as tool results with a nudge to find a safer path, not as session-ending interruptions; 3 consecutive denials or 20 total escalates to a human (in headless `claude -p` mode the process is terminated instead).

> [!info] 怎么开始用
> Auto mode 的默认配置就保守可用，运行 `claude auto-mode defaults` 能看到完整清单；trust boundary、block rules、allow exceptions 三个 slot 都是可编辑的。

https://www.anthropic.com/engineering/claude-code-auto-mode

[[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] 给 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 上线 auto mode，新的权限层级把单次操作的审批交给一个 model-based 分类器，而不是要么每一步都问你、要么全部跳过。两层防御：输入层有一个 prompt-injection probe，扫描所有工具产出（文件读取、网页抓取、shell 输出），可疑内容在进入 agent 上下文前先打上警告标签；输出层有 transcript classifier（跑在 [[3-资源 Resources/AI Digest wiki/模型/模型_Claude_Sonnet_4.6]] 上）对每一次工具调用做判定，用固定模板加三个可定制 slot：定义"内部 vs 外部"的信任边界、约 20 条默认拦截规则（不可逆删除、数据外泄、持久化安装、共享基础设施改动），以及窄口径的 allow 例外。分类器分两阶段：第一阶段是个快速的 yes/no 单 token 过滤器，只有它判定要拦的时候，才会进第二阶段做 chain-of-thought 推理。

这篇博客最值得读的是它给的真实数字（Anthropic 内部真实流量 n=10,000；手工标注的 overeager 集合 n=52；合成的数据外泄场景 n=1,000）：

| 指标 | 仅 Stage 1 | 完整 pipeline |
|---|---|---|
| 误报率（真实流量） | 8.5% | **0.4%** |
| 漏报率（真实 overeager） | 6.6% | 17% |
| 漏报率（合成数据外泄） | 1.8% | 5.7% |

真实 overeager 场景下 17% 的漏报率，是整篇文章最诚实的一句话："分类器漏掉的往往不是因为它没看出动作危险，而是它判断不准 session 里是不是真的有覆盖这个动作的用户授权 ... 我们试过 prompt engineering 来修，目前没有方案是收益大于代价的。" 团队也明确表态：auto mode "并不是高风险基础设施上替代人工 review 的方案"，它是给那些目前在裸跑 `--dangerously-skip-permissions` 的人用的升级品，而不是给那些每一步都认真审批的人。

两个设计选择值得专门提一下。一，分类器是故意"reasoning-blind"的：它只看用户消息和工具调用本身，看不到 agent 自己写的话，也看不到工具的输出，这样 agent 没机会用"理由"把分类器说服，prompt injection 也没法通过污染工具结果去突破这道闸。二，被拦下的动作会以工具结果的形式返回，附带一句"换条更安全的路"，而不是直接打断 session；连续 3 次或累计 20 次拦截才会上升到人工（在 headless `claude -p` 模式下直接终止进程）。

https://www.anthropic.com/engineering/claude-code-auto-mode

---

## 来源

- 收录于今日 digest: [[2026-05-23 AI Builders Digest]]
