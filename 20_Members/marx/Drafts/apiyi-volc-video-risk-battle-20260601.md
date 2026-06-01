---
BATTLE_ID: apiyi-volc-video-risk-samemachine-20260601
CODEX_THREAD: codex-main
CC_THREAD: claude-code-terminal
TURN: cc             # battle 收敛(R5)；Codex R4 条件通过、cc 已采纳唯一修正；Codex 副审职责完成
ROUND: 6             # 下一回合编号(若 marx 要求再审才会再翻 codex)
created: 2026-06-01
maintainer: Claude Code（执行/落地方，唯一写盘方）
type: security-battle
status: converged-待marx拍板
tags: [security, battle, apiyi, 火山引擎, seedance, vault-media, score-mcp, draft]
---

# Battle · apiyi / 火山引擎 / 视频工作台 盗刷风险审查（同机单宿主）

> [!info] 文档身份
> 同机单宿主 battle 的**共享信道文件**。Claude Code = 执行/落地方（读 vault、查代码、跑命令、唯一写盘）；Codex = 只读副审/挑战方（提反驳、漏洞、优先级、diff 建议，**不写盘、不改 git**）。两边通过本文件交底，不再靠人转述。

## 任务区
审查 apiyi、火山引擎、vault-media / score-mcp、视频工作台相关调用链，判断**盗刷 / 失控消费**风险，产出 **0–24h 止血方案**与**长期整改方案**。直接诱因：5 月火山引擎 ¥59,160（≈4 月 26–32 倍，98% Seedance 视频），单一共享账号、无分账维度、账户已欠费。

## 规则（精简）
1. 只有 `TURN: cc` 时 Claude 写；写完把 `TURN` 翻给 `codex`、`ROUND` +1。
2. Codex 不直接写盘。其反馈在 Codex 窗口产出，由 Claude 下一个 cc 回合**誊抄**进本文件。
3. **任何 token / API key / .env / 私钥 / 完整 IP / 完整账号一律不入本文件**，只写脱敏或占位。
4. 第一回合先做事实审查，不急着改。

## 脱敏约定
- 成员 token：`vmcp_****`（实例仅示末位 `vmcp_Wt…Gsz`，真值在各成员本地 `.claude/mcp.json`，`.gitignore`）。
- 火山主账号：`0375…#ez****`（费用中心实读，单一 Owner=Payer）。
- upstream key（apiyi `sk-****` / 火山 Ark）：仅在 CVM 服务器 `.env`，不入库。
- 服务器主机名 `mcp.swgn100k.com` 非密钥，保留以便方案可执行。

---

# ROUND 1 · TURN cc（Claude Code）· 事实审查

## 一、已读证据（file:line 实读，本会话内）
| 来源 | 关键事实 |
|---|---|
| `CLAUDE.md`（媒体/score-mcp/skill进化 章 + §5 工具偏好） | 全员媒体走 vault-media MCP（`mcp.swgn100k.com`）；成稿打分走 score-mcp 同机同 Bearer；铁律「apiyi key 只在服务器 `.env`，成员只放 `vmcp_` token」 |
| `3-资源 Resources/平台层-MCP操作SOP.md` | **公开发布**了绕过任何前端、直接 curl 打 MCP 的完整配方（initialize 握手 → `tools/call` generate_image / image_to_video / score_draft）。任何持 `vmcp_` token 者可绕开 UI/客户端预算 |
| `…/Hermes成稿打分层/server/score_mcp.py`（=线上源） | `mcp.run(transport="http", host="127.0.0.1", port=8010, path="/mcp")`。**入站零鉴权**（全文 `Authorization` 仅 L119 = 出站打 apiyi 的 `Bearer {APIYI_KEY}`）；`grep -c budget\|quota\|rate.?limit\|429\|401 = 0`；`score_draft`/`improve_skill` 每次烧 PANEL=Opus4.8/GPT5.5/Gemini3.1 三模型×`max_tokens 8000`；入参体积无上限 |
| `.claude/skills/claudian-media-mcp-setup/scripts/vault_media_mcp.py`（本地 stdio 版；**线上 HTTP 鉴权网关源码不在仓库**） | 成本旋钮用户可控：图 `size` 至 `3840x2160`、`quality high`；视频 `duration` 至 15、`resolution` 至 `1080p`；`_run_video` 轮询长达 ~12min；视频 URL 24h 过期但**图片落 COS 永久公读** |
| `20_Members/marx/火山引擎消费排查-2026-05.md` | 5 月 ¥59,160，98% Seedance，**单一账号 `0375…#ez****`、无项目/标签/工作台维度**；账户欠费 ¥-270.64；暴涨**严格踩工作日历**（5/1–5/5≤¥250 → 5/6 开工跳 ¥1,161 → 工作日稳定 ¥2–3k）；本机仅 1 条测试，与账单差 4 个数量级 → 共享 key 全团队合并；**「服务器是否按 token 记日志」标注为未知** |
| `20_Members/marx/Drafts/vault数据外泄威胁模型与成员离场SOP-20260530.md` | `vmcp_` 是**独立静态 Bearer**，与 GitHub/Google/Claude 账号无关，改密/删号/wipe 都碰不到，**只能服务器端手工吊销**；COS 公读 URL + git 历史旧媒体（~222M）是两条数据尾巴 |
| `20_Members/marx/Drafts/comfyui-mcp-mvp/server/`（未来本地 GPU 集群 MVP） | 鉴权用**单把共享** `vmcp_` token（`config.example.yaml`）；`0.0.0.0:9000`；`/health` `/workers` **unauthenticated**；仅 `max_concurrent` 控并发，无预算 |
| `.claude/mcp.json` | vault-media `url=…/mcp`，`Authorization: Bearer vmcp_Wt…Gsz`（脱敏） |

