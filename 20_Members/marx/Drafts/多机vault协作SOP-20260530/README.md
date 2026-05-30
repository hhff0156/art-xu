---
type: draft-sop
title: 多机 vault git 协作 SOP
status: draft-v0.1
created: 2026-05-30
author: marx (Claudian 起草)
source_conv: conv-e08c9d49-a3fd-4223-a46d-94067c9a75e0
target_scope: team
review_required:
  - "§3 canon-guard hook 拦截路径是否覆盖完整、CLAUDE.md §0 是否需要呼应"
  - "§2 Obsidian Git 参数是否合理 (尤其 auto-pull 间隔)"
  - "§5 onboarding 步骤是否会卡新人"
  - "决定本 SOP 是推 PR 进 3-资源 / 还是留在 marx Drafts"
---

# 多机 vault git 协作 SOP · v0.1 草稿

## 0. 适用场景

`comfyui-mcp` 落地后(见 conv-e08c9d49,详细架构在 [[20_Members/marx/Drafts/comfyui-mcp-mvp/]] ),5+1 本地 AI 集群中 **CORE 3090** 和 **M1-M4 艺术家工位**都将 clone 一份完整 vault。本 SOP 规定多机协作纪律、冲突处理、canon 守门 hook、新人 onboarding。

**不适用**:
- M5 夜间 render farm(纯算力,不装 vault)
- 仅跑 ComfyUI 不碰 Claudian/vault 的艺术家(给他们装个 ComfyUI 客户端就行,跟本 SOP 无关)
- marx 个人 mac(本 SOP 默认 marx 已经是熟练用户,主要面向团队其他成员)

## 1. 三条总原则

| # | 规则 | 来源 |
|---|---|---|
| L1 | 每个艺术家有且只有一份 `20_Members/{自己}/` 自由区,所有个人产出落在里面 | [[CLAUDE.md]] §0 |
| L2 | 写团队区(`10_Submissions/{当前用户}/` / `2-领域 Areas/{IP}-IP/`)必须 **Drafts → review → Move** 三步走 | [[CLAUDE.md]] §0 + §2.2 |
| L3 | `canon` / `超canon` / `_canon-*` / `task/lessons/` / `方法论银行/` **默认禁止 AI 写,靠 pre-commit hook 物理拦截**(本 SOP §3) | [[CLAUDE.md]] §0 |

L1/L2 已经在 CLAUDE.md 里;**本 SOP 的真实新增物 = L3 的物理拦截**(把"靠纪律"升级成"靠脚本")。

## 2. Obsidian Git 团队统一配置

每台艺术家工位的 **Obsidian Git** 插件设置:

| 选项 | 推荐值 | 理由 |
|---|---|---|
| Vault backup interval (auto-commit) | **30 min** | 与 CLAUDE.md §治理 commit 段假设一致 |
| Auto pull interval | **10 min** | 比 commit 短,优先吃别人改动,减少撞车 |
| Pull on startup | ✅ | 开 Obsidian 第一件事 pull |
| Push on backup | ✅ | commit 后立刻推 |
| Pull before push | ✅ | 减少 non-fast-forward |
| Commit message template | `vault: auto-sync by {hostname}` | log 里能看到来源 |
| Disable on this device | 仅 M5 / CORE | 见下 |

**例外配置**:
- **CORE 3090**:关掉 auto-push(它做运维/训练,改动多是临时实验,不应自动推到所有人那)。需要分享的产物手动 commit + push。
- **M5 render farm**:不装 vault,不需要 Obsidian Git。

## 3. canon 守门 hook(本 SOP 核心)

### 3.1 设计目标

拦截以下路径段的 staged 改动(commit 直接 fail):

| 触发段 | 含义 |
|---|---|
| `/canon/` | 模式 A canon(`{IP}/canon/`) |
| `/超canon/` | 模式 B / Mnemosyne canon |
| 以 `_canon-` 开头 | `_canon-XX特定` 子模式 canon |
| `/task/lessons/` | 项目级 lesson 库(IP owner 手动操作) |
| `/方法论银行/` | 跨故事核心资产 |

**显式覆盖**:`CANON_WRITE_OK=1 git commit ...` 通过——给 IP owner 在自己有意识的时候用。

**为什么要 hook 而不是只靠 CLAUDE.md 写自然语言**:
- AI(Claudian/Copilot)会"读 CLAUDE.md 但漏看一条";hook 是确定性的
- 5 个艺术家中难免有人手抖把文件拖到 canon 目录;hook 拦下
- 新人 onboarding 第一天就装上,不留时间窗

### 3.2 hook 实现

完整脚本见同目录 [[canon-guard-pre-commit.py]],核心逻辑:

```python
def is_blocked(path: str) -> str | None:
    parts = PurePosixPath(path).parts
    for i, seg in enumerate(parts):
        if seg in {"canon", "超canon"}:                return f"canon segment '{seg}'"
        if seg.startswith("_canon-"):                  return f"sub-canon '{seg}'"
        if seg == "方法论银行":                         return "protected '方法论银行'"
        if seg == "task" and i + 1 < len(parts) \
           and parts[i + 1] == "lessons":              return "protected 'task/lessons'"
    return None
```

