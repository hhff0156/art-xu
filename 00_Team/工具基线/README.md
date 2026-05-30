---
type: team-baseline-index
created: 2026-05-27
owner: marx
previous_owner: ff4551987（已退场 2026-05-30）
status: draft
---

# 工具基线（Tool Baseline）

> 这里收集**全员需要、但因含密钥/因机器而异不能进 git** 的工具配置「脱敏模板 + 同步指南」。
> 新成员入职第一天来这里抄一遍，就能把本机工具拉齐到团队基线。

## 为什么需要这个目录

历史问题：`.claude/mcp.json`、`.claudian/claudian-settings.json` 等本机配置含 Bearer token / 本机绝对路径，已在 `.gitignore` 排除。结果是：

- 新成员 `git pull` 之后**没有**这些文件
- 老成员升级配置（加新 MCP server / 换 endpoint）时，全员**不知道要跟着改**
- 教程散落在 `00_Team/Onboarding/`、个人 README、Claudian 弹窗里，对不上版本

「工具基线」目录用**脱敏模板 + 同步指南**解决：模板进 git，token 不进 git；新人复制 → 填 token → 落本机即可。

## 当前清单

| 模板文件 | 对应本机路径 | 用途 |
|---|---|---|
| `mcp.example.json` | `.claude/mcp.json` | Claude Code 的 MCP 服务清单（含 vault-media 远程图/视频服务） |
| `MCP-配置同步指南.md` | — | 上面这份模板的使用说明 + token 申领流程 |

> 后续如新增 `.claudian/claudian-settings.example.json`、`settings.local.example.json` 等模板，也都放本目录。

## 使用流程

1. 新成员入职 → 看本 README → 按清单逐项处理
2. 老成员升级团队 MCP 服务（加 server / 换 endpoint） → **改这里的 `*.example.*`** → PR → merge 后在团队群里通知
3. 各成员收到通知 → 对照新模板更新本机 `.claude/mcp.json`

## 与现有 Onboarding 文档的关系

- `00_Team/Onboarding/如何加入团队.md` 在「环境准备」一节**引用本目录**，不再复述具体字段
- `00_Team/Onboarding/生图生视频-Claudian接入.md` 中的 `mcp.json` 示例段落**改为指向**本目录的 `mcp.example.json`

（以上两处文档改动属于另一次治理改动，本草稿不一并提交，等本目录就位后再起一个 PR。）

## 维护规则

- 模板里**不要**出现真实 token；统一用 `<YOUR_XXX_TOKEN>` 占位
- 模板里**不要**出现本机绝对路径；用 `<HOME>` / `<VAULT_ROOT>` 占位
- 每次修改模板，都要在同名指南里加一行 changelog：`YYYY-MM-DD｜改了什么｜需要全员同步`
