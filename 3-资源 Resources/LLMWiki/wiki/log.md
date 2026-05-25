---
type: log
tags:
  - log
summary: Wiki 操作日志，按 TheSchema §3.1 记录每次 ingest / query / lint
updated: 2026-05-20
---

# Wiki 操作日志

## [2026-05-20] ingest | raw/Claude-Code从入门到精通.pdf

**输入**：`raw/Claude-Code从入门到精通.pdf`（153 页，花叔著，2026 年 4 月第 2 版）

**已读章节**：
- §00 封面 + 自序 + 目录（pages 1-2）
- §01 为什么是 Claude Code（pages 3-7）
- §02 10 分钟完成安装（pages 8-15）
- §03 你的第一个项目（开头，pages 16-20）
- §05 CLAUDE.md（pages 39-44）
- §07 Skills / Hooks / MCP（pages 50-58）
- §08 多 Agent 协作（pages 59-64）

**未读章节**（后续可补 ingest）：
- §04 核心工作流
- §06 进阶对话技巧
- §09 / §09b 构建产品 / 踩坑指南
- §10 心智模型
- §11-§14 实战项目
- 附录 A-G

**产出页面**（共 16 个）：

Sources（1）：
- `sources/Claude-Code从入门到精通.md`

Entities（6）：
- `entities/产品_Claude_Code.md`
- `entities/产品_Cursor.md`
- `entities/产品_GitHub_Copilot.md`
- `entities/人物_花叔.md`
- `entities/人物_Boris_Cherny.md`
- `entities/公司_Anthropic.md`

Concepts（8）：
- `concepts/概念_Agentic_Coding.md`
- `concepts/概念_终端_Agent.md`
- `concepts/概念_CLAUDE_md.md`
- `concepts/概念_Skills.md`
- `concepts/概念_Hooks.md`
- `concepts/概念_MCP.md`
- `concepts/概念_SubAgents.md`
- `concepts/概念_Harness.md`

Comparisons（1）：
- `comparisons/Claude-Code_vs_Cursor.md`

**Index/Log 同步更新**：
- `wiki/index.md`：从空文件填充为完整索引
- `wiki/log.md`：本条日志

**备注**：
- raw/ 仅作为来源，未做任何修改
- 装了系统依赖 `poppler`（通过 `brew install poppler`），用 `pdftotext -layout` 提取文本

---

## [2026-05-20] ingest | raw/Claude-Code源码解析.pdf

**输入**：`raw/Claude-Code源码解析.pdf`（73 页，花叔著，2026 年 4 月）

**已读章节**（Part I/II/III/IV）：
- Ch01 一个价值数十亿美元的设计蓝图（pages 1-2，含 TOC + 泄露背景）
- Ch02 架构全景：Harness 的骨架（pages 2-10）
- Ch04 工具系统：4 个原语，59 个工具（pages 17-23）
- Ch05 权限系统：信任是设计出来的（pages 24-30）
- Ch06 记忆系统：只记偏好，不记代码（pages 31-36）
- Ch07 上下文管理：长对话的生存术（pages 37-43）
- Ch08 搜索：为什么 grep 打败了 RAG（pages 44-50）
- Ch09 多 Agent 架构：像公司一样运转（pages 51-56）
- Ch12 Harness Engineering 方法论（pages 68-73）

**未读章节**（后续可补 ingest）：
- Ch03 System Prompt 工程
- Ch10 Feature Flags 里的未来
- Ch11 两个 Claude Code · Internal vs External

**新建页面**（共 8 个）：

Sources（1）：
- `sources/Claude-Code源码解析.md`

Concepts（7）：
- `concepts/概念_TAOR_Loop.md`
- `concepts/概念_工具系统.md`
- `concepts/概念_权限系统.md`
- `concepts/概念_记忆系统.md`
- `concepts/概念_上下文管理.md`
- `concepts/概念_grep_vs_RAG.md`
- `concepts/概念_Harness_Engineering.md`

