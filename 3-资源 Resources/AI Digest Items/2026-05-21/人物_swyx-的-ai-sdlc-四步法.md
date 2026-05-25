---
date: 2026-05-21
type: ai-content-item
source_type: x
people:
  - 人物_swyx
companies:
  - 公司_Cognition
products:
  - 产品_Latent_Space
models: []
concepts: []
url: https://x.com/swyx/status/2056877529991205072
tags:
  - ai-content-item
  - ai-source/x
generated_at: 2026-05-20T23:10:55.643Z
---
# [[3-资源 Resources/AI Digest wiki/人物/人物_Swyx]] 的 AI SDLC 四步法

[[3-资源 Resources/AI Digest wiki/公司/公司_Cognition]] / [[3-资源 Resources/AI Digest wiki/产品/产品_Latent_Space]] 主理人 [[3-资源 Resources/AI Digest wiki/人物/人物_Swyx]] 写了他目前在用的"AI SDLC"四步流程:(1) 先铺 ~50 个测试,并指示 agent 持续往里加,包括用 computer vision 在 mobile/desktop/iPad/ultrawide 各种分辨率下对 e2e UI 做视觉抽检;(2) `/plan` 把热路径拆成更小的文件,顺手补上日志、错误边界,问"还有什么该为可维护性/性能/AI 编辑重构的";(3) 带着 plan 跑全程,允许打破向后兼容,但要分段 commit/部署/测试,中间不能停;(4) 上线后人工抽检功能,边跑边 `/steer` 修 bug。来源:[原推文](https://x.com/swyx/status/2056877529991205072)。

[[3-资源 Resources/AI Digest wiki/公司/公司_Cognition]] / [[3-资源 Resources/AI Digest wiki/产品/产品_Latent_Space]] host [[3-资源 Resources/AI Digest wiki/人物/人物_Swyx]] laid out his current "AI SDLC" in four steps: (1) seed ~50 tests with standing instructions for the agent to grow the set, including computer-vision spot-checks of e2e UI at mobile/desktop/iPad/ultrawide; (2) `/plan` to split hot paths into smaller files and add logging plus error boundaries, asking "what else should we refactor for maintainability/performance/AI editing?"; (3) execute the plan end-to-end, allow breaking backwards compatibility, but stop periodically to commit/deploy/test without ending the run; (4) keep spot-checking deployed functionality and `/steer` bugs live. Source: [tweet](https://x.com/swyx/status/2056877529991205072). #ai/agents #ai/coding

---

## 来源

- 原文链接: https://x.com/swyx/status/2056877529991205072
- 收录于今日 digest: [[2026-05-21 AI Builders Digest]]
