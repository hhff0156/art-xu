---
name: video-storyboard-helper
description: 视频生成的辅助工程 skill — 角色卡管理、Obsidian 笔记/剧本切分成镜头(storyboarding)、批量生成 + 并发控制 + 失败重试、生成结果反写回 Obsidian 笔记的闭环。Use whenever user wants to make a multi-shot video sequence from a script, organize characters across shots, batch-generate from a storyboard, or sync video URLs back into Obsidian notes. 触发词:"做一段故事板 / 帮我分镜 / 把这段剧本切成镜头 / 批量生成视频 / 角色一致性 / character profile / storyboard / shot list / 反写回笔记". 不适用:单镜视频(用 video-prompt-craft);不做 mp4 剪辑(让用户用 CapCut/Premiere)。
owner: marx
version: 0.1
license: MIT
---

# Video Storyboard Helper — 让多镜视频从笔记长出来

> [[02-skill-A-video-prompt-craft]] 教你单镜怎么写好 prompt。
> 本 skill 解决多镜协作:角色一致、笔记切镜头、批量并发、反写回笔记。

## 0. 数据模型(三件套共享)

### 0.1 角色卡 — `20_Members/{user}/.video-studio/characters.json`

```json
[
  {
    "id": "ch_001",
    "name": "贝水",
    "description": "30 岁亚洲女性,长黑发到锁骨,白色棉麻衬衫,黑色围裙,温柔克制的咖啡师神态,眼神略带忧郁",
    "reference_image_url": "https://trbucket-shsg-1305275517.cos.ap-shanghai.myqcloud.com/obsidian-media/beishui-cup-quiet-presence.png",
    "tags": ["女性", "咖啡师", "贝水", "主角"],
    "created": "2026-05-28T01:23:45Z"
  },
  ...
]
```

**为什么 JSON 不是 markdown 文件**:web app 频繁读写,JSON parse 快;并且角色卡基本不需要人手编辑,从 web app 来 from 来 去。

### 0.2 画廊 — `20_Members/{user}/.video-studio/gallery.jsonl`

每行一条 JSON(append-only):

```json
{"id":"gen_001","kind":"video","model":"Seedance 2.0","tool":"text_to_video","url":"https://...mp4","prompt":"...","params":{"duration":5,"resolution":"720p","ratio":"16:9"},"characters":["ch_001"],"elapsed_s":78,"ts":"2026-05-28T01:23:45Z"}
```

为什么 jsonl 不是 json 数组:append 时不用读全文重写,断电友好。

### 0.3 故事板 — `20_Members/{user}/.video-studio/storyboards/{slug}.json`

```json
{
  "id": "sb_001",
  "title": "贝水开店的清晨",
  "source_note": "1-项目 Projects/银河遗纪/贝水短片-第1场.md",
  "shots": [
    {
      "n": 1,
      "scene": "店门外,贝水推开木门",
      "shot_type": "medium wide",
      "camera": "static shot",
      "lighting": "soft morning light, mist",
      "characters": ["ch_001"],
      "duration": 5,
      "ratio": "16:9",
      "prompt_zh": "贝水站在咖啡店木门前,慢慢推开门",
      "prompt_en": "Medium wide shot of Beishui (a young Asian woman in white shirt and black apron) slowly pushing open the wooden door of a cafe, soft morning light, gentle mist, static shot, cinematic",
      "status": "pending|generating|done|failed",
      "gen_id": null,
      "video_url": null
    },
    ...
  ],
  "created": "..."
}
```

## 1. 从笔记到分镜(核心能力)

### 1.1 输入形态

| 输入 | 处理方式 |
|---|---|
| Obsidian wikilink `[[贝水短片-第1场]]` | resolve 到 vault 路径,Read 它 |
| 一段中文剧本(直接粘贴) | 直接读 |
| 一个 vault 路径 | Read 它 |
| 一段 plot 提纲 | 先扩展成 N 个场景(慎用,容易飘) |

### 1.2 切分启发式(给 Claude 跑)

```
1. 识别"场景边界":时间跳跃 / 地点切换 / 视角切换 都是分镜点
2. 单镜默认 5s,如果一段动作 < 5s,合并到下一镜
3. 每个镜头提取:主体 / 动作 / 地点 / 时间 / 情绪
4. 自动选镜头语言:
   - 进入新地点 → wide / establishing
   - 角色情绪转折 → close-up + dolly in
   - 跑步/行走 → tracking shot
   - 对话(就算无声音)→ medium / over-shoulder
   - 静态思考 → static / slow zoom
5. 每个镜头标注涉及的角色 id(从 characters.json 匹配 name)
6. 写出中文 prompt 和英文 prompt
```

