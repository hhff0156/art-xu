---
type: runbook
tags:
  - openclaw
  - runbook
  - 诊断
  - mac
  - 代理
created: 2026-05-26
source: RUNBOOK-agent-behind-proxy.md v0.2 §2
适用: openclaw / 任何 mac 上跑的 agent 框架
---

# RUNBOOK · 诊断五板斧(Mac 版)

> [!info] 文档身份
> 这是 [[RUNBOOK-agent-behind-proxy]] §2 "诊断五板斧" 的 Mac 改写版,适配你当前 openclaw 部署(brew + launchd + apiyi + Clash TUN)。
> 上游适用 Hermes 在 Windows 的实战;本文聚焦你 Mac 上 openclaw 卡死时怎么 30 秒抓数据。

---

## 0. 先看症状,再选板斧

| 症状 | 主嫌 | 先用板斧 |
|---|---|---|
| `openclaw agent` 跑起来但无输出,挂着 | SSL / 凭据 | 1 → 4 |
| 飞书 bot 不回 | 飞书 WS / LLM | gateway.log → 板斧 3 |
| 突然报 401 / 403 | 凭据劫持 / key 过期 | **板斧 4 优先** |
| Clash 连接数飙高、网速变慢 | 代理负载 | 板斧 5 |
| 进程在跑但 CPU 不动 | 本地阻塞 | 板斧 1 + 板斧 2 |
| oneshot 退出码 0 但什么都没干 | 凭据 / config / 静默错误 | 板斧 4 + 看日志 |

---

## 板斧 1:栈采样看卡点

`sample <PID> <时长秒>` 是 macOS 原生命令,不用装。

```bash
# 找到 openclaw gateway PID
PID=$(launchctl list | grep openclaw | awk '{print $1}')
# 采样 2 秒,看栈顶
sample $PID 2
```

**判读**:

- 栈顶 `_ssl__SSLSocket_do_handshake_impl → PySSL_select → poll` = **卡 SSL 握手**(走板斧 3 + 4 验证不是 401 后的副作用)
- 栈顶在自己代码里循环 = 推理死循环(stop 它,看 SOUL §6 应急)
- 栈顶在 `epoll_wait` / `kqueue` 等 = 正常空闲,不是卡

---

## 板斧 2:连接看去向

```bash
PID=$(launchctl list | grep openclaw | awk '{print $1}')
lsof -nP -a -p $PID -iTCP
```

`-a` 是 AND(没它,条件会被 OR-ed,结果会泛滥),容易漏。

**关键判断**:

- **TCP 连接数 = 0** → 它根本没在联网 → 本地阻塞(凭据 / 配置 / cwd),**不是代理**——这是戳破"代理嫌疑"的决定性诊断
- 看到大量到 `127.0.0.1:7890`(Clash 代理) → 走代理出去了,正常
- 看到直连 `api.apiyi.com` 而不是经代理 → 检查 `HTTPS_PROXY` 是否被 launchd 环境吞了

---

## 板斧 3:curl 直连模型隔离变量

OpenClaw 走 OpenAI 协议(apiyi 中转),所以用 OpenAI 格式 curl,**不是** Anthropic:

```bash
# 从 secrets 文件读 key 和 base url
source ~/.openclaw-secrets.env

# 测一发(替换 model 为实际用的)
curl -sS "$OPENAI_BASE_URL/v1/chat/completions" \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"gpt-4o","max_tokens":50,"messages":[{"role":"user","content":"ping"}]}'
```

**判读**:

- 通了 = 网络 / key / 模型都没问题 → 问题在 openclaw 框架内部
- 401 = key 错或过期 → 走板斧 4
- hang 住 = 网络 / 代理 / TLS 问题 → 走板斧 5

---

## 板斧 4:抓真实鉴权头(揭穿凭据劫持)

> [!warning] OpenClaw 的 debug log 开关待你实测
> 上游 RUNBOOK 是 Anthropic SDK 的 `ANTHROPIC_LOG=debug`。OpenClaw 走 OpenAI 协议,对应开关可能是 `OPENAI_LOG`、`DEBUG=openai:*`、或自有的 `OPENCLAW_LOG_LEVEL=debug`。**真用的时候先 `openclaw --help` / `openclaw doctor` / 翻官方文档确认**。

### 方法 A:env 开 debug(最简单,先试)

```bash
# 加到 ~/.openclaw-secrets.env 试
OPENAI_LOG=debug
OPENCLAW_LOG_LEVEL=debug

# reload
launchctl stop ai.openclaw.gateway && sleep 2 && launchctl start ai.openclaw.gateway

# 看实时日志,跑一次 agent,grep 出鉴权头
tail -f ~/.openclaw/gateway.log | grep -iE "authorization|api-key|bearer"
```

