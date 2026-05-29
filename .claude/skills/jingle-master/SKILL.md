---
name: jingle-master
description: 给一部宣传片/短剧的「剧本 + 海报」做主题曲——读剧本(.md/.docx/.txt)+海报(.png/.jpg/.webp)→ 调度 lyric-writing + music-composition 两个姐妹 skill 出歌词与风格 prompt → 通过 suno MCP 实际生成音频(.mp3/.wav)→ COS/平台 URL → 内联 `<audio>` 嵌入笔记 + 登记进音乐 URL 记录本。这是「主题曲大师 v0.1.1」生态明确未覆盖的「最后一公里:真音频出片」。触发关键词:"给这部片做主题曲 / 主题曲生成 / 出主题曲 / suno 生成 / 用 suno 出歌 / 宣传片主题曲 / 片头曲 / 片尾曲 / theme song from script" 同时上下文出现「剧本+海报+suno/音频」组合。不适用:纯歌词诊断(交给 lyric-writing)、纯作曲方案(交给 music-composition)、音频后期(EQ/混音/母带)、MIDI 文件、粤语九声、专业 rap flow。
---

# jingle-master · 剧本+海报 → 真主题曲

## 1. 用前提

成员必须**先在自己的 `.claude/mcp.json` 加 suno MCP**(mcp.json 在 `.gitignore`,不随 git 分发,每人粘一次):

```json
{
  "mcpServers": {
    "suno": {
      "type": "sse",
      "url": "https://mcp.suno.cn/mcp/sse",
      "headers": { "Authorization": "Bearer <你自己的 sk- key>" }
    }
  }
}
```

加完重启 Claude Code 会话。本 skill 假设 suno MCP 已挂载——若未挂,**第一步就停下来提示成员去配 mcp.json**,不要 fallback 到 curl。

## 2. 输入约定

成员把素材放到:

```
20_Members/{当前用户}/jingle-master/{项目名}/
├── script.{md|docx|txt}     ← 剧本(任一格式)
└── poster.{png|jpg|jpeg|webp}  ← 海报
```

触发时:

- 若用户在指令里明确说了项目名(「给『母女争吵』做主题曲」),用 `20_Members/{user}/jingle-master/母女争吵/`
- 若没说,扫 `20_Members/{user}/jingle-master/` 下最近修改的子目录
- 若该目录同时只有一份 script-like 文件 + 一张图,自动配对;多文件时列出来问成员

**.docx 解析**:不依赖 office,用 Python 标准库 zipfile + xml 解 `word/document.xml`:

```python
import zipfile, re
with zipfile.ZipFile(path) as z:
    xml = z.read('word/document.xml').decode('utf-8')
# 抽 <w:t> 文本节点,去 XML 标签
text = re.sub(r'<[^>]+>', '', xml)
text = re.sub(r'\s+', ' ', text).strip()
```

## 3. 工作流(7 步)

### 第 1 步:验证环境
- 检查 `.claude/mcp.json` 是否含 `suno` 服务器条目。无 → 停,贴上一节的配置模板让成员加。
- Suno MCP 真实暴露的工具(2026-05-29 实测,服务器自称「音乐 AI 助手 v1.0.0」):

| 工具 | 用途 |
|---|---|
| `generate_music` | 主力——提交生成,返回 serial_no |
| `get_task_status` | 轮询拿音频 URL,支持逗号分隔批量 |
| `get_user_info` | 查积分余额 + VIP 状态(防 0 余额误烧) |
| `generate_lyrics` | 让 Suno 自己写歌词。本 skill **不用**(歌词由 lyric-writing 出) |
| `extend_music` | 续写已有歌曲。v2 再考虑 |
| `get_task_lyrics` | 拿已生成任务的歌词文本 |
| `get_my_music` | 翻最近生成列表 |

- 调用前用 `get_user_info` 探一下余额。少于 80 分(单次生成约 40 分 × 2 首)→ 停,提示充值。
- 若 `tools/list` 失败(401/403)→ key 错或过期,停。

