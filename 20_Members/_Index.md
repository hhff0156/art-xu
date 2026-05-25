# 团队成员索引

本页用 Dataview 自动列出所有团队成员。**新成员只需复制 `_template/` 目录到 `20_Members/{你的名字}/`，改 `README.md` 的 frontmatter，刷新即可出现在下方。**

详细 onboarding 步骤见 [[00_Team/Onboarding/如何加入团队]]。

## 当前成员

```dataview
TABLE name AS "姓名", role AS "角色", phase AS "阶段", joined AS "加入日期"
FROM "20_Members"
WHERE type = "member-profile"
SORT joined ASC
```

## 待 onboard / 模板状态

```dataview
TABLE file.folder AS "位置", name AS "占位姓名"
FROM "20_Members"
WHERE type = "member-template"
```

> 上表正常情况下只应有一行 `20_Members/_template/README`。如果出现其他行，说明某位成员忘记把 `type` 字段从 `member-template` 改成 `member-profile`。
