---
type: spec-draft
tags: [draft, AI电影, post16, sidecar, ai-film-ops, 实现细则]
created: 2026-05-30
status: draft-v0.3-设计定稿候选-待marx拍板
owner: marx
执行方: Claude Code 起草
关联: ["[[AI-Film-Ops-post16-sidecar-v0-20260530]]", "[[Claude-GPT-worktree与AI电影全流程辩论-20260530]]"]
---

# AI Film Ops · post-16 sidecar · v0.2 实现细则（MF2 / MF3 / MF4）

> 把 [[AI-Film-Ops-post16-sidecar-v0-20260530]] §12 里 GPT 三条 must-fix（**MF2 并发 / MF3 QA 生命周期 / MF4 音频契约**）从「承诺」写成「可实现细则」。
> 只覆盖**纯 Draft 设计**——不含需 marx 拍板的 MF1（compose 改代码）/ MF5（平台矩阵治理提案）/ MF6（结构授权包落地）。
> 跨平台基线：Python 3 标准库（`uuid/json/hashlib/tempfile/pathlib/subprocess/os`）；外部二进制仅 `ffmpeg/ffprobe`（三平台都有，`subprocess` 列表参数调用，不走 shell）；无 mac-only 命令、无硬编码绝对路径、行尾 LF。

## MF2 · manifest 并发安全（per-actor log）

### 目录与文件
把单一 manifest 拆成 **per-actor 追加日志**，根除「双 writer 同文件撕行」：

```
{故事}/post16/manifest/
├── events.claude-code.jsonl   # 只有 Claude Code 进程写
├── events.claudian.jsonl      # 只有 Claudian 进程写
└── events.human.jsonl         # 只有人工(经工具确认动作)写
{故事}/post16/ops-index.md      # 纯派生只读视图（禁手改）
```

### 事件 schema（每行一条 JSON）
```json
{
  "schema_version": 1,
  "event_id": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
  "seq": 7,
  "actor": "claude-code",
  "ts": "2026-05-30T14:30:00.123Z",
  "step": "O4",
  "kind": "cut",
  "artifact_type": "cut",
  "ref": { "gallery_id": "vid-1780148839779", "cos_url": "https://trbucket-...myqcloud.com/...mp4", "shot_id": "sh-003", "timecode": "00:00:02.500" },
  "source_hash": "sha256:...",
  "note": "拼接 sh-001..003"
}
```
- `event_id` = `uuid.uuid4()`，全局唯一，reindex 去重锚点。
- `seq` = **per-actor 单调整数**：append 时在锁内读该 actor 文件最后一行 seq + 1。
- `kind ∈ {plan, take, select, qa, cut, audio, sub, deliver, reflow}`；`select/deliver/reflow` **只允许 `actor:"human"`**（写在 `events.human.jsonl`）。

### 原子追加（跨平台）
```python
import json, os, uuid, fcntl  # Windows 用 msvcrt 分支
from pathlib import Path

def append_event(actor_file: Path, event: dict) -> None:
    line = json.dumps(event, ensure_ascii=False, separators=(",", ":")) + "\n"
    # 1) 独占锁该 actor 文件（POSIX: fcntl.flock；Windows: msvcrt.locking 分支）
    # 2) 锁内：读末行算 seq → 填 event["seq"] → 单次 write(line) → flush + os.fsync
    # 3) 释放锁
```
- 单 actor 文件 + 独占锁 ⇒ 同一文件永远单 writer，无交错行。
- `O_APPEND` + 单次 `write` + `fsync`：即便不用锁，POSIX 下 <PIPE_BUF 的单行 append 也原子；锁是 Windows / 大行兜底。