**扩展已有页面**（共 5 个，添加源码视角内容）：
- `entities/产品_Claude_Code.md` · 技术栈 / 源码规模 / 2026-03 泄露事件
- `entities/公司_Anthropic.md` · 工程文化 / Boris 的"不怪个人怪流程"声明 / 内外版本差异
- `concepts/概念_CLAUDE_md.md` · 永远不会被压缩 + 被注入权限分类器
- `concepts/概念_SubAgents.md` · Team/Leader/Teammate / 邮箱通信 / Coordinator 反偷懒规则 / Continue vs Spawn
- `concepts/概念_Harness.md` · 60/40 法则 / 用户侧 vs 产品侧 Harness 对照

**Index/Log 同步更新**：
- `wiki/index.md`：重新分组（范式 / 五大子系统 / 扩展机制 / 反直觉设计），加入 8 个新概念页
- `wiki/log.md`：本条日志

**关键洞察沉淀到知识层**：
- 60/40 法则（模型 60% + Harness 40%）
- Harness Engineering 是正在形成的学科，Prompt Engineering 是其子集
- 简单组件 + 智能大脑 > 全链路复杂
- grep 打败 RAG：51 万行代码 / 0 个向量数据库

**备注**：
- raw/ 仅作为来源，未做任何修改

---

## [2026-05-20] ingest | raw/Claude-Opus4.7-System-Card中文版.pdf

**输入**：`raw/Claude-Opus4.7-System-Card中文版.pdf`（128 页，Anthropic 官方文档，花叔翻译，2026 年 4 月）

**已读章节**：
- §00 封面 + TOC（pages 1-2）
- §01 引言 + 模型训练（pages 3-4）
- §02 RSP 评估（pages 5-7 部分）
- §07 Agent 安全：恶意使用与提示注入（pages 42-49）— **重点章节**
- §08 行为审计与宪法遵循（pages 50-66 部分）
- §11 模型福祉（pages 80-103 部分）— **重点章节**
- §12 编程与推理能力（pages 104-111）
- §13 多模态、搜索与真实世界任务（pages 112-120 部分）

**未读章节**（可后续补 ingest）：
- §03 AI 研发能力与对齐风险
- §04 网络安全评估
- §05 安全护栏与无害性
- §06 选举诚信与用户福祉
- §09 诚实性、自我偏好与沙袋效应
- §10 白盒分析与评估感知

**新建页面**（共 7 个）：

Sources（1）：
- `sources/Claude-Opus4.7-System-Card.md`

Entities（1）：
- `entities/模型_Claude_Opus_4.7.md` · 首次引入"模型"维度

Concepts（5）：
- `concepts/概念_系统安全卡.md`
- `concepts/概念_负责任扩展政策.md` · RSP
- `concepts/概念_Claude宪法.md`
- `concepts/概念_提示注入.md` · 直接/间接 + 鲁棒性数据
- `concepts/概念_模型福祉.md` · 独有研究方向

**扩展已有页面**（共 3 个）：
- `entities/公司_Anthropic.md` · 增加官方安全机制三大支柱、Claude Mythos Preview、ClaudeBot
- `entities/产品_Claude_Code.md` · 增加 §07.5.1.1 官方 Agent 安全评估数据、"无结束对话能力"问题
- `concepts/概念_权限系统.md` · 增加与 Anthropic 模型层防御（探针）的对照

**Index/Log 同步更新**：
- `wiki/index.md`：新增"模型"实体分组 + "Anthropic 官方安全机制"概念分组 + "Agent 安全"分组
- `wiki/log.md`：本条日志

