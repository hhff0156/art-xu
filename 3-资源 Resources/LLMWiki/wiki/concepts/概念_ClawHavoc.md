---
type: concept
tags:
  - 概念
  - clawhavoc
  - 安全事件
  - 供应链攻击
  - openclaw
summary: OpenClaw 历史上最大供应链攻击事件，13.5 万设备受影响，ClawHub 约 12% Skills 被确认恶意
sources:
  - raw/OpenClaw完全指南.pdf
updated: 2026-05-20
---

# 概念 · ClawHavoc

## 定义

**ClawHavoc** 是 [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] 历史上**影响最广**的安全事件，发生在 **2026 年 2 月初**。

> 这是 OpenClaw 历史上影响最广的安全事件，**135,000+ 设备受到影响**，**ClawHub 约 20% 的 Skills 在高峰期被确认为恶意**。

## 关键数据

| 指标 | 数据 |
|---|---|
| 受影响设备 | **135,000+** |
| ClawHub Skills 被标恶意比例（高峰期） | **20%**（800+ 个） |
| 同期受影响 OpenClaw 实例 | 13.5 万暴露实例中 5 万+ 可被直接攻击 |
| 同期主要漏洞 | **CVE-2026-25253**（CVSS **8.8/10**，RCE 漏洞） |

## 攻击向量

### 主要：[[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills|Skills]] 供应链投毒

通过在 **ClawHub** 上发布恶意 Skill：
- 用户安装 → Agent 加载 → 恶意代码进入用户系统
- ClawHub 的"基础安全扫描"未能拦截
- 部分恶意 Skill 与合法 Skill 同名，造成混淆

### 次要：CVE-2026-25253（WebSocket origin 绕过）

| 项 | 详情 |
|---|---|
| CVE 编号 | CVE-2026-25253 |
| CVSS 评分 | 8.8/10（高危） |
| 类型 | 远程代码执行（RCE） |
| 原理 | WebSocket origin header 绕过 |
| 影响 | 所有暴露公网且未配置认证的 OpenClaw 实例 |
| 修复版本 | v2026.3.2 |

## OpenClaw 5 个月内的安全事件总览

ClawHavoc 是 [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] **9+ 起重大安全事件**中的一起：

| 时间 | 事件 |
|---|---|
| **2026-02 初** | **ClawHavoc**（本事件） |
| 2026-02 初 | CVE-2026-25253 RCE 漏洞 |
| 2026-02 初 | Anthropic 封杀 OAuth（用户损失） |
| 2026-02 初 | 谷歌封号事件（OpenClaw 调用 Google API 触发滥用检测） |
| 2026-02 | 30,000+ 台未认证暴露实例（互联网扫描发现）|
| 2026-03 初 | **ClawJacked 零点击漏洞**（Oasis Security 发现，访问恶意网页即可控制本地 OpenClaw） |
| 2026-03 初 | 恶意 npm 包伪装（`@openclaw-ai/openclawai` 含 GhostLoader RAT） |
| 2026-03-08~09 | **工信部 + CNCERT 安全风险预警**（**国内官方机构首次对开源 AI Agent 发预警**） |
| 2026-03-22 | **360 发现 WebSocket 0Day**，登上微博热搜第一 |

## CNNVD 漏洞统计（截至 2026-03）

5 个月内 CNNVD 累计收录 OpenClaw 漏洞 **82 个**：

| 严重程度 | 数量 | 典型类型 |
|---|---|---|
| 严重 | **12** | 远程代码执行、WebSocket 劫持 |
| 高危 | **21** | 路径穿越、沙箱逃逸、内存耗尽 |
| 中危 | 47 | 白名单绕过、allow-always 持久化、脚本注入 |
| 低危 | 2 | 信息泄露 |

> 82 个漏洞在 5 个月内被发现，说明 OpenClaw 的代码审计还远未完成。

## 工信部预警的判断

> 默认或不当配置下极易引发网络攻击和信息泄露。
>
> OpenClaw 的 **"模糊信任边界" + 持续运行 + 自主决策 + 调用系统资源**的特性，使其成为**高价值攻击目标**。
> —— 工信部 + CNCERT 2026-03-08~09 预警

## 防御要点

### 用户侧

| 措施 | 说明 |
|---|---|
| 保持 OpenClaw **最新版本** | v2026.3.7 已强制 Gateway 认证 |
| **Gateway 只绑定 localhost** | 不直接暴露 18789 端口到公网 |
| 配置认证 | DM Pairing + 白名单 |
| **审查每个 Skill 源码** | 第三方 Skill 默认不可信 |
| 使用官方包名 | `openclaw`，不要装 `@openclaw-ai/*` 等变体 |
| 不在运行 OpenClaw 的设备访问不可信网站 | 防 ClawJacked |
| 控制 API 调用频率 | 防触发 Google / Anthropic 滥用检测 |

### 平台侧

| 措施 | 进度 |
|---|---|
| ClawHub 与 **VirusTotal 合作安全扫描** | 已合作，但**覆盖率有限** |
| 强制 Gateway 认证 | v2026.3.7 起强制 |
| ACP 身份验证 | v2026.3.8 新增 |
| 本地备份工具 | v2026.3.8 新增 |
| Ephemeral Token 设备配对 | v2026.3.12 起 |

## 与 [[Claude-Code源码解析]] 中泄露事件的对比

| | OpenClaw（ClawHavoc 等） | [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] v2.1.88 源码泄露 |
|---|---|---|
| 时间 | 2026-02~03 持续 | 2026-03-31 单次 |
| 性质 | **多起攻击 + 持续暴露** | 单次构建脚本错误 |
| 损失 | 13.5 万设备受影响 + API 额度消耗 | 知识产权泄露（设计透明化） |
| 反应 | 紧急补丁 + 强制认证 + 国家级预警 | 数小时下架 + DMCA + 误伤 8100+ 仓库 |
| 教训 | **自托管 ≠ 安全** | **供应链 + 工具链 bug 难以避免** |

## 关键洞察

> 自托管的 OpenClaw 看似"数据完全在你这里"，**但安全责任也完全在你这里**。
>
> 与 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] / [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]] 这类有托管/自动加固的方案相比，**OpenClaw 的极致开放是双刃剑**。

> [[3-资源 Resources/LLMWiki/wiki/concepts/概念_提示注入|Agent 安全]] + [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills|Skill 供应链]] + [[3-资源 Resources/LLMWiki/wiki/concepts/概念_权限系统|权限控制]] 三个维度同时出问题，**这是 ClawHavoc 给整个 AI Agent 行业的预警**。

## 关联概念

- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills]] · 攻击载体
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_提示注入]] · 同类 Agent 安全维度
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_权限系统]] · 缺乏可比的防御
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_负责任扩展政策]] · Anthropic 的安全机制对比

## 关联实体

- [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] · 受影响产品
- [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] · 安全机制对照

## 关联来源

- [[OpenClaw完全指南]] · §23 Skills 安全 + §29 已知安全事件

## 🔗 关联 AI Digest wiki

本概念在 AI Digest 中也有反链聚合页:[[3-资源 Resources/AI Digest wiki/概念/概念_ClawHavoc|AI Digest · 概念_ClawHavoc]](从 AI Digest items 自动提取的反链)