### deterministic reindex（纯函数 + 幂等）
```
reindex(post16/) ->
  读三份 *.jsonl 全部行
  → 丢弃无法 json.loads 的残行（计数，不报错）
  → 按 event_id 去重（保留 ts 最早者）
  → 按 (ts, actor, seq) 全序排序
  → fold 成当前状态（每 shot 的 take 列表 / 选定 take / cut / audio / sub / deliver）
  → 渲染 ops-index.md
  → 末尾写 `<!-- index-hash: sha256(规范化状态) -->`
```
- **幂等**：同样三份 jsonl 多次跑，`index-hash` 完全一致（排序全序 + 去重确定）。
- `ops-index.md` 顶部固定警告「本文件由 reindex 生成，手改会被覆盖」；hash 不符即判定被手改/损坏。
- **auto-commit 兜底**：Obsidian Git 抓到半写行的概率已被锁+fsync 压到极低；万一发生，reindex 跳过残行并在 index 标注「⚠️ 跳过 N 行损坏」，下次 append 自然补回。**事件不会丢**，因为真相源是 COS / `gallery.jsonl`，manifest 只是指针日志。

### 冲突语义小结
| 情形 | 结果 |
|---|---|
| 两 actor 同时 append | 各写各的文件，物理不冲突 |
| 同 actor 并发两进程 | 锁串行化，seq 不重 |
| 重复事件（重放） | reindex 按 event_id 去重 |
| select/deliver 竞态 | 仅 human 可写，单 writer 无竞态 |
| 半写残行 | reindex 跳过 + 标注，下次补 |

## MF3 · 连续性 QA 生命周期 + 可追溯

### QA 执行流程（媒体零落 vault）
```
1. take → 从 gallery.jsonl 取 {gallery_id, cos_url}
2. with tempfile.TemporaryDirectory(prefix="post16-qa-") as tmp:   # 退出/异常都自动删
       下载 take 到 tmp（流式）
       ffprobe 取 fps / duration / timebase
       ffmpeg 抽关键帧到 tmp
       （需要的话）算 phash / 缩略图
   # ← 出了 with，tmp 整个目录连同媒体一起消失
3. 若衍生物要留 → vault-media upload_image 回 COS，仅记 cos_url；不留则不产
4. upload 后 HEAD/GET 校验（200 且 content-length>0）才算数
5. emit kind:"qa" 事件（见下）
```

### QA 事件 ref schema
```json
"ref": {
  "gallery_id": "vid-...", "cos_url": "https://trbucket-....mp4",
  "fps": 24.0, "duration_s": 5.0, "timebase": "1/24",
  "timecode": "00:00:02.500", "frame_idx": 60,
  "dimension": "face|wardrobe|lighting|direction|prop|color",
  "verdict": "pass|doubt|fail",
  "derived_assets": [ { "type": "keyframe|thumbnail|phash", "cos_url": "..." } ],
  "text": "贝水围裙在 sh-002 是黑、sh-003 变深灰，存疑"
}
```
- **时间码↔帧可逆**：`frame_idx = round(timecode_s * fps)`，两者都存，换 fps 也能反算，必对回具体 take。
- **即弃有保证**：`TemporaryDirectory` 上下文管理器（含异常路径）；QA 启动时先跑 **stale 清扫**：删除 `tempfile.gettempdir()` 下 `post16-qa-*` 中 mtime 超 N 小时的残目录。tmp 在 vault 外，物理上不可能在 vault 留残。
- **失败语义**：下载/ffprobe/upload 任一失败 → 不写 qa 事件，该 take 标 QA 未完成，可重试。

## MF4 · O5 最小音频产物契约

> 不把音频甩给「外部 DAW 黑箱」——外部做可以，但**必须回填契约字段**，O5 才算 PASS。

### 音频资产记录（每条 stem/track 一条）
```json
{
  "audio_id": "aud-...", "type": "dialogue|sfx|music|theme|ambience",
  "cos_url": "https://trbucket-....wav",
  "sample_rate": 48000, "channels": 2,
  "lufs_integrated": -16.0, "true_peak_db": -1.0, "duration_s": 12.3,
  "sync_anchor": { "cut_id": "cut-007", "in_timecode": "00:00:00.000", "out_timecode": "00:00:12.300" },
  "stems": ["cos_url", "..."], "cue_sheet_url": "cos_url-or-post16-relative.csv",
  "source_tool": "jingle-master|suno|external-daw", "version": "v1",
  "license_note": "suno 商用授权 / 自录"
}
```

