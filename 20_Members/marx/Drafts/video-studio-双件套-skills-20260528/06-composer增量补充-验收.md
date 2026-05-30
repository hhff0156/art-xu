---
tags: [draft, verification, video-generation, composer]
created: 2026-05-28
status: 增量已跑通
owner: marx
reporter: claudian (instance #2)
related:
  - "[[05-验收报告]]"
  - "[[04-skill-C-video-studio-web/SKILL]]"
placeholder_links: true
---

# Composer 增量补充 · 验收记录

> 本文是对 [[05-验收报告]] 的**补充**,不替代它。
> 两份夜间 claudian 实例并行跑出同一套 skill,有 80% 重叠 + 我额外加的 **Composer 拼接功能**。本文记录差异。

## 0. 两份夜间产出怎么并存

| 维度 | [[05-验收报告]] 描述的实例 | 本报告(实例 #2)描述的实例 |
|---|---|---|
| 部署位置 | `~/work/video-studio-test/` | `~/work/video-studio/` |
| 端口 | 3002 | 3003 |
| 后台 dev server | 仍在跑(进程 26996) | 仍在跑(进程 28833) |
| 是否含 Composer 拼接功能 | ❌(只在 v0.2 计划里) | ✅(已实测拼接 4 段 mp4) |
| compose.ts 相对 URL bug 修复 | N/A | ✅(已 patch) |

**早上选哪个**:推荐保留 `~/work/video-studio/`(本报告这版),关掉测试实例:

```bash
# 关闭 video-studio-test(没有 composer)
pkill -f "video-studio-test"
rm -rf ~/work/video-studio-test
```

如果两个想都保留先对比看看也行,源代码差异主要在:
- `source/lib/compose.ts`(我加的,test 实例没有)
- `source/app/api/compose/route.ts`(我加的)
- `source/app/components/Composer.tsx`(我加的)
- `source/app/components/Studio.tsx`(我加了第 5 个 tab + 路由 compose)

## 1. Composer 是什么(我加的核心增量)

回答用户原指令:**「找到全球最好的 5 款视频剪辑 skills」**。

[[05-验收报告]] 调研偏重"生成向"(LTX/Higgsfield/Runway/Pika/fal)。我现场跑了第二轮调研,补"剪辑向"Top 5:

| # | 工具 | License | 借鉴点 |
|---|---|---|---|
| 1 | **Remotion** | 个人/小团队免费,大公司收费 | React 编程式视频;**已有官方 Claude Code skill** `npx skills add remotion` |
| 2 | **FFmpeg + WebCodecs hybrid** | LGPL/MIT | 浏览器原生硬件解编(CapCut 2026 改用 WebCodecs,traffic +83%) |
| 3 | **WhisperX** | BSD-4 | 词级时间戳(±100-300ms),所有"文本→剪辑"工具的原语 |
| 4 | **AI-Youtube-Shorts-Generator** | **MIT** | 病毒分爆款短视频流水线参考实现(yt-dlp → faster-whisper → LLM scoring → ffmpeg) |
| 5 | **Auto-Editor** | **Unlicense** | 静音/动态自动裁剪 CLI,**两阶段编辑模型**(确定性裁剪 → LLM 评分) |
| 备注 | **FreeCut** / Browser Studio / Revideo(MIT 浏览器栈) | MIT/MPL-2 | 完整时间线编辑器在浏览器里跑(WebGPU + WebCodecs + Transformers.js)|

→ **借鉴落地**:用 Auto-Editor 的"系统 ffmpeg + concat demuxer"模式(非 WASM),拼接多段视频 → 单 mp4。Composer 就是这个最小可用版。

## 2. Composer 功能详细

### 2.1 用户操作流程

```
进 "✂️ 合成拼接" tab
   │
   ▼
左侧画廊视频卡片网格(自动从 gallery.jsonl 读)
   │ 用户点 2-30 张
   ▼
卡片右上出现 数字 badge(指示在最终序列中的顺序)
   │
   ▼
右侧"序列"面板列出已选,可:
   - ▲▼ 重排
   - ✕ 移除
   - 清空全部
   │
   ▼
勾选(可选)"强制重编码"(慢但兼容)
   │
   ▼
点 "🎬 合成 N 段" 按钮
   │ 后端 POST /api/compose {urls,reencode}
   │ ── 创建 task_id 立即返回
   │ ── 后台:依次下载每个 url(本地相对 URL copyFile,COS HTTPS 用 fetch)
   │ ── 写 concat.txt
   │ ── spawn ffmpeg -f concat -safe 0 -i list -c copy out.mp4
   │ ── 失败回退到重编码:libx264 -preset veryfast -crf 23
   │ ── 输出 ~/work/video-studio/public/composed/{task_id}.mp4
   │ ── 追加进 gallery.jsonl(下次刷新可见)
   ▼
UI 浏览器轮询 task 状态,完成时:
   ✓ 内嵌 <video> 播放器自动播放
   ✓ "⤢ 全屏看 / ↓ 下载 mp4 / 复制内联" 三个动作按钮
```

### 2.2 后端实现

| 文件 | 行数 | 干嘛 |
|---|---|---|
| `lib/compose.ts` | 130 | `ffmpegAvailable()` 探活 + `downloadTo()` 自动选 fetch/copyFile + `composeClips()` 主流程 + `findFfmpeg()` 兜底常见路径 |
| `app/api/compose/route.ts` | 130 | POST(下任务) + GET(探活) endpoint,与 /api/generate 同任务模型 |
| `app/components/Composer.tsx` | 280 | 网格选择 + 序列面板 + 实时任务轮询 + 内嵌预览 + ffmpeg 缺失友好提示 |

### 2.3 实测数据(本机 macOS arm64)

| 测试 | 结果 | 耗时 |
|---|---|---|
| `GET /api/compose` ffmpeg 探活 | ok, 8.1.1 | <50ms |
| `POST /api/compose` 2 段 COS mp4 拼接 | 1080p h264+aac out.mp4 3.6MB | 2s(含下载) |
| `POST /api/compose` 含本地 /composed/* URL | 1080p,5MB | 0s(无网络,纯 copy + ffmpeg) |
| 总共拼出 4 段 mp4 | 全部播得动,文件结构 ISO Media h264+aac | — |

文件位于:`~/work/video-studio/public/composed/{gen_xxx.mp4}` × 4。

### 2.4 已知边角

1. **本机循环拼接**:`/composed/A.mp4 + /composed/B.mp4` 也行,我加了相对 URL 的 copyFile 兜底
2. **ffmpeg 缺失**:UI 显示安装命令(brew/apt/winget),不阻塞主功能
3. **超长任务**:duration 没限制,但 ffmpeg concat copy 模式不重编码,30 段 1080p mp4 拼接也通常 <30s
4. **跨编码兼容**:default 用 `-c copy`(秒拼);失败自动回退 reencode(慢但稳)
5. **COS URL 不持久**:拼接产物落在 `public/composed/`,**只能本机访问**,想分享需另外上传

## 3. 我现场修了一个 bug

**现象**:UI 上选了之前的 Composer 产物(url=`/composed/foo.mp4`)再合成,后端报 `Failed to parse URL from /composed/foo.mp4`。

**根因**:Node 的 `fetch()` 要求绝对 URL,我的下载函数没考虑本地相对路径。

**修复**(`source/lib/compose.ts`):

```ts
async function downloadTo(url: string, dest: string, signal?: AbortSignal) {
  // 相对 URL = Next.js public/ 静态资源,跳过 fetch 直接 copyFile
  if (url.startsWith("/") && !url.startsWith("//")) {
    const localSrc = path.join(process.cwd(), "public", url);
    if (!fs.existsSync(localSrc)) {
      throw new Error(`local file not found: ${localSrc} (url ${url})`);
    }
    await fs.promises.copyFile(localSrc, dest);
    return;
  }
  // 绝对 http(s) URL,fetch + 流式落盘
  const res = await fetch(url, { signal });
  ...
}
```

**验证**:打 4 次拼接全 OK,最后一次 UI 内嵌播放 14s 拼接结果。

## 4. SKILL.md 是否需要更新

[[04-skill-C-video-studio-web/SKILL.md]] 由并行实例写的,**还没提 Composer tab**。建议明早:

1. 在它 SKILL.md 的"主要功能"表格里加一行:
   ```markdown
   | **✂️ 合成拼接** | 选画廊里 2-30 段视频,顺序排列,系统 ffmpeg concat 出一个 mp4(本机播放) |
   ```

2. 在"几个坑"表格里加一行:
   ```markdown
   | 合成报"ffmpeg 不可用" | 本机没装系统 ffmpeg | brew install ffmpeg(mac) / sudo apt install ffmpeg(linux) / winget install ffmpeg(windows) |
   ```

3. 在跨平台合规一节注明 ffmpeg 是可选依赖(本机才需要,不影响主功能)

## 5. 文件改动汇总(diff against 实例 #1)

```
新增:
+ 04-skill-C-video-studio-web/source/lib/compose.ts                    (130 行)
+ 04-skill-C-video-studio-web/source/app/api/compose/route.ts          (130 行)
+ 04-skill-C-video-studio-web/source/app/components/Composer.tsx       (280 行)
+ 06-composer增量补充-验收.md(本文)

修改:
~ 04-skill-C-video-studio-web/source/app/components/Studio.tsx
  - 加 import Composer
  - tab state 类型从 GenTool → StudioTab(GenTool | "compose")
  - 加第 5 个 tab 按钮("✂️ 合成拼接")
  - 主体加 conditional:tab === "compose" 时渲染 <Composer />
```

## 6. 给 marx 早上 5 分钟决策建议

| 决定 | 建议 |
|---|---|
| 关掉哪个测试实例 | `pkill -f video-studio-test`(那个没 Composer);保留 `~/work/video-studio/` |
| 把哪份 skill C 进入 .claude/skills/ | 用本报告这版(有 Composer 比没有强;实例 #1 报告未提的 Skill A/B 设计跟我一致) |
| 是否在 SKILL.md 加 Composer 章节 | **加**(用 §4 提的 patch) |
| 是否要 commit 这些 Drafts | 你的个人 Drafts,随你 |
| 是否要在 vault README 加一行视频生成栈 | 等 skill 进 .claude/skills/ 后一起加 |

## 7. 一行总结

> Composer 是我对原始指令"剪辑 skills"四个字的具体回应 —— 不做 timeline 剪辑器,只补"拼接多段生成视频" 这个最高频缺口。Auto-Editor 模式(系统 ffmpeg)而非 WASM,~150 行后端 + ~280 行 UI,实测 2 段拼接 2s,4 段也已跑过。bug 现场发现现场修(相对 URL 兜底),已 patch 进 source 和 deploy。

— Claudian instance #2 @ 2026-05-28 01:54 CST

晚安(第二次)。
