# Claudian 常用指令（团队成员手册）

本文档列出团队成员可以对 Claudian 说的标准句式，覆盖 lesson 评审流程的所有动作。每个动作下面列了几种等价说法，**说任意一句 Claudian 都能识别意图**。

## 推进 lesson 到团队评审队列

**前置**：当前打开的笔记必须是一条项目层 lesson（frontmatter 含 `tags: [lesson]`、`scope: project`）。

**等价说法**：
- "把当前这条 lesson 推进团队评审队列"
- "promote to candidate"
- "把这条提交评审"
- "提名这条到团队层"

**Claudian 会做**：在当前笔记 frontmatter 的 `tags` 数组里追加 `candidate-team`，保存。

**谁能用**：所有团队成员。

---

## 从评审队列撤回

**等价说法**：
- "把当前这条 lesson 从评审队列撤回"
- "撤回评审"
- "withdraw from candidate"

**Claudian 会做**：从当前笔记 frontmatter 的 `tags` 移除 `candidate-team`（不存在则报告"这条不在队列里"）。

**谁能用**：所有团队成员（建议自己提名的自己撤）。

---

## 通过晋升（lesson → 团队层）

**等价说法**（`[[lesson 标题]]` 是占位符，使用时替换为真实 lesson 笔记名）：
- "把 [[lesson 标题]] 晋升到团队层" <!-- placeholder: 模板示例,使用时替换 -->
- "approve and promote [[lesson 标题]]" <!-- placeholder: 模板示例,使用时替换 -->
- "通过 [[lesson 标题]]" <!-- placeholder: 模板示例,使用时替换 -->

**Claudian 会做**：打开被引用的 lesson → 检查它确实有 `candidate-team` 标签 → 把 `scope` 改为 `team`、从 `tags` 移除 `candidate-team`、追加 `team-lesson`。

**谁能用**：团队 lead 或当周指定评审人。Claudian 会做口头确认（"请确认你被授权做这个决定"），但**最终责任在团队规范上**，Git commit 历史会留下操作者记录。

---

## 驳回评审（lesson 回到普通项目层）

**等价说法**（`[[lesson 标题]]` 是占位符）：
- "驳回 [[lesson 标题]]" <!-- placeholder: 模板示例,使用时替换 -->
- "reject [[lesson 标题]]" <!-- placeholder: 模板示例,使用时替换 -->
- "拒绝晋升 [[lesson 标题]]" <!-- placeholder: 模板示例,使用时替换 -->

**Claudian 会做**：打开被引用的 lesson → 检查它确实有 `candidate-team` 标签 → 从 `tags` 移除 `candidate-team`（`scope` 保持 `project`，文件位置不变）。

**谁能用**：团队 lead 或当周指定评审人（同上）。

---

## 查询当前评审队列

**等价说法**：
- "现在评审队列里有哪些 lesson"
- "show me the candidate queue"
- "列出待评审 lessons"

**Claudian 会做**：扫描全 vault，列出所有同时有 `#lesson` 和 `#candidate-team` 标签的笔记，按更新时间倒序，每行显示：标题 / 源项目 / 作者 / 最后更新时间。

**谁能用**：所有团队成员（只读操作）。

---

## 使用注意

- 大部分指令以**当前打开的笔记**为操作对象。如果要操作不是当前打开的 lesson，必须用 `[[标题]]` 明确指出
- Claudian 第一次对 `task/lessons/` 目录做写操作时会向你确认——这是 CLAUDE.md 里的保护机制，正常现象，回"确认"即可
- 所有操作都只改 frontmatter，**不会移动文件、不会改笔记正文**
- 如果 Claudian 误解了你的意图，回"撤销"，它会回滚刚才那一步的 frontmatter 改动