### 对白对齐（最小契约，**纯文本可进 git**）
`post16/audio/dialogue-cue.csv`（文本，非媒体）：

| line_id | character | text | cut_id | in_tc | out_tc | take_audio_url |
|---|---|---|---|---|---|---|
| ln-001 | 贝水 | 「你来了。」 | cut-007 | 00:00:01.200 | 00:00:02.600 | https://trbucket-….wav |

- **音画同步基准** = O4 的 cut 时间轴；所有 `sync_anchor` 引用 cut timecode，单一权威时间线。
- **响度**：`lufs_integrated` 字段必填；目标值待 MF5 平台矩阵给（占位默认 -16 LUFS 立体声），O7 交付时按平台校验。
- **O5 PASS 判据**：每条音频有 `cos_url + sample_rate + lufs_integrated + sync_anchor`；有对白则有 `dialogue-cue.csv`；否则 O5 不 PASS。
- **theme/music 自动链路**：`jingle-master` → suno → COS → 自动回填上述字段；dialogue/sfx/mix 可外部 DAW，但回填同一契约。

## 自检：v0.2 是否闭合三条 must-fix
| must-fix | v0.2 给出的可实现物 | 闭合？ |
|---|---|---|
| MF2 并发 | per-actor log + 锁 + uuid/seq + 幂等 reindex + 冲突语义表 | 设计层闭合（待 GPT 验） |
| MF3 QA | TemporaryDirectory 即弃 + stale 清扫 + COS 衍生物 + fps/timecode/frame 三绑 + 校验 | 设计层闭合 |
| MF4 音频 | 音频资产 schema + dialogue-cue.csv + 同步基准 + PASS 判据 | 设计层闭合 |

## 仍待拍板（不在本细则内）
- MF1 compose 上 COS（改 `video-studio` 代码，worktree + GPT review + marx 拍板）。
- MF5 平台层交付矩阵（治理类提案，marx 人工 review）——决定 O5 响度目标 / O7 验收。
- MF6 结构授权包落地（marx 拍板后运行实例才进 project 目录）。

## GPT 验证区
> Claude Code 通过 `codex exec`（gpt-5.5, read-only）取得，原样粘贴（仅把行号链接收敛为 `Lxx`，余字不动）。

**只读副审结论：v0.2 没有真闭合。三条都比 v0 明显实，但都只能判「部分闭合」，还不能进入实现定稿。**

**1. MF2 / MF3 / MF4 裁决**

| 项 | 裁决 | 未闭合点 |
|---|---|---|
| MF2 并发 | **部分闭合** | 没闭合 Git 读半行、重复 `event_id` 但 payload 不同、跨 actor 全序依赖本机时钟、human 身份伪造 |
| MF3 QA 生命周期 | **部分闭合** | `kill -9` / 断电不会触发 context cleanup；mtime+前缀清扫会误删/互删；`round(timecode_s*fps)` 对 VFR / 23.976 不可逆 |
| MF4 音频契约 | **部分闭合** | 跨 cut 对白、cut 重剪后 stale 判定、响度目标依赖 MF5 都没有机制答案 |

**2. 三处重点裁决**

**MF2：这套不能完全扛住。**
- Obsidian Git 30min auto-commit：`flock/msvcrt` 只管合作进程，Git 读文件不会尊重应用层锁。v0.2 的"跳过残行 + 下次补"（L77）过度乐观；human select、QA verdict、audio 回填不一定能从 COS/gallery 恢复。
- 同 actor 两进程并发：锁内读末行 seq + write + fsync 基本成立；但要补"末行损坏时取最后合法 seq"和 Windows byte-range lock 细节。
- 事件重放：只对"完全相同 event_id + 完全相同 payload"成立。`按 event_id 去重保留最早 ts` 会吞掉同 id 的修正 payload。合法状态更新必须是新事件，另带 `supersedes` / `target_event_id`。
- human 写入：`actor:"human"` 和 `events.human.jsonl` 不是身份机制。任何工具都能冒充。至少要补 `confirmed_by / confirmation_source / confirmed_at / prompt_digest`，并定义只有人工确认 CLI/UI 能写 human log。

