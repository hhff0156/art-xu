---
type: governance-proposal
target: 00_Team/Onboarding/生图生视频-Claudian接入.md
depends-on: 第一步（00_Team/工具基线/ 已落地）
created: 2026-05-27
original_author: ff4551987 via Claudian（已退场 2026-05-30）
inherited_by: marx
inherited_on: 2026-05-30
inherited_reason: ff4551987 退场，原 owner 字段已转 marx，提案随之接手到 marx Drafts 继续推进
status: inherited-awaiting-marx-decision
placeholder_links: true
---

# 第二步草案：让 Onboarding 文档指向「工具基线」

> [!info] 接手记录（2026-05-30）
> 本提案原由 ff4551987 起草于 2026-05-27 落 `20_Members/ff4551987/Drafts/工具基线/`。
> ff4551987 2026-05-30 退场（不在 22 人 org），提案随 [[20_Members/marx/Drafts/审查执行-20260530/B7-ff4551987-迁移删除方案]] 接手到 marx Drafts；正文未做改动，等 marx 决定是否实际推进。

> 前置条件：第一步（[[00_Team/工具基线/README|README]]、[[mcp.example.json]]、[[MCP-配置同步指南]]）已经被 Move 到 `00_Team/工具基线/`。

## 一、改动范围

只改一份文件：

- `00_Team/Onboarding/生图生视频-Claudian接入.md`

其他文档检查结论：

| 文件 | 检查 | 结论 |
|---|---|---|
| `00_Team/Onboarding/如何加入团队.md` | 不涉及 `.claude/mcp.json` | 不动 |
| `00_Team/Onboarding/ONBOARDING.md` | 不涉及 | 不动 |
| `00_Team/Onboarding/一键接入提示词.md` | 仅一处「千万别动 `.claude/mcp.json`」 | 不动（这句仍然成立） |

## 二、为什么改

当前 `生图生视频-Claudian接入.md` §1 把 `.claude/mcp.json` 的 JSON 片段**内联**在文档里。一旦团队升级（加 server / 换 endpoint），有两个地方要同步：

1. 这份 Onboarding 文档
2. 各成员本机 `.claude/mcp.json`

容易漏改。第一步建好 `00_Team/工具基线/` 后，模板有了**单一来源**(single source of truth)，Onboarding 改为**指向**模板即可。

## 三、精确改动（diff 视图）

### 改动点 A：§1 的 fallback JSON 段（行 40-51）

**改前**：

````markdown
> 如果界面里没有"请求头 / Header"输入框，改为编辑**本库**的 `.claude/mcp.json`：
> ```json
> {
>   "mcpServers": {
>     "vault-media": {
>       "type": "http",
>       "url": "https://mcp.swgn100k.com/mcp",
>       "headers": { "Authorization": "Bearer 你的令牌" }
>     }
>   }
> }
> ```
````

**改后**：

````markdown
> 如果界面里没有"请求头 / Header"输入框，改为编辑**本库**的 `.claude/mcp.json`。
> 完整模板与字段说明见 [[00_Team/工具基线/mcp.example.json]] 和 [[00_Team/工具基线/MCP-配置同步指南]]。
> 速查：
>
> ```bash
> cp 00_Team/工具基线/mcp.example.json .claude/mcp.json
> # 然后用编辑器把 <YOUR_VAULT_MEDIA_TOKEN> 换成 @marx 发给你的令牌
> ```
````

### 改动点 B：§4「注意事项」第 1 条（行 76）

**改前**：

```markdown
- **令牌是你专属的：别提交进 git、别发群、别外传。** 本库已把 `.claude/mcp.json` 加入忽略，正常不会被提交；但仍请留意，不要把令牌写进任何会提交的笔记。
```

**改后**（加一行指引）：

```markdown
- **令牌是你专属的：别提交进 git、别发群、别外传。** 本库已把 `.claude/mcp.json` 加入忽略，正常不会被提交；但仍请留意，不要把令牌写进任何会提交的笔记。详细令牌申领流程见 [[00_Team/工具基线/MCP-配置同步指南#三、token 怎么来]]。
```

### 改动点 C：「相关」段加链接（行 82-84）

**改前**：

```markdown
## 相关
- [[Claudian 常用指令]]
- [[ONBOARDING]]
```

**改后**：

```markdown
## 相关
- [[00_Team/工具基线/MCP-配置同步指南]] — token 申领 + 升级流程
- [[00_Team/工具基线/mcp.example.json]] — 配置模板
- [[Claudian 常用指令]]
- [[ONBOARDING]]
```

## 四、不改什么（明确边界）

- §1 表格（Server name / Type / URL / Header / Enabled / Context-saving mode）**保留**——这是 GUI 路径，多数人首选
- §2「重载 Obsidian」、§3「直接用」、§4 其他条款**全部保留**
- 标题、frontmatter、`status: active` **不动**

## 五、影响范围

