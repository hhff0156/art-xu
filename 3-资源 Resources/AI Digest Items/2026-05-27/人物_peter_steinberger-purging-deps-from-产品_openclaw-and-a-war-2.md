---
date: 2026-05-27
type: ai-content-item
source_type: x
people:
  - 人物_Peter_Steinberger
companies: []
products:
  - 产品_OpenClaw
  - 产品_Sharp
  - 产品_Jimp
models: []
concepts: []
url: https://x.com/steipete/status/2058922222790525272
tags:
  - ai-content-item
  - ai-source/x
generated_at: 2026-05-26T23:46:34.413Z
placeholder_links: true
---
# [[人物_Peter_Steinberger]] — purging deps from [[产品_OpenClaw]], and a warning on bloated skill descriptions

[[产品_OpenClaw]] maintainer [[人物_Peter_Steinberger]] posted two practical engineering threads.

First, he removed [[产品_Sharp]] and [[产品_Jimp]] from OpenClaw and replaced them with `photon`, a small WebAssembly module that runs compiled Rust for image processing. The result: 2MB instead of 140MB. ([原贴](https://x.com/steipete/status/2058922222790525272))

Second, a sharp warning to skill authors: *"when you write skills, ask your agent to be token efficient, relax grammar. I see too many skills that write books in the skill description, and all that crap is loaded into every context."* He published a companion skill that scans for the worst offenders. ([原贴](https://x.com/steipete/status/2058917897590673525))

[[产品_OpenClaw]] 维护者 [[人物_Peter_Steinberger]] 今天发了两条偏工程实操的内容。

第一条:他从 OpenClaw 里干掉了 [[产品_Sharp]] 和 [[产品_Jimp]],换成 `photon` — 一个跑编译后 Rust 的小 WebAssembly 模块,用来处理图像。体积从 140MB 砍到 2MB。([原贴](https://x.com/steipete/status/2058922222790525272))

第二条是给 skill 作者的扎心提醒:"写 skill 的时候让你的 agent 追求 token efficient,语法可以放松。我看到太多 skill 在 description 里写小说,这些垃圾每次都会被塞进 context。" 他还顺手写了个 skill,专门用来扫出那些最严重的犯规者。([原贴](https://x.com/steipete/status/2058917897590673525))

---

## 来源

- 原文链接: https://x.com/steipete/status/2058922222790525272
- 收录于今日 digest: [[2026-05-27 AI Builders Digest]]