### 第 2 步:定位输入
按 §2 约定,定出 `script_path` + `poster_path`。

### 第 3 步:读素材
- script: .md/.txt 直接读;.docx 用上面的 Python 片段抽文本。
- poster: 用 Read 工具直接读图(Claude 多模态)。

### 第 4 步:分析→出创作 brief
**让 lyric-writing + music-composition 两个姐妹 skill 自动协同**(它们已通过 `.claude/skills/` 团队共享,自动加载)。本 skill 不重复它们的能力,只输出一份**音乐 brief**给它们当输入:

```yaml
# brief 字段(本 skill 在内部凝练)
theme:          # 剧本核心立意,一句话
emotional_arc:  # 情绪弧线 3-5 个 beat(剧本结构推断)
visual_palette: # 海报视觉关键词(色调/构图/人物/年代/场景)
target_mood:    # 综合定下的歌曲情绪(如:克制隐忍的母女张力)
language:       # zh / en / 双语(默认从剧本语言判断)
suggested_genre:    # 1-3 个候选 genre(海报+剧本风格推断)
duration_target:    # 默认 120-180s,可被成员覆盖
```

把这份 brief 喂给 lyric-writing 出**完整歌词**(verse-prechorus-chorus-bridge,中文要过字调对位检查),喂给 music-composition 出**Suno style prompt**(genre + instrumentation + tempo + vocal characteristic)。

> **风格 prompt 输出约束(按成员 SOUL.md 优先)**:若 `20_Members/{当前用户}/SOUL.md` 声明了"风格 prompt"偏好(语言 / 长度 / 结构),严格按其执行。**默认(未声明时)**:中文为主、允许必要英文术语(BPM / ostinato / 艺人原名等)、**≤500 字符**(含标点空格)、按"体裁定调 → 编曲 → 氛围层 → 人声 → 参考 → 情绪标签 → 结构与时长"顺序组织,不要长段散文。**理由**:实际喂 Suno/Udio 时短而密的中文更可控,英文长 prompt 反而模糊。

### 第 5 步:调 suno MCP 生成
**调 `generate_music`,custom_mode = true**(让 Suno 用我们的歌词,不要它自己写):

```jsonc
{
  "name": "generate_music",
  "arguments": {
    "custom_mode": true,
    "prompt": "<完整歌词,含 [Verse 1]/[Pre-Chorus]/[Chorus]/[Bridge]/[Outro] 段落标记;Suno 读得懂>",
    "tags": "<逗号分隔的风格 tag 串,如 'cinematic art pop, mandarin female vocal, piano-led, swelling strings, 72bpm, A minor, melancholic'>",
    "title": "<片名·副标>",
    "mv": "chirp-fenix",       // v5.5,默认最稳。也可填 v5 / v4.5 / v4 等别名
    "instrumental": false       // 想要纯音乐版传 true
  }
}
```

**返回**:`已提交生成任务,共 2 首,编号:<serial_no_A>、<serial_no_B>`——一次提交固定返回 **2 首变体**,序号由 `、` 分隔。提取时用正则 `(\d{15,})` 抓所有长数字。

**异步处理 — 轮询 `get_task_status`**:
- 字段:`serial_no`(多首用 `,` 逗号分隔,如 `"123,456"`)
- 节奏:**12 秒一次**,实测 14 次(约 3 分钟)出结果。最多 25 次(5 分钟)
- 状态文本规律:
  - 未完成:`【<serial>】生成中...\n部分歌曲还在生成中`
  - 完成:`🎵 <title>(<serial>)时长 X分Y秒,点击收听:https://mcp.suno.cn/mcp/audio?t=<hash>`
- **URL 形态注意**:Suno 返回的音频 URL **没有 `.mp3` 后缀**,是 `https://mcp.suno.cn/mcp/audio?t=<64位hash>`。Content-Type 是 `audio/mpeg`,公开可访问无需 Bearer。
- 抓 URL 的正则:`https://mcp\.suno\.cn/mcp/audio\?t=[0-9a-f]{64}`,不要用 `\.mp3` 这种后缀匹配