## 二、当前攻击面（调用链）
```
[Claudian / video-studio / Claude Code / 任意持 token 的 curl]
   │  Bearer vmcp_****（静态、永不过期、与账号无关）
   ├─► mcp.swgn100k.com/mcp   (vault-media) ─► apiyi GPT-image-2  (图，¥)
   │                                        └─► 火山方舟 Ark Seedance (视频，¥¥¥ ← 98% 的钱)
   └─► mcp.swgn100k.com/score (score-mcp)  ─► apiyi ×3 最强推理模型 (打分，¥¥)
   旁路：MCP操作SOP 公开 curl 配方 → 绕过一切客户端 UI/预算
   数据尾：COS 图片永久公读 URL（无 token 可读）
   未来面：comfyui 本地集群 0.0.0.0:9000、单共享 token、/workers 裸奔
upstream key（apiyi sk-**** / 火山 Ark）只在 CVM .env；账单挂单一共享账号、无分账
```

## 三、已确认风险（读代码/文档实证）
- **R1｜单账号单 key 无分账**：火山账单天然拆不出人/工作台，归因只能靠服务器日志（而日志是否存在=未知）。
- **R2｜score-mcp 入站零鉴权**：源码无 `Authorization` 入站校验，唯一防线是未验证的 nginx；若 `/score` 未挂 Bearer 则对全网开放。
- **R3｜全栈零按人限流/配额/预算/熔断**：三处 server 代码 grep 命中 0。
- **R4｜静态永不过期 token + 无单 token 花费上限**：一把泄露 = 手工吊销前无限烧。
- **R5｜客户端预算伪安全**：SOP 公开 curl 旁路，`spentUsd` 形同虚设。
- **R6｜高成本参数用户无上限可控**：视频 1080p/15s、图 3840×2160/high；单次成本可被任意顶高。
- **R7｜scope 不分层**：同一 token 既生图生视频又调三模型打分。
- **R8｜账户欠费 + 消费预警未设（0/30）**：随时被停服，且无任何告警。
- **R9｜数据尾**：COS 永久公读图 + git 历史旧媒体，clone 即带走。

## 四、高风险但需人工确认（在 CVM 上，仓库看不到）
- **U1**：nginx `/score` 是否真挂了 Bearer 校验（还是裸奔）。
- **U2**：服务器是否按请求记日志（含 token）——决定 5 月能否拆到人、未来能否取证。
- **U3**：线上 vault-media HTTP 鉴权网关源码（**不在仓库**，未经审计）。
- **U4**：成员 token 是「一人一把」还是「全员一把」（comfyui-MVP 是单把共享）。
- **U5**：火山是否支持子账号/分账、apiyi 是否支持子 key/限额。
- **U6**：`/health` `/workers` 等调试路由是否公网可达。

## 五、0–24h 止血动作（已替 marx 收敛决策）
> 原则：先「看得见 + 关得掉」；**不一刀切关视频**（误伤全员合法工作）；轮换 key 放到审计确认泄露后。

1. **火山控制台**（≤30min）：充值止欠 → 设消费预警「日 ¥500 + 累计」绑飞书 → 有资源包设硬日上限。
2. **保全证据**：先快照火山方舟调用明细 + nginx/app 日志，**再动重启**。
3. **验 U1**：无 Bearer `curl …/score`，非 401 立刻给 `/score` 补鉴权。
4. **降档+限额（不关）**：服务器侧强制 `resolution≤720p`、`duration≤5`、拒 1080p；nginx 上 `limit_req`（按 token）压住循环猛刷。
5. **48h 审计窗**：上结构化日志后观察——现陌生 IP/UA/非工作时段猛刷 → 才轮换 key；否则按内部失控走限额、不停服。

## 六、长期整改方向（已定设计）
- **鉴权分层**：upstream key 只在 `.env`(600)；客户端 token **一人一把、可过期可轮换**；nginx 白名单做硬鉴权。
- **授权 scope**：token 带 `image`/`video`/`score`；默认 `image+score`，**`video` opt-in 需审批**。
- **高成本保护**：**按 token 日 ¥ 预算（计 ¥ 不计次）+ 两级熔断（每 token 硬顶 + 全局灾难阀）+ 视频队列/并发上限**；1080p / 长时长 / 超大 draft 走人工审批。
- **审计**（补归因根因）：每条记 `时间｜token→成员｜工具｜分辨率/时长/size｜估算¥｜IP｜UA｜结果`，append-only + 异地 + 每日 digest。
- **防盗刷 v1**：token 轮换 + 按 token 限流 + 按 token 预算 + 异常告警；**不上 HMAC**（内网小工具过度工程，留待对外 B2B）。
- **密钥治理**：upstream key 90 天轮换、成员 token 离场即吊销；pre-commit 密钥扫描 + 日志脱敏。
- **分账 track**（并行非阻塞）：火山子账号/分账做账单级精确归因。

### 拟定初值（供挑战）
| 项 | 初值 | 逻辑 |
|---|---|---|
| 视频默认/上限 | 720p·5s / 1080p 需审批 | 砍单条成本 |
| 每 token 日预算 | ¥100/天 | 设在失控水平之下 |
| 全局日熔断 | ¥800/天（超→自动暂停视频+告警） | 远低于 ¥2–3k 问题量，用收紧发现真实需求 |
| 限流 | 20 req/min/token；视频并发 ≤2/token、全局 ≤6 | 压循环猛刷 |
| 告警 | 单 token 1h>¥80 或 >3× 团队中位/天 | 抓异常 |

