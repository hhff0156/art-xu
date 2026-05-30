---
type: runbook
tags:
  - agent
  - runbook
  - 诊断
  - mac
  - 代理
created: 2026-05-26
source: marx 版 RUNBOOK-诊断五板斧-Mac v0.1(团队级模板化)
适用: 任何 mac 上跑的 agent 框架(openclaw / hermes / claude code 等)
placeholder_links: true
---

# RUNBOOK · Mac 上 agent 诊断五板斧

> [!info] 文档身份
> 这是 [[04-RUNBOOK-agent-behind-proxy]] §2 "诊断五板斧" 的 Mac 改写版。
> 适用任何 Mac 上以 launchd / brew 装的 agent 框架(openclaw / hermes / claude code 等)卡死时怎么 30 秒抓数据。
>
> **本文用 `<service-name>` 等占位符,你按自己装的服务名替换**(例 OpenClaw 的 launchd label 是 `ai.openclaw.gateway`,Hermes 类似)。

---

## 0. 先看症状,再选板斧

| 症状 | 主嫌 | 先用板斧 |
|---|---|---|
| agent 跑起来但无输出,挂着 | SSL / 凭据 | 1 → 4 |
| IM bot(飞书/Telegram)不回 | IM WS / LLM | 看 gateway.log → 板斧 3 |
| 突然报 401 / 403 | 凭据劫持 / key 过期 | **板斧 4 优先** |
| Clash 连接数飙高、网速变慢 | 代理负载 | 板斧 5 |
| 进程在跑但 CPU 不动 | 本地阻塞 | 板斧 1 + 板斧 2 |
| oneshot 退出码 0 但什么都没干 | 凭据 / config / 静默错误 | 板斧 4 + 看日志 |

---

## 板斧 1:栈采样看卡点

`sample <PID> <时长秒>` 是 macOS 原生命令,不用装。

```bash
# 找到 agent 的 PID(替换 <service-name> 为你的 launchd label 的关键词,如 openclaw / hermes)
PID=$(launchctl list | grep <service-name> | awk '{print $1}')
# 采样 2 秒,看栈顶
sample $PID 2
```

**判读**:

- 栈顶 `_ssl__SSLSocket_do_handshake_impl → PySSL_select → poll` = **卡 SSL 握手**(走板斧 3 + 4 验证不是 401 后的副作用)
- 栈顶在自己代码里循环 = 推理死循环
- 栈顶在 `epoll_wait` / `kqueue` 等 = 正常空闲,不是卡

---

## 板斧 2:连接看去向

```bash
PID=$(launchctl list | grep <service-name> | awk '{print $1}')
lsof -nP -a -p $PID -iTCP
```

`-a` 是 AND(没它,条件会被 OR-ed,结果会泛滥),容易漏。

**关键判断**:

- **TCP 连接数 = 0** → 它根本没在联网 → 本地阻塞(凭据 / 配置 / cwd),**不是代理**——这是戳破"代理嫌疑"的决定性诊断
- 看到大量到 `127.0.0.1:7890`(Clash 默认代理端口) → 走代理出去了,正常
- 看到直连模型 API 而不是经代理 → 检查 `HTTPS_PROXY` 是否被 launchd 环境吞了

---

## 板斧 3:curl 直连模型隔离变量

根据你 agent 用的协议选 OpenAI 格式或 Anthropic 格式:

```bash
# 从 secrets 文件读 key 和 base url(路径按你自己的)
source ~/.<service-name>-secrets.env   # 例 ~/.openclaw-secrets.env 或 ~/.hermes/.env

# === OpenAI 格式(apiyi / openrouter / 等中转大多用这个) ===
curl -sS "$OPENAI_BASE_URL/v1/chat/completions" \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"gpt-4o","max_tokens":50,"messages":[{"role":"user","content":"ping"}]}'

# === Anthropic 格式 ===
curl -sS "$ANTHROPIC_BASE_URL/v1/messages" \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -H "content-type: application/json" \
  -d '{"model":"claude-sonnet-4-5","max_tokens":50,"messages":[{"role":"user","content":"ping"}]}'
```

**判读**:

- 通了 = 网络 / key / 模型都没问题 → 问题在 agent 框架内部
- 401 = key 错或过期 → 走板斧 4
- hang 住 = 网络 / 代理 / TLS 问题 → 走板斧 5

---

## 板斧 4:抓真实鉴权头(揭穿凭据劫持)

> [!warning] debug log 开关各框架不同
> 不同 agent 框架的 debug log 开关不同。常见值:
> - Anthropic SDK 系:`ANTHROPIC_LOG=debug`
> - OpenAI SDK 系:`OPENAI_LOG=debug` 或 `DEBUG=openai:*`
> - 框架自有:`<framework>_LOG_LEVEL=debug`(看官方文档)
>
> **真用的时候先 `<your-agent> --help` / `<your-agent> doctor` / 翻官方文档确认**。

