---
placeholder_links: true
---

# AI 助手写盘边界（团队协作规则）

适用范围：本 vault 内所有 AI 写盘类插件（Claudian / Copilot / Smart Connections 等）。

## 默认写权限

- ✅ 允许自由写入：`20_Members/{当前用户}/**` 下任意路径
- ⚠️ 需要人工确认后才能写：`10_Submissions/{当前用户}/**`、`2-领域 Areas/{IP}-IP/**`（IP 工作区，含 task/、README、草稿等。**例外**：canon 路径、`{IP}-IP/task/lessons/**`、`{IP}-IP/方法论银行/**` 仍按"默认禁止"处理）
- ❌ 默认禁止写入：`00_Team/**`、`3-资源 Resources/**`、`2-领域 Areas 下不属于任何 IP-IP 的目录`、`4-归档 Archives/**`、`_templates/**`、其他成员的 `20_Members/{他人}/**`、`canon 路径（详见下方"Canon 路径的特殊保护"小节）`、`任意 IP 下 task/lessons/**`、`任意 IP 下的 方法论银行/**`（项目核心资产，必须人工 review 后由用户移入）

## 写入团队区的标准流程

1. AI 在 `20_Members/{当前用户}/Drafts/` 下生成草稿
2. 由用户人工 review
3. 由用户用 Obsidian 的 Move file 移到目标位置（保留反向链接）

## 硬性指令

- 任何 create / write / rename 操作之前，先检查目标路径是否在允许范围
- 不在允许范围的写操作，必须先向用户确认，等明确"可以"才执行
- 不要批量写入团队区。一次操作如果涉及超过 5 个团队区文件，停下来请求分批确认
- 移动文件一律使用 Obsidian 的 fileManager API，禁止用文件系统层面的 rename

## Canon 路径的特殊保护

Canon 在不同 IP 下可能有不同物理位置（模式 A：`{IP}/canon/`；模式 B / Mnemosyne 范式：`{IP}/超canon/` + `{IP}/{sub-unit}/_canon-{sub-unit}特定/`）。判断目标路径是否属于 canon 时，匹配以下任一规则即视为 canon，按"默认禁止"处理：

- 路径段名等于 `canon`
- 路径段名等于 `超canon`
- 路径段名以 `_canon-` 开头（含 `_canon-XX特定` 这种）

**理由**：canon 是 IP 的根基，AI 误写会污染所有依赖它的剧本、分镜、世界观笔记，恢复成本极高。

## 治理类改动的执行边界（决策 / 执行 / 起草三权分离）

针对**治理类**改动（影响他人或团队规则的修改），AI **只能起草建议**，不得代为执行编辑器/git 操作。**决策权和执行权都在改动发起人手里**。

### 什么算"治理类"

- 本 `CLAUDE.md`、各成员 `SOUL.md`、`canon/` / `超canon/` / `_canon-*` 路径内的文件
- 项目根的 `.gitignore`、`.gitattributes`、其他团队共享配置
- `.obsidian/`、`.claude/`、`.claudian/` 下任何团队共享的配置（除已在 `.gitignore` 列出的本机 per-user 项）
- 任何影响多名成员的命名约定、PARA 结构、wikilink 模式约定
- 任何会改变现有反向链接关系的批量重命名 / 移动
- 任何 host 上影响多 agent 共用的全局配置（如 `~/.claude/skills/` 团队共享 skill）

### 三种角色对应的行为

| 角色 | AI 可以做的 | AI 不可以做的 |
|---|---|---|
| **起草** | 写 proposal 草稿（放发起人自由区，如 `20_Members/{当前用户}/Drafts/`）；给精确到字符的 diff / patch / commit message；列出影响范围与回滚方案 | — |
| **决策** | — | ❌ 替发起人做"该不该改"的决定 |
| **执行** | — | ❌ 直接 Edit/Write 治理文件；❌ 自动 `git add` / `git commit` / `git push` 治理改动 |

### 例外（已显式授权）

- 发起人本人**在当次会话**明确说"执行 / 改 / 写"——AI 才可以执行**该次明确指定的**改动
- 默认状态：等同"未授权"，按起草建议走