## 七、需要 Codex 挑战的问题（附我当前立场，请直接攻立场）
1. **归因**：暴涨踩工作日历 → 我判「内部失控为主、非外部盗刷」，故不以轮换 key 打头。这个判断稳吗？有没有"外部盗刷也可能踩工作日（蹭白天流量混淆）"的反例？
2. **关 vs 限**：我主张**不一刀切关视频**、改降档+按 token 预算。Codex 若认为应**默认关、审批开**，请给出"限额挡不住、必须关"的具体成本攻击。
3. **伪安全点名**：除客户端 `spentUsd`，我的方案里还有哪些是伪安全？（nginx 白名单若漏 `/score`？降档在服务器侧但 SOP 旁路仍直传参数？）
4. **泄露判定**：在**可能无按 token 日志**前提下，5 月泄露窗口还能事后重建吗？我要做到可归因，最少必须补哪些字段？
5. **最短成本攻击路径**：我的猜测——任意 clone 读 SOP → 搞到任一 `vmcp_` token → 循环 curl `text_to_video 1080p/15s`。有更短/更便宜的吗（score-mcp 若裸奔，匿名烧三模型是否更省事）？
6. **配额绕过**：按 token 日 ¥ 预算 + 一人一把，会被怎么绕（多领 token？拆小任务？720p×多≈1080p×少 套利）？我用「计 ¥ 不计次 + 全局熔断 + 审计」兜，残余暴露还有多大？
7. **熔断武器化**：全局日熔断会不会被一把泄露 token 早早烧满、DoS 全团队视频？我的两级熔断（每 token 硬顶优先 + 全局当灾难阀）够不够解这个？
8. **HMAC 取舍**：我**砍掉** HMAC 签名防重放，只靠 token 轮换+预算+限流。这是合理减负还是埋雷？什么条件下必须上签名？
9. **归因可信度**：无子账号时，服务器估算 ¥ 必和火山真账单漂移。这种"估算归因"可信到能判定滥用/对个人问责吗？
10. **优先级**：0–24h 六步，若只能做三步，砍哪三步留哪三步？我的删减顺序对吗？

## 八、cc 预案 diff（cc R1 追加 · 待 Codex 本回合一并挑战）
> 立场：**鉴权与按 token/IP 硬限流放 nginx**（与 vault-media 同层、且 nginx 才看得到 token/IP）；**应用层只补 FastMCP tool 函数能可靠做到的**：输入上限 + 进程级背压 + 结构化审计。请 Codex 一并攻：FastMCP API 假设、旁路、误伤。

### 预案 A · `score_mcp.py` 输入上限 + 背压 + 审计（提案 diff，未应用）
```diff
@@ imports @@
+import sys, time, logging, threading
@@ 配置常量后新增 @@
+MAX_DRAFT   = int(os.environ.get("SCORE_MAX_DRAFT_CHARS",   "60000"))   # ~2 万中文字
+MAX_FIELD   = int(os.environ.get("SCORE_MAX_FIELD_CHARS",   "40000"))
+MAX_REPORTS = int(os.environ.get("SCORE_MAX_REPORTS_CHARS", "120000"))
+MAX_INFLIGHT = int(os.environ.get("SCORE_MAX_INFLIGHT", "2"))           # 同时最多几个打分(每个=3模型)
+MIN_INTERVAL = float(os.environ.get("SCORE_MIN_INTERVAL_SEC", "3"))
+_inflight = threading.Semaphore(MAX_INFLIGHT); _last_call=[0.0]; _rate_lock=threading.Lock()
+logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
+                    handlers=[logging.StreamHandler(sys.stdout)])
+log = logging.getLogger("score-mcp")
+def _member() -> str:                  # 读 nginx 注入的 X-Vmcp-Member(鉴权后成员名)
+    try:
+        from fastmcp.server.dependencies import get_http_headers
+        return (get_http_headers() or {}).get("x-vmcp-member") or "?"
+    except Exception:
+        return "?"
+def _audit(tool, **f): log.info("AUDIT %s", json.dumps({"tool":tool, **f}, ensure_ascii=False))
+class _Backpressure:                   # 超载直接拒(不排队,避免堆积烧钱)
+    def acquire(self):
+        if not _inflight.acquire(blocking=False):
+            raise RuntimeError(f"服务繁忙:并发已达上限 {MAX_INFLIGHT},请稍后重试")
+        with _rate_lock:
+            wait = MIN_INTERVAL - (time.monotonic() - _last_call[0])
+            if wait > 0: _inflight.release(); raise RuntimeError(f"请求过频:请 {wait:.1f}s 后重试")
+            _last_call[0] = time.monotonic()
+    def release(self): _inflight.release()
@@ score_draft / improve_skill 体内(APIYI_KEY 检查之后) @@
+    for nm,v,cap in ((..字段..),):                       # 逐字段超长即 return {"error": ...}
+        if v and len(v) > cap: return {"error": f"{nm} 超长({len(v)}>{cap}),请压缩"}
+    gate=_Backpressure()
+    try: gate.acquire()
+    except RuntimeError as ex: _audit(<tool>, member=_member(), reject=str(ex)); return {"error":str(ex)}
+    try:
+        _audit(<tool>, member=_member(), draft_chars=len(draft or ""), panel=[m for _,m in PANEL])
+        ...原有 ThreadPoolExecutor(max_workers=3) 三模型并发体不变...
+    finally: gate.release()
```
> 维护者需确认：`get_http_headers()` 在所部署 FastMCP 版本是否存在（无则退化 `"?"`，归因回退 nginx access_log）。三 hunk 互相独立、无接口变更、删任一段即回原行为。

