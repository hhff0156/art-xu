---
文档类型: skill-field-report
skill: "obsidian-md-to-revealjs"
reporter: "claudian (代 marx 夜跑 Hermes 进化)"
date: "2026-05-28"
severity: "难受"
status: queued
tags: [skill进化, field-report, dogfood]
placeholder_links: true
---

# Field Report · obsidian-md-to-revealjs · 2026-05-28

> Hermes skill 进化系统首次 dogfood。Claudian 夜跑评估时,**没刻意按 SKILL.md §用法 一节先看就直接试用脚本**——这模拟了一个新员工/新 agent 第一次接触本 skill 的真实场景。

## 1. 真实输入 / 场景

Claudian 在 vault 根目录直接试这条命令(模拟 agent 凭直觉写的命令,无标准库 / Python 最常见的 `<script> <input> -o <output>` 模式):

```bash
python3 .claude/skills/obsidian-md-to-revealjs/convert.py \
  20_Members/marx/Drafts/IP创作操作台-A骨架B语言-总体设计-草稿-20260527.md \
  -o /tmp/dogfood-revealjs.reveal.js.html
```

## 2. skill 实际产出

```
usage: convert.py [-h] [--config CONFIG] [--source SOURCE] [--output OUTPUT]
                  [--title TITLE] [--vault-root VAULT_ROOT]
                  [--reveal-js-cdn REVEAL_JS_CDN]
                  [--reveal-css-cdn REVEAL_CSS_CDN]
                  [--reveal-reset-cdn REVEAL_RESET_CDN]
                  [--mermaid-cdn MERMAID_CDN]
convert.py: error: unrecognized arguments: 20_Members/marx/Drafts/IP创作操作台-A骨架B语言-总体设计-草稿-20260527.md -o /tmp/dogfood-revealjs.reveal.js.html
```

改用 SKILL.md §用法 §A 的写法后:

```bash
python3 .claude/skills/obsidian-md-to-revealjs/convert.py \
  --source <SRC> --output <OUT>
```

成功:`✓ 1 cover + 14 content = 15 slides` · 48 KB single-file HTML · 头部 reveal.js@4.6.0 CDN ✓ · CJK font stack ✓。功能本身没问题。

## 3. 哪里不对

- **description / 何时触发** 把 90% 篇幅花在"触发关键词",**没有任何关于「这个 skill 怎么调用」的可见提示**——agent 第一眼看不到 `--source/--output` 的 flag 形式,凭直觉用 `<src> -o <out>` 直接失败
- **SKILL.md §用法 §A 才到第 73 行**——agent 节流读 SKILL.md(LLM 上下文成本)时常只读 description + 前 ~30 行,踩坑率高
- 这是**触发准确(rubric#1)+ 清晰可执行(rubric#5)** 的复合问题:触发到了,但**触发后 agent 不会用**

## 4. 我期望的结果

- description 末尾 / 触发条件之后,加一行简短的"调用方式锚点":`Always invoked via 'python3 convert.py --source X --output Y' (flag-based, NOT positional args).`
- 或者在 SKILL.md 第一屏(头 30 行)用一个 H2 § 块"Quick Usage(给 agent 看)",列最小可用命令
- 让 agent 凭"读了头 30 行"就能正确调用一次

## 5. 可固化为断言?

- [x] 可以:
  - assert: `description 或 SKILL.md 前 800 字符 含 "--source"` (确保最小调用语法在 agent 第一屏可见)
  - assert: `description 或 SKILL.md 前 800 字符 含 "--output"`
  - assert: `用错误命令 'python3 convert.py <src> -o <out>' 调用时,脚本必须给出非空 usage 错误` (already passes — 当前 argparse 已经做对了)
  - 语义判据:agent 只读 description 后能否正确写出第一条 invocation?

## 6. 归类

- [x] skill 的锅(SKILL.md 信息架构问题——agent 一眼看到的内容不足以正确调用)
