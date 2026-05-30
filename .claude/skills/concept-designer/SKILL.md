---
name: concept-designer
description: 战锤 40K 级 grimdark / gothic sci-fi 概念设计师。用户说"画一个概念图 / 设计一个角色 / 做 concept art / 给我一张 hero shot / 设计派系徽 / 出一张 keyframe / 画 Mnemosyne / 画银河遗纪 / 画熵烬纪 / 画拉普拉斯 / 画 grimdark / 画战锤风 / 画 warhammer / 画 40k"等触发本 skill。**强制走 6 段管线**(philosophy → reference → silhouette → thumbnail → blockout → detail → polish),**强制商标安全化**(GPT-image-2 会拒 Warhammer/Space Marine 等词,自动翻译成描述性 lore-paraphrase),**强制结合 vault-media MCP**(`generate_image` + `edit_image`),**强制识别 Mnemosyne IP**(用户提银河遗纪相关词时自动切到 IP profile)。出图同时附**网页版工作台**(`webapp/index.html`,本地起 `scripts/server.py` 跑 `localhost:7878`)。不适用于:照片级写实人脸 / 卡通可爱风 / 纯抽象生成艺术 / DAW/3D 建模操作。
owner: marx
version: 0.1.1
license: MIT
---

# Concept Designer — 战锤 40K 级 grimdark 概念设计师

> 一个把"画一张图"提升成"做一次专业 concept design"的 skill。
> 不允许 single-shot。强制 6 段管线 + 命名设计哲学 + 商标安全词 + IP 识别 + 复现登记。
> 默认对标战锤 40K 视觉质感,自动识别 Mnemosyne IP 时切到银河遗纪档案。
> 配 web 工作台:`localhost:7878`,在浏览器里跑 pipeline 而不是只在 chat 里。

---

## Why this exists

普通"出图"工作流(一个 prompt → 一张图 → done)在 grimdark / 40k 这种**强风格强 lore** 题材上**必然失败**,因为:

1. **GPT-image-2(我们的 vault-media 主力)拒商标词**——`Warhammer 40k` / `Space Marine` / `John Blanche` 都被 safety 过滤掉。需要**描述→翻译**层。
2. **AI slop default** 太强——不加纪律的话每张图都是 ArtStation 流量陷阱式 polish,不是 grimdark。
3. **single-shot 输出** 无法达到 hero-shot 级——concept artist 真实工作流是 silhouette → thumbnail → blockout → detail → polish,**这套节奏必须保留**。
4. **Mnemosyne 是 marx 自己的 IP**——通用 40k pack 不够,要识别"银河遗纪 / 熵烬纪 / 断翼凤"等触发词切到 IP profile。
5. **复现性** 经常丢——跑了 20 张你不记得哪张哪个 prompt,无法 iterate。

本 skill 解决以上 5 个问题。

---

## 触发判定 & 不适用场景

### ✅ 触发本 skill 的句式

**通用 concept art**:
- "画一个 concept" / "做 concept design" / "出一张 keyframe"
- "设计一个角色 / 派系 / 武器 / 载具 / 环境"
- "画 grimdark / 画 40k / 画战锤风 / 画 warhammer"
- "出 hero shot / key art / 派系徽 / chapter symbol"

**Mnemosyne 专属**(自动切 IP profile):
- "画 Mnemosyne / 画银河遗纪 / 画熵烬纪 / 画拉普拉斯 / 画长城军团 / 画楚式凤鸟"
- "断翼凤 / 龙形剪影 / 偏刻环"
- "摇篮纪 / 大探索纪 / 大繁荣纪 / 大衰退纪"
- "熵归 / 熵烬诸神 / 末日寄居者 / 星河断绝"

### ❌ **不要** 触发本 skill