跨平台 Python 3 标准库(per [[CLAUDE.md]] §5.x),无依赖,mac/Windows/Linux 通跑。

### 3.3 测试用例(必须全绿才能合入团队 .githooks/)

| 改动路径 | 期望 |
|---|---|
| `20_Members/marx/Drafts/x.md` | ✅ pass |
| `2-领域 Areas/IDB-IP/canon/角色.md` | ❌ block: canon segment |
| `1-项目 Projects/Mnemosyne-银河遗纪/超canon/世界观.md` | ❌ block: 超canon |
| `1-项目 Projects/IDB/_canon-科幻特定/y.md` | ❌ block: sub-canon |
| `1-项目 Projects/IDB/task/lessons/L-001.md` | ❌ block: task/lessons |
| `2-领域 Areas/IDB-IP/方法论银行/写作大师.md` | ❌ block: 方法论银行 |
| 任何 canon 改动 + `CANON_WRITE_OK=1` | ✅ pass (bypass) |
| 删除 `canon/foo.md` | ❌ block(也是危险操作) |

(对应自动化测试 `.scripts/test-canon-guard.py` 待写,见 §6 TODO。)

### 3.4 安装

**艺术家本地一行装**(待 §6 TODO 的 `install-hooks.py` 写出来后):

```bash
python3 .scripts/install-hooks.py
```

**手动装**(无 install 脚本时):

```bash
# vault 根目录
cp 20_Members/marx/Drafts/多机vault协作SOP-20260530/canon-guard-pre-commit.py .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

> ⚠️ hook 文件落到团队共享 `.githooks/` 是**治理类改动**,本草稿阶段先在 marx Drafts 区。marx review 通过后开 PR 推 `.githooks/`,且需在 `CLAUDE.md` §2.1 加一句"团队已部署 canon-guard pre-commit hook"。

## 4. 冲突最小化 + 故障 playbook

### 4.1 per-user 拆分(CLAUDE.md 已经管住的)

| 文件类型 | 写到哪 | 来源 |
|---|---|---|
| 图片 URL 登记 | `20_Members/{自己}/attachments/图片URL.md` | CLAUDE.md §媒体工作流 |
| 视频 URL 登记 | `20_Members/{自己}/attachments/视频URL.md` | 同上 |
| 草稿 | `20_Members/{自己}/Drafts/` | CLAUDE.md §0 |
| 个人 memory | `20_Members/{自己}/Memory/` | CLAUDE.md §0 |
| 个人 lessons(未推团队) | `20_Members/{自己}/Lessons/`(不进 git,见 README) | marx 现有约定 |

**艺术家只要遵守 CLAUDE.md 现有写权限规则,自动不撞车**——本 SOP 不引入新拆分。

### 4.2 真正会撞的共享文件 + 改动协议

| 文件 | 协议 |
|---|---|
| `CLAUDE.md` | 治理类,**PR + GOVERNANCE_PUSH_OK=1**,绝不 auto-commit |
| `00_Team/团队联系人.md` | 单一维护者(目前 marx),其他人提改动经 marx |
| 各 IP 项目根 README | 项目 owner 改,其他人 PR |
| `_templates/` | 治理类,PR |
| `.claude/skills/` 共享 skill | 治理类,PR (per CLAUDE.md §2.1) |

### 4.3 撞车了怎么办

#### 场景 A:Obsidian Git auto-pull 失败 / merge conflict

1. Obsidian Git 状态栏变红 + 弹窗。**不要点 "force" 按钮**。
2. Obsidian Git settings → 临时关掉 auto-commit + auto-push 两个 toggle。
3. 终端 `cd "Obsidian Vault" && git status` 看冲突文件。
4. 冲突文件如果是自己改的 → 手动编辑解决 → `git add` → `git commit`。
5. 冲突文件如果是别人的 `20_Members/` 区 → 你不该在那边有改动,先 `git checkout --theirs <file>` 撤掉自己乱改。
6. 重开 auto-commit + auto-push,确认状态栏绿。

#### 场景 B:auto-push 一直 non-fast-forward

通常是别人推过你没拉到。终端 `git pull --rebase`,无冲突就 `git push`,有冲突按场景 A。

#### 场景 C:不小心提交了 canon 改动(hook 失灵 / 被 bypass 了)

1. **commit 已发生但没 push**:`git reset --soft HEAD~1` → `git restore --staged <canon 文件>` → 改回去再 commit。
2. **已 push**:**别 force push**(CLAUDE.md §治理段禁)。在 IM 通报 marx,等 IP owner 决定 revert 还是接受。

### 4.4 频次纪律

- **每天早晨开机**:Obsidian 起来等 auto-pull 跑完(看状态栏)再写
- **下班关机**:确认 Obsidian Git 已 push 最新 commit
- **>1h 不动 vault**:回来先手动 pull,避免大冲突
- **改 IP 项目区 / 团队区前**:`git pull` + `git log -5 -- <目标文件夹>` 确认没人在动同片区域

## 5. 新人 onboarding 速成(45 分钟)

新艺术家从零到第一张本地生图。

### Step 0 — 申请(marx 操作,5 分钟)

- [ ] 给 ta 起一个简短英文 username(后面 vault 路径用,小写)
- [ ] GitHub org `swgn100k` 加 ta 进 vault repo,write 权限
- [ ] 分一份 apiyi 子 key + 一个 `vmcp_xxx` token
- [ ] **marx 手动**在 `00_Team/团队联系人.md` 加一行(00_Team 是默认禁止 AI 写区,必须人工)

### Step 1 — 装 Claude Code + git(艺术家自己,10 分钟)

```bash
# mac
brew install claude-code git python@3

