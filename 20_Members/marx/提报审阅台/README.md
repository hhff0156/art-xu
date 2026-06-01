# 提报审阅台 (Submission Review Console)

> 审阅团队成员通过 GitHub **PR 提报**的「工作技能沉淀 / IP lessons」。这些文件挂在各自 PR 分支上、还没 merge 到 main，本机 vault 看不到——本台把它们从 PR 分支**只读**拉出来、渲染成可读全文，并支持一站式 Approve / 评论 / Request changes / Merge 入库。

- **端口**：`8766`（登记于 [[PORT-REGISTRY]]）
- **性质**：marx 自由区个人工具，非团队 skill；纯 Python 3 标准库，跨平台（符合 [[CLAUDE.md]] §5.x）
- **姊妹工具**：[[工作技能沉淀-工作台]]（8765）扫的是**已入库**的本地卡；本台管的是**还在 PR 里、未入库**的提报

## 启动

```bash
cd 20_Members/marx/提报审阅台
python3 server.py            # http://127.0.0.1:8766
PORT=8767 python3 server.py  # 换端口
```

依赖：`gh`（已登录）+ `git`。markdown 渲染用 jsdelivr CDN（marked + DOMPurify）——审阅 PR 本就要联网（gh API），不新增联网前提。

## 界面（三栏）

| 栏 | 内容 |
|---|---|
| 左 · PR 列表 | **默认列出全部 open PR**（避免漏看标题/分支没踩关键词的提报）。命中「沉淀类」关键词（沉淀·lessons·技能·技法·方法论·skill·提报）的带蓝色「沉淀」徽章；勾「只看沉淀类」可收窄到这些 PR。另显示 review 状态（待 review / 已 Approve / 待修改）。 |
| 中 · 文件 + 操作 | 选中 PR 的文件按 **A 沉淀卡 / B IP-lessons(入库) / C Drafts 源 / D 提报清单 / E 其他** 分组；顶部是审阅意见框 + 操作按钮。 |
| 右 · 全文 | 点文件渲染该文件 markdown 全文（frontmatter 可折叠 + 正文 + 「在 GitHub 看」链接）。 |

## 操作语义（后端调 gh，决策由你点按钮）

| 按钮 | 等价命令 | 说明 |
|---|---|---|
| ✓ Approve | `gh pr review --approve` | 意见可留空 |
| 💬 评论 | `gh pr comment --body` | 意见必填 |
| ✗ Request changes | `gh pr review --request-changes --body` | 意见必填 |
| ⤵ Merge 入库 | `gh pr merge --merge/--squash [--delete-branch]` | **二次确认**；默认 Merge commit 保留语义 commit |

## 安全边界

- **只读拉 PR 分支**：`git fetch origin <branch>` + `git show origin/<branch>:<path>`，**只更新 remote-tracking ref，绝不 checkout、不切 HEAD、不动你的工作树**（vault 是多 session 共用工作树；已实测 HEAD/工作树在拉取前后不变）。
- **唯一会改 main 的动作 = Merge**：merge 发生在 GitHub 远端，本机工作树不变；入库后你自己 `git pull` 才落到本地。本台**不自动 pull**（避免在多 session 工作树触发冲突）。
- branch protection 要求先 Approve 才能 Merge；没 Approve 直接点 Merge 会被 gh 拒绝并提示。
- 仅监听 `127.0.0.1`，无鉴权（单机本地工具）。

## 已知取舍

- 「沉淀类」徽章靠标题/分支名关键词启发式，可能漏标（如纯故事产物 PR，标题只写名字的 PR）；但**列表默认显示全部 open PR，不会因此漏看**——关键词只影响「沉淀」徽章与「只看沉淀类」筛选，不影响默认可见性。
- 文件全文用 `git fetch + git show` 只读拉取，按分支做 8 秒 TTL 去抖：同一 PR 连续翻文件不重复 fetch，隔几秒重看会重拉，故成员在审阅期间往同分支推的新 commit 也能看到（无需重启服务）。
- 文件分组按路径规则推断（A=含「工作技能沉淀」；B=`/task/lessons/`；C=`/Drafts/`；D=提报清单/索引；E=其余），个别文件可能落入 E，不影响阅读。
