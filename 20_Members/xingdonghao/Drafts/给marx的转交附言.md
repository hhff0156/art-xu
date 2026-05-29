---
type: governance-draft
target: 转给 marx (飞书 / 微信 / 当面)
created: 2026-05-29
author: xingdonghao
status: pending-delivery
---

# 给 marx 的转交附言

> 📋 **怎么用**:
> - **IM(飞书 / 微信)** → 只发下面 "TL;DR" 那一段(200 字)
> - **正式 review** → 发整段 "详版 memo",或转 PDF / 截图
> - 当面口述 → 按 1–5 节顺序说

---

## TL;DR(IM 版,~200 字)

@marx,用了你「主题曲大师」做了首 IDB《午餐》主题曲,Suno 真出了 2 首 demo(在我 `20_Members/xingdonghao/attachments/音乐URL.md`)。同步衍生:

1. **新 skill `jingle-master`**,补你 README 写"不输出音频"那一刀(草稿在 `20_Members/xingdonghao/Drafts/jingle-master/`)。
2. **vault-media `mirror_url_to_cos` proposal**——Suno URL 3-7 天会失效,需要镜像到团队 COS(`20_Members/xingdonghao/Drafts/vault-media-mirror-url-proposal.md`)。
3. **3 条 README 反馈**(详记在 `Drafts/试跑1-反馈.md`),其中 1 条是 README 跟 vault 实况脱节(`.claude/skills/{music-composition,lyric-writing}/` 在我 vault 里**找不到**——可能没 commit 进 git 或没同步)。

按治理规则我没自己 Move 进 `.claude/skills/`、没改你的文件,等你 review 拍板。Suno demo URL 倒计时 3-7 天。

---

## 详版 memo

### 1. jingle-master skill(草稿)

`20_Members/xingdonghao/Drafts/jingle-master/`
- `SKILL.md` — 本体(189 行,7 步工作流 + 失败模式 + 边界)
- `README.md` — 给你的 review 指南,部署后删

**定位**:补「主题曲大师 README §不擅长」明文写的"不输出音频"——读剧本 + 海报 → 调度 lyric-writing + music-composition → 调 Suno MCP 真出歌 → 登记 + 内联。

**要你 review 的点**:
- (a) frontmatter description 触发词覆盖够不够
- (b) §3 第 4 步"让两个姐妹 skill 自动协同"的调度方式认可吗
- (c) §6 不做的事是否合理
- (d) 整体能否进 `.claude/skills/` 作团队共享
- (e) 项目名约定:我倾向中文(`午餐`/`母女争吵`),你建议 slug?

### 2. vault-media `mirror_url_to_cos` proposal

`20_Members/xingdonghao/Drafts/vault-media-mirror-url-proposal.md`

**动机**:Suno 返回的 URL 是 `https://mcp.suno.cn/mcp/audio?t=<64hex>`,绑生成者 Suno 账户,3-7 天会失效。CLAUDE.md §媒体工作流已经把图 / 视频对齐到 COS,音频应该对齐。

**设计**:加一个**通用** `mirror_url_to_cos(url, key_prefix, filename, max_size_mb)` 工具。不只服务 jingle-master,任何 skill 出外链音视频都能复用。

**proposal 里有**:工具 schema + handler 伪代码 + 4 条测试用例 + SSRF 防护考虑 + 部署影响。

**要你确认**:
- `upload_to_cos` helper 是否真的可复用(我从你 generate_image 推断)
- SSRF 防护够不够(allowlist `*.suno.cn` 等?)
- 是否同意纳入 v3.4.0
- 估算工作量:服务端 ~2h,部署 ~10min,jingle-master 跟进 ~30min

owner OK 后 → 你执行服务端改动 + redeploy → 回我一声 → 我改 jingle-master SKILL.md §3 第 6 步。

### 3. 端到端跑通(真音频)

Suno 真出了 2 首《又是这个味道》变体:
- 变体 A(3:17)`https://mcp.suno.cn/mcp/audio?t=5ba71f45...`
- 变体 B(3:24)`https://mcp.suno.cn/mcp/audio?t=f1892818...`

完整登记 + 内联在 `20_Members/xingdonghao/attachments/音乐URL.md`,Obsidian 阅读模式可播。

### 4. 你 README 的 3 个反馈

#### 4.1 ⚠️ 物理文件 gap(最严重)

README 写 `.claude/skills/music-composition/` 和 `.claude/skills/lyric-writing/` 是团队共享 skill。但我 vault 里**这两个目录不存在**。

可能原因(你来定位):
- (a) 没 commit 进 git → 团队成员 pull 不到
- (b) commit 了但我这台没拉最新
- (c) 你只在本机 host (`~/.claude/skills/`) 装了,没放 vault `.claude/skills/`

**修订建议**:README 应明确"在 host 还是 vault 哪个位置 + 同步命令"。jingle-master skill 强依赖这两个,如果团队没有,触发会失败回落到"我自己干"(这次实战就是这种情况)。

#### 4.2 💡 缺剧本工作流章节

你 README 的 6 条起步 prompt 没覆盖"剧本 + 海报 → 主题曲"这个**高频影视场景**(IDB / 短片 / 剧集都需要)。

**修订建议**:v0.2 加一条:
> 这是 [剧名] 第 X 场关键画面 + 剧本片段。基于这场戏的情绪 / 人物状态 / 视觉色调,给我:歌词全结构 + 字调对位 + vocal direction + 和弦 + 风格 prompt。

#### 4.3 💡 Hook 范式注脚

"Hook 设计"工艺写的是流行歌范式(5 物理特征 + ear-worm 机制)。但**心理惊悚 / cinematic / dark ambient** 类需要 **reverse hook**——越冷越好。

**修订建议**:加一条"genre 反差工艺"注脚,提醒不同体裁的 hook 设计原则不同。

### 5. 时间敏感性

Suno URL 3-7 天会失效——proposal 越早 merge,我那 2 首 demo 就越早能锁进 COS。如果两周内 proposal 没进展,我会手动下载 demo 备份本地,但那违反 vault 媒体工作流原则,只是 fallback。

---

## 附:本次实战完整记录

`20_Members/xingdonghao/Drafts/试跑1-反馈.md` — 内含完整歌词、字调对位、vocal direction、和弦方案、中文 prompt、产物清单、未解决项。

(以上 Drafts 文件都没 git commit,你可以直接走 vault 文件树。)

— xingdonghao,2026-05-29
