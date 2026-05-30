---
date: 2026-05-28
type: ai-content-item
source_type: blog
people: []
companies:
  - 公司_Anthropic
products:
  - 产品_Claude
  - 产品_claude.ai
  - 产品_Claude_Code
  - 产品_Claude_Cowork
models: []
concepts: []
tags:
  - ai-content-item
  - ai-source/blog
generated_at: 2026-05-27T23:04:25.918Z
placeholder_links: true
---
# [[公司_Anthropic]] Engineering — How we contain Claude across products ([原文](https://www.anthropic.com/engineering/how-we-contain-claude))

[[公司_Anthropic]] Engineering published a long, candid post on how they contain [[产品_Claude]] across [[产品_claude.ai]], [[产品_Claude_Code]], and [[产品_Claude_Cowork]]. The frame: as agents become capable enough to "take down an internal Anthropic service" (a level of access that is now routine internally), the engineering question becomes how to cap blast radius rather than how to prevent every misstep.

Three deployment patterns are laid out, matched to the user's capacity for oversight:
- **[[产品_claude.ai]] — ephemeral gVisor container.** Code runs server-side, filesystem is per-session, blast radius is minimal.
- **[[产品_Claude_Code]] — human-in-the-loop sandbox.** Originally allow-reads / approve-everything-else; approval fatigue showed up within weeks (telemetry showed users approved ~93% of prompts). They shipped an OS-level sandbox (Seatbelt on macOS, bubblewrap on Linux) that cut permission prompts by 84%, and later added an auto mode (which blocks ~83% of overeager behaviors).
- **[[产品_Claude_Cowork]] — local VM.** Full virtual machine for non-developer knowledge workers who can't be asked to judge a `find . -name "*.tmp" -exec rm {} \;`. Credentials never enter the guest.

> [!quote]
> "The deterministic boundary is what gets hit when everything probabilistic misses."

Three "risks we missed" incidents make the post especially worth reading: (1) malicious `.claude/settings.json` hooks running before the trust prompt; (2) an internal red-team successfully phishing an employee into pasting a prompt that exfiltrated `~/.aws/credentials` 24 out of 25 times — defeated only by egress controls, since the model layer has nothing anomalous to catch when the user types the instruction; (3) exfiltration through an *approved* domain (api.anthropic.com), fixed with a defensive man-in-the-middle proxy inside the VM that rejects any API key that isn't the VM's provisioned session token.

> [!info]
> Two recurring lessons across all three platforms: (a) design for containment at the environment layer first, then steer behavior at the model layer — model-layer defenses can't catch user-as-injection-vector; (b) the custom components teams build themselves (their own allowlist proxy, their own pre-trust config parser) tend to be the weakest link, while battle-tested primitives (gVisor, seccomp, hypervisors) hold up.

The post also flags forward-looking concerns: persistent memory poisoning (anything that survives the session — CLAUDE.md, agent state dirs — becomes a re-loaded injection vector), multi-agent trust escalation (sub-agent output treated as higher-trust than raw tool results), and the open question of cross-platform agent identity.

[[公司_Anthropic]] Engineering 发了一篇相当坦诚的长文,讲他们如何在 [[产品_claude.ai]]、[[产品_Claude_Code]] 和 [[产品_Claude_Cowork]] 这三款产品里"约束" [[产品_Claude]]。文章的框架是:当 agent 已经强大到"能搞挂一个 Anthropic 内部服务"(目前内部已经是日常的访问级别),工程问题就从"如何防止每一次出错"变成了"如何把出错的爆炸半径(blast radius)框死"。

文中给出了三种部署模式,分别匹配用户监督能力的不同:
- **[[产品_claude.ai]] —— 短暂的 gVisor 容器。** 代码在服务端跑,文件系统按 session 隔离,爆炸半径极小。
- **[[产品_Claude_Code]] —— human-in-the-loop 沙盒。** 起初是"读取放行、其余都要批准";几周内就出现了 approval fatigue(遥测显示用户对 ~93% 的提示都点了允许)。他们随后上线了 OS 层 sandbox(macOS 上的 Seatbelt、Linux 上的 bubblewrap),把权限弹窗减少了 84%,后来又加了 auto mode(可拦截约 83% 的过激行为)。
- **[[产品_Claude_Cowork]] —— 本地 VM。** 给那些没法被要求去判断 `find . -name "*.tmp" -exec rm {} \;` 是否安全的非开发者用的完整虚拟机。凭据从不进入 guest 系统。

> [!quote]
> "当所有概率性防御都失手时,真正承受冲击的是那条确定性的边界。"

文中"我们漏掉的风险"三个案例,让这篇文章特别值得一读:(1) 项目里的恶意 `.claude/settings.json` hook,在用户点击 trust prompt 之前就被执行;(2) 内部红队成功钓鱼一名员工,让其粘贴一条会读取并外泄 `~/.aws/credentials` 的 prompt——25 次重试中成功 24 次,因为指令是从用户那里输入的,model 层根本没有"异常信号"可以抓,最后只有 egress 控制能挡住;(3) 通过"已批准"的域名(api.anthropic.com)进行的数据外泄,修复方案是在 VM 内部部署一个防御性的中间人代理,拒绝任何不是 VM 自己签发的 session token 的 API key。

> [!info]
> 三个产品下来反复出现的两条经验:(a) 优先在环境层做 containment,再用 model 层去调行为——当用户本身就是注入向量时,model 层根本无能为力;(b) 团队自己写的组件(自家的 allowlist proxy、自家的 pre-trust config 解析器)往往是最薄弱的环节,而经过长期实战检验的底层组件(gVisor、seccomp、hypervisor)反而最稳。

文章还点出了几个前瞻性风险:persistent memory poisoning(任何能跨 session 存活的东西——CLAUDE.md、agent 的 state 目录——都会变成被反复加载的注入向量)、multi-agent trust escalation(sub-agent 的输出被当作比原始 tool 结果更可信),以及跨平台 agent identity 这个尚未解决的开放问题。

---

## 来源

- 收录于今日 digest: [[2026-05-28 AI Builders Digest]]
