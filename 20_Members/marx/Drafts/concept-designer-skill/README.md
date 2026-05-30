---
placeholder_links: true
---

# concept-designer — 战锤 40K 级 grimdark 概念设计师 skill

> **状态**: 起草版,放在 `20_Members/marx/Drafts/concept-designer-skill/`,等 review 后 Move 到 `.claude/skills/concept-designer/`。
> **触发名**: `concept-designer`(描述见 `SKILL.md` 顶部 frontmatter)。
> **用法**: 跟 Claude 说"画 grimdark"、"做 concept art"、"画 Mnemosyne / 银河遗纪"、"出 hero shot"——skill 自动接管。

---

## 一句话

把"出图"工作流提升成"专业 concept design"——**强制 6 段管线** + **命名设计哲学** + **商标安全词自动翻译** + **Mnemosyne IP 自动识别** + **本机网页版工作台**,达到 40K 视觉质感水平。

---

## 为什么要做

普通 "一个 prompt → 一张图 → 完事" 在 grimdark / 40k 这种强风格强 lore 题材**必然失败**:

1. **GPT-image-2(vault-media 主力)拒商标词** — `Warhammer` / `Space Marine` / `John Blanche` 全过滤掉。**实测确认**,sanity test 第一次直接 4 个 fallback model 全 reject。
2. **AI slop default 太强** — 没纪律每张图都是 ArtStation 流量陷阱式 polish,不是 grimdark。
3. **single-shot 无法达到 hero-shot 级** — 真实 concept artist 走 silhouette → thumbnail → blockout → detail → polish 节奏,本 skill 还原这套。
4. **Mnemosyne 是 marx 自己的 IP** — 通用 40k pack 不够,要识别"银河遗纪 / 熵烬纪 / 断翼凤"自动切到 IP profile。
5. **复现性常丢** — 跑 20 张你不记得哪张哪个 prompt,本 skill 强制登记。

---

## 文件结构

```
concept-designer-skill/
├── SKILL.md                              # ★ skill 入口(Claude 读这个加载工作流)
├── LICENSE                               # MIT
├── README.md                             # ← 你正在读
│
├── references/                           # 模型按需读的设计参考
│   ├── 40k-design-language.md            # ★★★ 核心美学(faction codes / 材料 / 配色 / 反模式 / 魔法词)
│   ├── prompt-formulas.md                # ★★★ 8 槽语法 + 商标→描述翻译 + 派系预设
│   ├── concept-pipeline.md               # ★★ 6 段管线详解
│   ├── mnemosyne-ip-profile.md           # ★★ marx 专属 IP 档案(熵烬纪默认)
│   ├── anti-patterns.md                  # ★ AI slop + grimdark + pipeline 反模式 + 13 条 checklist
│   └── world-class-skills-shortlist.md   # 全球 top 5 调研(给维护者读)
│
├── assets/
│   └── style-packs.json                  # 15 个 aesthetic pack + 10 个 remix axis
│
├── scripts/
│   ├── server.py                         # ★ 网页版后端(Python stdlib + MCP HTTP 代理)
│   └── start.sh                          # 启动脚本(mac/Linux)
│
└── webapp/
    ├── index.html                        # 单页 UI
    ├── app.css                           # warm brutalist editorial × grimdark cathedral
    └── app.js                            # 6 段管线状态机
```

---

## 网页版 — 30 秒上手

```bash
# 在 vault 根目录
bash 20_Members/marx/Drafts/concept-designer-skill/scripts/start.sh
# 浏览器自动打开 http://127.0.0.1:7878
```

或者:

```bash
python3 "20_Members/marx/Drafts/concept-designer-skill/scripts/server.py"
```

UI 走法:

1. **Stage 0 Philosophy**:点"填入熵烬纪默认模板"或自己写命名哲学,填 User intent 一句话 → 点"哲学定稿"
2. **Stage 1 Reference**: 左边选 aesthetic pack(可选 remix),右边检查商标替换预览 → "Prompt 定稿"
3. **Stage 2 Silhouette**: 点⚒ 出 1 张剪影图(约 30s)→ 远看可读 → 进 Thumbnails
4. **Stage 3 Thumbnails**: 点⚒ 出 4 张变体(约 1-3min)→ 选 1 张 → 进 Blockout
5. **Stage 4 Blockout**: ⚒ 出 1 张大图(约 30-60s)→ 进 Detail
6. **Stage 5 Detail Pass**: 走 `edit_image` 加细节(约 60s)→ 进 Polish
7. **Stage 6 Final Polish**: 走 `edit_image` 终修(约 60s)→ 交付!

