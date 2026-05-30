---
type: character
id: lin-ziyao                     # 全局唯一 slug，用于 MCP 调用
display_name: 林子瑶
ip: Mnemosyne-银河遗纪              # 所属 IP
story: 邮局守夜人                   # 所属故事
status: active                    # active | retired | draft

# ─── LoRA 资产 ─────────────────────────────────
trigger: lin_ziyao_woman          # LoRA 触发词，prompt 里必须出现
sdxl_lora_url: https://trbucket-XXX.cos.ap-shanghai.myqcloud.com/obsidian-media/loras/lin-ziyao-sdxl-v3.safetensors
sdxl_lora_strength: 0.85
flux_lora_url:                    # 训出来后填
flux_lora_strength: 0.85

# ─── 参考图（COS URL）─────────────────────────
reference_images:
  - https://trbucket-XXX.cos.ap-shanghai.myqcloud.com/obsidian-media/refs/lin-ziyao-001.png
  - https://trbucket-XXX.cos.ap-shanghai.myqcloud.com/obsidian-media/refs/lin-ziyao-002.png

# ─── 默认风格 prompt ───────────────────────────
style_prompt: "cinematic portrait, 35mm film grain, soft natural light, shallow depth of field"
negative_prompt: "cartoon, anime, 3d render, plastic skin, oversaturated"

# ─── 训练元数据（每次重训更新）──────────────────
base_model: sdxl-1.0
trained_at: 2026-05-30
trained_on: 24 张参考图, kohya_ss, rank=16, steps=1500
training_log_url:                 # 训练日志（可选）

aliases: [林子瑶, Lin Ziyao, 子瑶]
tags: [character, mnemosyne, main-cast]
---

# 林子瑶

## 一句话定位
邮局守夜的最后一个真人雇员，每晚守着 23:00–04:00 的时段，听陌生人寄遥远的信。

## 外貌
- 年龄 31
- 身高 165
- 黑发齐肩，常用一根铁制发夹别在左侧
- 眼神：警觉但不锐利，长期失眠的灰
- 穿邮局深绿色制服 + 灰色围巾

## 性格 / 行为
- 极少说话；听话比说话仔细
- 习惯：边听陌生人讲话边在便签纸边缘画无意义的螺旋
- 厌烦：被打断、被叫名字、强光

## 视觉演化记录

| 版本 | 日期 | 备注 | LoRA |
|---|---|---|---|
| v1 | 2026-05-15 | 初版，眼神太硬 | lin-ziyao-sdxl-v1.safetensors |
| v2 | 2026-05-22 | 调柔，仍偏年轻 3 岁 | lin-ziyao-sdxl-v2.safetensors |
| **v3** | **2026-05-30** | **当前，已过审** | **lin-ziyao-sdxl-v3.safetensors** |

## 调用示例（给 Claudian 看的）

> "用林子瑶 v3 + 邮局-黎明场景，出 4 张她背对镜头看窗外的镜头，SDXL"

Claudian 会：
1. 读本文件 → 抽 `trigger`、`sdxl_lora_url`、`sdxl_lora_strength`、`style_prompt`
2. 读 `场景/邮局-黎明.md` → 抽 `base_prompt`、`controlnet_depth`
3. 调 `comfyui-mcp.generate_image(...)` 拼好 prompt
4. 内联 4 张 URL 到当前笔记 + append 到 `20_Members/marx/attachments/图片URL.md`
