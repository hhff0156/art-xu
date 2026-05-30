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
  - 产品_Photon
models: []
concepts:
  - 概念_WebAssembly
  - 概念_Rust
url: https://x.com/steipete/status/2058922222790525272
tags:
  - ai-content-item
  - ai-source/x
generated_at: 2026-05-27T00:02:46.307Z
placeholder_links: true
---
# OpenClaw maintainer Peter Steinberger on dependency diets and token-efficient skills

[[人物_Peter_Steinberger]], the maintainer behind [[产品_OpenClaw]], shared two practitioner notes from his ongoing dependency purge. He ripped out [[产品_Sharp]] and [[产品_Jimp]] and replaced them with [[产品_Photon]], a small [[概念_WebAssembly]] module that runs compiled [[概念_Rust]] for image processing: 2MB versus 140MB ([原推文](https://x.com/steipete/status/2058922222790525272)). Separately, on writing skills he warns: ask your agent to be token-efficient and to relax grammar, because too many skill descriptions are "writing books" that get loaded into every context. He shipped a skill that finds the worst offenders ([原推文](https://x.com/steipete/status/2058917897590673525)).

[[产品_OpenClaw]] 的维护者 [[人物_Peter_Steinberger]] 从他的"依赖瘦身"工程里分享了两条很接地气的经验。第一,他把 [[产品_Sharp]] 和 [[产品_Jimp]] 都干掉了,换成了 [[产品_Photon]] 这个用 [[概念_Rust]] 编译出来的小 [[概念_WebAssembly]] 模块来处理图像:2MB vs 140MB([原推文](https://x.com/steipete/status/2058922222790525272))。第二,写 skill 的时候请你的 agent 节省 token、放松语法,因为现在太多 skill 描述写得跟书一样长,这些垃圾会被塞进每一次的 context。他顺手做了一个 skill 专门用来找这种"超字数"的违规者([原推文](https://x.com/steipete/status/2058917897590673525))。

---

## 来源

- 原文链接: https://x.com/steipete/status/2058922222790525272
- 收录于今日 digest: [[2026-05-27 AI Builders Digest]]
