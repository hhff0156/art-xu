---
type: runbook
tags:
  - agent
  - runbook
  - proxy
  - clash
  - tun
created: 2026-05-26
source: marx 版 RUNBOOK-agent-behind-proxy v0.2(团队级模板化)
适用: Hermes / OpenClaw / Claude Code / 其它 agent 框架
placeholder_links: true
---

# RUNBOOK — 在本地 TUN 代理(Clash/Mihomo 类)下跑 Agent 框架的避坑指南

> 来源:① Mac 2026-05-21 Hermes MVP Step 2 未跑通的排查(v0.1);② Windows 2026-05-25 完整跑通的实战(v0.2 合并版,本文件)。
> 适用:Hermes、OpenClaw(Phase 2,见 §6 警告)、其它类似 agent 框架。
> **诚实声明(重要修订)**:v0.1 把矛头指向"代理",结论是"打不赢代理,只能隔离"。**Windows 实战推翻了这个结论**——5+ 小时全程 Clash TUN 开着、几十次启停、Clash 连接数全程稳,agent 完全跑通。**真凶不是代理,是凭据劫持 + 框架在 Windows 上的工具链坑。** 见 §3、§5。

---

## 0. 一句话(v0.2 重写)

**代理常被冤枉成元凶;真凶往往在「凭据解析顺序」「框架的工具后端配置」「.ps1 编码」「终端环境 cwd」。先验证凭据隔离 + 工具后端,再怀疑代理。** Hermes 在 Windows TUN 代理下完全可以稳定跑——前提是把下面四件事配齐。

---

## 1. 症状(怎么认出可能是这个坑)

**框架启动后异常表现**:

- 命令跑起来后**长时间无输出**;oneshot 退出码可能是 0(静默)或一直挂着。
- **直连模型 API(curl)很快成功**,但通过框架跑就卡 / 失败。
- 进程在跑、CPU 不高、日志停在很早位置不再前进。
- **Windows 特有**:oneshot 跑得通、**交互模式所有 `read_file`/`search_files` 都报 File not found**——但文件其实存在(cwd 漂移)。
- **Windows 特有**:报 `execvpe(/bin/bash) failed` / WSL 错误——`bash` 解析到了坏 WSL。

---

## 2. 诊断五板斧(合并 Mac 三板斧 + Windows 两板斧)

> 详细操作步骤见同包 [[03-RUNBOOK-诊断五板斧-Mac]](Mac 版,带通用占位符)。

1. **栈采样看卡点(Mac/Linux)**:`sample <PID> 2`
   - 栈顶 `_ssl__SSLSocket_do_handshake_impl → PySSL_select → poll` = 卡 SSL 握手。
2. **连接看去向**:
   - Mac/Linux:`lsof -nP -a -p <PID> -iTCP`(注意 **`-a`** 把条件 AND)。
   - **Windows**:`netstat -ano | findstr <PID>` 或 PowerShell `Get-NetTCPConnection -OwningProcess <PID>`。
   - **关键判断**:**如果卡死时进程的 TCP 连接数 = 0,它根本没在联网**——是**本地阻塞**(凭据 / cwd / 编码),不是代理。这是 Windows 上戳破"代理嫌疑"的决定性诊断。
3. **直连隔离变量**:用 curl 直连模型端点(带 key),通了 = 模型/网络/key 都没问题,问题在框架内部。
   ```
   curl -sS <base>/v1/messages -H "x-api-key: <KEY>" \
     -H "anthropic-version: 2023-06-01" -H "content-type: application/json" \
     -d '{"model":"<model>","max_tokens":50,"messages":[{"role":"user","content":"ping"}]}'
   ```
4. **抓真实鉴权头(揭穿凭据劫持,Windows 实战新增)**:设 `ANTHROPIC_LOG=debug`,看框架真实发出的 HTTP,重点关注 token 前缀。
   - 看到 `sk-ant-oat01...` = **是 Claude Code 的 OAuth token**,不是你 key——**凭据被劫持了**(见 §3 真因 A)。
   - 看到你自己的 key = 至少凭据对,再继续往下查。