### 对比：什么不算"治理类"（AI 在已授权场景下可执行）

| 类型 | 例子 | AI 行为 |
|---|---|---|
| 发起人自由区写盘 | `20_Members/{当前用户}/Drafts/` 任何文件 | 按本文件"默认写权限"默认允许 |
| 发起人本机配置 | `~/.openclaw/`、`~/.claude/settings.local.json` | 发起人授权后可执行（非团队共享） |
| 发起人主导的内容创作 | IDB 剧本 / 鱼骨图 / 笔记内容 | 按常规白名单 |

---

# 图片 / 视频生成工作流（Claudian 行为规则）

`vault-media` MCP 服务（部署在团队共享服务器 `mcp.swgn100k.com`）已升级为**「生成 → 自动上传腾讯云 COS → 返回公读 URL」**。媒体**不再落本地、不进 git 仓库**：笔记里只放一行 URL、内联从 COS 显示——既看得见、又不占盘、不撑大仓库，且队友 pull 后都能直接看。

> 为什么规则写在 CLAUDE.md：`.claude/mcp.json`、`.claudian/claudian-settings.json` 已被 `.gitignore` 忽略（防令牌泄露、因机器而异），改它们不会随 git 分发；服务器是共享的、已统一返回 COS URL。能随 git 发给全员的只有 CLAUDE.md。

## 硬性规则

1. **生成媒体 = 调 `vault-media` 工具，用服务器返回的 COS 公读 URL**（`generate_image` / `image_to_video` / `text_to_video`）。服务器已把文件传进 COS，返回的是**永久公读 URL**（形如 `https://trbucket-….cos.ap-shanghai.myqcloud.com/obsidian-media/...`）。**不要再 base64 解码、不要再下载到本地 `attachments/`**——那是旧流程、已废弃（会占盘、撑大仓库）。
2. **内联嵌入**（让用户直接看见，不是裸链接）：
   - 图片：`![](COS_URL)`
   - 视频：`<video controls src="COS_URL" width="640"></video>`（**阅读模式**才渲染成播放器）
3. **登记 URL**：每次生成后把 URL 追加进当前用户的记录本（不存在就按模板新建：表头 `日期 | 描述 | 模型 | COS URL` + 预览区）：
   - 图片 → `20_Members/{当前用户}/attachments/图片URL.md`
   - 视频 → `20_Members/{当前用户}/attachments/视频URL.md`
   - **只记用户主动让生成的；测试 / 废弃的不进表。**
4. **标注模型**：`generate_image`→**GPT-image-2**；`image_to_video` / `text_to_video`→**Seedance 2.0**（经 `api.apiyi.com` / 火山方舟，返回数据不带模型字段，以工具定义为准）。
5. **不要改 `.claude/mcp.json` 的 `contextSaving`**（省 context 模式，与存图无关）。
6. 图生视频的参考图须先压缩（见下「图生视频补充」），否则被 nginx 413 拦。

## 标准操作步骤（直接 HTTP 调 MCP，取 COS URL）

凭据从各自 `.claude/mcp.json` 读，自动适配每个员工：

```bash
URL=$(python3 -c "import json;print(json.load(open('.claude/mcp.json'))['mcpServers']['vault-media']['url'])")
AUTH=$(python3 -c "import json;print(json.load(open('.claude/mcp.json'))['mcpServers']['vault-media']['headers']['Authorization'])")
SID=$(curl -sS -D - -o /dev/null -X POST "$URL" -H "Authorization: $AUTH" -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"cli","version":"1"}}}' \
  | tr -d '\r' | awk -F': ' '/^mcp-session-id/{print $2}')
curl -sS -X POST "$URL" -H "Authorization: $AUTH" -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" -H "mcp-session-id: $SID" \
  -d '{"jsonrpc":"2.0","method":"notifications/initialized"}' >/dev/null
# 调 generate_image（size 1024x1024 最稳；偶发 400 / 限流就重试或回退 1024）
curl -sS -X POST "$URL" -H "Authorization: $AUTH" -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" -H "mcp-session-id: $SID" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"generate_image","arguments":{"prompt":"<英文提示词>","size":"1536x1024"}}}' \
  -o /tmp/vm_resp.txt
# 从返回文本提取 COS 图片 URL
python3 - <<'PY'
import json,re
raw=open('/tmp/vm_resp.txt',encoding='utf-8',errors='replace').read()
msg=next(o for l in raw.splitlines() if l.startswith('data:') and l[5:].strip().startswith('{') for o in [json.loads(l[5:])] if o.get('id')==2)
txt=" ".join(c.get('text','') for c in msg['result']['content'] if c.get('type')=='text')
print(re.search(r'https?://\S+?\.(?:png|jpg|jpeg|webp)', txt).group(0))
PY
```

