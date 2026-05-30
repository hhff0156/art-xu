---
date: 2026-05-27
type: ai-content-item
source_type: x
people:
  - 人物_Peter_Steinberger
companies: []
products:
  - 产品_OpenClaw
models: []
concepts: []
tags:
  - ai-content-item
  - ai-source/x
generated_at: 2026-05-26T23:54:32.927Z
placeholder_links: true
---
# [[人物_Peter_Steinberger]] on the [[产品_OpenClaw]] dependency purge and token-efficient skills ([原推 1](https://x.com/steipete/status/2058922222790525272) · [原推 2](https://x.com/steipete/status/2058917897590673525))

[[人物_Peter_Steinberger]] shared two engineering-focused posts. First, [[产品_OpenClaw]] continued its dependency purge by replacing Sharp and Jimp with **photon**, a small WebAssembly module running compiled Rust for image processing — **2MB vs 140MB**. Second, a sharp note on skill design: most skills "write books in the skill description, and all that crap is loaded into every context." He recommends asking your agent to be token-efficient and to relax grammar when authoring skills, and shared a skill he wrote that finds the worst offenders.

[[人物_Peter_Steinberger]] 发了两条工程向的内容。一是 [[产品_OpenClaw]] 继续清理依赖,把 Sharp 和 Jimp 换成了 **photon** —— 一个用 Rust 编译进 WebAssembly 的小模块来做图像处理,**2MB 替代了原来的 140MB**。二是对 skill 设计的犀利提醒:很多人把 skill description 写成一本书,"所有这些垃圾都会被加载到每一个 context 里"。他建议在写 skill 时让 agent 注意 token 效率、放宽语法约束,并附上了他自己写的、专门找出最严重违规者的 skill。

#ai/agents #ai/skills

---

## 来源

- 收录于今日 digest: [[2026-05-27 AI Builders Digest]]