- 照片级写实人脸 / 真人肖像 → 通用 image gen
- Q 版 / 卡通 / 萌系 → 通用 image gen
- 纯抽象生成艺术(p5.js / shader) → `algorithmic-art` skill
- DAW / 3D 建模 / Photoshop 操作 → 那是后期,本 skill 不管
- "做一张普通 logo" → 用 `frontend-design` 或专 logo skill
- "出一张 dashboard / UI" → `mercury-design` / `frontend-design`
- 视频生成(独立题,见 `claudian-media-mcp-setup` 的 `text_to_video` / `image_to_video`)

---

## 核心原则(读完再开工)

### 1. 永远先写命名设计哲学(.md)

任何作业**第一步**——在出任何图之前——写一份 1-2 词命名 + 4-6 段的 `philosophy.md`(参 `references/concept-pipeline.md` §0)。

跳过这一步 = 必然平庸输出。理由:`canvas-design` skill 实证有效,我们抄。

### 2. 永远走 6 段管线

```
Philosophy → Reference → Silhouette → Thumbnail → Blockout → Detail → Polish
```

**不许 single-shot**。最短捷径(用户赶时间):`Reference → Blockout → Polish`,但至少 3 次出图。

每段独立的 prompt 调整 + 独立 generate_image 调用。

### 3. 永远走商标安全词

GPT-image-2 拒 trademark。Skill 在 prompt-compose 前**强制**应用 `references/prompt-formulas.md` §2 的翻译表。

用户**可以 opt-in 原词**(`--unsafe` flag 或网页版 toggle),适合 Midjourney/SDXL 路径但 GPT-image-2 大概率被拒。

### 4. 永远走 Mnemosyne 自动识别

用户消息出现 `references/mnemosyne-ip-profile.md` §11 列出的关键词时:

- **自动**加载 `mnemosyne-ip-profile.md` 而不是通用 grimdark pack
- 默认目标纪元 = **熵烬纪**(用户没明指时)
- 必出现至少一个跨纪元元素(熵烬光 / 拉普拉斯几何 / 断翼凤 / 龙 / 偏刻环)

### 5. 永远登记 prompt + URL

每次出图后,append 到:

- `20_Members/{user}/attachments/图片URL.md` (vault 通用,per CLAUDE.md 媒体规则)
- `20_Members/{user}/attachments/concept-designer-log.md` (本 skill 专,带完整 pipeline 元数据)

后者格式见 `references/concept-pipeline.md` §"复现登记"。

### 6. 永远跑 anti-pattern 自检

每张图出完,对照 `references/anti-patterns.md` §6 的 13 条 checklist。不全过 → 不交付,回 pipeline。

---

## 工作流(Claude 在 chat 里走的)

### Step 0: 接到请求

用户说"画一个 grimdark 角色 hero shot"或类似 → Skill 触发。

**先问 3 个问题**(如果用户没在第一句说清):

1. **题材**: 角色 / 派系徽 / 武器 / 载具 / 环境 / keyframe?
2. **气质/纪元**: 通用 grimdark? Imperium? Chaos? Mnemosyne 哪个纪元?
3. **比例 + 阶段**: 要走完整 6 段还是 fast lane(3 段)?

(用户说"你看着办"也 OK——Claude 用合理默认:角色 hero shot / 通用 grimdark-imperium / 完整 6 段)

### Step 1: 写 philosophy.md

```
20_Members/{user}/.concept-designer/work/{YYYY-MM-DD}-{slug}/philosophy.md
```

格式见 `references/concept-pipeline.md` §0。1-2 词命名(粗体)+ 6 段(space-and-form / color-and-material / scale-and-rhythm / composition-and-balance / visual-hierarchy / subtle-reference)+ "What This Is NOT" 段。

**写完后给用户看,等批准或改**。不要直接进 Step 2。

### Step 2: 选 aesthetic pack + remix(reference 阶段)

从 `assets/style-packs.json` 选 1 个 pack(自动识别 Mnemosyne 关键词时切),可选叠 1 个 remix axis。

输出完整 8 槽 prompt 草稿(`references/prompt-formulas.md` §1)。

