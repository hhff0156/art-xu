---
tags:
  - claudian
  - 配置
  - apiyi
created: 2026-05-31
aliases:
  - Claudian apiyi 自动兜底
---

# Claudian → apiyi 半自动兜底（包装脚本 v0.1）

> [!warning] 这是"选项 2"，实验性
> 我之前标过它**脆弱/不推荐**；[[Claudian-apiyi-兜底切换备忘|手动一键切换（选项1）]]更稳。这里是你要求"执行 2"后的产物。**默认不激活**——按下面步骤你自己接入，随时一行回滚。

## 它是什么 / 不是什么

| | 说明 |
|---|---|
| ✅ 是 | 夹在 Claudian 与真实 `claude` 之间的启动器。默认纯订阅（`os.execv` 透传，零代理）。订阅触顶后**下一轮起**自动改用 apiyi，窗口（默认 5h）过期自动回订阅。 |
| ✅ 失败安全 | 任何决策逻辑异常 → 一律退回订阅透传，不会因脚本 bug 卡死 Claudian。 |
| ❌ 不是 | **不能同轮无缝重试**。SDK 用持久 stream-json 双向流，中途换凭证会断协议。触顶那一轮仍会失败，**滞后一轮**才切。 |

## 文件

- `claude-apiyi-fallback.py` — 启动器（已 `chmod +x`，靠 shebang 直接运行）
- 凭证文件 **你自己建**，在 vault 之外、不进 git：`~/.claude/claudian-apiyi.env`

---

## 接入（3 步，你来做）

### 1. 建凭证文件（key 你自己填，绝不进 git）
```
mkdir -p ~/.claude
cat > ~/.claude/claudian-apiyi.env <<'EOF'
ANTHROPIC_BASE_URL=https://api.apiyi.com
ANTHROPIC_AUTH_TOKEN=sk-你的apiyi密钥
# 想开实验性自动侦测再取消下一行注释（默认关，先用手动）
# AUTO_DETECT=1
EOF
chmod 600 ~/.claude/claudian-apiyi.env
```

### 2. 把 Claudian 的 CLI path 指向本脚本
Obsidian 设置 → Claudian → **Setup** 区 → **CLI path**，填：
```
/Users/marx13738460375/Documents/Obsidian Vault/20_Members/marx/claudian-apiyi-fallback/claude-apiyi-fallback.py
```

### 3. 验证
```
python3 "/Users/marx13738460375/Documents/Obsidian Vault/20_Members/marx/claudian-apiyi-fallback/claude-apiyi-fallback.py" --fallback status
```
- `当前模式: 订阅` + `creds 文件: 已配 apiyi` → 接入成功，且现在走订阅 ✅
- 新开一个 Claudian 对话，正常能聊 → 透传 OK。

---

## 日常用法

### 手动开关（可靠，推荐先用这个）
```
python3 .../claude-apiyi-fallback.py --fallback on       # 切 apiyi，5h 后自动回订阅
python3 .../claude-apiyi-fallback.py --fallback on 8     # 切 apiyi，8h 窗口
python3 .../claude-apiyi-fallback.py --fallback off      # 立刻切回订阅
python3 .../claude-apiyi-fallback.py --fallback status   # 看当前模式
```
> 改完**新开对话**生效（每轮重新拉起进程时读 marker）。

### 自动侦测（实验，默认关）
凭证文件里写 `AUTO_DETECT=1` 才启用。启动时扫最新 transcript 尾部，命中订阅触顶措辞就 arm 兜底窗口。

> [!danger] 为什么默认关：误报风险
> 自动侦测靠在 transcript 里匹配 "usage limit reached" 这类措辞。硬伤：
> 1. **没有真实触顶样本校准**——我不知道订阅触顶错误在 jsonl 里的确切结构，正则是best-effort（已尽量只扫 system/result/error 类记录、跳过 user/assistant 正文，避免命中"你我讨论 usage limit"的文本，但不保证）。
> 2. **误报 = 误扣 apiyi**：若把非触顶误判为触顶，会白白走 apiyi 计费。
>
> **校准路径**：真遇到订阅触顶时，在 `~/.claude/projects/-Users-…-Obsidian-Vault/` 找当时的 `.jsonl`，把触顶那条记录发我 → 我据真实结构改 `LIMIT_RE` 与记录过滤 → 校准后再开 `AUTO_DETECT=1`，那时才是可靠的"真·自动"。

---

## 回滚（一步）
Claudian → Setup → **CLI path 清空** → 新开对话即恢复官方默认（纯订阅，脚本彻底不参与）。
凭证文件可留着不影响（cliPath 不指向脚本时它就是个普通文件）。

## 风险与边界
- **blast radius**：cliPath 指向本脚本后，**所有** Claudian 对话都过它。已用 `os.execv`（订阅态纯替换、零代理）+ 全程 try/except 退回订阅，把风险压到最低，但仍是你 Claudian 的单点。出任何怪事先按"回滚"。
- 多 Claudian 标签/会话并发时，自动侦测取"最新 jsonl"可能选错会话（小概率）。手动开关无此问题。
- 升级 Claudian/Claude Code 后，若 cliPath 处理或 jsonl 结构变化，复测一遍 `--fallback status` + 新开对话。
- 仅在本机（mac，路径写死）有效；脚本本身无密钥，可进 git；密钥只在 `~/.claude/claudian-apiyi.env`（vault 外，不进 git）。
- 日志：`~/.claude/claudian-apiyi.log`（侦测/arm 记录，排错用）。
