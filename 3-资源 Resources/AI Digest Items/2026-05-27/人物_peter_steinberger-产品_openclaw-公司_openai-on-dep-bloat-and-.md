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
  - 产品_Sharp
  - 产品_Jimp
  - 产品_photon
models: []
concepts:
  - 概念_Skill_File
tags:
  - ai-content-item
  - ai-source/x
generated_at: 2026-05-27T00:16:41.657Z
placeholder_links: true
---
# [[人物_Peter_Steinberger]] ([[产品_OpenClaw]] / [[公司_OpenAI]]) on dep bloat and writing leaner [[概念_Skill_File]]s

[[产品_OpenClaw]]'s [[人物_Peter_Steinberger]] posted two practitioner-grade notes. First, a concrete dependency purge: "[[产品_OpenClaw]]'s dependency purge continues. Killed [[产品_Sharp]] and [[产品_Jimp]]. Replaced it with [[产品_photon]], a small WebAssembly that runs compiled Rust for image processing. 2MB vs 140MB." Second, a craft note for anyone authoring [[概念_Skill_File]]s: "When you write skills, ask your agent to be token efficient, relax grammar. I see too many skills that write books in the skill description, and all that crap is loaded into every context." He's also shipped a skill that finds the worst offenders.
https://x.com/steipete/status/2058922222790525272
https://x.com/steipete/status/2058917897590673525

[[产品_OpenClaw]] 背后的 [[人物_Peter_Steinberger]] 今天有两条偏工程实战的内容。一条是依赖瘦身实录:"[[产品_OpenClaw]] 的依赖清理还在继续。干掉了 [[产品_Sharp]] 和 [[产品_Jimp]],换成 [[产品_photon]] —— 一个调用 Rust 编译产物的小型 WebAssembly,做图像处理。2MB 对 140MB。"另一条是给所有写 skill 的人:"写 [[概念_Skill_File]] 的时候,记得让你的 agent 走 token-efficient 风格,语法可以宽松点。我看到太多 skill 在 description 里写了一整本书,这些垃圾会被塞进每一次上下文。"他还顺手做了个 skill 专门揪出最严重的那些。
https://x.com/steipete/status/2058922222790525272
https://x.com/steipete/status/2058917897590673525

---

## 来源

- 收录于今日 digest: [[2026-05-27 AI Builders Digest]]
