---
tags: [lesson, 团队, 创作环节]
type: team-lesson
status: 审核中
阶段: 跨阶段
project: 平台级
submitter: marx
submit_date: 2026-05-26
reviewer: marx
review_date:
review_note:
severity: medium
aliases: []
---

# 用软链而非复制把 SOUL.md 接到 host——vault 是权威源

> **TL;DR**(一句话):
> 把 `~/.hermes/SOUL.md` 做成 vault 内 SOUL.md 的软链,vault 一改 host 自动跟,彻底消灭"两份文件版本漂移"问题。

---

## 🎯 背景 Context

昨晚部署 Hermes Agent 时需要在 `~/.hermes/SOUL.md` 放一份人格核心文件。vault 内已有权威源(`20_Members/marx/hermes-workspace/SOUL.md`),需要决定:是 `cp` 复制到 host,还是 `ln -s` 软链?

## 🐛 现象 Symptom

cp 模式的隐患:vault 内 SOUL.md 更新后,`~/.hermes/SOUL.md` 仍是旧版本。Hermes 读旧 SOUL 运行,行为与最新规则不一致。两份文件静默分叉,除非人工记得手动同步,否则不会有任何报错提示。

## 🔍 根因 Root Cause

cp 把文件内容在 inode 层面做了一次完整拷贝,之后两个路径互不感知。vault 是 Obsidian 管理的单一信源,但 host 消费方持有的是副本而非引用。版本漂移的根因是"引用 vs. 副本"设计选择错了。

## ✅ 解法 Resolution

```bash
# 删掉已有副本(若有)
rm -f "$HOME/.hermes/SOUL.md"

# 建软链:vault 内文件为源,host 路径为链接
VAULT="/Users/marx13738460375/Documents/Obsidian Vault"
ln -s "$VAULT/20_Members/marx/hermes-workspace/SOUL.md" "$HOME/.hermes/SOUL.md"

# 验证
ls -la "$HOME/.hermes/SOUL.md"
# 应看到: ~/.hermes/SOUL.md -> /Users/marx13738460375/Documents/Obsidian Vault/...
```

Hermes 读软链与读普通文件无任何区别,无需改配置。

## 🚧 适用边界 Boundaries

- **适用**:vault 是 single source of truth、host/容器只是消费方的场景(SOUL.md、技能配置、模板文件等)。
- **不适用**:host 端需要私有覆盖 vault 内容时(例如 `.env`、机器专属 override 配置),那种情况应复制 + 明确注释"此文件不同步 vault"。
- **失效信号**:vault 路径被 Obsidian Sync 挪动,或用户把 vault 整体移位——软链会断,`ls -la` 会显示红色路径,此时须重建软链。

## 📌 给未来自己的话 Note to Self

任何"vault 是源 + host/容器消费"的场景,**默认软链,不要 cp**。cp + 同步脚本是技术债,软链是零成本的正确答案。部署脚本里把 `ln -s` 写成标准步骤,别留给记忆。

---

## 🔗 关联

- 关联流程文档:[[20_Members/marx/hermes-workspace/SOUL.md]]
- 关联其他 lesson:[[20_Members/marx/Drafts/睡醒看-Hermes 部署结果-20260526]]
- 关联人才库 / 方法论:[[20_Members/marx/hermes-workspace/IDENTITY.md]]

## 📝 审核记录(reviewer 填)

- [ ] 内容真实(不是猜测)
- [ ] 根因挖到底了(不止表象)
- [ ] 解法可复用(不是 one-off)
- [ ] 适用边界清晰(避免被误套)
- [ ] 与现有平台 lessons 不冲突
