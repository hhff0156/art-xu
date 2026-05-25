---
type: concept
tags:
  - 概念
  - hooks
  - claude-code
  - 扩展
summary: Claude Code 平台层的 Shell 钩子，在生命周期节点强制触发，Claude 无法跳过
sources:
  - raw/Claude-Code从入门到精通.pdf
updated: 2026-05-20
---

# 概念 · Hooks

## 定义

**Hooks** 是 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 在**特定生命周期节点**触发的 **Shell 脚本钩子**。与 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills]]、[[3-资源 Resources/LLMWiki/wiki/concepts/概念_CLAUDE_md|CLAUDE.md]] 不同，Hooks 在平台层强制执行，**Claude 无法跳过或忽略**。

## 关键定位：CLAUDE.md 是建议，Hooks 是强制

| | [[3-资源 Resources/LLMWiki/wiki/concepts/概念_CLAUDE_md\|CLAUDE.md]] / [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills\|Skills]] | Hooks |
|---|---|---|
| 性质 | 自然语言指令，advisory | Shell 脚本，**100% 确定执行** |
| 失效场景 | 长对话上下文压缩后可能被遗忘 | 不会失效 |
| 实现层 | LLM 决策层 | Claude Code 平台层 |

> 我自己踩过一个坑：在 CLAUDE.md 里写了「每次编辑文件后跑 eslint 格式化」，前几轮对话都好好的，聊到后面上下文一压缩，这条规则就被吃掉了。Hooks 就是为了解决这个问题。

## 生命周期钩子

| 钩子 | 触发时机 | 典型用途 |
|---|---|---|
| `PreToolUse` | Claude 调用工具之前 | 拦截危险操作 |
| `PostToolUse` | Claude 调用工具之后 | 自动格式化、自动测试 |
| `PermissionRequest` | 需要用户授权时 | 自动批准低风险操作 |
| `Stop` | Claude 完成回合时 | 推动继续执行 |
| `PostCompact` | 上下文压缩后 | 注入关键指令防遗忘 |
| `PermissionDenied` | Auto 模式分类器拒绝操作后 | 记录、通知、触发替代方案 |

## 典型配置

```json
// .claude/settings.json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "command": "npx eslint --fix $CLAUDE_FILE_PATH"
      }
    ]
  }
}
```

## 四个实用案例

| 案例 | 钩子 | 效果 |
|---|---|---|
| 自动格式化 | `PostToolUse` | 每次 Edit/Write 后自动跑 eslint |
| 自动批准低风险操作 | `PermissionRequest` | 路由到脚本，读文件 / 跑测试自动批准；删文件 / 推代码仍需确认 |
| 防上下文压缩遗忘 | `PostCompact` | 压缩后自动重新注入关键规则 |
| 推动继续 | `Stop` | 检测到 Claude 停下时自动让它继续，适合无人值守 |

## 实操技巧

> 你不需要自己从零写 hooks。直接告诉 Claude：「Write a hook that runs eslint after every file edit」，它会帮你生成配置并写入 `.claude/settings.json`。

## 何时用 Hooks vs CLAUDE.md

- **大多数事**：写进 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_CLAUDE_md|CLAUDE.md]] 即可
- **必须 100% 执行**（格式化、安全检查、危险操作拦截）：用 Hooks

## 关联概念

- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_CLAUDE_md]] · 建议层，Hooks 是强制层
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills]] · 同为扩展机制
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_MCP]] · 外部世界连接
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Harness]] · Hooks 是其核心组件

## 关联来源

- [[Claude-Code从入门到精通]] · §07

## 🔗 关联 AI Digest wiki

本概念在 AI Digest 中也有反链聚合页:[[3-资源 Resources/AI Digest wiki/概念/概念_Hooks|AI Digest · 概念_Hooks]](从 AI Digest items 自动提取的反链)
