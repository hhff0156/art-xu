---
name: video-prompt-craft
description: 给 vault-media MCP 写好视频生成 prompt 的工程手册 — 包含三模型决策树(Seedance 2.0 文/图生 vs Google Veo 3.1)、镜头语言词库、风格 token、中英对照、参数最佳实践、负面 prompt 规避。Use whenever user asks to generate a video via vault-media (text_to_video / image_to_video / veo_text_to_video), or says things like "生成一段视频 / 帮我用 Seedance / 用 Veo / 把这张图变成视频 / 文生视频". 不适用:不教如何部署 vault-media MCP(看 claudian-media-mcp-setup),不做后期剪辑。
owner: marx
version: 0.1
license: MIT
---

# Video Prompt Craft — 给 vault-media 写好视频 prompt

> 你的目标不是"写一句让 AI 听懂的话",是"写一段能让 Seedance/Veo 一次出片不返工"的 prompt。

## 0. 三模型决策树(用户没指明时,你自己选)

```
┌─ 用户给了参考图(或上一步刚生成了一张图)?
│   ├─ 是 → image_to_video (Seedance 2.0)
│   │       参数默认:duration=5, resolution=720p, ratio 跟参考图比例
│   └─ 否 → 继续判断:
│
├─ 用户明确要求"带强烈同步音轨" / "8 秒"  →  veo_text_to_video
│   (Veo 3.1 固定 8s,原生同步音轨;fast=True 省钱;landscape 默认 false=竖屏)
│
├─ 用户要求 1080p / 时长非 8s / 特定 ratio (9:16 / 1:1 / 21:9)  →  text_to_video
│   (Seedance 2.0 灵活:duration 4-15, resolution 480p/720p/1080p,
│    ratio 16:9/9:16/1:1/4:3/3:4/21:9,**原生带音频**)
│
└─ 其它默认  →  text_to_video (Seedance 2.0, 720p, 5s, 16:9)
```

**为什么默认 Seedance**:更灵活的时长/分辨率/比例,带原生音频(Veo 也带,但只能 8s)。
**为什么 Veo 用于"强同步音"**:Veo 3.1 的音频和画面 lip-sync 比 Seedance 更稳。
**为什么默认 720p**:480p 看起来糊,1080p 慢 2 倍且 COS 占用大。720p 是甜区。

## 1. 镜头语言词库(英文,直接拼进 prompt)

### 1.1 相机运动

| 中文 | 英文 token | 用途 |
|---|---|---|
| 静止 | `static shot`, `locked-off camera` | 对话 / 静态构图 |
| 横移 | `pan left`, `pan right` | 揭示场景 / 跟随主体 |
| 推进 | `dolly in`, `push in`, `slow zoom in` | 强化情绪 / 进入注意力 |
| 拉远 | `dolly out`, `pull back` | 揭示更大场景 / 离别感 |
| 升降 | `crane up`, `crane down`, `tilt up`, `tilt down` | 宏大感 / 仰视 / 俯视 |
| 环绕 | `orbit shot`, `360 around subject` | 角色 hero shot |
| 手持 | `handheld`, `shaky cam`, `documentary feel` | 真实感 / 紧张 |
| 跟拍 | `tracking shot`, `follow shot`, `walking with subject` | 跟随移动 |

### 1.2 景别

`extreme close-up` / `close-up` / `medium shot` / `wide shot` / `establishing shot` / `bird's eye view` / `low angle` / `high angle` / `dutch angle`(倾斜)

### 1.3 光线 / 时间

| 场景 | token |
|---|---|
| 黄昏 | `golden hour`, `warm sunset light`, `low sun` |
| 清晨 | `soft morning light`, `cool blue hour`, `mist` |
| 阴天 | `overcast diffused light`, `flat lighting` |
| 夜晚 | `night scene`, `neon lighting`, `practical lights`, `street lamps` |
| 室内 | `interior lighting`, `window light`, `practical lamp`, `low key` / `high key` |
| 电影感 | `cinematic lighting`, `volumetric light`, `god rays`, `rim light` |

### 1.4 风格 / 质感(慎用堆叠,3 个以内)

`cinematic`, `35mm film grain`, `anamorphic lens`, `shallow depth of field`, `bokeh`, `photorealistic`, `documentary style`, `Wes Anderson symmetry`, `Roger Deakins lighting`, `Studio Ghibli illustration`, `Pixar 3D animation`

**反例**:堆 10 个风格 token 不会让画面更好,会让画面"四不像"。

## 2. Prompt 结构模板(英文,Seedance/Veo 共用)

```
[shot type] of [subject + appearance + action],
[location + time + atmosphere],
[camera movement],
[lighting + style]
```

**示范 1**(简单文生):
> Medium shot of a young Asian woman in a white shirt and black apron, slowly pouring espresso into a small ceramic cup at a wooden counter, warm afternoon sunlight through a cafe window, static shot, shallow depth of field, cinematic 35mm film look

**示范 2**(动作):
> Tracking shot following a black SUV driving along a coastal cliff road at golden hour, ocean waves crashing on the left, camera flying alongside at medium height, lens flare, anamorphic widescreen

**示范 3**(图生视频时,prompt 主要描述"运动",不要重复参考图已有的视觉):
> Subject slowly turns head to camera and smiles, soft hair movement in the breeze, gentle dolly-in, cinematic

## 3. 中文用户输入 → 英文 prompt 的处理

用户给中文 prompt(80% 情况),你的职责:

1. **翻译核心动作/主体**(精准,不要美化)
2. **补充镜头语言**(中文用户经常省略,你要根据语境选一个默认值)
3. **补充光线/氛围**(中文用户也常省略)
4. **保留专有名词**(人名、地名、品牌)— 如有不易翻译的,音译 + 括号补描述
5. **结果给用户审一眼**,告诉他"我准备喂给 Seedance 的英文 prompt 是 X,确认吗?"——避免暗中翻译走样