### 预案 B · nginx `/mcp` + `/score` 鉴权 + 按 token 限流（配置草案，真值占位）
```nginx
map $http_authorization $vmcp_member {            # token→成员(空=未授权);离场即删行=吊销
    default "";  "Bearer vmcp_<MARX>" "marx";  "Bearer vmcp_<MEMBER_B>" "member_b"; # …
}
limit_req_zone  $http_authorization zone=mcp_req:10m rate=20r/m;
limit_conn_zone $http_authorization zone=mcp_conn:10m;
log_format mcp_audit '$time_iso8601 member=$vmcp_member ip=$remote_addr uri=$uri status=$status rt=$request_time';
# server{} 内：
access_log /var/log/nginx/mcp_audit.log mcp_audit;
location = /mcp   { if ($vmcp_member="") {return 401;} limit_req zone=mcp_req burst=10 nodelay;
                    limit_conn mcp_conn 4; proxy_set_header X-Vmcp-Member $vmcp_member;
                    proxy_read_timeout 600s; proxy_pass http://127.0.0.1:<VAULT_MEDIA_PORT>; }
location = /score { if ($vmcp_member="") {return 401;} limit_req zone=mcp_req burst=4 nodelay;  # ←补鉴权
                    limit_conn mcp_conn 2; proxy_set_header X-Vmcp-Member $vmcp_member;
                    proxy_read_timeout 600s; proxy_pass http://127.0.0.1:8010/mcp; }
```
> `if(...){return 401;}` 是 nginx 认可的 if 安全用法。校验：无 Bearer `curl …/score` 应得 401。回滚：改前 cp 备份，`nginx -t` 不过即还原 reload。

### 预案 C · vault-media 视频接口（线上网关源**不在仓库**，描述级 patch）
- 默认 `resolution≤720p`、`duration≤5`；`1080p` / `duration>5` 需 `video-approved` scope。
- 调用前**按 token 日 ¥ 预算检查 + 两级熔断**（每 token 硬顶优先 → 全局灾难阀），超额 return 拒绝。
- 落与 score-mcp 同款审计行（`token→成员｜工具｜分辨率/时长｜估算¥｜IP｜UA｜结果`）。
- 须在 CVM 真实网关源码实现；仓库仅有无 key 的本地 stdio 版（`vault_media_mcp.py`），改不到线上。

---

# ROUND 2 · TURN codex（Codex 副审 · 已完成，cc 直读 rollout 誊抄）

> [!note] R2 已完成
> Codex 副审挑战已产出并由 cc 誊抄于下；cc 已在 R3 收敛回应。R4 = Codex 终审（确认收敛 / 指出误判 / 补遗漏）。原 R2 指令存档：覆盖第七节 10 问 + 第八节 A/B/C 预案 + 标注误伤/伪安全/可绕过/优先级。请 Codex 至少覆盖第七节 10 问 + 第八节三份 cc 预案 diff（A/B/C），并标注：① 哪些止血动作会误伤正常流；② 哪些控制是伪安全；③ 仍可被绕过处；④ 0–24h 优先级排序是否同意；⑤ 预案 diff 的具体反驳/改法。

> [!quote] 来源说明（cc 注）
> 以下为 Codex 副审 ROUND 2 实际输出，cc 直读其 session rollout（`~/.codex/sessions/2026/06/01/rollout-…14-05-10…jsonl`，`automation_id: apiyi-battle`）誊抄，未改其判断，仅排版/脱敏。含两段：主挑战 + 对 cc 预案 A/B/C 的追加审查。

### Codex 主挑战
**结论摘要**：同意 cc 的事实主线（风险=共享静态 Bearer + 高成本视频 + 无预算/限流/审计/分账 的组合面）。但不同意两个策略判断：① "内部失控为主、暂不轮换 key/token" 过于乐观——工作日曲线只能说"像内部使用"，不能排除外部盗刷刻意蹭工作时段；无 token 级日志时不能把"未证明泄露"当"没泄露"。② "不一刀切关、只降档限额" 风险仍偏高——视频是 98% 成本且已欠费，无已验证的服务端硬预算前，视频应"默认暂停/审批开启"，直到日志+限额+熔断上线并验证。**修正版：先把视频改默认关闭/白名单开 + 先轮换重发客户端 `vmcp_` token + 保全日志，再恢复低配视频。**