拿到 URL → 回复里 `![](URL)` 嵌入 + 追加进 `图片URL.md`。

## 图生视频补充（image_to_video / text_to_video）

1. **参考图压缩**（避免 nginx 413，上限约 1MB；跨平台 Python 实现，需 `pip install Pillow`）：

   ```bash
   python -c "import sys,tempfile,pathlib; from PIL import Image, ImageOps; src=sys.argv[1]; im=ImageOps.exif_transpose(Image.open(src).convert('RGB')); im.thumbnail((640,640)); out=str(pathlib.Path(tempfile.gettempdir())/'vm_ref.jpg'); im.save(out,'JPEG',quality=60); print(out)" <源图>
   ```

   输出路径打印在 stdout（mac 通常是 `/tmp/vm_ref.jpg`，Windows 通常是 `%TEMP%\vm_ref.jpg`）；下游 base64 编码读这个路径即可。一张 1024² PNG（~1.8MB）压成最长边 640 的 JPEG 约 100KB。
   > 旧 mac-only 写法 `sips -s format jpeg -s formatOptions 60 -Z 640 <源图> --out /tmp/vm_ref.jpg` 已按 §5 第 7 条作废。
2. 视频同样返回 **COS 公读 URL**（`.mp4`）。用 `<video controls src="URL" width="640"></video>` 嵌入 + 追加进 `视频URL.md`；图生视频可用**源图当封面**：`<video controls poster="源图URL" src="视频URL">`。**`poster=` 的唯一合法来源是「本次 `image_to_video` 调用入参的那张源图 URL」**（即本会话上一步真正喂给视频生成的图）。跨会话引用旧视频、或拿不到当时的入参源图时，**一律不加 `poster=`**，让浏览器用 mp4 第一帧当封面——宁可没封面，也不要错封面。`text_to_video` 没有入参源图，**永远不加 `poster=`**。

```bash
# 前置：URL / AUTH / SID 握手同上
python3 - <<'PY'
import json,base64
b64=base64.b64encode(open('/tmp/vm_ref.jpg','rb').read()).decode()
json.dump({"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"image_to_video",
  "arguments":{"image_base64":b64,"duration":5,"resolution":"480p","ratio":"16:9","prompt":"<运动提示词>"}}}, open('/tmp/vm_vreq.json','w'))
PY
curl -sS -X POST "$URL" -H "Authorization: $AUTH" -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" -H "mcp-session-id: $SID" \
  --data-binary @/tmp/vm_vreq.json -o /tmp/vm_vresp.txt
python3 - <<'PY'
import json,re
raw=open('/tmp/vm_vresp.txt',encoding='utf-8',errors='replace').read()
txt=next(c['text'] for l in raw.splitlines() if l.startswith('data:') and l[5:].strip().startswith('{') for o in [json.loads(l[5:])] if o.get('id')==2 for c in o['result']['content'] if c.get('type')=='text')
print(re.search(r'https?://\S+?\.mp4', txt).group(0))
PY
```

参数：`duration` 默认 5；`resolution` `480p` / `720p`；`ratio` 默认 `16:9`，方图想保留全画面用 `1:1`。

---

# 成稿打分工作流 · gate2 三模型评委会（Claudian 行为规则）