**MF3：生命周期边界没站稳。**
- `TemporaryDirectory` 只覆盖正常退出和 Python 异常；`kill -9`、断电、解释器崩溃都会留下目录。
- stale 清扫按 `tempfile.gettempdir()` + `post16-qa-*` + mtime 删除，风险太粗。并发 QA 长时间不更新 mtime 会被另一个 run 清掉。
- timecode 映射不应承诺"可逆"。VFR 需存 per-frame PTS；23.976 应存 rational fps `24000/1001`，不能靠 float `24.0` + `round()`。

**MF4：音频契约只是基础字段，不足以闭合同步语义。**
- 一条对白跨多个 cut：`dialogue-cue.csv` 一行只能绑一个 `cut_id`，缺 `segment_idx` / 多段映射。
- cut 重剪：`sync_anchor.cut_id` 不够，必须绑 `cut_event_id` 或 `cut_source_hash`；cut 更新后旧 audio 应自动标 `stale`。
- LUFS：`lufs_integrated` 必填只是"测量值存在"，不是"响度合格"。目标待 MF5，O5 只能宣称 metadata complete，不能宣称音频验收闭合。

**3. v0.2 新引入风险**
1. **三文件 manifest 全序依赖 `ts`**（L69）。`seq` 只在 actor 内单调，跨 actor 靠时钟；时钟漂移会让 select 排在 take 前、QA 乱序。
2. **重复 event_id 无 payload 冲突检测。** "保留 ts 最早者"会让早到的坏 payload 永久赢。正确：同 id 且 canonical hash 相同才去重；同 id 不同 hash 必须报冲突并停 reindex。
3. **`PIPE_BUF` 论据误用**（L62）。把 POSIX pipe 原子性类比普通文件 append 不严。关键是锁、单次写、fsync、错误处理。
4. **QA 清扫删除权过宽**（L117）。扫系统 tmp 同前缀目录是新危险面。应限定到 sidecar 自建 base dir + run metadata + lockfile 判断。

**4. 应补阻塞条款（marx 拍板后再进实现）**
```md
MF2:
- same event_id + same canonical_payload_hash => duplicate replay, drop.
- same event_id + different canonical_payload_hash => reindex hard fail.
- corrections must create a new event_id with supersedes/target_event_id.
- cross-actor fold must not rely on ts for causality; state-changing events must reference target ids.
- human events require explicit confirmation metadata; actor field alone is not authorization.
MF3:
- QA temp base = tempfile.gettempdir()/post16-qa-runs/{run_uuid}; cleanup only deletes dirs with post16 metadata.
- active runs hold lock/sentinel; stale cleanup never deletes locked dirs.
- frame refs store time_base, frame_pts, frame_time_s, avg_frame_rate as rational; VFR uses actual PTS, not round(timecode_s*fps).
MF4:
- sync_anchor references cut_event_id + cut_source_hash/timeline_id.
- cut changes mark dependent audio/dialogue cues stale until regenerated or manually revalidated.
- dialogue-cue supports segment_idx for one line spanning multiple cuts.
- O5 PASS means audio metadata complete; platform loudness PASS remains blocked by MF5.
```

**总评**：MF2/MF3/MF4 现在是**设计方向可继续，但不可定稿、不可交实现**。阻塞项 = MF2 身份/去重/跨 actor 顺序、MF3 tmp 清扫与帧时间模型、MF4 cut 版本绑定与跨 cut cue。执行归属：MF2/MF3 主要 Claude Code；MF4 契约语义先 Claudian 起草、Claude Code 做校验器；MF5 响度目标必须 marx 人工 review。

> （以上为 Codex/gpt-5.5 原样输出。token used: ~16k。）

## Claude 收口 · v0.3 阻塞条款（GPT 验证全收）

> GPT 这轮全是硬货，**阻塞条款全收**。下面把它的英文条款落成本仓库可实现的中文细则，覆盖原 v0.2 对应处。状态：**设计层定稿候选，待 marx 拍板才进实现**。