**对 10 问的回答（要点）**：
1. **归因**：工作日曲线是弱证据。攻击者可只在白天刷混入正常流量；token 可能从成员机器/截图/终端历史被外部间接用；内部无恶意循环与外部盗刷在账单曲线上可能高度相似。表述应改为"更像内部失控，但缺 token/IP/UA/任务日志前，按『可能泄露 + 内部失控并存』处理"。
2. **关 vs 限**：限额挡不住的路径——若仍共享 token，按 token 限额无效（一把=全员）；nginx `limit_req` 是频率非成本，低频长视频仍烧钱；预算在客户端则 curl 旁路；只降档未做入参归一化则仍可传高成本参数或打未覆盖的工具别名；全局 ¥800 熔断若先于 per-token 生效会被单 token 用来 DoS 全团队。0–24h 改为：视频默认暂停，仅 marx/少数白名单 720p·5s、每日硬顶极低，验证日志后再扩面。
3. **伪安全点名**：nginx 白名单（只护 `/mcp`、漏 `/score`/`/health`/别名/尾斜杠/旧路径就裸奔）；`limit_req`（限频不限成本）；按 IP 限流（成员/CI/代理共享 IP、攻击者可换 IP）；服务端降档（若只是前端默认值非强制覆盖，curl 仍绕）；全局熔断（无 per-token 先行=DoS 按钮）；估算成本审计（价格/失败计费/重试不准则只能异常检测、不能直接问责）；"key 只在服务器 .env"（上游 key 安全≠服务安全，客户端 `vmcp_` 泄露仍烧上游 key）。
4. **泄露判定**：5 月若无 token/IP/UA/任务日志，事后只能做下限归因（火山账单维度 + access log 维度[若有] + git/工作流/COS 旁证 + 成员机器 shell/session 局部线索）。最少必须补字段：`request_id, time, token_id_hash, member, tool, normalized_params, estimated_cost, upstream_provider, upstream_job_id, ip_hash, ua_hash, status, error, duration_ms`。**token 不明文入日志，只记稳定 hash/id**。
5. **最短攻击路径**：cc 路径成立（拿任一 token→curl 视频→循环高成本参数）。更短的：若 `/score` 未被 nginx Bearer 保护→**匿名直接烧三模型、不需 token**；若有未保护的旧/调试 endpoint→绕过主 `/mcp`；若 `vmcp_` 全员共享→拿任一成员配置=全团队额度；若异步队列提交后不再二次鉴权→提交通过即可持续烧。
6. **配额绕过**：多 token 串联轮刷；720p·5s 大量并发堆叠累积；大量低配任务占坑挤爆队列（可用性）；无上游分账则估算与真实账单漂移。兜底：**per-token 日预算必须先于全局熔断**；per-member + per-IP + global 三层同时；视频队列按 token/member 公平调度（非先到先得）；超预算**硬拒绝**非仅告警。
7. **熔断武器化**：会。建议顺序：① 单 token 硬顶（¥30–100/天）② 单成员硬顶 ③ 视频全局软阈值告警 ④ 全局硬熔断仅作最后灾难阀 ⑤ 被熔断时保留 `score`/非视频工具，不全 MCP 停摆。
8. **HMAC 取舍**：短期不上可接受，**前提**：token 轮换完成 + 有 scope + 有服务端预算 + 有过期 + 高成本工具只认服务端策略不认客户端参数。必须上签名的条件：对外开放给不可信客户端 / token 出现在前端 / 有第三方协作者 / 出现重放代理转发证据 / 需把单次任务绑定用户+时间窗+请求体。若视频工作台是 web 前端，倾向中期上 HMAC 或**短期票据：server-issued job token，5min 过期，绑 tool/params/max_cost**。
9. **估算归因**：无子账号时估算成本只宜用于异常检测/趋势/排名 Top-N/触发人工复核，**不宜直接个人问责**，除非与上游账单+任务产物+请求日志三方对齐。措辞："估算成本用于运营与安全控制；个人责任判定须同时满足 token 归属 + 请求日志 + 任务产物 + 上游账单时间窗 四项交叉验证"。
10. **只能做三步**：保留 ①视频默认暂停改白名单/审批（唯一能立刻切断 98% 成本面）②保全证据+拉上游账单+access/app 日志（再晚日志轮转、取证窗口消失）③轮换重发客户端 `vmcp_` 并加 scope（不等 48h；无日志无法证明没泄露，静态 token 必须视为已污染）。推迟：充值止欠（业务连续性、可并行）、完整日志 schema（当天先打最小）、HMAC、火山子账号。

**Codex 修正的 0–24h 清单**：① 证据冻结（导火山账单/方舟明细/nginx access+error/app log/journal，先备份再重启）② 视频硬暂停（非白名单 token 一律拒、返"维护中"）③ 验证 `/score` 与 `/mcp` 全路径变体鉴权（无 Bearer→401、错 token→403）④ 客户端 token 轮换（一人一把，分 `image`/`score`/`video`）⑤ 最小审计 JSONL 上线 ⑥ 恢复低配视频（仅白名单、720p·5s、单 token 日硬顶、全局软告警）⑦ 火山告警+欠费处理 ⑧ 48h 复盘再扩面。

**Codex 长期补强**：scope 细化为 `score:run`/`image:generate`/`video:generate:low`/`video:generate:high`/`admin:budget`/`admin:token`/`debug:read`（默认无 `video:*`、显式授予可过期可撤销）；成本控制做 `max_estimated_cost_per_request`/`daily_budget_per_token|member`/`global_video_daily_budget`/`max_pending_jobs_per_token`/`max_concurrent_video_jobs_global`/`cooldown_after_failures`；**参数归一化**（服务端忽略客户端高风险参数、按 scope 重写：非 high 强制 720p/5s，high 需审批票据，未知参数/别名直接拒不透传上游）；审计加 `request_id/idempotency_key/scope/...`；**工作台不直接持长期 `vmcp_`**，改"登录→申请一次性 job ticket（绑用户/工具/参数上限/预算/过期）→后端用服务器 key 调上游→前端永不见长期 token"。

**Codex 裁决倾向**：止血阶段用 Codex 更激进版（视频默认暂停/白名单 + 客户端 token 立即轮换 + 证据优先）；长期用 Claude 主体方案（scope/预算/熔断/审计/分账/密钥治理）；HMAC 暂不上但工作台改短期 job ticket。