### 方法 B:mitmproxy(最可靠,但要装)

```bash
brew install mitmproxy

# 反代到 apiyi(假设 apiyi 走 https)
mitmproxy --mode reverse:https://api.apiyi.com --listen-port 18443

# 临时把 OPENAI_BASE_URL 改成 https://localhost:18443
# 重启 openclaw,跑一次 agent,mitmproxy 里就能看到完整出站请求(含 Authorization header)
```

### 判读(关键)

| 看到的 token 前缀 | 含义 | 处置 |
|---|---|---|
| 你 secrets 里那把 OPENAI_API_KEY 的前缀 | 凭据来源正确 | ✅ 继续查别处 |
| `sk-ant-oat01...` | **Claude Code 的 OAuth token 被劫持**(L-011 OpenClaw 变体) | 排查 openclaw 是否读了 `~/.claude/.credentials.json` |
| 其他任何不预期的 key | 凭据被其他源劫持 | 停手,溯源 |

---

## 板斧 5:代理负载实时观测

Clash 默认 mixed port 是 7890(看你 Clash 配置,可能是 7891 或其他)。Mac 没有 Windows 的 `netstat | findstr`,用 lsof:

```bash
# Clash 当前总连接数(快速一瞥)
lsof -nP -iTCP | grep ':7890' | wc -l

# openclaw 自己占了多少
PID=$(launchctl list | grep openclaw | awk '{print $1}')
lsof -nP -a -p $PID -iTCP | grep ':7890' | wc -l

# 持续观察(每秒一次)
while true; do
  TOTAL=$(lsof -nP -iTCP | grep ':7890' | wc -l | tr -d ' ')
  OC=$(lsof -nP -a -p $PID -iTCP | grep ':7890' | wc -l | tr -d ' ')
  echo "$(date +%H:%M:%S) clash_total=$TOTAL openclaw=$OC"
  sleep 1
done
```

**判读**:

- openclaw 连接数稳定在几条 = 正常
- openclaw 连接数一直涨不释放 = 连接泄漏,看是否有 retry storm
- Clash 总数 > 1000 + 你网速明显变慢 = 可能负载已经满,跟 openclaw 不一定有关
- **RUNBOOK v0.2 Windows 实测,在 Clash TUN 下 5h+ Hermes 没拖垮代理**。先别预设代理是元凶——直到板斧 2 显示 openclaw 真有海量连接且 Clash 真负载满,再考虑这条假说。

---

## 一键收集脚本(卡死时直接跑)

```bash
cat > ~/openclaw-diag.sh <<'EOF'
#!/usr/bin/env bash
set -u
PID=$(launchctl list | grep openclaw | awk '{print $1}')
echo "=== PID: $PID ==="
echo "=== STACK (top 30 lines) ==="
sample $PID 2 2>&1 | head -30
echo
echo "=== TCP connections ==="
lsof -nP -a -p $PID -iTCP
echo
echo "=== CLASH load (assuming port 7890) ==="
echo "total: $(lsof -nP -iTCP | grep ':7890' | wc -l | tr -d ' ')"
echo "openclaw share: $(lsof -nP -a -p $PID -iTCP | grep ':7890' | wc -l | tr -d ' ')"
echo
echo "=== LAST 30 GATEWAY LOG ==="
tail -30 ~/.openclaw/gateway.log
EOF
chmod +x ~/openclaw-diag.sh

# 用:
~/openclaw-diag.sh
# 想存档:
~/openclaw-diag.sh > /tmp/openclaw-diag-$(date +%Y%m%d-%H%M%S).log
```

---

## 关联

- [[RUNBOOK-agent-behind-proxy]] — 上游原文(Hermes v0.2,Boris)
- [[20_Members/marx/openclaw-workspace/SOUL]] §6 应急 — 配套行为规则
- [[20_Members/marx/Drafts/openclaw-Phase2-红线-草稿]] — Phase 2 边界(待并入 SOUL)
- [[20_Members/marx/Drafts/睡醒看-OpenClaw 部署结果-20260526]] — 当前部署实况

---

## 变更记录

| 版本 | 日期 | 改动 |
|---|---|---|
| v0.1 | 2026-05-26 | 初版:从 RUNBOOK v0.2 §2 改写到 Mac/openclaw 环境;新增板斧 4 OpenClaw 适配方法 + 一键收集脚本 |