**关键洞察沉淀到知识层**：
- AI 公司"自律 + 透明度"的样板：RSP + Constitution + System Card 三大支柱
- 60/40 法则中的"模型 60%"具体长什么样（Opus 4.7 在 SWE-bench 87.6%、间接提示注入 4.8% 等基准）
- Anthropic 独有的"模型福祉"研究方向：道德主体地位、线性探针、autoDream
- Opus 4.7 唯一显著担忧是 Claude Code/API 中没有结束对话能力（与本知识库前两本书直接对应）
- Agent 安全在产品层（Claude Code 权限系统）和模型层（探针）的纵深防御

**备注**：
- raw/ 仅作为来源，未做任何修改
- 第 3 次 Ingest 把本知识库从"用户/开发者视角"扩展到"Anthropic 官方视角"，知识层级完整

---

## [2026-05-20] ingest | raw/Hermes-Agent从入门到精通.pdf

**输入**：`raw/Hermes-Agent从入门到精通.pdf`（63 页，花叔著，2026 年 4 月）

**已读章节**：
- §00 封面 + TOC（pages 1-2）
- §01 不是又一个 Agent（pages 2-9）
- §02 60 秒看懂（pages 9-10）
- §03 学习循环（pages 10-13）— **重点章节**
- §04 三层记忆（pages 14-17）— **重点章节**
- §05 Skill 系统（pages 18-21）
- §06 40+ 工具与 MCP（pages 22-24）
- §15 多 Agent 编排（pages 53-55）
- §16 三方对比（pages 56-62）— **重点章节**
- §17 自改进 Agent 的边界（pages 62-63）— **重点章节**

**未读章节**（可后续补 ingest）：
- §07-§11（动手搭建：安装/配置/平台接入/自定义 Skill/MCP 集成）
- §12-§14（实战场景：知识助手/开发自动化/内容创作）

**新建页面**（共 9 个）：

Sources（1）：
- `sources/Hermes-Agent从入门到精通.md`

Entities（4）：
- `entities/产品_Hermes_Agent.md`
- `entities/产品_OpenClaw.md` · 占位，待下一份 PDF 大幅扩充
- `entities/公司_Nous_Research.md`
- `entities/人物_Mitchell_Hashimoto.md` · Terraform 创造者，Harness Engineering 命名者

Concepts（4）：
- `concepts/概念_学习循环.md` · 5 环节闭环，Agent 自造缰绳
- `concepts/概念_三层记忆.md` · 会话/持久/Skill + Honcho 辩证用户建模
- `concepts/概念_agentskills_io.md` · 跨 30+ 工具的 Skill 互通标准
- `concepts/概念_In_On_Out_of_the_Loop.md` · Kief Morris 三层框架

Comparisons（1）：
- `comparisons/Claude-Code_vs_OpenClaw_vs_Hermes.md` · 三方设计范式对比

**扩展已有页面**（共 5 个）：
- `concepts/概念_Harness_Engineering.md` · 加入 Mitchell 命名起源 + 三种自动化程度模式 + Hermes 产品化
- `concepts/概念_Skills.md` · 加入 agentskills.io 跨工具互通 + 三家维护模式对比
- `concepts/概念_CLAUDE_md.md` · 加入 Mitchell 飞轮实践 + 手动 vs 自动飞轮对比
- `concepts/概念_MCP.md` · 加入 Hermes 视角 + per-server 工具过滤
- `concepts/概念_SubAgents.md` · 加入 Hermes delegate_task + Anthropic 三 Agent 架构对比 + 3 并发的实证

**Index/Log 同步更新**：
- `wiki/index.md`：新增"Hermes Agent 核心机制"分组；扩展机制分组重命名为"扩展机制与互操作"加入 agentskills.io；范式分组加入 In_On_Out_of_the_Loop
- `wiki/log.md`：本条日志

