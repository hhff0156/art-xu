# jingle-master · test 测试项目

最小测试输入,验证 jingle-master skill 端到端跑通。

## 目录约定(对齐 SKILL.md §2)

```
20_Members/xingdonghao/jingle-master/test/
├── script.md       ← 占位剧本(已有)
├── poster.png      ← 可选海报(未提供,缺失也能跑)
└── README.md       ← 本文件
```

## 怎么跑

部署 jingle-master skill 完之后(Move 到 `.claude/skills/jingle-master/`、配 `.claude/mcp.json` 的 suno、重启 Claudian),在 Claudian 里说:

```
给 test 做主题曲
```

或

```
用 jingle-master 给 20_Members/xingdonghao/jingle-master/test/ 这个项目出一首主题曲
```

skill 会自动:

1. 定位本目录(扫 `jingle-master/` 最近修改的子目录 OR 按指令里的项目名)
2. 读 `script.md`(`.md`/`.txt` 直接读,`.docx` 用 zipfile + xml)
3. 跳过 `poster`(可选项,缺失只是不参考视觉调性)
4. 凝出音乐 brief(theme / emotional_arc / target_mood / genre / language / duration)
5. 协同 lyric-writing + music-composition 出歌词 + Suno style prompt
6. 调 Suno MCP `generate_music` 提交生成
7. 12 秒一次轮询 `get_task_status`,实测 ~3 分钟出 2 首变体
8. 登记 URL 到 `20_Members/xingdonghao/attachments/音乐URL.md`
9. 回复时内联 `<audio controls>` 让你阅读模式直接播

## 真实测试

要用真数据测,看隔壁:

```
20_Members/xingdonghao/jingle-master/午餐/
├── script.docx     ← IDB 短片《午餐》剧本
└── poster.png      ← 第三幕母女争吵静帧
```

调用:`给「午餐」做主题曲`(skill 会按项目名定位)。

之前已经跑过一次(无 jingle-master 时手动 Claudian + 工作台协作),2 首 demo 在 `音乐URL.md` 里。