小说**成稿**的打分（gate2）已部署成共享 MCP 服务 `score-mcp`（部署在团队服务器 `mcp.swgn100k.com`，与 vault-media 同机、同一套 Bearer 鉴权）。三个异构模型 **Opus 4.7 / GPT-5.5 / Gemini 3.1 Pro** 经 apiyi 各自独立按统一 rubric 打分、**互不通气、不聚合**，返回三份 scorecard。系统全貌见 [[审稿系统-Hermes]]，流程见 [[打分loop-SOP]]，rubric 见 [[成稿打分-rubric-v1]]。

## 硬性规则

1. **成稿打分 = 调 `score-mcp` 的 `score_draft` 工具**，不要在本地手搓三次模型调用。服务器握 apiyi key、并行三模型、返回三份独立 scorecard（六维分 + Top3 改稿优先级 + 一句话总评 + 该模型自判）。
2. **三家各打各的，不聚合**：放行与否由**人工**看三份分 + 稿子签字。Claude/服务都不得自动签 verdict。
3. **服务 stateless，记忆/记录留 git 仓库**：把三份 scorecard 套 `打分记录.md.template` 写进 `1-项目 Projects/{IP}/{故事名}/审稿/{故事名}打分-v{N}.md`（写 project 属「需人工确认」，先点头）；跨故事「反复弱项/校准」记忆维护在仓库内 `3-资源 Resources/平台层-审稿系统-Hermes/Hermes成稿打分层/记忆/scorer-{IP}.MEMORY.md`（Hermes 格式，随 git 全队共享，谁打分谁 commit）。
4. **模型版本不焊死**：以 apiyi 当前最强推理档为准（勿用 Flash/mini 速度档）。换版改服务器 `score_mcp.py` 的 `PANEL` 即可，源在仓库 `Hermes成稿打分层/server/score_mcp.py`。
5. **密钥铁律**：apiyi key 只在服务器 `.env`；成员只在自己 `.claude/mcp.json` 放 `vmcp_` token，绝不进 git。

## 成员一次性接入（在自己 `.claude/mcp.json` 加，token 用已有的 vault-media `vmcp_` 那把）

```json
"score-mcp": {
  "type": "http",
  "url": "https://mcp.swgn100k.com/score",
  "headers": { "Authorization": "Bearer vmcp_你的token" }
}
```

## 标准操作步骤（直接 HTTP 调 MCP）

握手同 vault-media（initialize → notifications/initialized 取 `mcp-session-id`），端点换成 `https://mcp.swgn100k.com/score`。然后 `tools/call` 调 `score_draft`，`arguments` 传文本：

```
{ "name":"score_draft", "arguments":{
    "draft":"<小说稿全文>",
    "rubric":"<成稿打分-rubric-v1.md 全文>",
    "upstream":"<鱼骨图 + 写执 等上游全文>",
    "context":"<可选：作者品味-跨IP 等>",
    "memory":"<可选：scorer-{IP}.MEMORY.md 内容>",
    "story":"<故事名>", "version":"<第几稿>" } }
```

返回 `scorecards`（三份，每份含 `scores`/`reasons`/`composite`/`top3`/`summary`/`verdict`）。打分约 2 分钟（nginx 已设 600s 超时）。探活可先调 `health`。

---

# Skill 自我进化工作流 · 三模型逼问（Claudian 行为规则）

我们的 skill 用**真实使用反馈 + 三模型评委会**持续进化(配方源自 [[人物_Garry_Tan]],见 [[概念_Evals]])。体系全貌见 [[skill进化-Hermes]],流程见 [[skill进化-SOP]],测试规范见 [[evals规范]]。评委会复用同一个 `score-mcp` 服务的 `improve_skill` 工具。

## 硬性规则