**例**:
> 用户:"贝水在咖啡店里慢慢倒咖啡"
> 你的拼:"Medium shot of Beishui (a young Asian woman with long black hair, white shirt, black apron) slowly pouring espresso at a wooden cafe counter, warm afternoon light, static shot, cinematic"

如果有"角色卡"(从 `20_Members/{user}/.video-studio/characters.json` 读),自动把那张卡的 description 拼进去,不要再问用户。

## 4. 参数最佳实践

### 4.1 duration

| 场景 | 推荐 duration |
|---|---|
| 单镜情绪 / Loop / GIF 替代 | 4-5s |
| 一段动作 / 一句对话 | 5-7s |
| 一个完整镜头 | 8-10s |
| 长镜(变焦/穿越) | 12-15s |

> 一般来说越长越贵越慢,且 8s+ Seedance 容易出现"运动失控"(主体变形)。**默认 5s** 是最稳的甜区。

### 4.2 resolution

| 用途 | 推荐 |
|---|---|
| 内部草稿 / 故事板 | 480p |
| 演示 / 发朋友圈 | 720p |
| 投屏 / 客户交付 | 1080p |

> COS 公读 URL 不收带宽费,但生成时间 1080p ≈ 720p × 1.8。能用 720p 就别上 1080p。

### 4.3 ratio

| 用途 | ratio |
|---|---|
| 横屏视频 / YouTube / 电影感 | `16:9` |
| 抖音 / Reels / TikTok | `9:16` |
| 朋友圈正方 / 头像动图 | `1:1` |
| 老电视 / 复古 | `4:3` |
| 竖屏文档 | `3:4` |
| 电影宽屏 | `21:9` |

**Veo 3.1 例外**:只能 `landscape=True`(横)或 `landscape=False`(竖),没有 1:1 / 21:9。要 1:1 走 Seedance。

## 5. 负面 prompt / 常见踩坑

Seedance / Veo 都**不支持显式 negative prompt**,但可以在 prompt 里反向描述:

| 现象 | 在 prompt 里加 |
|---|---|
| 主体扭曲 / 多手指 / 怪脸 | `anatomically correct`, `natural body`, `realistic hands` |
| 画面糊 / 抖动 | `crisp focus`, `sharp details`, `stable camera` |
| 多余物体闪现 | `clean composition`, `minimal background clutter` |
| 文字 / logo 出现 | `no text, no watermark, no logo`(Seedance 听话率 70%) |
| 时长不够节奏快 | 把 duration 调到 5s + 加 `slow motion` 反而稳 |

## 6. 跨工具串联工作流(推荐流程)

```
1. generate_image(prompt + 风格 token)
   → 出概念图 / 角色参考图 / 首帧
   → COS URL 拿到

2. (可选)edit_image(同一张图 + 新指令)
   → 调整角色姿势 / 灯光 / 背景

3. image_to_video(那张 URL → 自动压缩 → image_base64,duration=5, prompt=运动描述)
   → 30-180s 后拿到 mp4 URL

4. 内联写回笔记:
   ![](image_url)
   <video controls poster="image_url" src="video_url" width="640"></video>
   + 追加到 视频URL.md / 图片URL.md 登记表
```

## 7. 关于"原生音频"

- **Seedance 2.0** 和 **Veo 3.1** 都自带原生音频生成。这是 2026 上半年的新能力,不用单独喂音轨。
- 但**音频质量参差**:风声/脚步声/环境音通常 OK;对白和唇形同步只有 Veo 稳。
- 不想要任何音轨?目前没有官方关闭开关。如果交付方要无声,生成完用任何剪辑软件静音音轨即可。

## 8. 给 Claudian / claude CLI 的硬性规则

当用户说"生成视频"时,你必须:

1. **直接调 vault-media MCP 工具**(不要走 CLAUDE.md §媒体工作流里那段 bash heredoc 兜底脚本——那是 MCP 没装时的退路)
2. **如果用户没说英文 prompt,你帮他拼好英文 prompt,先复述给用户审一眼**("我准备喂的英文 prompt 是 X,确认吗?")。除非用户明说"直接生成不要问"
3. **图生视频时**,如果源图是 COS URL,用 §6 工作流(下载 + 压缩 + base64,**一条 Python 一次性做完**),不要拆 5 个 Bash 步
4. **结果用 markdown / HTML 嵌入笔记 + 追加 `视频URL.md` 登记表**(见 vault CLAUDE.md §"图片/视频生成工作流")

## 9. 进阶:风格一致性技巧

跨多个镜头要保持主角脸不变:

1. **第一帧锚定法**:先用 `generate_image` 出一张高质量主角图 → 多个镜头都用这张图 + `image_to_video`(不同 prompt 描述不同运动)
2. **角色卡固定描述**:在 `20_Members/{user}/.video-studio/characters.json` 写死一段长描述(如:"30 岁亚洲女性,长黑发到锁骨,白色棉麻衬衫,黑色围裙,温柔克制神态"),每次拼进 prompt。第一帧未必完全一致,但概率好很多
3. **不要混用模型做同一组镜头**:Seedance 和 Veo 风格差异显著,跨镜头切换会突兀

## 10. 相关

- [[03-skill-B-video-storyboard-helper]] — 故事板分镜 / 批量任务管理
- [[04-skill-C-video-studio-web]] — 网页版图形化操作
- vault [[CLAUDE.md]] §"图片/视频生成工作流" — 顶层硬性规则
- 上游 skill [[claudian-media-mcp-setup]] — vault-media MCP 部署