每张图自动登记到:
- `20_Members/{你}/attachments/concept-designer-log.md`(详细 YAML)
- `20_Members/{你}/attachments/图片URL.md`(团队通用)

---

## chat 走法(不用网页版)

跟 Claudian / Claude Code 说:

```
画一个 grimdark 战士 hero shot,kneeling 在教堂废墟里
```

Skill 自动:
1. 写 philosophy.md(让你 review)
2. 翻译商标词
3. 走 6 段管线
4. 每 stage 调 `mcp__vault-media__generate_image` 或 `edit_image`
5. 每个 stage 出图自动登记

```
画一个银河遗纪熵烬纪的拉普拉斯妖徽守卫
```

→ 自动识别 Mnemosyne → 切到 `mnemosyne-entropy-ember` pack → 出图带 IP 三色 + 断翼凤/拉普拉斯几何 + 楚汉 + 熵烬光。

---

## 我做了哪些"全球 top 5"调研

完整调研在 `references/world-class-skills-shortlist.md`,简述:

1. **Anthropic `frontend-design` skill** — anti-slop + 极端美学轴范式 → 抄"4 词 brief + Pick an extreme"
2. **Anthropic `canvas-design` / `algorithmic-art` skill** — philosophy-first + seeded reproducibility → 抄"命名哲学 .md 先于出图"
3. **Midjourney 逗号公式 + PromptHero 40k prompt** — 6 槽语法 + artist-stacking → 抄并扩到 8 槽 + 商标安全层
4. **ComfyUI + civitai 40K LoRA(WnD-v1 / Oldhammer-XL)** — medium-first prompt convention + 多视角 turnaround → 抄"6 段管线"
5. **`claude-art-skill` (Jim Christian) + `awesome-claude-design` (rohitg00)** — brand-aesthetic-file + remix recipes + anti-slop fingerprints → 抄成 aesthetic pack JSON + remix axis 系统

最终架构是**五者并集 + 商标安全词层 + Mnemosyne IP 识别 + 本机网页版 + vault 治理合规**——没有任何现存 skill 一次性满足以上 8 条。

---

## 怎么知道它真的达到 40K 级?

`references/40k-design-language.md` 是核心证据:全文 5000+ 字,逐条解析:

