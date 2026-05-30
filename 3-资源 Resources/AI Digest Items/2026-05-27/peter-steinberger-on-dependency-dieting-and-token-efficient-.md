---
date: 2026-05-27
type: ai-content-item
source_type: x
people:
  - 人物_Peter_Steinberger
companies:
  - 公司_OpenClaw
products:
  - 产品_Sharp
  - 产品_Jimp
  - 产品_photon
models: []
concepts:
  - 概念_Skill_File
url: https://x.com/steipete/status/2058917897590673525
tags:
  - ai-content-item
  - ai-source/x
generated_at: 2026-05-26T23:23:08.778Z
placeholder_links: true
---
# Peter Steinberger on dependency dieting and token-efficient skills ([原推文](https://x.com/steipete/status/2058922222790525272))

[[公司_OpenClaw]] founder [[人物_Peter_Steinberger]] shipped two pragmatic takes on agent infra. First, dependency dieting: OpenClaw replaced [[产品_Sharp]] and [[产品_Jimp]] with [[产品_photon]], a small WebAssembly running compiled Rust for image processing, going from 140MB to 2MB. Second, a callout to skill authors: stop dumping books into [[概念_Skill_File]] descriptions, because the whole thing gets loaded into every context. He asks authors to make their agents write token-efficient skills with relaxed grammar, and even shipped a skill that hunts down the worst offenders.

[[公司_OpenClaw]] 创始人 [[人物_Peter_Steinberger]] 同时丢出两条很务实的 agent 基建观点。第一条是依赖瘦身:OpenClaw 用 [[产品_photon]](一个跑编译后 Rust 的小型 WebAssembly)替掉了 [[产品_Sharp]] 和 [[产品_Jimp]],体积从 140MB 砍到 2MB。第二条是给 [[概念_Skill_File]] 作者的提醒:别在 skill 描述里写一本书,这些内容会被加载进每一次 context;让 agent 自己写得 token 高效一些,语法放松点。他还顺手写了一个 skill 专门揪"写最啰嗦"的 skill。

更多原推文 / More tweets:
- [Skill files that load books into context](https://x.com/steipete/status/2058917897590673525)

---

## 来源

- 原文链接: https://x.com/steipete/status/2058917897590673525
- 收录于今日 digest: [[2026-05-27 AI Builders Digest]]