1. **员工用完任意团队 skill,主动写 field report**:当用户说"我用完 X skill" / "记一下用 X 遇到的问题" / 或你判断刚用了某团队 skill 且有改进点时,**按 `field-report模板.md.template` 写一份带「真实输入 + skill 实际输出 + 哪里不对 + 期望」的报告**(只写一句抽象抱怨没用——评委会要看真实 I/O 才能"尝菜"),然后 `python3 平台层-skill进化-Hermes/scripts/collect_report.py {skill} <报告>` 入队。敏感信息先脱敏。
2. **进化是批量 + 人审,不是 per-report 自动改**:攒够(默认≥3)或维护者说"进化 X"才跑 `evolve.py {skill}`。它只产出**提案**(skill diff + 回归测试),**绝不自动改 skill**。skill 是团队共享资产(治理类),落地由维护者 review 后手动执行。
3. **改进必须落两层测试**:每条采纳的改法配一条**确定性回归断言**(进 `队列/{skill}/evals/`,`run_eval.py` 跑)+ 必要时 LLM-judge 语义判据。只靠 LLM-judge 会漂移、会被刷分。
4. **被修复的 field report → 永久 eval 用例**,`source` 指回原报告;以后谁把它改坏,`run_eval.py` 立刻红。
5. **triage**:不是所有"问题"都改 skill——分清 skill 的锅 / 用户输入问题 / 模型能力天花板。
6. **落地后**:skill-board 该 skill 版本号 +1 记一条日志,对应 report `status` 改 `resolved`。

## 触发语(用户对 Claudian 说)

| 用户说 | Claudian 动作 |
|---|---|
| 「记一下我用 {skill} 遇到的问题」/「我用完 {skill} 了」 | 按模板写 field report(带真实 I/O)→ collect_report 入队 |
| 「进化 {skill}」/「{skill} 攒够了跑一轮」 | `evolve.py {skill}` → 三模型提案 → 提示维护者 review,**不自动改 skill** |
| 「跑 {skill} 的回归」 | `run_eval.py {skill}` → 确定性断言全绿才算没回归 |

---

# Lesson 工作流指令映射（Claudian 行为规则）

本节是给 Claudian 自己读的执行手册：用户说出下列任意自然语言指令时，按对应的精确操作执行。

## 指令：推进评审队列

**用户句式**：包含"推进评审 / 提交评审 / 提名 / promote to candidate"任一关键词。

**前置检查**：
1. 当前活动笔记存在
2. 笔记 frontmatter 包含 `lesson` 标签和 `scope: project`，否则停下来报告"这不是一条项目层 lesson"

**操作**：在 `tags` 数组追加 `candidate-team`（已存在则跳过，报告"已经在队列里了"）。

**权限**:任意用户。

---

## 指令：撤回评审

**用户句式**：包含"撤回评审 / 退出评审 / withdraw from candidate"任一关键词。

**前置检查**：当前笔记 `tags` 含 `candidate-team`，否则报告"这条不在评审队列里"。

**操作**：从 `tags` 移除 `candidate-team`。

**权限**：任意用户。

---

## 指令：通过晋升

**用户句式**：包含"晋升 / 通过 / approve and promote"任一关键词。

**前置检查**：
1. 用户必须用 `[[标题]]` 形式明确给出目标，不接受"当前笔记"作为隐式目标
2. 目标笔记必须有 `#lesson` 和 `candidate-team` 标签，否则停下来报告
3. **honor-system 权限确认**：执行前必须复述意图——"我理解你想把 [[X]] 晋升到团队层，请确认你被授权做这个决定"——用户回"确认/yes/可以"才执行。无法验证身份是已知限制，Git commit 会留下操作者记录

**操作**：
1. 把目标笔记 frontmatter 的 `scope` 改为 `team`
2. 从 `tags` 移除 `candidate-team`
3. 在 `tags` 追加 `team-lesson`

---

## 指令：驳回评审

**用户句式**：包含"驳回 / 拒绝晋升 / reject"任一关键词。

**前置检查**：同"通过晋升"的 1、2、3 项。

**操作**：从目标笔记 `tags` 移除 `candidate-team`（`scope` 保持 `project`，不动文件位置）。

---

## 指令：查询评审队列

**用户句式**：包含"评审队列 / 候选 / candidate queue / 待评审"任一关键词。

**操作**：扫描全 vault，过滤出同时有 `#lesson` 和 `#candidate-team` 的笔记，按 `file.mtime` 降序，每行输出：`标题 | 源项目 | 作者 | 最后更新日期`。