# windows: 装 Git for Windows、Python 3、Claude Code CLI(参考官方文档)
```

### Step 2 — clone vault(5 分钟)

```bash
cd ~/Documents
git clone git@github.com:swgn100k/<vault-repo>.git "Obsidian Vault"
cd "Obsidian Vault"
```

### Step 3 — 装 canon-guard hook(2 分钟)

```bash
python .scripts/install-hooks.py
```

(install-hooks.py 待 §6 TODO,本阶段手动 cp 见 §3.4。)

### Step 4 — 起自己的 20_Members 自由区(10 分钟)

跑 init 脚本(待 §6 TODO):

```bash
python .scripts/init-member.py --name {username}
```

自动创建:

```
20_Members/{username}/
├── README.md        # 从 _templates/member-readme.md 抄
├── Memory/
│   └── README.md
├── Drafts/
└── attachments/
    ├── 图片URL.md   # 空表头
    └── 视频URL.md   # 空表头
```

> 本步骤是**写自由区**,所以 init-member.py 不需要 canon hook bypass。

### Step 5 — 装 Obsidian + 插件(10 分钟)

1. 装 Obsidian 桌面客户端,打开 vault 文件夹
2. Settings → Community plugins → 装:
   - **Obsidian Git**(参数按本 SOP §2)
   - **Claudian**(团队自研,从内部分发渠道装)
3. `.claude/mcp.json` 从 `.claude/mcp.json.template` 复制,填自己的 `vmcp_xxx` token

### Step 6 — 第一次生图(3 分钟)

Obsidian 起一个临时笔记,跟 Claudian 说:

> "用 GPT-image-2 出一张测试图:海上日落,赛博朋克"

检查 ✅:
- 图片返回 COS URL
- 内联渲染 OK
- append 进自己的 `20_Members/{username}/attachments/图片URL.md`
- 30 min 内 Obsidian Git auto-commit + push 把这条记录推上去

跑通这步 = onboarding 完成。

## 6. TODO(本 SOP 落地待办)

- [ ] marx review 本 README
- [ ] marx 跑一遍 `canon-guard-pre-commit.py` 的 §3.3 测试用例(可以手动构造 staging 跑)
- [ ] 写 `.scripts/install-hooks.py`(用 pathlib 跨平台 copy hook + chmod)
- [ ] 写 `.scripts/init-member.py`(起 `20_Members/{name}/` 三件套 + 表头模板)
- [ ] 写 `.scripts/test-canon-guard.py`(自动跑 §3.3 测试用例,CI 用)
- [ ] `.claude/mcp.json.template` 在团队共享区落定(目前各人 mcp.json 是私有的,模板要去敏感字段)
- [ ] `_templates/member-readme.md`(从 marx 自己的 README 抽通用骨架,治理 PR)
- [ ] 决定:`canon-guard-pre-commit.py` 放哪——`.githooks/` 标准 + 让 `core.hooksPath` 指过去,还是 install 脚本 copy 到 `.git/hooks/`(治理 PR 时定)
- [ ] CLAUDE.md §0 / §2.1 是否要加一句"团队部署了 canon-guard pre-commit hook,bypass 走 CANON_WRITE_OK=1"——marx 决定
- [ ] PoC:虚拟开一个 fake 艺术家(`20_Members/test-user/`),从 Step 0 跑到 Step 6,确认 SOP 没漏点

## 7. 不属于本 SOP 的相邻提案

以下都是讨论中被提到、但本 SOP **不**覆盖、需要单独提案的:

- **Tailscale / Cloudflare Tunnel 跨地点 vault 同步**(conv-e08c9d49 §三 阶段 B/C):远程协作期再做
- **`.claude/skills/` 多机分发的 git 同步策略**:目前 skills 跟 vault 同 repo,自动同步;若未来抽出成独立 repo,需另开 SOP
- **Hermes/OpenClaw 多机不重复推 IM 的 leader election**:本 SOP §1 强调"hermes/openclaw 留 marx 一人",但如果未来想给其他成员开,需要锁机制
- **vault 体积治理**(LFS 大附件、定期 prune):目前 vault 几 GB 量级,暂不急

## 8. 版本

| 版本 | 日期 | 改了什么 |
|---|---|---|
| v0.1-draft | 2026-05-30 | Claudian 在 conv-e08c9d49 后续讨论中起草初稿 |