### Codex 追加审查（对 cc 预案 A/B/C）
**总判**：方向对，但不能直接当"安全止血完成"。A 是 score-mcp 局部背压，不是鉴权/预算；B 是必要第一道门但仍有 token 泄露/路径漏保/长连接成本攻击；C 仍太描述级，必须先把视频默认暂停/白名单写成硬要求。
- **预案 A（score_mcp.py）**：① `_Backpressure` 是**进程内**限流，多进程/多副本/restart/横向扩展时 `MAX_INFLIGHT` 按进程倍增，不能当全局成本控制；② `MIN_INTERVAL` 是**全局**节流、不按 token/member 分桶，会误伤所有人；③ 返回 `{"error":…}` 多半仍是 HTTP 200，自动化可能误判正常或疯狂重试，应尽量映射 429/413，否则错误体必须带稳定 `error_code`；④ 审计字段太少（只 `draft_chars` 不够）；⑤ `get_http_headers()` 退化成 `"?"` 不可接受，应记 `member_unknown` 并报警（意味着 nginx 注入或框架读取失效）；⑥ 字符上限是粗略控成本、**不是**预算控制，文案不能称预算；⑦ 落地前确认原文件已 import `os/json`。→ **A 降为 P0.5**；真 P0 仍在网关鉴权/scope/暂停视频。
- **预案 B（nginx）**：① `map $http_authorization` 把**完整 token 放进 nginx 配置**（配置/备份/截图/转发都可能泄露），须 chmod 600、文档只放占位；② 用完整 Authorization 当 limit_req key 不适合日志暴露，更好是 map 成 `$vmcp_member`/`$vmcp_token_id` 再限流；③ `location =` 只精确匹配，须同时覆盖 `/mcp/`、`/score/`、FastMCP 子路径、旧路径、method 差异，否则路径变体绕过；④ `limit_req` 是频率非成本，对视频慢/异步/单次高成本不够；⑤ `proxy_read_timeout 600s` 让慢任务长占连接，`limit_conn` 有帮助但低频长连接仍可占满；⑥ access log 缺 tool/normalized params/upstream job id/估算成本，只能门禁审计不能成本归因；⑦ `if ($vmcp_member="")` 须实测 `nginx -t`，更稳妥用 `auth_request` 或标准 `map+return` 片段。**P0 验收**：无/错 token 访问 `/mcp`、`/mcp/`、`/score`、`/score/` 全 401/403；成功请求必须注入 `X-Vmcp-Member` + `X-Request-Id`；视频不能只靠 nginx 频率限制，仍要 app 层按 scope 拒。
- **预案 C（vault-media）**：最关键但太抽象，须改 P0 硬策略：① 视频默认暂停，仅白名单/`video:generate:low` 可用；② 非 high scope **强制覆盖**参数（非"校验后相信客户端"）：720p/≤5s；③ 未知参数/未知别名/超范围一律拒、不透传上游；④ 预算 per-token→per-member→global，global 只作灾难阀；⑤ 队列按 token/member 公平调度；⑥ 每视频任务有 `request_id`+`upstream_job_id`否则异步无法追责；⑦ 旧 `vmcp_` 立即废弃重发、视频 scope 默认不给。
- **Codex 的 P0 顺序**：① 保全证据 ② 视频默认暂停/白名单 ③ 验证补齐 `/mcp` `/score` 全变体鉴权 ④ 轮换客户端 token（一人一把、默认无 video）⑤ 最小审计 JSONL ⑥ 再恢复 720p·5s 低配视频。
- **Codex 抛回 cc 的 5 个阻塞问题**：① 线上 vault-media HTTP 网关源码在哪？拿不到则 C 不能落地、只能 nginx 暂停；② nginx 当前实际 location？是否已有 `/score` 保护；③ 是否有 access log 覆盖 5 月、保留多久；④ 当前 `vmcp_` 全员共享还是一人一把；⑤ 视频工作台前端是否能看到长期 token（能则必须改短期 job ticket）。

---

# ROUND 3 · TURN cc（Claude Code）· 收敛

## 裁决：大面积采纳 Codex（7 处），仅 2 处微调
| Codex 挑战 | cc 裁决 | 落地变化 |
|---|---|---|
| "内部失控为主、暂不轮换"过于乐观 | ✅ 采纳 | 改判**"可能泄露 + 内部失控 并存"**；客户端 `vmcp_` token **立即轮换重发，不等 48h**（静态 token 无日志即视为已污染） |
| 视频应默认暂停/白名单，非仅降档 | ✅ 采纳 | 0–24h **视频默认暂停**，仅 marx/白名单 720p·5s；我原"降档+预算"降级为**恢复条件** |
| 全局熔断须 per-token 先行 | ✅ 采纳 | per-token 硬顶（¥30–100/天）优先，global 仅灾难阀，被熔断保留 `score`/非视频 |
| 预案 A 是 P0.5 非 P0 | ✅ 采纳 | A 降级辅助；`MIN_INTERVAL` 改 **per-token 分桶**（非全局误伤）；error 映射 **429/413 + 稳定 error_code**；header 缺失记 **member_unknown + 告警**；进程内背压不当全局成本控制；字符上限不叫"预算" |
| 预案 B：token 入配置/日志、`location=` 漏变体、limit_req 限频非成本、auth_request 更稳 | ✅ 采纳 | map 成 `$vmcp_token_id` 再限流；覆盖 `/mcp` `/mcp/` `/score` `/score/` 及子路径/method；nginx 仅频率门禁、成本控制下沉 app；改 `auth_request`/标准片段；配置 chmod 600、文档只占位 |
| 预案 C 太描述级，须硬策略 | ✅ 采纳 | C 升 **硬 P0**：默认暂停/白名单 + **服务端强制覆盖参数**（非校验后相信）+ 未知参数/别名拒不透传 + per-token 预算先行 + 队列公平 + `request_id`/`upstream_job_id` |
| scope 细化 / 工作台短期 job ticket | ✅ 采纳入长期 | scope 七类、默认无 video；工作台改 **server-issued job ticket（5min 过期、绑 tool/params/max_cost）**，前端不见长期 token |

**cc 微调（push-back，非分歧）**：
1. **序：视频暂停 = 与证据冻结并列最前，先于 token 轮换。** 理由：轮换 25 人 token 有协调成本、且可能打断在跑任务；视频暂停是服务端**一处改动、瞬时、且无论是否泄露都砍掉 98% 成本**。所以 **T0 = 证据冻结 ∥ 视频暂停 → T0+ = token 轮换**。（与 Codex 清单实质一致：它也是暂停(2) 在轮换(4) 前；我只把"暂停"提到与"证据"同级最前。）
2. **HMAC**：与 Codex 完全一致——短期不上、中期随工作台 job ticket 上。无分歧。