**权限**：任意用户（只读）。

---

## 通用规则

1. 上述所有写入操作的目标都在 `1-项目 Projects/{IP}/task/lessons/`，该路径按 CLAUDE.md 的写权限规则属"默认禁止 AI 写入"。但用户明确发起本节列举的指令本身即构成 explicit user instruction，可以执行——**严格限定在本节列举的指令范围内、只改 frontmatter、每次操作单文件**。任何超出范围的写入仍走"先向用户确认"的标准流程。
2. 如果用户句式接近但不完全匹配上述关键词，Claudian 必须先复述理解的意图，让用户确认后再执行（"我理解你想把当前这条 lesson 推进评审队列，对吗？"）。
3. 所有操作完成后简短报告：动了哪个文件、frontmatter diff、有无警告。
4. 用户说"撤销"或"undo"时，回滚刚才那一步的 frontmatter 改动。

---

# CLAUDE.md — Obsidian Vault 工作约定

本文件用于约束 Claude 在本目录中的所有行为。任何与本文件冲突的默认习惯,均以本文件为准。

---

## 0. 仓库性质

- **当前目录是一个 Obsidian Vault**(库),不是普通代码仓库。
- 所有 `.md` 文件按 **Obsidian Flavored Markdown (OFM)** 处理,而非 GitHub Flavored Markdown。
- 仓库根目录:`/Users/marx13738460375/Documents/Obsidian Vault`

---

## 1. Obsidian 工作规范

### 1.1 链接与引用
- **优先使用双链**:`[[笔记名]]`,而不是 `[文本](路径.md)`。
- **不要把已有的 wikilink 自动改写成普通 Markdown 链接**。
- **不要破坏笔记之间已有的链接关系**:重命名 / 移动文件前必须先排查反向链接(backlinks)。
- 嵌入语法 `![[笔记名]]`、块引用 `[[笔记名#^块ID]]`、标题引用 `[[笔记名#标题]]` 均需保留原样。

### 1.2 笔记命名
- **新建笔记优先使用清晰的中文标题**,例如 `学习 Obsidian.md`、`每日回顾模板.md`。
- 文件名即标题,避免使用 `/ \ : * ? " < > |` 等会破坏跨平台兼容性的字符。
- 同主题多篇笔记可使用前缀分组,如 `Obsidian-插件清单.md`、`Obsidian-快捷键.md`。

### 1.3 Obsidian 专有语法(保留并正确使用)
- **Frontmatter (YAML)**:
  ```yaml
  ---
  tags: [学习, obsidian]
  created: 2026-05-20
  aliases: [别名1, 别名2]
  ---
  ```
- **标签**:行内 `#标签` 与 Frontmatter 中的 `tags:` 字段。
- **Callout**:
  ```markdown
  > [!note] 标题
  > 内容
  ```
  常用类型:`note` / `tip` / `warning` / `important` / `quote` / `todo`。
- **任务列表**:`- [ ]` 未完成 / `- [x]` 已完成。
- **内部链接**:`[[笔记]]`、`[[笔记|显示文本]]`、`[[笔记#标题]]`、`[[笔记#^块ID]]`。
- **嵌入**:`![[图片.png]]`、`![[笔记]]`、`![[笔记#标题]]`。

---

## 2. Vault 安全规则

### 2.1 隐藏目录(默认禁止改动)
未经我明确要求,**不得修改或删除**以下目录中的任何内容:
- `.obsidian/` — Obsidian 配置、插件、主题、快捷键
- `.claude/` — Claude Code 项目配置
  - **例外**:`.claude/skills/` 是**团队共享 skill 资产**(2026-05-26 commit `d410b8f` 起)。允许 AI **读 + 触发使用**;但**写改动**(新增 skill / 改 SKILL.md / 删 skill)仍按本节"默认禁止"处理,走 §"治理类改动的执行边界" 的起草-review-Move 流程。索引见 `.claude/skills/README.md`。
