---
type: scene
id: youju-dawn                    # 全局唯一 slug
display_name: 邮局-黎明
ip: Mnemosyne-银河遗纪
story: 邮局守夜人
status: active

# ─── 场景 LoRA（风格统一）─────────────────────
style_lora_url: https://trbucket-XXX.cos.ap-shanghai.myqcloud.com/obsidian-media/loras/scene-mnemo-style-v2.safetensors
style_lora_strength: 0.6

# ─── ControlNet 模板（锁构图）─────────────────
controlnet:
  - type: depth
    image_url: https://trbucket-XXX.cos.ap-shanghai.myqcloud.com/obsidian-media/controlnet/youju-depth.png
    strength: 0.7
  - type: lineart
    image_url: https://trbucket-XXX.cos.ap-shanghai.myqcloud.com/obsidian-media/controlnet/youju-lineart.png
    strength: 0.4

# ─── 场景 prompt（与角色 prompt 拼接）─────────
base_prompt: "邮局内景, 黎明微光, 木质柜台, 黄铜计重器, 蒸汽笼罩, 老式邮戳机, 1960 年代东亚地方邮局"
negative_prompt: "modern, neon, futuristic, plastic"
default_aspect: "16:9"
default_resolution: "1344x768"

# ─── 参考图（人工挑的，作为视觉锚）──────────────
reference_images:
  - https://trbucket-XXX.cos.ap-shanghai.myqcloud.com/obsidian-media/refs/youju-mockup-001.png
  - https://trbucket-XXX.cos.ap-shanghai.myqcloud.com/obsidian-media/refs/youju-mockup-002.png

tags: [scene, mnemosyne, interior, recurring-set]
---

# 邮局-黎明

## 物理设定
- 地点：江盈府县城北街，三层水泥楼一层
- 时段：04:30–06:00，天色由墨蓝转灰白
- 天气：常年湿冷，玻璃带霜
- 重要道具：黄铜计重器 / 老式邮戳机 / 三排木格信架 / 一只搪瓷缸

## 光源
- 主光：东窗微光，色温 4500K，偏冷
- 辅光：柜台后一盏 25W 黄炽吊灯（暖橘 2700K）
- 阴影边界要软

## 出现的角色
- 林子瑶（[[lin-ziyao]]）— 主守夜人
- 老吴（[[lao-wu]]）— 偶尔早班交接

## 关键镜头清单
- [ ] 04:35 子瑶在柜台前整理信架（中景）
- [ ] 04:50 第一位陌生人推门进来（全景）
- [ ] 05:20 子瑶背对镜头看窗外（背影中景，关键 emotional beat）
- [ ] 05:45 黎明光打在邮戳机上（特写）

## 视觉演化记录

| 版本 | 日期 | 备注 |
|---|---|---|
| v1 | 2026-05-18 | 太亮，黎明感不足 |
| v2 | 2026-05-26 | 加冷光、降饱和，过 |

## 调用示例

> "邮局-黎明场景，子瑶背对镜头看窗外，中景，1344x768，出 6 张"

Claudian 拼：
- 读本卡 → 场景 LoRA + Depth/Lineart ControlNet + base_prompt
- 读 [[lin-ziyao]] → 角色 LoRA + trigger
- 合成 prompt：`lin_ziyao_woman, 邮局内景, 黎明微光, 木质柜台, ..., back to camera, looking out window, mid shot`