### 方法 A:env 开 debug(最简单,先试)

```bash
# 加到 secrets 文件试
ANTHROPIC_LOG=debug      # 或 OPENAI_LOG=debug,按框架
<FRAMEWORK>_LOG_LEVEL=debug

# reload(替换 <service-label> 为你的 launchd label,如 ai.openclaw.gateway)
launchctl stop <service-label> && sleep 2 && launchctl start <service-label>

# 看实时日志,跑一次 agent,grep 出鉴权头
tail -f ~/.<service-name>/gateway.log | grep -iE "authorization|api-key|bearer"
```

### 方法 B:mitmproxy(最可靠,但要装)

```bash
brew install mitmproxy

# 反代到你的模型 API
mitmproxy --mode reverse:https://<your-api-host> --listen-port 18443

# 临时把 OPENAI_BASE_URL / ANTHROPIC_BASE_URL 改成 https://localhost:18443
# 重启 agent,跑一次,mitmproxy 里就能看到完整出站请求(含 Authorization header)
```

### 判读(关键)

| 看到的 token 前缀 | 含义 | 处置 |
|---|---|---|
| 你 secrets 里那把 key 的前缀 | 凭据来源正确 | ✅ 继续查别处 |
| `sk-ant-oat01...` | **Claude Code 的 OAuth token 被劫持**(本机装了 Claude Code 时常见) | 排查 agent 是否读了 `~/.claude/.credentials.json` |
| 其他任何不预期的 key | 凭据被其他源劫持 | 停手,溯源 |

---

## 板斧 5:代理负载实时观测

Clash / Mihomo 默认 mixed port 是 7890(看你的配置,可能是 7891 或其他)。Mac 没有 Windows 的 `netstat | findstr`,用 lsof:

```bash
# Clash 当前总连接数(快速一瞥)
lsof -nP -iTCP | grep ':7890' | wc -l

# agent 自己占了多少
PID=$(launchctl list | grep <service-name> | awk '{print $1}')
lsof -nP -a -p $PID -iTCP | grep ':7890' | wc -l

# 持续观察(每秒一次)
while true; do
  TOTAL=$(lsof -nP -iTCP | grep ':7890' | wc -l | tr -d ' ')
  AGENT=$(lsof -nP -a -p $PID -iTCP | grep ':7890' | wc -l | tr -d ' ')
  echo "$(date +%H:%M:%S) clash_total=$TOTAL agent=$AGENT"
  sleep 1
done
```

**判读**:

- agent 连接数稳定在几条 = 正常
- agent 连接数一直涨不释放 = 连接泄漏,看是否有 retry storm
- Clash 总数 > 1000 + 你网速明显变慢 = 可能负载已经满,跟 agent 不一定有关
- **Windows 实测,Clash TUN 下 5h+ Hermes 没拖垮代理**(见 [[04-RUNBOOK-agent-behind-proxy]] §5)。先别预设代理是元凶——直到板斧 2 显示 agent 真有海量连接且 Clash 真负载满,再考虑这条假说。

---

## 一键收集脚本(卡死时直接跑)

把 `<service-name>` 替换成你自己的 launchd label 关键词:

```bash
SVC="<service-name>"   # 例 openclaw 或 hermes

cat > ~/${SVC}-diag.sh <<EOF
#!/usr/bin/env bash
set -u
PID=\$(launchctl list | grep $SVC | awk '{print \$1}')
echo "=== PID: \$PID ==="
echo "=== STACK (top 30 lines) ==="
sample \$PID 2 2>&1 | head -30
echo
echo "=== TCP connections ==="
lsof -nP -a -p \$PID -iTCP
echo
echo "=== CLASH load (assuming port 7890) ==="
echo "total: \$(lsof -nP -iTCP | grep ':7890' | wc -l | tr -d ' ')"
echo "$SVC share: \$(lsof -nP -a -p \$PID -iTCP | grep ':7890' | wc -l | tr -d ' ')"
echo
echo "=== LAST 30 GATEWAY LOG ==="
tail -30 ~/.$SVC/gateway.log 2>/dev/null || tail -30 ~/.$SVC/logs/agent.log
EOF
chmod +x ~/${SVC}-diag.sh

# 用:
~/${SVC}-diag.sh
# 想存档:
~/${SVC}-diag.sh > /tmp/${SVC}-diag-\$(date +%Y%m%d-%H%M%S).log
```

---

## 关联

- 上游:[[04-RUNBOOK-agent-behind-proxy]](理论 + Windows 实战)
- 各自的 SOUL.md §应急(配套行为规则)
- 各自的 部署 checklist / 装机报告

---

## 变更记录

| 版本 | 日期 | 改动 |
|---|---|---|
| v0.1(团队) | 2026-05-26 | 从 marx 版 v0.1 通用化:去掉 openclaw 硬编码、引入 `<service-name>` 占位符、双协议 curl 示例(OpenAI + Anthropic)、一键收集脚本通用化 |
