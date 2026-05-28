---
type: governance-proposal
tags: [治理, skill, transmodal-workstation, 草稿]
created: 2026-05-28
status: draft-待Move进skill源
---

# transmodal-workstation 模板 · opt1+opt3 起草包（2026-05-28）

把本机实例（`~/work/transmodal-workstation/`）已落地的**优化 1（冷启动 profile 服务端预注入）**和**优化 3（🔄 重置会话按钮）**，移植进**团队共享 skill 模板**，让以后队友 setup 出来就自带这两项。

## 为什么是"草稿"而不是直接改

`.claude/skills/**` 是团队共享 skill 资产（CLAUDE.md §2.1），属**治理类**。AI 只起草、不直接写；落地由你 review 后手动 Move 进 skill 源。本包就是那份草稿。

## 包内文件（已按 skill 源的相对路径镜像摆好）

| 草稿文件 | Move 目标 |
|---|---|
| `app/api/chat/route.ts` | `.claude/skills/transmodal-workstation/source/app/api/chat/route.ts` |
| `app/components/ChatView.tsx` | `.claude/skills/transmodal-workstation/source/app/components/ChatView.tsx` |

> 这两份是**基于模板当前版本**改的，不是把本机实例直接拷过来——本机实例已和模板分叉（多了 auto-invoke / skill-scoped page 等特性）。本包只把 opt1+opt3 两项**精准**叠加到模板，不带入本机实例的其它分叉改动。

## 改了什么

**`route.ts`（opt1）**
- 新增 `loadMemberProfile()`：Node 端读 `20_Members/{member}/README.md` + `hermes-workspace/SOUL.md` + `Memory/` 文件名，拼进系统提示。
- 把原 `[User identity warm-up]`「第一轮去 Read 这些文件」的指令，换成 `[User identity — PRE-LOADED …]`「已预加载、不要重复 Read」+ 内嵌 profile。

**`ChatView.tsx`（opt3）**
- 新增 `resetSession()`：断开 `--resume` 的 sessionId + 清 context% 表，保留可见对话，插一条「已重置会话」系统分隔。
- header 加 **🔄 重置会话** 按钮（在「+ 新会话」左侧）。
- `MessageBubble` 加 `role === "system"` 分支 + 新增 `SystemDivider` 组件。

> ⚠️ 注意：本机实例顺手修的「发送按钮 `onClick={send}`」bug **模板里不存在**（模板的 `send` 不带参数，`onClick={send}` 是对的），所以本包**没有**那处改动——这是对的，别把模板的发送按钮也改了。

## 已验证

- 用模板源拷一份临时副本、软链本机实例的 `node_modules`（依赖版本完全一致：next 16.2.6 / react 19.2.4 …），应用上述改动后 `npx tsc --noEmit` **零报错**。

## 落地步骤（你来执行，属治理类 Move）

1. 用 Obsidian「Move file」或文件系统，把本包两份文件覆盖到上表的 Move 目标路径。
2. （可选自测）`cd .claude/skills/transmodal-workstation/source && npm i && npx tsc --noEmit`。
3. git 提交 skill 源改动（团队共享，commit 留你名字）。
4. 之后队友重新 setup → 新实例自带 opt1+opt3。

## 回滚

`git checkout -- .claude/skills/transmodal-workstation/source/app/...` 即可；本草稿包可留作记录或删除。