- `.claudian/` — Claudian 相关配置
- 其他以 `.` 开头的隐藏目录

### 2.2 文件操作前必须确认
- **删除 / 移动 / 重命名笔记前**,必须先:
  1. 说明影响范围(包括反向链接、嵌入引用、Canvas 引用)
  2. 列出受影响的文件清单
  3. **明确征求我的确认**,得到「确认 / 同意 / 执行」等明确回复后再动手
- **批量修改文件前**,必须先给出:
  - 完整计划
  - 文件清单(精确到路径)
  - 预期变更(摘要级别即可)

### 2.3 默认不动以下内容(除非我明确要求)
- 附件:`.png` `.jpg` `.jpeg` `.gif` `.webp` `.svg` `.pdf` `.mp4` `.mp3` 等
- Canvas 文件:`.canvas`
- Bases 文件:`.base`
- 模板目录(若存在):通常是 `Templates/` 或 `模板/`
- Daily Notes 目录(若存在)

---

## 3. PARA 组织规则

本 Vault 使用 **PARA** 结构组织内容:

| 目录 | 含义 | 收录内容 |
|---|---|---|
| `1-项目 Projects/` | 项目 | **有明确目标和截止时间**的事项,如「6 月前完成简历改版」 |
| `2-领域 Areas/` | 领域 | **长期承担的责任**,如健康、财务、家庭、职业发展、习惯 |
| `3-资源 Resources/` | 资源 | **感兴趣的主题与参考资料**,如教程、读书笔记、技术参考 |
| `4-归档 Archives/` | 归档 | 已完成或不再活跃的内容 |

### 归位指引
- 学习资料 / 教程 / 参考内容 → `3-资源 Resources/`
- 长期维护的责任、习惯、健康、财务 → `2-领域 Areas/`
- 有明确目标和截止时间的事项 → `1-项目 Projects/`
- 已完成或不再活跃 → `4-归档 Archives/`

### 子目录建议
- 在每个 PARA 一级目录下,按主题再分子目录,例如 `3-资源 Resources/Obsidian/`、`2-领域 Areas/健康/`。
- 子目录名称可使用中英文混合,保持一致风格即可。

---

## 4. 执行习惯

1. **先只读分析,再提建议**:接到模糊请求时,默认先扫描 / 阅读,再给出方案,不要直接动手改文件。
2. **修改前先列出文件清单**:即使只改一个文件,也明确说明路径。
3. **修改后给出变更摘要**:简明列出新增 / 修改 / 删除项。
4. **输出风格**:简洁、结构化、中文为主;能用表格 / 列表说明的,不用大段散文。
5. **不主动总结闲聊**:仅在做出实质变更或回答问题时输出必要内容。

---

## 5. 工具偏好（本 vault 制作 HTML / 演示文稿）

任何在本 vault 内"做 HTML"的需求,**先判断目的是演示还是阅读,然后走对应的 Python skill,不允许手写 HTML**。

| 需求场景 | 走哪个 skill | 输出文件后缀 |
|---|---|---|
| **演示用 HTML / 给团队展示 / 投屏 / 幻灯片** | `~/.claude/skills/obsidian-md-to-revealjs/convert.py` | `*.reveal.js.html` |
| 阅读 / 打印 / 邮件分享用的静态网页 | `~/.claude/skills/obsidian-md-to-html/convert.py` | `*.html` |

**硬性约定**:

