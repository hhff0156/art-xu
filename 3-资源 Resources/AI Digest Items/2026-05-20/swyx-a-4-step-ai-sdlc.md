---
date: 2026-05-20
type: ai-content-item
source_type: x
people: []
companies: []
products: []
models: []
concepts: []
url: https://x.com/swyx/status/2056877529991205072
tags:
  - ai-content-item
  - ai-source/x
generated_at: 2026-05-20T12:59:39.856Z
---
# [[3-资源 Resources/AI Digest wiki/人物/人物_Swyx]] — A 4-step AI SDLC

[原推 / Tweet](https://x.com/swyx/status/2056877529991205072) · [contextual got windsurfed](https://x.com/swyx/status/2056999228405346812) · [RSI is here](https://x.com/swyx/status/2056790544731484358)

Latent Space's Swyx (also at Cognition, AI Engineer, Temporal) wrote down his concrete recipe for an AI-driven SDLC: (1) keep ~50 tests in place with explicit instructions to add more, including computer-vision-based visual spot checks across mobile/desktop/iPad/ultrawide; (2) plan a refactor that isolates hot paths, adds proper logging and error boundaries; (3) explicitly allow breaking backward compatibility and map all remaining work before grinding through a slice, with periodic commit/deploy/test pauses; (4) periodically spot-check the deployed app and "/steer" bugs as they show up.

Latent Space 的 Swyx(同时也在 Cognition、AI Engineer、Temporal)写出了他这套 AI 驱动 SDLC 的具体配方:1)预先放好大约 50 个测试,并明确指示 agent 继续加测试,包括用 computer vision 在 mobile/desktop/iPad/ultrawide 上做视觉 spot check;2)做一轮规划,把 hot path 切成独立文件,加上规范的 logging 和 error boundary;3)明确允许打破向后兼容,先把剩余工作整体梳理清楚,再一片片推进,中间定时停下来 commit、部署和测试;4)定期对线上功能做 spot check,出现 bug 就用 /steer 现场纠偏。

#ai/devworkflow

---

## 来源

- 原文链接: https://x.com/swyx/status/2056877529991205072
- 收录于今日 digest: [[2026-05-20 AI Builders Digest]]