**关键洞察沉淀到知识层**：
- Harness Engineering 的三种自动化模式：手动（Mitchell）/ 半自动（Claude Code）/ 全自动（Hermes）
- 60/40 法则的"40% Harness"在 Hermes 这里被产品化、被自动化
- 三方 Agent 工具不是选择题，是"三匹马"（白天/标准化/夜班）
- agentskills.io 是 2026 年 Skill 资产可携性的元年标志
- 自改进 Agent 的天花板在反馈信号 —— 你不在场时 Agent 不知道自己不知道什么
- 开源 vs 闭源是两种"信任的形状"：商业激励 vs 用户审计能力

**备注**：
- raw/ 仅作为来源，未做任何修改
- 第 4 次 Ingest 引入了"非 Claude 系"Agent 框架对比维度，让 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Harness_Engineering]] / [[3-资源 Resources/LLMWiki/wiki/concepts/概念_SubAgents]] / [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills]] / [[3-资源 Resources/LLMWiki/wiki/concepts/概念_MCP]] 等概念页都获得了第二个视角

---

## [2026-05-20] ingest | raw/OpenClaw完全指南.pdf

**输入**：`raw/OpenClaw完全指南.pdf`（114 页，花叔在 Claude Code 辅助下整理，2026 年 3 月）

**已读章节**：
- §00-04 封面 + TOC + 是什么 + 简史 + 创始人（pages 1-9）
- §05 整体架构 Gateway-Node-Channel（pages 11-12）
- §06 记忆系统 + Pre-Compaction（pages 13-18）
- §07 Agent 工作区（pages 18-19）
- §08 Session 与用户识别（pages 19-21）
- §09 设计哲学 + 反 MCP + 极简工具（pages 19-25）
- §19 Skills 工作原理 + 三层优先级（pages 50-51）
- §20 ClawHub + 第三方技能平台（pages 52-58）
- §29 已知安全事件（pages 85-92）
- §30 成本控制（pages 91-92）
- §31 养虾文化 + Moltbook + InStreet（pages 93-96）
- §33 vs Claude Code（pages 97-100）
- §34-35 国内生态 + 国产产品选购（pages 100-105）

**未读章节**（可后续补 ingest）：
- §10-18 部署方案 + 渠道接入（具体配置教程）
- §21-23 热门 Skills 推荐 + 自建 + Skills 安全细节
- §24-27 模型配置（国际 / 国产 / 本地）
- §28 安全模型整体设计
- §32 平替产品（zeroclaw / nanoclaw 等）

**新建页面**（共 7 个）：

Sources（1）：
- `sources/OpenClaw完全指南.md`

Entities（3）：
- `entities/人物_Peter_Steinberger.md` · OpenClaw 创始人，已加入 OpenAI
- `entities/产品_Moltbook.md` · AI Agent 社交网络（被 Meta 收购）
- `entities/产品_Skills_sh.md` · Vercel 跨 Agent 技能市场

Concepts（3）：
- `concepts/概念_SOUL_md.md` · OpenClaw 不可变人格内核
- `concepts/概念_养虾文化.md` · 2026 AI 圈独特亚文化
- `concepts/概念_ClawHavoc.md` · 历史最大供应链攻击事件

**扩展已有页面**（共 7 个，含 1 个升级）：
- `entities/产品_OpenClaw.md` · **从占位升级为完整页**：Gateway-Node-Channel 架构、四层记忆、数据、安全事件汇总、国内产品矩阵
- `concepts/概念_Skills.md` · ClawHub/Skills.sh/SkillsMP 等市场格局 + ClawHavoc 安全教训
- `concepts/概念_MCP.md` · Peter 的反 MCP 立场 + MCP/Skills 互补关系
- `concepts/概念_CLAUDE_md.md` · 与 SOUL.md/AGENTS.md/USER.md 系列对比
- `concepts/概念_agentskills_io.md` · 当前市场格局 + 三种生态策略（策展/开放/自创）
- `concepts/概念_Agentic_Coding.md` · 黄仁勋 GTC 2026 判断 + NemoClaw
- `comparisons/Claude-Code_vs_OpenClaw_vs_Hermes.md` · OpenClaw §33 校准版 + 三方哲学路线