5. **代理负载实时观测**:跑 agent 之前/之后 `netstat -ano | grep <代理端口> | wc -l`,看代理连接数。Windows 实测全程稳定,**没看到 Mac v0.1 推断的"agent 把代理拖垮"**。

---

## 3. 根因(v0.2 大改)

### 真因 A:凭据劫持(**最常见,被代理症状掩盖**)

装了 Claude Code 的机器上跑 Hermes,`agent/anthropic_adapter.py: resolve_anthropic_token()` 取值优先级为:

```
ANTHROPIC_TOKEN → CLAUDE_CODE_OAUTH_TOKEN(env) → ~/.claude/.credentials.json → ANTHROPIC_API_KEY
```

agent 每次调用前都调它,于是第 2/3 步就拿到 **CC 的 `sk-ant-oat01`**,把客户端 key 换掉发给你的中转(apiyi 等)→ 401。**症状像"网络卡",本质是认证错。** v0.1(Mac)当时归因到 SSL 握手——但 SSL 握手挂死也可能是后端拒绝认证后不优雅关闭导致的副作用,不一定是代理本身的锅。

### 真因 B:Windows 工具后端跑去用坏 WSL

交互模式下 `read_file`/`search_files` 走"终端环境" → `bash`。`shutil.which("bash")` 从 PowerShell 启动时命中 `C:\Windows\System32\bash.exe`(= WSL 启动器);若 WSL 无可用发行版 → `execvpe(/bin/bash) failed` → 文件工具全挂。**和代理无关**。

### 真因 C:隔离 `HOME` 引发的 cwd 漂移

为了隔离凭据(治真因 A)把 `HOME=_nohome` 后,交互模式终端环境的 cwd 跟随进程 cwd → 漂到 `_nohome` 空目录 → `read_file` 解析相对路径失败。修法:显式 `TERMINAL_CWD=<repo root>`。

### 真因 D:`.ps1` 启动器被 GBK 误解码

Windows PowerShell 5.1 以 GBK 读取无 BOM 的 .ps1。脚本里的中文注释被乱码化、**打乱后面赋值的解析**(`HERMES_GIT_BASH_PATH=...` 不生效,回退到 WSL bash)。修法:启动器纯 ASCII 注释。

### 真因 E:旧"代理拖垮"假说——**未证实**

v0.1 推断"agent 卡死连接把 Clash 拖不稳 → CC 反复跳登录"。Windows 5+ 小时实战**没观察到**这个现象:Clash 连接数全程稳定,CC 会话一次没断。**这条假说至今没有代理内部数据证实,不应再当作主要根因传播。**

---

## 4. 避坑 / 正解(v0.2 重排,按优先级)

**最重要的四件(Windows agent + CC 共存场景)**:

1. **隔离凭据(治真因 A)**:启动器里 unset `CLAUDE_CODE_OAUTH_TOKEN` + `ANTHROPIC_TOKEN`,把 `HOME`/`USERPROFILE` 指向空目录屏蔽 `~/.claude`,显式 export 你自己的 `ANTHROPIC_API_KEY`。
2. **强制 Git Bash(治真因 B)**:装 Git for Windows,启动器设 `HERMES_GIT_BASH_PATH=C:\Program Files\Git\bin\bash.exe`。
3. **钉死终端环境 cwd(治真因 C)**:启动器设 `TERMINAL_CWD=<repo root>`,并 `cd` 到仓库根。
4. **`.ps1` 启动器 ASCII-only(治真因 D)**:去掉所有中文/非 ASCII 注释,避免 PowerShell 5.1 的 GBK 误解码。

**Windows/Mac 通用**:

5. **装 ripgrep**:放本地 `bin/` + PATH 注入,`search_files`/`Glob` 才稳。
6. **永远先 curl 直连验证再跑框架**:模型可达性、key 有效性,30 秒查清,省下排查一小时。
7. **关掉框架非必要联网(可选优化)**:辅助模型指到能直连/稳定的 provider,关更新检查/遥测。这不是必需,但能减少噪声。
8. **代理一般不用关**:Windows 实测全程 TUN 开着稳定。**Mac v0.1 建议"关 Clash/TUN"在 Windows 上不必要**——除非你确认有真因 A-D 之外的代理特有问题。

> 一句话原则:**先把上面 4 件做对,再来谈代理**。绝大多数情况这 4 件做对了,代理问题就消失了——因为本来就不是代理的错。

---

## 5. 具体教训对照

| 维度 | Mac v0.1(2026-05-21,未跑通) | Windows v0.2(2026-05-25,完整跑通) |
|---|---|---|
| 模型 curl 直连 | ✓ apiyi `/v1/messages` | ✓ apiyi `/v1/messages` + `/v1/chat/completions` |
| 框架 oneshot | ✗ 卡死 SSL 握手(症状) | ✓ 跑通(修复 4 大真因后) |
| 框架交互 | 未试 | ✓ 完整 PRD 生产,含 clarify 反问 |
| 跨 session 记忆 | 未试 | ✓ 配辅助模型后,`session_search` 跨会话召回 |
| 当时归因 | "TUN 代理劫持辅助调用" | **凭据劫持 + Git Bash + cwd + .ps1 编码** |
| 现行结论 | 关代理才能跑 | **不关代理也能稳跑**(前提是配齐 §4 前 4 条) |

**Mac v0.1 没"打赢代理"是事实;但 Windows v0.2 证明:不需要打赢代理——代理多半不是元凶。**

---

## 6. ⚠ 给 OpenClaw 的特别警告(Phase 2,保留 v0.1 主旨)

- OpenClaw 不只调模型——它**写/推代码、连 GitHub、跑测试、(将来) 连 staging DB**,会碰**凭据**。
- 在 flaky 环境下,OpenClaw 的失败后果远比"聊天卡住"严重:**半完成的 push、超时的部署、卡在握手的凭据交换**。
- **建议红线**:OpenClaw 在 Phase 2 阶段**永不连 prod,staging dry-run 为上限**(参考各自 SOUL.md 的红线表述)。
- 最低前提:① **凭据隔离做到位**(§4 第 1 条尤其关键,OpenClaw 的凭据面更宽);② 凭据走**短期 token + 审计**;③ 先 **dry-run**;④ 代理稳不稳次要——**凭据安全是头等**。

---

## 7. 一句话总结(v0.2 重写)

**代理常背锅;真凶在「凭据解析顺序」「框架在 Windows 的工具后端」「终端环境 cwd」「.ps1 编码」。先用 §2 板斧 4 抓真实鉴权头、板斧 2 看进程是否真有 TCP 连接——大概率你会发现根本不是代理的事。Hermes 在 TUN 代理下能稳定跑,不必关代理。**

---

## 8. 变更记录

| 版本 | 日期 | 修改人 | 修改内容 |
|---|---|---|---|
| v0.1 | 2026-05-21 | Boris (Mac/Code) | 从 Hermes MVP Step 2 未跑通的代理排查沉淀;当时结论"TUN 代理劫持辅助调用是元凶" |
| v0.2 | 2026-05-25 | Boris (Windows/Code) | 融合 Windows 完整跑通的实战;**重大修订**:v0.1 主结论部分证伪——真凶是凭据劫持 + Git Bash 缺失 + cwd 漂移 + .ps1 GBK 解码,**代理本身不是元凶**;§0/§3/§4/§7 全部重写;§2 新增板斧 4-5(鉴权头抓取、代理负载实时观测);§5 新增 Mac/Windows 对照表 |
| v0.2(团队) | 2026-05-26 | marx 草拟 | 从 marx 版 v0.2 通用化:去掉项目内 LESSONS.md 引用、§6 改为"建议红线" 而非项目硬约定、保留所有技术内容原汁原味 |