**自动应用商标→描述翻译**(`references/prompt-formulas.md` §2)。

### Step 3: Silhouette(1 张图)

调 vault-media:

```python
mcp__vault-media__generate_image(
  prompt="[reference prompt] + silhouette study, high contrast values, no detail, bold shape read, against neutral grey backdrop, monochromatic value structure only",
  size="1024x1024",
  quality="medium")
```

返回 COS URL → 在 chat 里 `![](URL)` 嵌入 + 登记 attachments → 让用户**远 1m 看 1 秒能识别派系/身份**。

不行 → 回 Step 1/2 改。

### Step 4: Thumbnail 批量(4-6 张)

同 prompt 基础上**各加一个变体轴**(参 `references/concept-pipeline.md` §3 的 6 个变体)。

并行(连续快速调)4-6 次 generate_image,`size=1024x1024 quality=medium`。

显示 4-6 张缩略图,让用户选 1 张。

### Step 5: Blockout(1 张大图)

选中的 thumbnail prompt 加成 + `size=1536x1024 quality=high`(或竖版 `1024x1536`)。

### Step 6: Detail Pass

**优先用 `edit_image`** 在 blockout 基础上加细节(保 composition):

```python
mcp__vault-media__edit_image(
  image_base64=<blockout_b64>,  # 从 COS URL 下载再 base64
  prompt="Add extreme ornament density to all surfaces. Add tattered parchment seals with red wax stamps. Add gilt double-headed eagle filigree. Add edge highlights on all chipped armor surfaces. Add OSL glow on energy weapons. Add dust motes and ember sparks in light beams. Keep composition / pose / camera / lighting EXACTLY the same.",
  size="1536x1024",
  quality="high")
```

### Step 7: Polish

同样用 `edit_image`:

```python
mcp__vault-media__edit_image(
  image_base64=<detail_b64>,
  prompt="Final polish pass: strengthen cool ambient fill, deepen shadow side, add subtle rim light on figure silhouette edge from back-key, add atmospheric depth (more smoke midground), slight color grade (lift shadows toward cool blue, push highlights toward warm gold), sharpen focal point (face/chest insignia). Keep all forms, composition, ornament EXACTLY as in source.",
  size="1536x1024",
  quality="high")
```

### Step 8: 自检 + 交付

对照 `references/anti-patterns.md` §6(13 条)。不全过 → 回上一步用 `edit_image` 修。

全过 → 在 chat 里 ship,附带:

```markdown
## 最终 hero shot
![](https://trbucket-...png)

**Prompt 哲学**: [Movement Name]
**Aesthetic Pack**: grimdark-imperium-v1
**Remix Axis**: × Beksinski Dystopian Dread
**Pipeline Stages**: 6/6 通过
**完整 prompt 记录**: [[20_Members/marx/.concept-designer/work/2026-05-28-warrior-knight/log.md]]
```

---

## 网页版工作台(替代 chat 流程)

如果用户说"我想在网页版做"/"打开 web 版"/"启动工作台",Claude:

```bash
cd .claude/skills/concept-designer
python scripts/server.py
```

(`start.sh` 是 thin wrapper,等价 `bash .claude/skills/concept-designer/scripts/start.sh`;Windows 同学走 `python scripts\server.py`)

服务起在 `http://localhost:7878`。

网页版**复制**了 chat 里走的同一条 6 段管线,但:
- UI 让你看到所有 stage 的图(thumbnail wall + iteration history)
- 单击切 aesthetic pack / remix axis,实时看 prompt 变化
- "Re-roll" 按钮快速换种子
- "Send to Detail" / "Send to Polish" 按钮一键进下个 stage
- 内置 trademark scanner — 红色高亮被拒词,绿色提示替换建议

网页版完全本机跑,不要求云端账号。后端 Python 用 vault `.claude/mcp.json` 里的 vault-media token 做 MCP HTTP 代理,前端是单页应用。

