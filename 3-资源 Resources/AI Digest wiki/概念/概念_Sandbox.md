---
type: ai-entity
category: 概念
name: Sandbox
slug: 概念_Sandbox
status: has-content
created: 2026-05-27
last_updated: 2026-05-27
tags: [ai-digest, 概念]
placeholder_links: true
---

# Sandbox

类别:**概念**

## TL;DR

为 AI agent 专属配置的**隔离执行环境**，提供独立的计算资源（本地 CPU / RAM / 磁盘）、独立身份（银行账户、电话号码、信用卡额度上限）和网络上下文。类比"给数字员工配一台专属电脑"——agent 可以在有边界、有权限控制的环境里执行真实任务，而无需使用宿主系统的凭证或共享基础设施。

[[人物_Ivan_Burazin]]（[[公司_Daytona]] CEO）的核心论点：标准公有云（[[公司_AWS]]、[[公司_Azure]]）使用网络挂载硬盘，IOPS 仅有几十万级，无法满足 agent 规模任务的需求；Daytona 的 sandbox 直接用每台机器本地的 CPU/内存/磁盘，IOPS 达几千万级，并为此抛弃了 [[产品_Kubernetes]]，自研调度器。

## 为什么 agent 需要自己的 Sandbox

[[人物_Ivan_Burazin]] 用自己准备董事会汇报的经历说明：他让 [[产品_Claude]] 帮他从银行账户取数据，Claude 平静地要求他提供登录凭证。这一刻让他意识到，agent 不能共用宿主的账号，必须有属于自己的数字身份和权限边界。

解决方案：给 agent 配置——
- 专属 sandbox 计算环境（独立 CPU/内存/磁盘）
- 独立银行账户
- 独立电话号码（用于 2FA）
- 有每日上限的信用卡（如 $100/天）

## 公有云的局限

| 维度 | 标准公有云（AWS/Azure） | Sandbox 专用（Daytona 模式） |
|---|---|---|
| 存储 | 网络挂载硬盘 | 本地磁盘 |
| IOPS | 数十万 | 数千万 |
| 适用场景 | 静态/批量工作负载 | agent 实时交互任务 |
| 调度器 | Kubernetes | 自研 |

## 🔗 关联实体

- [[人物_Ivan_Burazin]] — Sandbox 核心倡导者
- [[公司_Daytona]] — 代表性 sandbox 基础设施产品
- [[概念_Agent]] — sandbox 的使用方
- [[公司_AWS]] · [[公司_Azure]] — 被指出局限性的对比对象
- [[产品_Kubernetes]] — 被 Daytona 抛弃、以自研调度器替代
