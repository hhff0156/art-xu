---
date: 2026-05-27
type: ai-content-item
source_type: x
people:
  - 人物_Peter_Steinberger
companies:
  - 公司_OpenAI
products:
  - 产品_OpenClaw
models: []
concepts: []
url: https://x.com/steipete/status/2058922222790525272
tags:
  - ai-content-item
  - ai-source/x
generated_at: 2026-05-26T23:31:31.874Z
placeholder_links: true
---
# [[人物_Peter_Steinberger]] — [[产品_OpenClaw]] / [[公司_OpenAI]]

[[人物_Peter_Steinberger]], one of the people building on [[产品_OpenClaw]] (and at [[公司_OpenAI]]), reported a fairly extreme dependency cut: he replaced Sharp and Jimp in [[产品_OpenClaw]] with `photon`, a small WebAssembly module that ships compiled Rust for image processing — 2MB versus 140MB ([tweet](https://x.com/steipete/status/2058922222790525272)). In a separate post, he made a practical point about skill authoring that's easy to miss: "when you write skills, ask your agent to be token efficient, relax grammar. I see too many skills that write books in the skill description, and all that crap is loaded into every context." He shipped a skill that grades other skills on this and surfaces the worst offenders ([tweet](https://x.com/steipete/status/2058917897590673525)). #ai/skills #ai/tooling

在 [[产品_OpenClaw]] 上写代码、同时也在 [[公司_OpenAI]] 的 [[人物_Peter_Steinberger]] 干了一件相当激进的依赖清理:把 [[产品_OpenClaw]] 里的 Sharp 和 Jimp 全删掉,换成 `photon`,一个跑编译过的 Rust 来做图像处理的小型 WebAssembly,体积从 140MB 直接压到 2MB([tweet](https://x.com/steipete/status/2058922222790525272))。另一条 post 里他提了一个写 skill 时很容易忽略的实操要点:"写 skill 的时候,记得让你的 agent 节省 token,语法放宽一点。我看到太多 skill 在描述里写成长篇大论,而这些垃圾会被加载进每一轮 context。"他还顺手做了一个 skill,专门去给别的 skill 打分,把最罗嗦的那几个揪出来([tweet](https://x.com/steipete/status/2058917897590673525))。 #ai/skills #ai/tooling

---

## 来源

- 原文链接: https://x.com/steipete/status/2058922222790525272
- 收录于今日 digest: [[2026-05-27 AI Builders Digest]]