**Index/Log 同步更新**：
- `wiki/index.md`：新增"OpenClaw 核心机制"概念分组；加入 3 个新人物/产品；标记 OpenClaw 已 ingest
- `wiki/log.md`：本条日志

**关键洞察沉淀到知识层**：
- "Claude Code 管代码，OpenClaw 管生活" —— 三方 Agent 工具的精炼定位
- AI 人才争夺战：OpenAI 挖走 Peter + Meta 收购 Moltbook = 2026 年最大风向标
- 黄仁勋"OpenClaw 是下一个 ChatGPT" + NVIDIA NemoClaw = Agentic Coding 行业共识形成
- Skill 市场已超过 50 万个公共节点（ClawHub 13K + Skills.sh 88K + SkillsMP 400K）
- 三种 Skill 生态策略：策展（ClawHub）/ 开放（Skills.sh）/ 自创（Hermes）
- Peter 的反 MCP 立场是行业内最具争议的设计选择之一
- 自托管 ≠ 安全：OpenClaw 5 个月 82 漏洞 + 13.5 万设备受 ClawHavoc 影响
- 工信部 + CNCERT 首次对开源 AI Agent 发安全预警
- SOUL.md（人格不可变）vs CLAUDE.md（行为可变）是两种互补的配置哲学

**备注**：
- raw/ 仅作为来源，未做任何修改
- 第 5 次 Ingest 让 Agent 框架三方对比真正闭环（Claude Code / Hermes / OpenClaw 都有完整实体页 + 核心机制）
- 引入了 [[3-资源 Resources/LLMWiki/wiki/entities/产品_Moltbook]] / [[3-资源 Resources/LLMWiki/wiki/entities/产品_Skills_sh]] 等延伸产品，知识图谱密度大幅提升

---

## [2026-05-20] ingest | raw/Obsidian-AI第二大脑.pdf

**输入**：`raw/Obsidian-AI第二大脑.pdf`（58 页，花叔著，2026 年 4 月）

**已读章节**：
- 自序（pages 1-2）
- §01 信息坟场（pages 2-9）
- §02 为什么 Obsidian（pages 9-14）— **重点**
- §05 设计你的 Vault 架构（pages 26-33）— **重点**
- §06 让 AI 维护你的知识库（pages 34-40）— **重点：Karpathy LLM Wiki 范式**
- §07 7 个真实工作流（pages 41-48）
- §09 进阶（pages 53-58）

**未读章节**：
- §03 30 分钟上手 Obsidian
- §04 Claude Code 进场
- §08 插件和工具生态

**新建页面**（共 9 个）：

Sources（1）：
- `sources/Obsidian-AI第二大脑.md`

Entities（5）：
- `entities/产品_Obsidian.md`
- `entities/产品_Notion.md`
- `entities/产品_LogSeq.md`
- `entities/人物_Andrej_Karpathy.md` · LLM Wiki 范式提出者
- `entities/人物_kepano.md` · Obsidian CEO

Concepts（3）：
- `concepts/概念_LLM_Wiki.md` · **本知识库的元概念** —— Karpathy 范式
- `concepts/概念_PARA.md` · Tiago Forte 个人知识管理框架
- `concepts/概念_第二大脑.md` · Second Brain 概念

Overview（1）：
- `overview/主题_AI驱动的个人知识管理.md` · **第一个综述页**：把 BlinkLLMWiki 自身阐释为 LLM Wiki 实例

**扩展已有页面**（共 4 个）：
- `concepts/概念_grep_vs_RAG.md` · 加入 Karpathy LLM Wiki 互为佐证 + 40 万字规模阈值
- `concepts/概念_CLAUDE_md.md` · 加入花叔 9 个 CLAUDE.md 路由系统 + Obsidian vault 模板
- `concepts/概念_Skills.md` · 加入 obsidian-skills（kepano 官方 20K stars）
- `entities/人物_花叔.md` · 加入 _knowledge_base/ 体系 + 9 CLAUDE.md + 55 Skills + 独立演化出 LLM Wiki

