---
tags:
  - claudian
  - 配置
  - apiyi
created: 2026-05-30
aliases:
  - Claudian 订阅用完切 apiyi
---

# Claudian · 订阅 → apiyi 兜底一键切换

> [!note] 这张备忘解决什么
> 让 Claudian **优先吃订阅额度**；订阅触顶后，**手动**切到 apiyi 的 Claude 按 token 计费继续用，用完再切回。

## 一条铁律（先记住）

> [!warning] 没有"自动" fallback
> Claude Code / Claudian **不会**在订阅用完时自动切到 apiyi。订阅(OAuth) 和 apiyi(API key) 是两条**互斥**通道，启动时按"环境里有没有 API 凭证"二选一定死：
> - **环境变量为空** → 走订阅（订阅触顶只会报错，不会自动换）
> - **填了 apiyi 凭证** → **立刻全部**走 apiyi 按 token 计费（订阅完全不用）
>
> 所以"订阅优先"= 平时把下面的环境变量**留空**。这是手动开关，不是自动的。

## 当前状态（2026-05-30 实测）

| 项 | 值 |
|---|---|
| `ANTHROPIC_API_KEY` / `ANTHROPIC_AUTH_TOKEN` | 未设置 |
| `ANTHROPIC_BASE_URL` | 未设置 |
| 实际模式 | **纯订阅**（没花任何 API token）✅ |

→ 需求「优先用订阅」已经是默认状态，平时**什么都不用动**。

---

## ▶️ 订阅用完时：切到 apiyi

### ① 打开 Claudian 设置页
1. 左下角齿轮图标（设置 Settings），或快捷键 `Cmd +,`
2. 左侧栏往下滚到「**社区插件 / Community plugins**」分组 → 点 **Claudian**
3. 右侧即 Claudian 设置页，**默认就在 Claude provider**（若顶部有 provider 切换标签且不在 Claude，先点一下 Claude）

### ② 找到 Environment 框
往下滚到**接近最底部**。区块顺序：

> Setup → Safety → Models → Slash commands → Subagents → MCP servers → Plugins → **Environment** ← 就是它（在最后一个「Experimental」的正上方）

认准这个 **6 行高的多行文本框**，两个特征对一下就不会错：
- **描述**写着：`Claude-owned runtime variables only. Use this for ANTHROPIC_*...`
- **灰色占位符**开头是 `ANTHROPIC_API_KEY=your-key`

### ③ 粘贴并生效
1. 框里粘这两行（密钥换成你自己的 apiyi key）：

```
ANTHROPIC_BASE_URL=https://api.apiyi.com
ANTHROPIC_AUTH_TOKEN=sk-你的apiyi密钥
```

2. **点框外空白处**（失焦即自动保存）
3. **新开一个对话** → 即走 apiyi

> [!tip] 排错
> - 若 401 / 鉴权失败：把 `ANTHROPIC_AUTH_TOKEN` 换成 `ANTHROPIC_API_KEY=sk-你的apiyi密钥` 再试（Bearer vs x-api-key，看 apiyi 文档要哪个）。
> - 若提示 model not found：加一行 `ANTHROPIC_MODEL=claude-sonnet-4-6`（用 apiyi 支持的型号名）。
> - base URL 以 apiyi 后台/文档为准；个别代理要带 `/v1`。

## ◀️ 想切回订阅

把那两（三）行**全部删空** → 失焦保存 → 新开对话即回订阅。

> [!important] 别忘了切回去
> 只要 apiyi 凭证还在框里，就一直按 token 烧钱、订阅一直闲置。订阅额度恢复后记得清空。

---

## 怎么确认现在在哪个模式

在 Claudian 里让我（Claude）跑一句：

```
printenv ANTHROPIC_BASE_URL; [ -n "$(printenv ANTHROPIC_AUTH_TOKEN)$(printenv ANTHROPIC_API_KEY)" ] && echo "→ 当前走 API/apiyi" || echo "→ 当前走订阅"
```

- 输出 `→ 当前走订阅`：在吃订阅额度
- 输出 apiyi 的 base URL + `→ 当前走 API/apiyi`：在按 token 计费

## 成本 & 安全

- **两套余额独立**：apiyi 不会扣订阅，订阅也不会扣 apiyi。用 apiyi 前确保 apiyi 账户有余额。
- **API 更贵**：按 token 实时计费，重度跑 agent 烧得快，临时兜底用、用完切回。
- **密钥安全**：key 只存在 `.obsidian/plugins/claudian/data.json`，已被 `.gitignore`（第 14 行 `.obsidian/plugins/*/data.json`）排除，**不进 git**。别把 key 抄进任何会提交的笔记。