启动后:浏览器自动开 `localhost:7878`。**网页版用法详见 webapp/README.md。**

---

## 关键文件

```
concept-designer/
├── SKILL.md                           # 本文件(skill 入口)
├── LICENSE                            # MIT
├── README.md                          # 团队 onboarding
│
├── references/                        # 模型按需读的参考文档
│   ├── 40k-design-language.md         # ★ 核心美学词汇(faction codes + 材料 + 配色 + 反模式)
│   ├── prompt-formulas.md             # ★ 8 槽语法 + 商标→描述翻译表 + 派系预设
│   ├── concept-pipeline.md            # ★ 6 段管线详解
│   ├── mnemosyne-ip-profile.md        # Mnemosyne IP 视觉档案(marx 专)
│   ├── anti-patterns.md               # AI slop + grimdark + pipeline 反模式 + 13 条 checklist
│   └── world-class-skills-shortlist.md # 全球 top 5 concept designer skill 调研(给维护者读)
│
├── assets/                            # 数据,不是文档
│   └── style-packs.json               # 15 个 aesthetic pack(grimdark / mnemosyne / remix)
│
├── scripts/                           # 本机 web app 服务器
│   ├── server.py                      # Python http.server + MCP HTTP 代理
│   ├── start.sh                       # 跨平台启动脚本(macOS 用 bash;Windows 单独)
│   └── trademark_translate.py         # 商标→描述翻译实用工具
│
└── webapp/                            # 网页版工作台
    ├── index.html                     # 单页 UI(原生 JS,零依赖)
    ├── app.css                        # 战锤 40K 风 brutalist + editorial 主题
    └── app.js                         # 状态机 + MCP 调用 + 图库
```

---

## 触发示例对话

### 例 1: 通用 grimdark

```
用户: 给我画一个战锤 40k 风格的战士 hero shot
Claude: [触发 concept-designer]
        ⤵
        ## Step 0: 我理解你的需求
        - 题材: 角色 hero shot
        - 气质: 战锤 40k 风(grimdark)
        - 派系: 默认 Imperium(没指定的话),如果你要 Chaos/Xenos 告我
        - 阶段: 完整 6 段管线
        
        ⤵
        ## Step 1: 设计哲学
        Movement Name: **Sanctified Decay**
        
        ## Space and Form
        Verticality dominates. The figure is small...
        [6 段]
        
        🔔 这是哲学初稿。看完后告诉我"继续"或"改 XX"。
```

### 例 2: Mnemosyne(自动识别)

```
用户: 画一个银河遗纪熵烬纪的拉普拉斯妖徽守卫
Claude: [触发 concept-designer + 自动识别 Mnemosyne]
        ⤵
        🎯 检测到 Mnemosyne 关键词,加载 IP profile
        默认目标纪元: 熵烬纪
        aesthetic pack: mnemosyne-entropy-ember
        
        ## Step 1: 设计哲学
        Movement Name: **Geometric Vigil**
        ...
```

### 例 3: 网页版

```
用户: 我想用网页版做,启动一下
Claude: [触发 concept-designer + 起 web app]
        ⤵
        启动中... (cd 到 skill 目录跑 server.py)
        
        ✅ 工作台已启动:http://localhost:7878
        
        浏览器自动开了。完整 6 段管线在网页里跑,
        所有图自动登记到 vault attachments。
        
        关闭服务器:在我这边发 "停止工作台"。
```

---

## 跟其他 skill 协作 / 边界

| Skill | 关系 |
|---|---|
| `claudian-media-mcp-setup` | 装 vault-media MCP 的前置 skill。本 skill **假设** MCP 已装好 + 在 `.claude/mcp.json` 里。 |
| `frontend-design` / `mercury-design` | 做**网页 UI** 用那俩;做 **concept art** 用本 skill。明确不重叠。 |
| `obsidian-md-to-revealjs` / `obsidian-md-to-html` | 做演示 / HTML 用那俩。本 skill 是**网页应用**(本机服务 + 实时生成),不是静态 HTML。 |
| `transmodal-workstation` | 那是网页版**通用聊天工作台**(浏览器版 Claudian)。本 skill 是网页版**专用 concept design 工作台**——区别在 UI 完全针对 6 段管线优化,不是通用 chat。两者可以并存。 |
| `lyric-writing` / `music-composition` | 跨模态没冲突——一个写词曲一个画图。可以协作做 music video 概念设计 + 词曲。 |

