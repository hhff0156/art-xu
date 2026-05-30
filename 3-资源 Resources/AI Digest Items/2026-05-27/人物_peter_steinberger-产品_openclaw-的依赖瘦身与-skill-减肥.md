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
concepts:
  - 概念_Skill_File
tags:
  - ai-content-item
  - ai-source/x
generated_at: 2026-05-27T00:23:36.413Z
placeholder_links: true
---
# [[人物_Peter_Steinberger]] — [[产品_OpenClaw]] 的依赖瘦身与 skill 减肥

[[产品_OpenClaw]] founder [[人物_Peter_Steinberger]] shares two builder-grade lessons. First, [[产品_OpenClaw]]'s dependency purge continues: he ripped out Sharp and Jimp and replaced them with photon, a small WebAssembly that runs compiled Rust for image processing, 2MB instead of 140MB. Second, when you author [[概念_Skill_File]], ask the agent to write them token-efficient and to relax grammar; too many skills today ship book-length descriptions that get loaded into every context window. He even shipped a meta-skill that scans for the worst offenders.

- https://x.com/steipete/status/2058922222790525272
- https://x.com/steipete/status/2058917897590673525

[[产品_OpenClaw]] 作者 [[人物_Peter_Steinberger]] 分享了两条实操级心得。第一,[[产品_OpenClaw]] 的依赖瘦身仍在继续:他把 Sharp 和 Jimp 一起干掉,换成 photon,一个跑编译后 Rust 的小型 WebAssembly 图像处理库,体积从 140MB 直接砍到 2MB。第二,写 [[概念_Skill_File]] 时务必让 agent 写得 token 高效、语法可以放松点;太多 skill 把描述写成长篇大论,这些内容会被塞进每一次上下文里。他还专门做了一个 meta-skill,用来扫描最严重的"超长 skill"问题户。

- https://x.com/steipete/status/2058922222790525272
- https://x.com/steipete/status/2058917897590673525

---

## 来源

- 收录于今日 digest: [[2026-05-27 AI Builders Digest]]
