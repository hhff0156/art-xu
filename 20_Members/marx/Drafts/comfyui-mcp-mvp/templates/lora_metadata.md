---
type: lora-metadata
id: lin-ziyao-sdxl-v3
name: 林子瑶 SDXL LoRA v3
ip: Mnemosyne-银河遗纪
linked_character: lin-ziyao        # 反向链接到角色卡
base_model: sdxl-1.0
trigger: lin_ziyao_woman
recommended_strength: 0.85
cos_url: https://trbucket-XXX.cos.ap-shanghai.myqcloud.com/obsidian-media/loras/lin-ziyao-sdxl-v3.safetensors
file_size_mb: 230
sha256: a1b2c3d4e5f6...                # 防 LoRA 被替换

# ─── 训练参数 ─────────────────────────────────
trainer: kohya_ss
trainer_version: v0.8.7
rank: 16
alpha: 16
steps: 1500
learning_rate: 1e-4
batch_size: 2
optimizer: AdamW8bit
clip_skip: 2
training_resolution: 1024
trained_on_gpu: RTX 3090 24GB (CORE)
training_duration_min: 47

# ─── 训练集 ────────────────────────────────────
training_image_count: 24
training_image_caption_style: tagged   # tagged | natural | both
training_images_cos_prefix: https://trbucket-XXX.cos.ap-shanghai.myqcloud.com/obsidian-media/training-sets/lin-ziyao-v3/
training_log_url: https://trbucket-XXX.cos.ap-shanghai.myqcloud.com/obsidian-media/training-logs/lin-ziyao-v3.log

# ─── 评估 ─────────────────────────────────────
created: 2026-05-30
evaluated_by: marx
verdict: passed                    # passed | needs-iteration | rejected
known_limitations:
  - "侧脸 3/4 角度脸偏少, 训练集缺这角度"
  - "笑容 prompt 触发率低, 训练集都是冷淡表情"

tags: [lora, sdxl, character, mnemosyne]
---

# 林子瑶 SDXL LoRA v3

## 用法

```
prompt: lin_ziyao_woman, <场景>, <表情>, <构图>, cinematic, 35mm film grain
负面: cartoon, anime, 3d, plastic skin
LoRA strength: 0.85
```

## 已知限制
- **侧脸角度**：3/4 侧脸容易崩，正脸或全侧脸稳定。修：v4 加 8 张 3/4 侧脸样本。
- **表情**：smile / laugh 触发率低，因训练集全是冷淡表情。需要时叠加 expression LoRA 或用 inpainting 修。

## 历史对比

| 版本 | 主要修复 | 弃用原因 |
|---|---|---|
| v1 | 初版 | 眼神过硬 |
| v2 | 调柔眼神 | 偏年轻 3 岁 |
| **v3** | **加年龄锚定 tag** | **当前** |
| v4 (planned) | 补 3/4 侧脸 + 表情多样性 | — |