---

## 已知限制 / 已知坑

1. **GPT-image-2 经常拒 prompt**(safety filter): 即便商标安全词版,某些场景词(`blood spray` / `gore` / `flayed skin`)仍被拒。skill **必须**尝试 3 次降级:原 prompt → 移除最敏感词 → 换更温和措辞。重试 3 次仍失败 → 报错给用户看具体被拒哪句。
2. **MCP 一次只能跑一个**(我们的 HTTP MCP 是 stateful session 单线程): thumbnail 阶段的 4-6 张是**连续快速调**,不是真并行。每张约 15-40s,4 张 = 1-3min。
3. **Seedance 视频** 异步,30-180s,只用于明确视频需求(动态 keyframe)——本 skill 默认不出视频,仅出静图。
4. **图片不能本地存** —— per CLAUDE.md 媒体工作流,所有图走 COS URL,本机不留(网页版历史靠 localStorage,不靠本地文件)。
5. **本机起服务** —— webapp 不是公网部署,只为本地用。多人共用需另起。

---

## 升级 / 改 skill

本 skill 是**团队共享 skill 起草版**,放在 `20_Members/marx/Drafts/`。

进入 `.claude/skills/concept-designer/` 走 vault `CLAUDE.md §"治理类改动"` 流程:

1. marx 起草(✅ 已完成)
2. 团队 review(等)
3. marx 用 Obsidian Move 移到 `.claude/skills/concept-designer/`
4. README 加一行

---

## License

MIT. 见 `LICENSE`。

无外部依赖(Python 3 标准库 + vault `.claude/mcp.json` 的 vault-media token)。**跨平台**(mac/Win/Linux 都能跑——前端是浏览器,后端是 Python stdlib)。

## 对外依赖

- vault-media MCP(团队服务器 `mcp.swgn100k.com`):本 skill 通过 vault `.claude/mcp.json` 读 URL + Bearer token,经 HTTP 代理 `generate_image` / `edit_image`。无 API key 嵌在源码。
- 本机 server 只绑 `127.0.0.1:7878`(不对外暴露;`HOST=` 可改但默认仅 loopback)。

## 更新日志

- v0.1.1 (2026-05-30) — server.py 明确仅绑 `127.0.0.1`(默认 HOST),文档 `python3 → python` 统一到 §5.x;`start.sh` 退为 thin wrapper(逻辑全在 `scripts/server.py`);新增"对外依赖"段。
- v0.1.0 (2026-05-28) — 首版起草。

---

## 调研致谢

本 skill 的设计借鉴了:

- **Anthropic 官方 skills**: `frontend-design`(anti-slop 范式)、`canvas-design`(philosophy-first 范式)、`algorithmic-art`(seeded reproducibility)
- **`claude-art-skill` (Jim Christian)**: brand-aesthetic-file + base-prompt-prefix 架构
- **`awesome-claude-design` (rohitg00)**: anti-slop fingerprint 目录 + remix recipe 范式
- **Midjourney / PromptHero**: 6-slot prompt grammar + concept artist 参考集
- **ComfyUI + civitai 40K LoRA stack**: WnD-v1 prompt convention + multi-view turnaround workflow

完整调研见 `references/world-class-skills-shortlist.md`。

40K 视觉语言深度调研致谢 John Blanche / Adrian Smith / Karl Kopinski / Jes Goodwin / Wayne England / David Gallagher / Aleksi Briclot / Igor Sid,见 `references/40k-design-language.md` 引用列表。