1. 演示类 HTML 文件名**必须**以 `.reveal.js.html` 结尾,普通静态 HTML 用 `.html`,便于一眼区分
2. 两个 skill 都是零外部依赖(Python 3 标准库 + jsdelivr CDN),可在 vault 内任何位置执行
3. `obsidian-md-to-revealjs` 依赖 `obsidian-md-to-html` 的 parser(改 parser 两边都受益),不要复制粘贴 parser 代码
4. **不要直接 Write 一份手写 HTML**,即便用户只是"想要个 HTML"——先确认目的、再选 skill、再跑 skill
5. 输出位置遵守 §0 写权限:落到 `00_Team/`、`3-资源 Resources/` 等"默认禁止"区,**必须先向用户确认**
6. **以上两个 skill 已通过 vault `.claude/skills/` 团队共享**(2026-05-26 commit `d410b8f` 起,索引见 `.claude/skills/README.md`)。队友 git pull 后 Claude Code 自动按 skill name 加载,**无需各自装**。本节路径列 `~/.claude/skills/` 是 marx 个人习惯位置;触发只看 skill name,host 或 vault 路径均可命中。
7. **团队共享脚本一律跨平台**(见下方"§5.x 跨平台脚本基线")。任何要进 git 且会被队友执行的脚本/片段,只能用 **Python 3 标准库** 或 **Node.js**;**禁止**把 mac-only 命令(`sips`、`pbcopy`、`pbpaste`、`open`、`osascript`、`say`、`afplay`、bash heredoc 等)写进 CLAUDE.md、`.claude/skills/`、`.claude/settings.json` 或其他团队共享路径。Mac 限定能力请封装在 mac-only skill 里,并在 SKILL.md 顶部显式标注 `Platform: macOS only`。

**触发关键词**:

- 演示类(走 revealjs):"演示文稿" / "幻灯片" / "slide deck" / "给团队展示" / "投屏" / "reveal.js" / "演讲用"
- 阅读类(走 html):"转 html" / "导出 HTML" / "可分享网页" / "可打印版本" / "做个小站"

### §5.x 跨平台脚本基线(团队共享脚本的硬约束)

团队成员混合 mac / Windows。**任何会进 git 仓库、被队友 Claude Code 加载或执行的脚本**,必须满足以下基线,否则一律不许合入:

| 维度 | 允许 | 禁止 |
|---|---|---|
| **语言** | Python 3(优先标准库;第三方依赖列 `requirements.txt`)、Node.js(列 `package.json`) | bash / zsh / PowerShell 专属脚本进团队共享路径 |
| **命令** | `python` / `node` / `git` / `curl`(三平台都有) | `sips`、`pbcopy`、`pbpaste`、`open`、`osascript`、`say`、`afplay`、`launchctl`、bash heredoc(`<<EOF`) 等 mac/Unix 专属 |
| **路径** | `pathlib.Path`、相对路径、`{当前用户}` 占位符 | 硬编码 `/Users/...`、`C:\Users\...` 等绝对路径 |
| **行尾** | 仓库根 `.gitattributes` 统一 `eol=lf` | 提交 CRLF / 混合行尾 |
| **入口** | `python convert.py`(mac 同学自己 `alias python=python3`) | 在团队脚本里写死 `python3`(Windows 默认只装 `python`) |

**适用范围**:

- `CLAUDE.md` 中的所有可执行代码块
- `.claude/skills/**`
- `.claude/settings.json` 的 hook 命令
- `00_Team/**` 下任何 `.sh` / `.py` / `.js`
- 任何在 CLAUDE.md 中被引用为"团队默认走的"工具脚本

**例外(显式标注后可保留)**:

- Mac 限定的 GUI 驱动类 skill(如 `claudian-bridge`、`feishu-cc-bridge-deploy`)——在 SKILL.md 顶部第一行写 `Platform: macOS only`,Windows 同学的 Claude Code 看到就跳过,不视为违规。
- 个人 host 上 `~/.claude/skills/` 的脚本(不进 git,纯本机)。

**违规处理**:发现团队共享路径里有 mac-only 片段,起草替换方案(Python/Node 等价实现)走治理类流程 review。

> 已知待整改项(规则生效时存在的历史违规,后续逐条单独提案):
> 1. ✅ 已整改(2026-05-27):「图片/视频生成工作流」中的 `sips` 压图命令已替换为 Python (Pillow) 跨平台实现。
> 2. 该工作流剩余的 bash / heredoc / `/tmp` 硬编码路径仍待整改,需单独提案。

---

## 6. 备忘

- 本文件本身也是一份「领域」级长期文件,任何修改请遵循 §2.2 的确认流程。
- 若发现本文件中的规则与 Obsidian 默认行为或某个插件冲突,先告知我,不要擅自调整。