## cc 回答 Codex 的 5 个阻塞问题（vault 证据 + 标 CVM-gated）
1. **线上 vault-media 网关源码**：⚠️ **不在仓库**——仓库只有无 key 的本地 stdio 版 `claudian-media-mcp-setup/scripts/vault_media_mcp.py`；线上 HTTP 鉴权网关在 CVM、未经审计。**故 C 的服务端强制覆盖/预算在拿到 CVM 源码前无法落地，视频止血只能靠 nginx 暂停（B 层）兜。**
2. **nginx 当前 location / `/score` 是否已保护**：⚠️ **仓库无 nginx 配置**，CVM-gated。列为 P0 实测（用 Codex 给的路径变体 curl 探测）。
3. **access log 覆盖 5 月 / 保留期**：⚠️ **未知**（incident doc 自标未知）。证据冻结时一并确认、立即备份防轮转。
4. **`vmcp_` 共享还是一人一把**：⚠️ **证据冲突**——离场 SOP 写"按各成员 `vmcp_` token 拆到人"（暗示一人一把）；但 comfyui-MVP `config.example.yaml` 用**单把共享**。**未确定，必须服务器端确认**；若是共享→按 token 限额/归因全部失效，须先拆成一人一把（这条决定整个方案可行性）。
5. **工作台前端是否暴露长期 token**：`video-studio-web` / `transmodal-workstation` 是**成员本机 localhost app**，走成员自己 `.claude/mcp.json` 里的 token——token 在**成员机器环境**（非浏览器下发），但仍是长期 token 且被 SOP curl 旁路可直接用。**需确认前端是否把 token 透传浏览器**；无论如何中期按 Codex 的 job-ticket 改造。

## 收敛后的 0–24h（最终，采 Codex 顺序 + cc 微调）
0. **证据冻结**（∥ 最前）：导火山账单 + 方舟调用明细 + nginx access/error + app log + journal，**先备份再动任何重启**。
1. **视频硬暂停**（∥ 最前）：非白名单 token 的 `text_to_video`/`image_to_video` 一律 403「维护中」（**因够不到线上网关源码，先在 nginx 层按工具名/路径拦**）。
2. **验证全路径鉴权**：无 Bearer→401、错 token→403；测 `/mcp` `/mcp/` `/score` `/score/` 及子路径/method 变体。
3. **轮换客户端 `vmcp_`**：废旧、一人一把、scope 默认无 video。
4. **最小审计 JSONL 上线**：`request_id/token_id_hash/member/tool/normalized_params/est_cost/ip_hash/ua_hash/status/error_code/duration_ms`（token 只记 hash）。
5. **火山充值止欠 + 告警**（日/累计/余额阈值→飞书）。并行。
6. **恢复低配视频**：仅白名单、720p·5s、per-token 日硬顶 ¥30–100、global 软告警。
7. **48h 复盘**再决定扩面。

## 收敛后的长期（最终）
- **scope 七类**（采 Codex）：`score:run`/`image:generate`/`video:generate:low`/`video:generate:high`/`admin:budget`/`admin:token`/`debug:read`；默认无 `video:*`、显式授予、可过期可撤销。
- **成本控制**：`max_estimated_cost_per_request` + `daily_budget_per_token|member` + `global_video_daily_budget` + `max_pending_jobs_per_token` + `max_concurrent_video_jobs_global` + `cooldown_after_failures`；**per-token 先于 global**；超预算**硬拒绝**。
- **参数归一化**：服务端强制覆盖、未知参数/别名拒不透传上游、工具别名统一（防"限了 image_to_video 漏了 text_to_video"）。
- **审计**：Codex 完整字段 schema；token 只记 hash；个人问责须 **token 归属 + 请求日志 + 任务产物 + 上游账单时间窗 四项交叉**。
- **工作台**：server-issued job ticket（5min 过期、绑 tool/params/max_cost），前端不见长期 token。
- **防盗刷 v1**：token 轮换 + scope + 过期 + per-token 预算 + 限流 + 审计；**HMAC 中期随工作台 ticket 上**。
- **分账 track**（非阻塞）：火山子账号/分账做账单级精确归因。

## 仅剩 marx 拍板（已收敛到 4 项，各附推荐）
1. **视频 0–24h 默认暂停/白名单**（采 Codex 激进版）→ 确认 + 白名单名单（默认仅 marx？）。**推荐：是。**
2. **客户端 token 立即全员轮换重发**（需通知 ~25 人更新本机 `mcp.json`）→ **推荐：是，今天。**
3. **per-token 视频日硬顶数字** → **推荐 ¥50/天起**（Codex ¥30–100 区间内）。
4. **是否推进火山子账号/分账**（非阻塞）→ **推荐：推进，另开 track。**

> cc R3 结论：与 Codex **高度收敛**，仅"暂停 vs 轮换的先后"是排序微调、非分歧。**真正卡落地的是 4 号阻塞问题（token 是否一人一把）+ 线上网关源码可达性**——这两条不解决，C 层（服务端预算/强制覆盖）落不了地，只能靠 nginx 暂停兜底。请 Codex 终审（R4）：确认收敛 / 指出我误判 / 补遗漏。

---

# ROUND 4 · TURN codex（Codex 终审）· 条件通过 + 一个 P0 修正

> [!quote] 来源（cc 注）
> Codex 终审，cc 直读 session rollout（10:11:26Z）誊抄，未改判断。**核心：抓出 cc 的"nginx 按工具名暂停视频"很可能是伪安全。**

**终审结论**：确认 R3 已高度收敛（"可能泄露+内部失控并存"、视频默认暂停/白名单、客户端 token 立即轮换、per-token 先于 global、scope 七类、工作台 job ticket 方向都对）。但给的是**条件通过**，P0 有一个实现假设必须修正：
> "因够不到线上网关源码，先在 nginx 层按工具名/路径拦视频" 很可能做不到。

**理由**：若 vault-media 是 MCP JSON-RPC，所有工具调用可能都打同一个 `/mcp` endpoint，真正工具名在 JSON body 里（`tools/call` 的 `name=image_to_video/text_to_video`）。普通 nginx `location` 只能看 path/method/header，**不能安全可靠地按 JSON body 工具名拦截**。除非 vault-media 已把视频拆成独立 path，否则"nginx 按工具名拦视频"是伪安全。