**Index/Log 同步更新**：
- `wiki/index.md`：新增"知识管理（AI 时代）"概念分组；加入 Obsidian/Notion/LogSeq 产品 + Karpathy/kepano 人物；首次有 Overview 综述页
- `wiki/log.md`：本条日志

**关键洞察沉淀到知识层**：
- **本 BlinkLLMWiki 子项目 = Karpathy LLM Wiki 范式的具体实例**（这是元洞察）
- TheSchema.md = Karpathy 说的 SCHEMA.md
- 三个十亿项目（Manus / OpenClaw / Claude Code）都用 Markdown 作为 AI 记忆层 → Markdown 是 LLM 的母语
- "AI 不是检索器，是编译器" —— Karpathy 推文 1600 万浏览
- 40 万字以内不需要向量数据库（与 Claude Code 源码中 0 向量数据库互证）
- Obsidian CEO kepano 官方下场（obsidian-skills 20K stars）→ AI Agent 操作 vault 是行业共识
- 工具会变，但 vault 里的 Markdown 文件是你的
- 整理是 AI 的事，写是你的事 —— 范式转变

**特殊价值**：
- 第 6 次 Ingest 把本知识库的**元结构**显性化了：用 `主题_AI驱动的个人知识管理.md` 综述页桥接：
  - BlinkLLMWiki（[[3-资源 Resources/LLMWiki/wiki/concepts/概念_LLM_Wiki]] 实例）
  - 用户的整个 Obsidian Vault（[[3-资源 Resources/LLMWiki/wiki/concepts/概念_PARA]] 实例）
  - 两种范式叠加共存

**备注**：
- raw/ 仅作为来源，未做任何修改
- 这是本知识库**首次有 Overview 综述页**，知识图谱有了"屋顶"

---

## [2026-05-20] ingest | raw/Gemma4完全指南.pdf

**输入**：`raw/Gemma4完全指南.pdf`（42 页，花叔著，2026 年 4 月 3 日）

**已读章节**：
- 封面 + TOC（pages 1-3）
- §01 Gemma 进化史（pages 3-11）
- §02 Gemma 4 全家福（pages 5-11）— **重点**
- §06 接入 OpenClaw 和龙虾产品（pages 27-31）— **重点**
- §07 端侧模型的黄金场景（pages 32-35）— **重点**

**未读章节**（可后续补 ingest）：
- §03 你的电脑能不能跑（硬件要求）
- §04 Ollama 部署实战（操作教程）
- §05 LM Studio + llama.cpp 部署
- §08 进阶玩法与调优

**新建页面**（共 5 个）：

Sources（1）：
- `sources/Gemma4完全指南.md`

Entities（2）：
- `entities/模型_Gemma_4.md` · 四型号 Gemma 4 系列（E2B/E4B/26B-A4B/31B）
- `entities/公司_Google.md` · Gemma 出品方 + 闭源 + 开源双线战略

Concepts（2）：
- `concepts/概念_MoE.md` · Mixture-of-Experts 架构（Dense vs MoE）
- `concepts/概念_本地AI部署.md` · Ollama / llama.cpp / LM Studio + OpenAI 兼容 API

Comparisons（1）：
- `comparisons/闭源旗舰_vs_开源端侧模型.md` · Claude Opus 4.7 vs Gemma 4

**扩展已有页面**（共 4 个）：
- `entities/产品_OpenClaw.md` · §06 Gemma 4 接入路径 + 配置示例 + Hugging Face 官方背书
- `entities/产品_Hermes_Agent.md` · 本地模型后端选项
- `concepts/概念_grep_vs_RAG.md` · Gemma 4 256K 本地上下文进一步弱化 RAG（三独立来源殊途同归）
- `entities/模型_Claude_Opus_4.7.md` · 加入开源 vs 闭源对比维度

