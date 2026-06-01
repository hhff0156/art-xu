---
date: 2026-06-01
type: ai-content-item
source_type: podcast
people:
  - 人物_Oriol_Vinyals
  - 人物_Noam_Shazeer
  - 人物_Jeff_Dean
companies:
  - 公司_Google
  - 公司_Anthropic
products:
  - 产品_Gemini
models: []
concepts:
  - 概念_Continual_Learning
  - 概念_Memory
  - 概念_Bitter_Lesson
  - 概念_RL
url: https://www.youtube.com/watch?v=NQczevdpxq0
tags:
  - ai-content-item
  - ai-source/podcast
generated_at: 2026-05-31T23:12:25.548Z
---
# Unsupervised Learning Ep 87:[[人物_Oriol_Vinyals]] 谈世界模型、RL 的下一个领域与持续学习 #ai/rl

**The Takeaway:** What stands between today's strikingly capable models and the AGI researchers actually want is not raw intelligence but the ability to learn from experience, and the most promising path there looks less like retraining weights and more like letting a model write to its own file system.

[[人物_Oriol_Vinyals]], co-lead of [[产品_Gemini]] at [[公司_Google]] alongside [[人物_Noam_Shazeer]] and [[人物_Jeff_Dean]], thinks the field has quietly crossed a threshold. "In some way AGI is here," he says, just "not in the way I want to see it." The gap he keeps returning to is [[概念_Continual_Learning]]. Rather than baking new knowledge into weights (impractical when you serve one model to millions, since per-user weights are painful to host), he is most bullish on a nonparametric, file-system style of [[概念_Memory]]: agents writing their thoughts into files and directories and retrieving them later, roughly what the industry now calls "skills." He frames it as paradigm shifting, on the order of the reasoning-model shift of a year and a half ago, and notes the weights themselves have not yet caught up.

A second contrarian thread is the [[概念_Bitter_Lesson]] applied to agent scaffolding. The elaborate multi-agent, sub-agent, delegation systems people hand-code today are, he argues, just code that a capable enough model could write on the fly: "you could imagine not having just a system that is very general, but actually maybe no system, and just the model being able to write those depending on what it's being asked to do." On where [[概念_RL]] goes next, the thing that changed his mind this year is how well training on narrow, high-difficulty domains like math and coding generalizes to unrelated reasoning. The limiter is verifiability, but he takes hope from the asymmetry that judging a solution is easier than producing one, which points toward models grading themselves. His favorite test of real intelligence is delightfully old-school: hand a model the instruction manual for a game like Civilization and see whether it can both follow the rules and get better as it plays. And on [[公司_Google]] selling compute to [[公司_Anthropic]], he frames it as strategic reinvestment of a scarce asset rather than hoarding.

> [!quote] You could imagine not having just a system that is very general, but actually maybe no system, and just the model being able to write those depending on what it's being asked to do.

🔗 [原视频 / Watch](https://www.youtube.com/watch?v=NQczevdpxq0)

**核心要点:** 横在「今日已惊人强大的模型」与「研究者真正想要的 AGI」之间的,不是原始智力,而是「从经验中学习」的能力;而通往那里的最佳路径,看上去不像重训权重,更像让模型往自己的文件系统里写东西。

[[人物_Oriol_Vinyals]] 是 [[公司_Google]] [[产品_Gemini]] 的联合负责人(与 [[人物_Noam_Shazeer]]、[[人物_Jeff_Dean]] 一起),他认为这个领域已经悄悄跨过了一道门槛。「从某种意义上说,AGI 已经来了,」他说,只是「不是以我想看到的方式」。他反复回到的缺口是 [[概念_Continual_Learning]](持续学习)。比起把新知识烤进权重(当你要给数百万人服务同一个模型时这并不现实,因为按用户保存不同权重很难伺候),他更看好一种非参数、文件系统式的 [[概念_Memory]]:让 agent 把想法写进文件和目录、之后再检索,这大致就是业界现在所说的「skills」。他认为这是范式级的转变,堪比一年半前推理模型带来的转变,并指出权重本身还没跟上这种行为。

第二条反共识的线索,是把 [[概念_Bitter_Lesson]](苦涩的教训)套用到 agent 的脚手架上。他认为,人们今天手写的那些复杂的多 agent、子 agent、委派系统,本质上只是代码,而一个足够强的模型迟早能即时写出来:「你可以想象,不是有一个非常通用的系统,而是干脆没有系统,模型根据被要求做的事情自己把这些写出来。」谈到 [[概念_RL]] 的下一个领域,今年改变他看法的,是在数学、代码这类狭窄高难度领域上训练,竟能很好地泛化到不相关的推理上。瓶颈在于可验证性,但他从「判断一个解比给出一个解更容易」这一不对称性中看到希望,这指向让模型给自己打分。他最喜欢的真智能测试相当复古:把一款游戏(比如 Civilization)的说明书丢给模型,看它能否既看懂规则、又在玩的过程中越玩越好。至于 [[公司_Google]] 把算力卖给 [[公司_Anthropic]],他把这解读为对稀缺资产的战略性再投资,而非囤积。

> [!quote] 你可以想象,不是有一个非常通用的系统,而是干脆没有系统,而是模型根据它被要求做的事情,自己把这些写出来。

🔗 [原视频 / Watch](https://www.youtube.com/watch?v=NQczevdpxq0)

---

## 来源

- 原文链接: https://www.youtube.com/watch?v=NQczevdpxq0
- 收录于今日 digest: [[2026-06-01 AI Builders Digest]]