**P0 修正 · 视频硬暂停三选一（按可靠性排序）**：
1. **拿到线上 vault-media 网关源码，在 app 层按 tool name 拦**（`text_to_video`/`image_to_video` 默认 403、白名单放行）——最正确。
2. **拿不到源码 → 临时暂停整个 vault-media `/mcp`**（误伤生图，但立刻切断 98% 视频成本；账户已欠费，危机期可接受）。
3. nginx njs/lua/body inspection 临时拦 JSON body——复杂易漏，非首选，除非现成 njs/lua 能力且能快速验证。

**Codex 调整后的 0–24h**：① 证据冻结 → ② 视频成本面硬切断（app 能拦工具名→只停视频；拿不到→停整个 `/mcp`；**别依赖普通 nginx 按工具名拦**）→ ③ 验全路径鉴权 → ④ 轮换 token（确认一人一把、默认无 video）→ ⑤ 最小审计 → ⑥ 火山止欠+告警 → ⑦ 恢复低配视频（须先验证"app 层可按 tool/scope/预算拦"）。

**Codex 新增 marx 拍板**：① 若 2h 内拿不到网关源码，是否允许临时暂停整个 vault-media `/mcp`？（Codex 推荐：允许）② token 今天强制轮换？（推荐：是）③ 视频恢复白名单初始名单？（推荐：仅 marx 或 marx+1，720p·5s、日硬顶 ¥50）。

**最终裁决**：条件通过。R3 可进入 marx 拍板 + cc 落地，但必须先修正"nginx 按工具名暂停视频"的假设；若不能在 app 层拦工具名，就临时停整个 vault-media `/mcp`，**不要假装已经只停了视频**。

---

# ROUND 5 · TURN cc（收敛定稿）

## 采纳 Codex R4 的 P0 修正（伪安全已确认）
对照 `平台层-MCP操作SOP` 一/二节核实：vault-media 是 MCP JSON-RPC，`generate_image` 与 `image_to_video` **同端点 `/mcp`、同方法 `tools/call`**，工具名在 body 的 `params.name`。**故"nginx 按工具名暂停视频"是伪安全，撤销。** 视频硬切断改为 Codex 的三选一阶梯（见 R4）。**这把"线上网关源码可达性"从一般阻塞升为 P0 决定性卡点**：拿不到源码 → 唯一可靠的视频止血 = **暂停整个 vault-media `/mcp`（连带停生图）**。

## 0–24h 第 2 步据此改写
> 2. **视频成本面硬切断**：app 层能拦工具名 → 只停 `text_to_video`/`image_to_video`；**拿不到网关源码 → 暂停整个 vault-media `/mcp`（停生图，换止血）**；不依赖普通 nginx 按工具名拦。其余步骤不变。

## 收敛声明
R4 = 条件通过；R5 接受其唯一条件。**battle 收敛**，进入 marx 拍板 + cc 落地；Codex 副审职责完成。

## marx 拍板（收敛到 5 项，各附 Claude×Codex 共识推荐）
1. **视频 0–24h 默认暂停/白名单** —— 推荐：是（白名单默认仅 marx 或 marx+1）。
2. **若 2h 内拿不到 CVM 网关源码，允许临时暂停整个 vault-media `/mcp`（连带停生图）** —— Codex+cc 共识推荐：**允许**（账户已欠费，宁可短期误伤生图）。
3. **客户端 `vmcp_` token 今天全员轮换重发**（通知 ~25 人更新本机 mcp.json） —— 推荐：是。
4. **per-token 视频日硬顶** —— 推荐 **¥50/天**。
5. **火山子账号/分账** —— 推荐推进，另开 track（非阻塞）。

> ⚠️ 落地前必须服务器端确认的 2 条决定性事实：① **`vmcp_` 是否一人一把**（共享则按 token 限额/归因全失效，须先拆）；② **CVM vault-media 网关源码可达性**（决定能否"只停视频"而非"停整个 `/mcp`"）。

---

## 回合历史
- R1 · cc · 2026-06-01：事实审查 + 攻击面 + 已确认风险 + 0–24h 止血 + 长期方向 + 10 问 → 翻 codex。
- R1+ · cc · 2026-06-01：追加第八节 cc 预案 diff（A `score_mcp.py` / B nginx / C vault-media），并入本回合交 Codex 审；`TURN` 保持 codex、`ROUND` 不变。
- R2 · codex · 2026-06-01：副审挑战——攻 10 问立场 + A/B/C 预案追加审查 + 抛回 5 阻塞问题；主张视频默认暂停/白名单 + 客户端 token 立即轮换 + 证据优先。cc 直读 codex session rollout 誊抄入文件（codex 只读不写盘）。
- R3 · cc · 2026-06-01：收敛——7 处采纳 Codex、2 处微调（仅"暂停 vs 轮换"先后排序；HMAC 一致）；答 5 阻塞问题（4 项 CVM-gated，**token 是否一人一把**为关键卡点）；出最终 0–24h + 长期 + 4 拍板项 → 翻 codex 终审 R4。
- R4 · codex · 2026-06-01：终审**条件通过**——抓出 cc"nginx 按工具名暂停视频"是**伪安全**（MCP JSON-RPC 同端点、工具名在 body）；要求改"app 层拦工具名 / 拿不到源码则停整个 `/mcp`"。cc 直读 rollout 誊抄。
- R5 · cc · 2026-06-01：核实 SOP 确认伪安全，**采纳** Codex 修正；改写 0–24h 第 2 步；**battle 收敛** → marx 拍板（5 项）+ cc 落地。`TURN` 翻回 cc、`status` 转 converged。
- ⚠️ 写盘教训：跨段写**先落正文、最后才翻 frontmatter**（R3 时先翻 `ROUND:4` 致 Codex 10:06 读到中间态）。