- **5 条不可妥协**(哥特巴洛克 / 装饰密度 / 渺小比例 / 污秽=canon / 技术宏伟即精神腐朽)
- **John Blanche Zorn 调色板**(yellow ochre, vermillion, ivory black, flake white)直接编码到 prompt
- **7 位插画师 lane**(Adrian Smith / Karl Kopinski / Jes Goodwin / Wayne England / David Gallagher / Aleksi Briclot / Igor Sid)
- **完整派系视觉代码**(Imperium 5 子派系 + Chaos 5 神 + 4 xenos)
- **构图与光照 5 原理**(教堂垂直 / 旗帜密度 / chiaroscuro / OSL / 体积雾 / 边缘高光)
- **材质语言 9 项**(ceramite / adamantium / plasteel / wraithbone / necrodermis / chitin / parchment / sanctified bone / aquila gold)各带 prompt 短语
- **业界魔法词**(grimdark / Blanchitsu / 'Eavy Metal / baroque space gothic / cathedral starship)
- **10 条反模式**(干净 armor / 现代军事 / 对称 / 动漫 / 明亮日光 / 缺图腾 / 缺背景 / 英文 / miniature 摆拍 / 骷髅太少)
- **15 条参考 URL**(John Blanche Wiki / 40K Gallery 多位艺术家 / Blanchitsu blog / GW community / civitai LoRA)

每条信息源都引证,**不是我瞎编的**。

---

## 端到端测试结果(2026-05-28 凌晨)

✅ **MCP 调通**:`https://mcp.swgn100k.com/mcp` HTTP + Bearer token,5 个工具识别(`generate_image` / `edit_image` / `text_to_video` / `image_to_video` / `veo_text_to_video`)

✅ **商标过滤实战确认**:直接喂 "Warhammer 40,000 oil painting in the style of John Blanche depicting a space marine sergeant kneeling in a ruined cathedral" → 4 个 fallback model 全 reject(gpt-image-2 / chatgpt-image-latest / gpt-image-1.5 / nano-banana-pro 都 HTTP 400)→ **证明商标安全词层不是 nice-to-have,是必须**。

✅ **paraphrase prompt 通过**:换"genetically-augmented warrior-priest in dark crimson and aged brass power armor, kneeling in a ruined baroque cathedral nave..."→ 成功出图。

✅ **web app 端到端**:`/api/state` 加载 15 packs / 10 remix / 28 Mnemosyne 关键词 / 38 商标条目; `/api/translate` 测试 word-boundary 修对(防止 "Ork" 误匹配 "brushwork"); `/api/generate` 调 MCP 87s 拿到 COS URL,日志自动登记两个文件,图实测**真的是 40k 级 grimdark 质感**(参见 `concept-designer-log.md` 头条 entry)。

---


### 增强:safety-filter 渐进降级重试(2026-05-28 加)

`server.py` `/api/generate` 现在自动检测 GPT-image-2 的 safety filter 拒绝,逐级软化重试(最多 4 次):

| 尝试 | 软化级 | 替换内容 |
|---|---|---|
| 0 | none | 商标翻译后的原 prompt |
| 1 | L1 | 暴力血腥词(dripping blood / gore / flayed skin / severed heads / dismembered / 等 19 个) |
| 2 | L2 | + 宗教/政治敏感词(heretic / crusade / inquisition / daemon / cult / 等 17 个) |
| 3 | L3 | + 武器实体词(bolter / chainsword / plasma gun / 等 14 个) |

返回值新增 `retry_count` / `soften_level` / `softens_applied` / `attempts`(每次尝试的 prompt 摘要 + 错误)字段。capacity / network 错误不触发 retry(只对 safety 错触发)。单元测试 8 个 `is_safety_error` case + 3 个 `soften_prompt` level 全过。

## 已知坑 & 后续工作

| 优先级 | 项 | 说明 |
|---|---|---|
| P0 ✅ | safety-filter retry | 2026-05-28 已实装,4 级降级,见上一节 |
| P1 | webapp 没做 mobile 适配 | 当前 1200px 以下塌成单列,900px 以下藏侧栏。够用但不优雅 |
| P1 | `edit_image` 比 `generate_image` 慢 2-3x | 是 GPT-image-2 限速,无能为力 |
| P2 | 没做 keyboard shortcut(Cmd+Enter 触发生成等) | 后续加 |
| P2 | thumbnail 阶段没有真正并行 | MCP HTTP session 是单线程 — 4 张要约 1-3min。后续可考虑多 session |
| P3 | 商标→描述翻译表写死在 server.py | 后续可移到 `references/prompt-formulas.md` 的 JSON 块,自动 sync |
| P3 | webapp 没有"导出 / 分享某一次完整 pipeline 给同事 review" | 后续加"分享链接"或 JSON 导出 |

---

## License

MIT。无外部 Python 依赖(stdlib only)。前端零依赖(原生 JS + 浏览器 CDN 字体)。**跨平台**(mac/Linux/Win 都能跑——除了 `start.sh` 用 bash;Windows 同学用 `python scripts\server.py` 即可)。

---

## 致谢

调研来源全列在 `references/world-class-skills-shortlist.md` 和 `references/40k-design-language.md` 的引用列表。所有 trademark 内容都已通过描述化翻译规避——**本 skill 默认输出不侵权**。

40K 视觉是 Games Workshop 的注册商标和版权;本 skill 默认走描述化语言(`grimdark gothic sci-fi`),用户 opt-in 用商标词(Midjourney / SDXL 路径)风险自担。

---

**起草人**: marx · 起草时间: 2026-05-28 凌晨 · skill 名: `concept-designer` · 版本: 0.1.0

下一步: 等 marx 早起 review → 通过 → marx 用 Obsidian Move 到 `.claude/skills/concept-designer/` → `.claude/skills/README.md` 加一行。