- 反向链接：扫了 `生图生视频-Claudian接入` 的 backlinks（应该来自 `ONBOARDING.md` / `如何加入团队.md` / 各成员 README），文件名不改，**反链不影响**
- 新增 wikilink 目标：`[[00_Team/工具基线/MCP-配置同步指南]]`、`[[00_Team/工具基线/mcp.example.json]]`——前置条件是第一步已 Move 到位，否则会显示为"未创建"

## 六、回滚方案

如果改完发现新人更迷糊，`git revert` 这一个 commit 即可，原文档可独立回到自洽状态（因为 [[00_Team/工具基线/]] 是新增目录，独立存在，不会被这次 revert 撕坏）。

## 七、执行清单（给你照着做）

1. 确认第一步已 Move 完成，`00_Team/工具基线/` 三个文件都在
2. 打开 `00_Team/Onboarding/生图生视频-Claudian接入.md`
3. 按上面「改动点 A/B/C」三处修改
4. （可选）一并提交：`git add 00_Team/Onboarding/生图生视频-Claudian接入.md && git commit -m "onboarding: point vault-media setup to 00_Team/工具基线/"`

## 八、备用：完整新版本

如果你不想逐处手动改，下面是改完后的全文。可直接整文件替换。

---

````markdown
---
type: onboarding
tags:
  - team
  - 工具
  - claudian
  - 生图
  - 生视频
status: active
---

# 在 Claudian 接入「生图 / 生视频」(vault-media)

> 公司自建的 **生图（GPT-image-2）/ 生视频（Seedance 2.0）** 能力，已部署在公司服务器上。
> 你**不用装任何东西、不用申请 API Key**——只要 Claudian 能正常用，连上远程服务、填入你的专属令牌即可。
> API 密钥由公司在服务器统一保管，你看不到也不用管。

---

## 0. 前提

1. Claudian 已能正常对话（见 [[ONBOARDING]]）。
2. 找 **@marx** 要一个**你专属的访问令牌**（形如 `vmcp_xxxxxxxx`，每人一个）。⚠️ 别外传、别提交进 git。

---

## 1. 在 Claudian 添加远程 MCP 服务器

Claudian 设置 → **MCP 服务器** → 点 `+`，按下表填：

| 字段 | 填写 |
|---|---|
| Server name | `vault-media` |
| **Type** | **HTTP / Streamable HTTP**（**不是** Stdio）|
| **URL** | `https://mcp.swgn100k.com/mcp` |
| **鉴权头 / Header** | `Authorization: Bearer 你的令牌` |
| Enabled | 开 |
| Context-saving mode | 关（这样直接说话就能用，不必 @ 提及）|

> 如果界面里没有"请求头 / Header"输入框，改为编辑**本库**的 `.claude/mcp.json`。
> 完整模板与字段说明见 [[00_Team/工具基线/mcp.example.json]] 和 [[00_Team/工具基线/MCP-配置同步指南]]。
> 速查：
>
> ```bash
> cp 00_Team/工具基线/mcp.example.json .claude/mcp.json
> # 然后用编辑器把 <YOUR_VAULT_MEDIA_TOKEN> 换成 @marx 发给你的令牌
> ```

---

## 2. 重载 Obsidian

`Cmd/Ctrl + P` → 输入 `reload` → 选 **Reload app without saving**。

---

## 3. 直接用（说人话即可）

| 你说 | 结果 |
|---|---|
| `帮我生成一张极简风格的封面图` | 图片**自动存进** `attachments/`，笔记里直接显示 |
| `生成一个 5 秒的产品短视频` | 视频**自动下载进** `attachments/` 并嵌入，可直接播放 |
| `把我笔记里的 logo.png 背景改成白色` | 改图 |
| `把 cover.png 做成一个 5 秒动画` | 图生视频 |

> 生视频时 Claudian 会跑一条下载命令，按你的权限模式可能**弹一次确认**，点同意即可（不是出错）。

---

## 4. 注意事项

- **令牌是你专属的：别提交进 git、别发群、别外传。** 本库已把 `.claude/mcp.json` 加入忽略，正常不会被提交；但仍请留意，不要把令牌写进任何会提交的笔记。详细令牌申领流程见 [[00_Team/工具基线/MCP-配置同步指南#三、token 怎么来]]。
- 令牌丢失 / 人员变动，找 **@marx** 重发或吊销（不影响其他人）。
- 服务跑在公司服务器，偶发繁忙时生视频可能要等 1–3 分钟，属正常。

---

## 相关
- [[00_Team/工具基线/MCP-配置同步指南]] — token 申领 + 升级流程
- [[00_Team/工具基线/mcp.example.json]] — 配置模板
- [[Claudian 常用指令]]
- [[ONBOARDING]]
````

## 九、自检（review 时的清单）

- [ ] 第一步已落地（`00_Team/工具基线/` 三件套都在）
- [ ] 你认可改动点 A/B/C 的措辞，没引入歧义
- [ ] 没改 `status: active`、frontmatter、标题
- [ ] commit message 你拍板
- [ ] 提交后在团队群发一句"vault-media 配置已抽到 `00_Team/工具基线/`，老成员不用动，新成员按那边走"