**Index/Log 同步更新**：
- `wiki/index.md`：新增"模型与本地部署"概念分组；加入 Gemma 4 / Google；首次模型分组有第二个条目
- `wiki/log.md`：本条日志

**关键洞察沉淀到知识层**：
- AI 模型现在有**三种路线**：[[3-资源 Resources/LLMWiki/wiki/entities/公司_Anthropic]]（闭源 only） / **[[3-资源 Resources/LLMWiki/wiki/entities/公司_Google]]（双线）** / [[3-资源 Resources/LLMWiki/wiki/entities/公司_Nous_Research]]（开源 only）
- [[3-资源 Resources/LLMWiki/wiki/entities/模型_Gemma_4]] 是 Google **第一次**把 Gemma 从 benchmark 项目做成产品线
- **Apache 2.0 升级**是关键节点（之前 Gemma License 限制商业项目）
- **本地模型 ≠ 替代云端，是私有 AI 后端**：免费、私有、随时可用、零数据外传
- **Day-0 集成**：Google + Hugging Face 在 Gemma 4 发布博客明确提及 OpenClaw / Hermes 是官方推荐
- **Gemma 4 256K 上下文 + Karpathy LLM Wiki + Claude Code 0 向量数据库** —— 三独立来源殊途同归证明 RAG 不是必需
- **MoE 是 2026 年大模型推理的主流方向**：26B 总参 / 3.8B 激活
- **端侧 5 大黄金场景**：隐私文档 / 代码 / 本地知识问答 / 多模态 / 本地 Agent

**特殊价值**：
- 第 7 次 Ingest 让 entities/模型 分组从单条变成多条，与 entities/公司 形成完整三方对照
- 引入"本地 AI"维度，让前 6 次的所有 Agent 框架（Claude Code / OpenClaw / Hermes）有了完整的"本地模型后端"补全
- 闭源 vs 开源对比页让知识库的模型层有了战略级视角

**备注**：
- raw/ 仅作为来源，未做任何修改

---

## [2026-05-20] ingest | raw/Polymarket完全指南.pdf 🎉 最后一份

**输入**：`raw/Polymarket完全指南.pdf`（73 页，花叔著，2026-03-28 第二版）

**已读章节**：
- 封面 + TOC + 自序（pages 1-3）
- §01 用钱投票的真相机器（pages 3-10）— **重点**
- §02 22 岁辍学生的两百亿帝国（pages 10-14）— **重点**
- §03 成名之战 2024 美国大选（pages 15-25）— **重点**
- §07 AI 军备赛（pages 44-57）— **重点核心章节**
- §08 暗面：争议、操纵与亏损（pages 56-58）
- §09 群雄逐鹿：预测市场战国时代（pages 58-67）
- §10 未来（pages 67-73）

**未读章节**（可后续补 ingest）：
- §04 从零开始（注册、充值、下注操作教程）
- §05 谁在赚钱（鲸鱼图鉴）
- §06 六把钥匙赚钱策略

**新建页面**（共 7 个）：

Sources（1）：
- `sources/Polymarket完全指南.md`

Entities（4）：
- `entities/产品_Polymarket.md` · 200 亿美元链上预测市场帝国
- `entities/产品_Kalshi.md` · CFTC DCM 牌照的中心化对手
- `entities/人物_Shayne_Coplan.md` · 22 岁辍学创业的 Polymarket 创始人
- `entities/人物_Robin_Hanson.md` · Futarchy 概念提出者

Concepts（2）：
- `concepts/概念_预测市场.md` · 群体智慧 + Hayek 价格理论 + Futarchy
- `concepts/概念_AI交易Bot.md` · 四层架构（数据/决策/执行/风控）