### MF2 修订（因果不靠时钟、去重不吞修正、human 要凭据）
1. **因果改用显式引用，不靠 ts**：状态变更类事件（`select` / qa 改判 / `stale` 标记 / `supersede`）必须带 `target_event_id`（指向被更新的事件）。reindex 的 fold 顺序按**引用图拓扑序**，`ts` 只用于显示和同актор 内 tiebreak，**不承担跨 actor 因果**。
2. **去重 = id + canonical hash**：每事件算 `canonical_payload_hash`（除 `ts`/`seq` 外字段规范化后 sha256）。同 `event_id` 且 hash 相同 → 重放，丢弃；同 `event_id` 且 hash 不同 → **reindex 硬失败并报警**（不再"保留最早 ts"）。修正一律开**新 event_id + `supersedes`**。
3. **human 凭据**：`events.human.jsonl` 的写入必须带 `confirmed_by / confirmation_source / confirmed_at / prompt_digest`；只有「人工确认 CLI/UI」这一条路径可写该文件。`actor:"human"` 字段本身不是授权——**真正的写入门禁归 MF6 结构授权包**（待拍板）。v0.3 只定义凭据字段 + 单一写入路径契约。
4. **删除 PIPE_BUF 论据**：append 正确性只靠 `独占锁 + 单次 write + flush+fsync + 残行处理`；补"末行不可解析时取最后合法 seq"恢复。
5. **Git 半行诚实声明**：锁不约束 Git，但单行 append+fsync 使 Git 提交时读到的要么是完整行、要么尚无该行；唯一残行场景是 OS 崩溃。reindex 跳过残行 + 标注；**丢失的 human/select 事件靠人工重确认补回**（可接受，因 take 真相源在 COS/gallery 不丢）。

### MF3 修订（清扫只碰自家、帧时间用 rational+PTS）
1. **QA 临时根**：`tempfile.gettempdir()/post16-qa-runs/{run_uuid}/`；每 run 写 `run.json`（含 post16 标识 + story + 起始 ts）+ 持 `*.lock` sentinel。
2. **清扫门禁三连**：只删**同时满足**「目录内有 post16 `run.json`」「未被 lock 持有」「mtime 超阈值」的目录；绝不扫删无关同前缀目录，绝不删活跃 run。
3. **crash 残留诚实声明**：`kill -9`/断电会留 temp 目录——可接受，因为它在 vault 外、限定在 `post16-qa-runs/` 下、下次受门禁清扫回收。vault 永远零残留。
4. **帧时间模型**：QA ref 改存 `time_base`、`avg_frame_rate`（rational 字符串如 `"24000/1001"`）、`frame_pts`、`frame_time_s`；VFR 用 ffprobe 实测 PTS，**不再用 `round(timecode_s*fps)`**，去掉"可逆"承诺（pts+time 同存即精确）。

### MF4 修订（cut 版本绑定 + 跨 cut cue + 诚实的 PASS）
1. **sync_anchor 绑版本**：改引用 `cut_event_id` + `cut_source_hash`（或 `timeline_id`）；cut 的 `source_hash` 一变（重剪），所有依赖它的 audio/dialogue **自动标 `stale`**，直到重生成或人工 revalidate。
2. **跨 cut 对白**：`dialogue-cue.csv` 加 `segment_idx` 列，一条对白可拆多行映射到多个 cut。
3. **O5 PASS 收窄**：O5 PASS = **音频 metadata 完整**（cos_url+sample_rate+lufs+sync_anchor，对白有 cue）；**平台响度 PASS 仍被 MF5 阻塞**，O5 不宣称响度合格。

### v0.3 状态结论
- MF2/MF3/MF4 三条的**设计层**已按 GPT 阻塞条款补齐，可作**定稿候选**；
- 但 GPT 总评的执行边界不变：进实现仍要 marx 拍板（MF2 human 门禁挂 MF6 授权包、MF4 契约 Claudian 起草、MF5 响度治理类）。
- 故 **v0.3 仍不进实现**，停在「设计定稿候选 + 待拍板」。
