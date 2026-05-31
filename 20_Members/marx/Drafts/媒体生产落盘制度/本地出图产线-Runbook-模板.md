---
title: <成员/机器> 本地出图产线 Runbook
type: pipeline-runbook
member: <你的用户名>
modality: image-local
stack: ComfyUI
status: template
tags: [media-pipeline, runbook, local-gpu]
---

> [!note]+ ⏸ 暂缓件（未来）：ComfyUI / 本地 GPU **尚未配置**
> 当前出图走云端（GPT-image-2 + Nano Banana），见《云端出图模型脾气手册》。**本模板留待 ComfyUI 上线后启用**——GPU 集群已购，迟早用得上，先存着。下面内容是 ComfyUI 配好后的目标形态。
> 目标是让**一个新人照着这份文档 + 归档的 workflow 文件，能复现你的出图能力**。
> - 填得越像"操作手册"越好；能附**真实文件**就附（workflow JSON、配置），别只描述。
> - 建议顺序：**先把本地文件盘点、拷出来**（workflow / LoRA / 出图目录 / prompt 日志），再回来填这份。
> - 工程资产文件本身按 CLAUDE.md 媒体规则处理：大文件别进 git；workflow JSON 这类小文本可随文档归档，出图样本上 COS 贴 URL。

# <成员/机器> 本地出图产线 Runbook

## 1. 环境
| 项 | 值 |
|---|---|
| 机器 / GPU | <如 5×5060Ti 8G / 1×3090 24G> |
| ComfyUI 版本 / 启动方式 | <版本号 + 启动命令/脚本> |
| 关键自定义节点（custom nodes） | <列出非默认装的，缺了 workflow 就跑不起来的> |
| 模型存放路径约定 | <checkpoints/ loras/ controlnet/ 各放哪> |

## 2. 模型资产清单
*没有清单，新人连"用哪个模型"都不知道。*

| 类型 | 文件名 | 用途 / 出什么效果 | 来源/下载处 |
|---|---|---|---|
| Checkpoint | <xxx.safetensors> | <如 银河遗纪 grimdark 主力底模> | |
| LoRA | <xxx.safetensors> | <触发词 + 适配哪个底模> | |
| VAE / Upscaler | | | |
| ControlNet 模型 | | | |

## 3. 标准 workflow（每套一节，复制本节）

### Workflow：<名字，如 "派系徽记批量">
- **用途**：<出什么>
- **输入**：<文/图/线稿…>
- **关键节点与非默认参数**：<采样器/步数/CFG/分辨率/去噪…哪些是你调出来的、为什么>
- **workflow 文件**：`<归档路径或附件名>`（建议把 JSON 一并存本文件夹）
- **典型输出**：![](<COS_URL 样本>)
- **坑**：<这套最容易在哪一步崩>

## 4. LoRA 堆叠配置
- 加载顺序 / 权重区间：<如 风格 LoRA 0.6 + 角色 LoRA 0.8，谁先谁后>
- 触发词写法：<位置、与正向 prompt 的配合>
- 与底模的适配关系：<哪个 LoRA 只配哪个 checkpoint>

## 5. ControlNet / 结构约束
- 输入类型与制作：<线稿/深度/姿势——怎么做出来、用什么预处理器>
- 权重 / 介入区间：<typical 值 + 何时调>

## 6. 本地 → 云端交接（出图后接 Seedance 图生视频）
*这是"成片"链路的关键一环，最容易丢。*
- 出图后给视频用的**格式/分辨率/压缩**：<如最长边 640、JPEG q60 防 nginx 413>
- 参考图策略：<选哪一帧、要不要多帧>
- 交接 SOP 参考：[[平台层-MCP操作SOP]]

## 7. 跨镜头一致性（角色/场景锚定）
- workflow 层做法：<固定 seed？参考图？IPAdapter？哪些词最容易被丢>
- 同一角色跨多 shot 的稳定套路：<具体写法>

## 8. 避坑速查
| 症状 | 原因 | 处理 |
|---|---|---|
| 显存 OOM | | <降分辨率/分块/换底模…> |
| 节点报错 | | |
| 出图崩坏/肢体错乱 | | |

## 9. 复现性
- seed / 批量脚本：<怎么从 1 张扩到 N 张、怎么锁可复现>
- keeper 筛选标准：<你凭什么留这张、删那张>