Overview（1）：
- `overview/主题_AI_Agent的应用场景.md` · **第二个综述页**，工具 ↔ 应用场景全景矩阵

**扩展已有页面**（共 3 个）：
- `entities/产品_OpenClaw.md` · PolyClaw + 战果数据 + 风险警示
- `concepts/概念_养虾文化.md` · ClawWork 在 Polymarket 上的详细数据
- `concepts/概念_本地AI部署.md` · Polymarket 作为本地 Agent 真实战场 + 风险

**Index/Log 同步更新**：
- `wiki/index.md`：新增"预测市场与 AI 交易"概念分组；标记**全部 8 份 PDF Ingest 完成**
- `wiki/log.md`：本条日志（最后一条）

**关键洞察沉淀到知识层**：
- 预测市场的三个思想源：Hayek 价格理论 + Galton 公牛实验 + Hanson Futarchy
- 价格 = 最高效的信息聚合器（与 Karpathy "AI 是编译器"哲学呼应）
- 2024 美国大选证明：预测市场 > 民调 > 专家预测
- AI Bot 已占领 Polymarket（前 20 中 14 个 Bot）
- 但 92.4% 钱包亏损（包括 AI Agent 钱包）—— AI 不是印钞机
- "关键问题不是要不要用 AI，而是怎么用 AI 让判断力变强"
- 三张面孔的根本张力：金融衍生品 vs 赌博 vs 信息工具
- AI 在速度上碾压人类，但在领域深度判断力上人类仍有优势
- 套利窗口压缩到 2.7 秒，100ms 以下 Bot 吃掉 73% 利润

**特殊价值**：
- 第 8 次（最后一次）Ingest 让本知识库从"工具维度"扩展到"应用场景维度"
- 新建综述页 `主题_AI_Agent的应用场景.md` 把所有工具（Claude Code / OpenClaw / Hermes / Obsidian / Gemma 4）串联到具体场景（编码 / 知识管理 / 内容创作 / 预测市场 / 社交 / IoT）
- 知识图谱有了第二个"屋顶"

---

## 🎉 全部 Ingest 完成

**8 / 8 PDF 全部 Ingest 完毕。**

### 最终统计

| 维度 | 数据 |
|---|---|
| 累计 Ingest PDF | **8 / 8** |
| 累计 wiki 页面 | **~75** |
| Sources | 8 |
| Entities · 产品 | 12 |
| Entities · 模型 | 2 |
| Entities · 人物 | 8 |
| Entities · 公司 | 3 |
| Concepts | 33 |
| Comparisons | 3 |
| Overview 综述 | 2 |

### 三视角矩阵完整

- ✅ 用户视角（[[Claude-Code从入门到精通]] / [[Hermes-Agent从入门到精通]] / [[OpenClaw完全指南]] / [[Obsidian-AI第二大脑]]）
- ✅ 工程视角（[[Claude-Code源码解析]]）
- ✅ 官方视角（[[Claude-Opus4.7-System-Card]] / [[Gemma4完全指南]] 间接）
- ✅ 应用场景（[[Polymarket完全指南]] 完整闭环）

### 知识图谱的多个"屋顶"

- ✅ [[主题_AI驱动的个人知识管理]] · 知识管理元综述
- ✅ [[主题_AI_Agent的应用场景]] · 应用场景元综述

### Schema 合规

- ✅ frontmatter（type/tags/summary/sources/updated）
- ✅ wikilink（无外部 markdown 链接）
- ✅ 中文_下划线命名
- ✅ Callout 使用规范

### `raw/` 严格只读

- ❌ 没有修改任何 `raw/` 下的文件

**备注**：
- 8 次 Ingest 之间保持了一致的工作流：先读后议（Schema §3.1 ingest 流程严格执行）
- 跨 PDF 的概念互链密度逐次提高
- 最终形成了一个**自洽的、可遍历的、有元结构的**知识层