**示范**:

输入(笔记内容):
```markdown
# 贝水短片-第1场

清晨七点,贝水推开咖啡店的门。
店里还很安静,她慢慢走到吧台后,系上围裙。
第一缕阳光从窗子斜进来,落在她手背上。
她拿起一只白瓷杯,开始烧第一壶水。
```

输出(故事板,4 个镜头):

| n | 场景 | 镜头 | 时长 | 角色 |
|---|---|---|---|---|
| 1 | 店门外,推门 | medium wide / static / soft morning light | 5s | 贝水 |
| 2 | 走到吧台,系围裙 | tracking shot following her / interior morning light | 5s | 贝水 |
| 3 | 阳光落在手背 | extreme close-up of hand / slow zoom in / warm light | 5s | 贝水 |
| 4 | 拿白瓷杯,烧水 | medium shot / static / golden window light | 6s | 贝水 |

总时长 21s。

### 1.3 不要犯的错

- ❌ 强行切 10+ 镜:用户会被吓退,Seedance 一镜 30-180s,10 镜要等半小时
- ❌ 自作主张改剧本内容(只重组,不创作)
- ❌ 混用 16:9 和 9:16 在同一故事板里(除非用户明确要混剪)
- ❌ 把每个动词都切成一镜:"她走 → 她坐 → 她抬头" 这是一镜的事

## 2. 批量生成的工程要求

### 2.1 并发限制

vault-media MCP 后端排队,默认**最多并发 2 个视频任务**:

- 1 个:体验最稳,等待时间线性累加
- 2 个:省一半墙钟时间,但 Seedance 偶发排队
- 3+:经常报"任务已存在 / 资源不足",得不偿失

代码层面:用一个 semaphore 控制 `text_to_video` / `image_to_video` 的并发,`generate_image` 单独一个 semaphore(图快,可以并发 3-4)。

### 2.2 失败重试

| 错误类型 | 处理 |
|---|---|
| 网络超时 / 5xx | 等 30s 自动重试 1 次,再失败标 `failed` |
| 上游配额限流 | 等 5min 重试 |
| prompt 违规 / 内容审查 | 不重试,标记 `failed` + 原因,通知用户 |
| 任务卡 `running` > 5 分钟 | 主动 abort,标 `failed` |

### 2.3 进度模型(没有真实百分比)

UI 永远显示:
- "已等待 N 秒"(本任务从 start 到现在)
- "平均完成时间 K 秒"(过去 30 天该模型的均值,从 gallery.jsonl 算)
- 不显示假百分比

## 3. 反写回 Obsidian 笔记

### 3.1 标准格式

故事板生成完毕,在原笔记 **末尾追加** 一个段落(不动用户原文):

```markdown
---

## 🎬 视频生成记录(2026-05-28 由 video-studio 生成)

### 镜 1 — 店门外推门
> Prompt: Medium wide shot of Beishui slowly pushing open the wooden door...
> Model: Seedance 2.0 · 5s · 720p · 16:9

<video controls src="https://trbucket-.../sb001-shot1.mp4" width="640"></video>

### 镜 2 — 走到吧台系围裙
...
```

### 3.2 与 `视频URL.md` 登记表的关系

按 CLAUDE.md §"图片/视频生成工作流" 硬规:

- **每条**追加到 `20_Members/{user}/attachments/视频URL.md`(只追加,不删旧)
- 标注模型 + 描述 + URL
- 表头格式遵照 CLAUDE.md 模板

### 3.3 拼成一段:交棒给 web app 的 ✂️ 合成 tab

你做完批量分镜后,如果用户要"拼成完整一段",**不要在 Claudian 里手写 ffmpeg 命令**——直接告诉用户:

> 已完成 N 镜生成,URL 列表见上。要把它们拼成一段完整视频,请打开 [[04-skill-C-video-studio-web]] (http://localhost:3000) → ✂️ 合成拼接 tab,选这 N 段顺序拼接即可。系统 ffmpeg 秒拼。

理由:web app 的 compose 已经处理好 ffmpeg 探活、相对路径循环拼接、自动重编码回退等坑;Claudian 自己 shell 出 ffmpeg 容易踩 PATH / 编码不一致问题。 v0.2 也许会加 `compose` MCP 工具让 Claudian 也能调,但目前先这样分工。

### 3.3 写盘合规边界

按 CLAUDE.md §"AI 助手写盘边界":

- **笔记本身**(`1-项目 Projects/...` 或类似):⚠️ 默认禁止,要先向用户确认才追加
- **角色卡 / 画廊 / 故事板**(`.video-studio/`):✅ 允许(在 `20_Members/{user}/` 下)
- **`视频URL.md`**(`20_Members/{user}/attachments/`):✅ 允许

所以反写回笔记前必须给用户看 diff 让其确认。`.video-studio/` 内随便写。

## 4. 角色卡使用模式

### 4.1 创建角色卡

```
用户:"给贝水建个角色卡,参考图用 .../beishui-cup-quiet-presence.png"
你:
  1. 调 video-studio web app 的 /api/characters POST,或者直接写 characters.json
  2. description 从用户描述提炼;没有时反问"她长什么样?年龄/服装/神态?"
  3. tags 从描述自动提取
```

### 4.2 生成时引用

prompt 里 mention 角色名(中英文都行)→ 你自动:

1. 查 characters.json 找匹配的 name
2. 把 description 拼进英文 prompt 的主体部分
3. 如果是 image_to_video,优先用 reference_image_url
4. 在 gallery.jsonl 记录里 characters 字段填该 id

### 4.3 跨故事板复用

同一个角色卡可以在多个故事板里用。这是相对 Runway/Pika 站内 character 的优势 — 你的角色卡跟 vault 走,Git 同步给团队成员(虽然 `.video-studio/` 在 .gitignore 里,但你可以把成熟的角色卡 Move 到 `20_Members/{user}/角色卡/` 公开)。

## 5. 与 web app 的协作

| 场景 | web app 做 | 本 skill 做 |
|---|---|---|
| 单镜快速生成 | ✅ 表单 + 缩略图 | — |
| 角色卡 CRUD | ✅ GUI 列表 | ✅ 在 Claudian 里用自然语言"加个角色卡" |
| 笔记 → 分镜 | ⏸ v0.2 加 | ✅ 在 Claudian 里"把 [[xxx]] 切成镜头" |
| 批量生成 | ⏸ v0.2 加 | ✅ Claudian 里调一组 vault-media |
| 反写笔记 | ⏸ v0.2 加 | ✅ Claudian 直接 Edit |

短期:大多数批量/反写流程通过 Claudian + 本 skill 完成;web app 解决"快速单镜 + 画廊浏览"两个高频场景。

## 6. 实战示范:给 Claudian 的标准提示词

```
我有 [[贝水短片-第1场]] 这条笔记,帮我切成 3-5 个镜头,用 vault-media 生成,主角是「贝水」(已有角色卡)。
```

你的执行步骤:

1. Read `[[贝水短片-第1场]]` 笔记内容
2. Read `20_Members/{user}/.video-studio/characters.json` 找到 ch_001
3. 切镜头(按 §1.2),输出 markdown 表格给用户审一眼
4. 用户确认后,并发调 `text_to_video`(并发上限 2)
5. 每镜 done 后追加到 gallery.jsonl 和 视频URL.md
6. 全部 done 后,**先 diff** 反写笔记的 patch 给用户审,再 Edit

## 7. 失败模式 & 调试

| 现象 | 可能原因 | 处理 |
|---|---|---|
| 同一角色每镜脸不一样 | 没有用 image_to_video + 锚定参考图 | 第一镜出图,后续镜全部用第一镜的图做 image_to_video |
| 故事板 8 镜跑了 25 分钟 | 串行 + 每镜 180s | 加并发到 2;砍长度;用 480p 出草稿 |
| 反写笔记把原文吃了 | Edit 时 old_string 不够精确 | 永远用"末尾追加新段落"模式,不修改原段落 |
| 生成结果 URL 24h 后失效 | ❌ 错的!COS 公读 URL **永久有效**,不会失效;失效的是火山方舟的临时 video_url。vault-media 已经在服务端把 mp4 中转到 COS | 检查 URL 是不是 cos.myqcloud.com 域,是就放心 |

## 8. 相关

- [[02-skill-A-video-prompt-craft]] — 单镜 prompt 工程,本 skill 调用它的 token 库和决策树
- [[04-skill-C-video-studio-web]] — GUI 操作版,共享数据模型
- vault [[CLAUDE.md]] §"图片/视频生成工作流" — 硬性规则
- vault [[CLAUDE.md]] §"AI 助手写盘边界" — 反写笔记前的确认机制