### 第 6 步:产物落地
2 首变体的 URL 都保留登记,不下载本地——Suno 自有 CDN,直接引用。

格式始终是 `https://mcp.suno.cn/mcp/audio?t=<64hex>`,Content-Type `audio/mpeg`。

> **TODO(v0.2)**:Suno URL 绑定生成者 Suno 账户,长期不稳。proposal「`vault-media mirror_url_to_cos`」(见 [[20_Members/xingdonghao/Drafts/vault-media-mirror-url-proposal]])一旦由 vault-media owner merge 上线,本步骤改为「拿到 Suno URL → 调 vault-media `mirror_url_to_cos` 镜像到团队 COS → 用 COS URL 代替 Suno URL 登记」。**当前 v0.1 暂用 Suno URL 顶着**。

### 第 7 步:登记 + 内联

**登记到** `20_Members/{当前用户}/attachments/音乐URL.md`(不存在就建,表头同 `图片URL.md` / `视频URL.md` 风格):

```markdown
# 音乐 URL 登记

| 日期 | 项目 | 描述 | 模型 | URL |
|---|---|---|---|---|
| 2026-05-29 | 母女争吵 | 主题曲 v1 钢琴版 | Suno v4 | https://... |
| 2026-05-29 | 母女争吵 | 主题曲 v1 弦乐版 | Suno v4 | https://... |
```

**回复成员**时,把两条变体都内联(阅读模式才出播放器):

```html
<audio controls src="https://...变体A.mp3"></audio>
<audio controls src="https://...变体B.mp3"></audio>
```

并附**歌词 + style prompt 全文**,方便成员复用/迭代。

## 4. 跟现有 skill 的边界

| 场景 | 主责 | 说明 |
|---|---|---|
| 「写一首歌」(不要音频) | lyric-writing + music-composition | jingle-master 不抢,纯方案文字 |
| 「这段歌词有没有倒字」 | lyric-writing 独立 | jingle-master 不掺和 |
| 「reharmonize this」 | music-composition 独立 | 同上 |
| **「给这部片做主题曲」(要音频)** | **jingle-master** | 调度两个姐妹 + 落 Suno |
| 「主题曲改第二版」 | jingle-master | 复用 brief,调风格参数 |

## 5. 失败模式 & 回退

| 故障 | 表现 | 处理 |
|---|---|---|
| MCP 未挂载 | tools/list 失败 / 找不到 suno | 停,贴 §1 配置 |
| Key 失效 | 401/403 | 停,提示成员换 key |
| Suno 限流 | 429 | 退避 30s 重试 1 次,不行就停 |
| 轮询超时 | 3 分钟没拿到 URL | 把 task_id 记入 `音乐URL.md` 的「待领取」段,让成员稍后手动 query |
| 海报缺失 | poster.* 找不到 | 不强制,跳过 visual_palette,只从剧本推断风格 |
| 剧本缺失 | script.* 找不到 | 停,本 skill 强依赖剧本 |
| .docx 解析失败 | XML 异常 | 让成员另存为 .md 或 .txt |

## 6. 不做的事

- 音频后期(EQ/压缩/混音/母带)
- 真人录唱混入
- MIDI 文件生成
- 粤语九声协音(同 lyric-writing 限制)
- 专业 rap multi-syllable flow
- 把音频下载到本地附件(走 URL 引用)
- 自动 commit/push(走默认治理流程)

## 7. 维护

- 升级 Suno 模型/参数:改本文件 §3 第 5 步的字段说明
- 加新 genre 偏好或 prompt 模版:加 `references/style-templates.md`
- 实战反馈:在生成结果不对路时,记到 [[20_Members/xingdonghao/Lessons]] 或本 skill 同目录的 `LESSONS.md`
