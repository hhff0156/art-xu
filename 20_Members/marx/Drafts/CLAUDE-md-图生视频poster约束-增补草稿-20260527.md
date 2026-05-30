---
tags: [proposal, governance, claude-md, draft]
created: 2026-05-27
author: marx
scope: project
status: draft
target: CLAUDE.md §"图片 / 视频生成工作流（Claudian 行为规则）" → "图生视频补充（image_to_video / text_to_video）" → 第 2 条
placeholder_links: true
---

# CLAUDE.md 微调提案：给 `<video poster=...>` 加一句跨会话约束

## 背景 / 触发

2026-05-27 在「marx 的超模态工作台」(localhost:3000) 一次会话里，Claudian 把一条**在另一个会话里生成**的视频嵌进当前回话回复时，给 `<video>` 加的 `poster=` 用的是**当前会话**里另一张图，跟视频实际入参源图不是同一张。结果就是封面 ≠ 视频第一帧，挂羊头卖狗肉。

根因在 CLAUDE.md「图生视频补充」第 2 条只说"图生视频可用**源图当封面**"，没限定**哪一张源图**。跨会话/跨页面引用视频时，模型手边的"源图"可能根本不是这条视频的入参，于是套错。

## 改动范围

**只改 1 行**：CLAUDE.md `## 图生视频补充（image_to_video / text_to_video）` 下的第 2 条。

## 精确 diff

```diff
@@ §"图片 / 视频生成工作流（Claudian 行为规则）" / "图生视频补充（image_to_video / text_to_video）" 第 2 条 @@
-2. 视频同样返回 **COS 公读 URL**（`.mp4`）。用 `<video controls src="URL" width="640"></video>` 嵌入 + 追加进 `视频URL.md`；图生视频可用**源图当封面**：`<video controls poster="源图URL" src="视频URL">`。
+2. 视频同样返回 **COS 公读 URL**（`.mp4`）。用 `<video controls src="URL" width="640"></video>` 嵌入 + 追加进 `视频URL.md`；图生视频可用**源图当封面**：`<video controls poster="源图URL" src="视频URL">`。**`poster=` 的唯一合法来源是「本次 `image_to_video` 调用入参的那张源图 URL」**（即本会话上一步真正喂给视频生成的图）。跨会话引用旧视频、或拿不到当时的入参源图时，**一律不加 `poster=`**，让浏览器用 mp4 第一帧当封面——宁可没封面，也不要错封面。`text_to_video` 没有入参源图，**永远不加 `poster=`**。
```

## 不动的内容

- §0 / §2.1 写权限、隐藏目录规则等其他条款全部不变
- 「图片/视频生成工作流」的其他条款（硬性规则 1-6、标准操作步骤、参数说明）一字不动
- 历史视频登记本 `20_Members/marx/attachments/视频URL.md` 已存在的 poster 是否要回填/校对，由用户决定，不在本提案范围

## 影响范围

| 维度 | 影响 |
|---|---|
| 行为变化 | Claudian 加 `<video poster>` 之前要先回答："这个 URL 是我在本会话上一步真给 image_to_video 喂的那张吗？" 不是就别加 |
| 受影响成员 | 所有用 vault-media 生成视频的人（团队全员） |
| 兼容性 | 旧的、已经写好的 `<video poster=...>` 不强制回填；只约束新生成行为 |
| 反向链接 | 无（仅文案微调，无 wikilink / 路径变化） |
| 工具脚本 | 无；§5.x 跨平台基线也不受影响（不涉及命令） |

## 回滚方案

把这一行新增内容删回原句即可。改动只有一处，1 个 git revert 或 1 次 Edit 就能还原。

## 实施建议

1. 我（Claudian）**只起草**这份草稿，按治理类规则**不直接编辑** CLAUDE.md
2. 由 marx 本人 review → 用 Obsidian 的 Move file（或手工 Edit）把上述 diff 应用到 CLAUDE.md
3. commit message 建议：

    ```
    docs(CLAUDE.md): 约束 <video poster=> 唯一合法来源，杜绝跨会话封面错配

    起因：在「marx 的超模态工作台」一次会话里，把跨会话生成的视频嵌入当前回复时，
    poster 套了当前会话里另一张无关源图，造成封面≠视频第一帧。

    改动：「图生视频补充」第 2 条新增一句——poster 只能用本次 image_to_video
    入参的那张源图 URL；跨会话或拿不到入参源图时不加 poster；text_to_video
    永远不加 poster。

    范围：仅文案，无命令/路径/反向链接变更。
    ```

## 待 review 决策点

- [ ] 文案是否够清楚（特别是 `text_to_video` 永远不加 poster 这条要不要单独列）
- [ ] 是否要顺便给历史登记本里那两条带 poster 的视频（IDB 主 Logo / 大橡树）做一次回溯校对，确认 poster 跟真正源图对得上——这是数据清理，不属于本规则修改提案
- [ ] 是否要在 `00_Team/` 的团队广播里同步一下这条新约束（治理类改动按惯例需要广播）
