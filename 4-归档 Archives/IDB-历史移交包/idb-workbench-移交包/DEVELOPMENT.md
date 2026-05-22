# IDB 创作协作工作台 — 前端开发文档

> 本文档面向把 `idb-marx` 项目从 Cowork 创作环境迁移到 **VS Code + Claude Code** 进行正式前端开发的场景。
> 技术栈：**Next.js 14（App Router）+ TypeScript + Tailwind CSS**。
> 项目定位：**IDB 剧本与世界观的创作协作工作台**——同时承载剧本编辑、世界观查阅、审稿流程与多角色协作。

---

## 目录

1. [项目概览](#1-项目概览)
2. [环境搭建与 Claude Code 配置](#2-环境搭建与-claude-code-配置)
3. [项目架构与目录约定](#3-项目架构与目录约定)
4. [开发规范与 Git 工作流](#4-开发规范与-git-工作流)
5. [Claude Code 协作工作流](#5-claude-code-协作工作流)
6. [附录](#6-附录)

---

## 1. 项目概览

### 1.1 业务定位

IDB 是一个长篇连续叙事项目，原有素材以 Markdown 形式组织在 `idb-流程/` 目录下，包括：

- 世界观与设定（`idb 世界观.md`、`角色关系图.md`、`故事线（时间线）.md`）
- 故事结构（`IDB 故事核心树状图.md`、`IDB 故事鱼骨图.md`）
- 创作方法论（`工具+思维结构+方法论.md`、`作家风格大师.md`、`写作执行大师.md`）
- 审稿系统（`审稿系统/`）
- 剧本正稿（`剧本/`）

前端工作台需要把这些"散落的 Markdown"组织成一个**可检索、可编辑、可协作、可追踪状态**的 Web 应用。

### 1.2 核心模块（MVP）

| 模块 | 路由 | 主要能力 |
| --- | --- | --- |
| 仪表盘 | `/` | 项目进度、今日待办、近期产出 |
| 世界观库 | `/lore` | 设定文档浏览、全文检索、双向链接 |
| 剧本工作区 | `/scripts` | 章节列表、编辑器、版本对比 |
| 审稿中心 | `/review` | 自检表、评分、建议线、状态流转 |
| 角色与时间线 | `/timeline` | 角色关系图、时间线可视化 |
| 任务面板 | `/tasks` | 创作任务流、看板视图 |

### 1.3 角色

- **主创 / 编剧**：负责剧本撰写、审稿采纳
- **审稿人**：在审稿中心提出建议
- **协作者（含 AI 助手）**：通过 Claude Code 完成机械性任务（重命名、批量替换、生成模板等）

---

## 2. 环境搭建与 Claude Code 配置

### 2.1 基础依赖

| 工具 | 推荐版本 | 说明 |
| --- | --- | --- |
| Node.js | ≥ 20.11 LTS | 使用 `nvm` 或 `fnm` 管理多版本 |
| pnpm | ≥ 9.0 | 包管理器（**不要混用 npm / yarn**） |
| Git | ≥ 2.40 | 配合 GitHub / Gitee |
| VS Code | 最新稳定版 | 主编辑器 |
| Claude Code | 最新版 | CLI + VS Code 集成 |

安装命令（macOS）：

```bash
# Node 版本管理
brew install fnm
fnm install 20
fnm use 20

# 包管理器
corepack enable
corepack prepare pnpm@latest --activate

# Claude Code
npm install -g @anthropic-ai/claude-code
claude --version
```

### 2.2 VS Code 推荐插件

在仓库根目录创建 `.vscode/extensions.json`：

```json
{
  "recommendations": [
    "anthropic.claude-code",
    "dbaeumer.vscode-eslint",
    "esbenp.prettier-vscode",
    "bradlc.vscode-tailwindcss",
    "yoavbls.pretty-ts-errors",
    "streetsidesoftware.code-spell-checker",
    "yzhang.markdown-all-in-one",
    "eamodio.gitlens",
    "github.vscode-pull-request-github"
  ]
}
```

### 2.3 VS Code 工作区设置

`.vscode/settings.json`：

```json
{
  "editor.defaultFormatter": "esbenp.prettier-vscode",
  "editor.formatOnSave": true,
  "editor.codeActionsOnSave": {
    "source.fixAll.eslint": "explicit",
    "source.organizeImports": "explicit"
  },
  "typescript.tsdk": "node_modules/typescript/lib",
  "typescript.enablePromptUseWorkspaceTsdk": true,
  "tailwindCSS.experimental.classRegex": [
    ["cva\\(([^)]*)\\)", "[\"'`]([^\"'`]*).*?[\"'`]"],
    ["cn\\(([^)]*)\\)", "[\"'`]([^\"'`]*).*?[\"'`]"]
  ],
  "files.associations": {
    "*.md": "markdown"
  }
}
```

### 2.4 Claude Code 在 VS Code 中的接入

1. 在 VS Code 中安装官方 Claude Code 扩展（搜索 "Claude Code"，发布者 Anthropic）。
2. 在仓库根目录执行一次 `claude` 命令完成首次鉴权。
3. 仓库内会读取根目录的 `CLAUDE.md`（项目级指令）和 `.claude/` 目录下的自定义 commands / agents。
4. 推荐快捷键：在 VS Code 中按 `⌘+Esc`（macOS）或 `Ctrl+Esc`（Windows/Linux）唤起 Claude Code 面板。

### 2.5 初始化项目

```bash
# 从模板创建
pnpm create next-app@latest idb-workbench \
  --typescript --tailwind --eslint --app \
  --src-dir --import-alias "@/*"

cd idb-workbench
pnpm install

# 启动开发服务器
pnpm dev
```

### 2.6 环境变量

根目录新建 `.env.example`（提交仓库）和 `.env.local`（**不提交**）：

```bash
# .env.example
NEXT_PUBLIC_APP_NAME=IDB Workbench
NEXT_PUBLIC_APP_VERSION=0.1.0

# 后端 API（如果有）
API_BASE_URL=http://localhost:3001
API_TOKEN=

# 内容仓库根目录（指向 idb-流程/ 的绝对路径，用于内容同步脚本）
CONTENT_ROOT=/Users/<you>/Documents/idb-marx/idb-流程
```

---

## 3. 项目架构与目录约定

### 3.1 顶层目录

```
idb-workbench/
├── .claude/                  # Claude Code 项目级配置（commands、agents）
│   ├── commands/
│   └── agents/
├── .vscode/                  # VS Code 工作区配置
├── public/                   # 静态资源
├── src/
│   ├── app/                  # Next.js App Router 路由
│   │   ├── (dashboard)/      # 仪表盘路由组
│   │   ├── lore/             # 世界观
│   │   ├── scripts/          # 剧本
│   │   ├── review/           # 审稿
│   │   ├── timeline/         # 时间线
│   │   ├── tasks/            # 任务
│   │   ├── api/              # Route Handlers
│   │   ├── layout.tsx
│   │   └── page.tsx
│   ├── components/
│   │   ├── ui/               # 通用基础组件（Button、Dialog…）
│   │   ├── editor/           # 编辑器相关
│   │   ├── lore/             # 世界观模块组件
│   │   └── review/           # 审稿模块组件
│   ├── features/             # 按业务域聚合的"功能切片"
│   │   ├── scripts/
│   │   │   ├── api.ts
│   │   │   ├── hooks.ts
│   │   │   ├── types.ts
│   │   │   └── components/
│   │   └── review/
│   ├── lib/                  # 通用工具
│   │   ├── markdown.ts       # MD 解析、frontmatter
│   │   ├── content.ts        # 内容仓库读写
│   │   ├── utils.ts          # cn、formatDate 等
│   │   └── constants.ts
│   ├── hooks/                # 跨模块复用 hooks
│   ├── stores/               # 全局状态（Zustand / Jotai）
│   ├── types/                # 全局类型
│   └── styles/
│       └── globals.css
├── content/                  # 内容仓库镜像或软链
│   └── (符号链接到 idb-流程/)
├── scripts/                  # 开发脚本
│   ├── sync-content.ts       # 从 idb-流程/ 同步 MD
│   └── validate-frontmatter.ts
├── tasks/                    # Claude Code 的"活文档"工作区（纳入 git）
│   ├── todo.md               # 当前任务的可勾选计划 + Review 区
│   └── lessons.md            # 被纠错后沉淀的规则（现象→根因→规则）
├── tests/
│   ├── unit/
│   └── e2e/
├── CLAUDE.md                 # Claude Code 项目级指令
├── DEVELOPMENT.md            # 本文档
├── README.md
├── next.config.mjs
├── tailwind.config.ts
├── tsconfig.json
├── package.json
└── pnpm-lock.yaml
```

### 3.2 模块划分原则

- **`app/`** 只放路由、layout 和 page，**不放业务逻辑**。Page 组件保持 < 80 行，承担"组装"职责。
- **`features/<domain>/`** 是业务的中心。每个 feature 包含 `api`、`hooks`、`types`、`components` 四类文件。跨 feature 调用必须经过显式 export，禁止深层路径直接 import。
- **`components/ui/`** 仅放与业务无关的纯展示组件，参考 shadcn/ui 风格。
- **`lib/`** 中的函数必须是**纯函数**或**无副作用工具**。涉及 IO 的逻辑放到 `features/*/api.ts`。
- **`content/`** 通过符号链接指向 `idb-流程/`，让前端能直接读取创作素材；生产构建时由 `scripts/sync-content.ts` 拷贝快照。

### 3.3 命名规范

| 类型 | 规则 | 示例 |
| --- | --- | --- |
| 文件 | kebab-case | `script-editor.tsx` |
| 组件 | PascalCase | `ScriptEditor` |
| Hooks | camelCase + `use` 前缀 | `useScriptDraft` |
| 类型 / 接口 | PascalCase，不加 `I` 前缀 | `Script`, `ReviewItem` |
| 常量 | SCREAMING_SNAKE_CASE | `MAX_DRAFT_SIZE` |
| 路由段 | kebab-case | `/scripts/chapter-one` |

### 3.4 内容（Markdown）数据模型

每个 `.md` 文件统一使用 frontmatter 描述元数据：

```markdown
---
id: chapter-01-platform
title: 站台
type: script        # script | lore | review | task
status: draft       # draft | in-review | approved
authors: [marx]
chapter: 1
updatedAt: 2026-05-15
tags: [开端, 主线]
---

# 第一章 · 站台

正文…
```

`src/lib/content.ts` 提供统一读写接口：

```ts
export interface ContentMeta {
  id: string;
  title: string;
  type: 'script' | 'lore' | 'review' | 'task';
  status?: 'draft' | 'in-review' | 'approved';
  // …
}

export async function listContent(type: ContentMeta['type']): Promise<ContentMeta[]>;
export async function readContent(id: string): Promise<{ meta: ContentMeta; body: string }>;
export async function writeContent(id: string, meta: ContentMeta, body: string): Promise<void>;
```

### 3.5 推荐依赖

| 用途 | 选型 | 备注 |
| --- | --- | --- |
| 状态管理 | **Zustand** | 轻量，适合工作台级别复杂度 |
| 数据请求 | **TanStack Query** | 服务端状态、缓存、乐观更新 |
| 表单 | **React Hook Form + Zod** | 校验与 TS 类型一体 |
| Markdown 解析 | **remark / rehype + gray-matter** | App Router 友好 |
| 富文本编辑 | **TipTap**（基于 ProseMirror） | 剧本编辑器底座 |
| 图形 | **React Flow** | 角色关系图、鱼骨图 |
| 时间线 | **vis-timeline** 或自绘 SVG | 看实际需求 |
| 组件库 | **shadcn/ui** | 按需复制源码 |
| 测试 | **Vitest + Playwright** | 单测 + E2E |

---

## 4. 开发规范与 Git 工作流

### 4.1 TypeScript

- `tsconfig.json` 启用 `"strict": true`，禁止隐式 `any`。
- 业务类型集中在 `features/<domain>/types.ts`，跨域共享放 `src/types/`。
- 严禁使用 `as unknown as T` 强转，必须通过 Zod / 类型守卫窄化。
- 组件 props 一律显式声明 `interface`，不要内联匿名类型。

### 4.2 React / Next.js

- 默认写 **Server Component**；只有需要 hooks / 事件处理时才加 `"use client"`，并放到尽量小的叶子组件。
- 数据获取优先使用 Server Component 的 `async function` + `fetch`（带 `revalidate`），客户端用 TanStack Query。
- 路由分组（`(group)`）只用于 layout 共享，不影响 URL。
- `Image`、`Link`、`Script` 一律用 `next/*` 提供的版本。

### 4.3 Tailwind / 样式

- 不写自定义 CSS 文件，必要时通过 `@layer components` 在 `globals.css` 抽取。
- 使用 `clsx` + `tailwind-merge`（封装为 `cn()`）合并类名。
- 设计 tokens 集中放在 `tailwind.config.ts` 的 `theme.extend.colors` 与 CSS 变量里，便于深色模式。

### 4.4 代码质量工具链

`package.json` 关键脚本：

```json
{
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start",
    "lint": "next lint",
    "typecheck": "tsc --noEmit",
    "format": "prettier --write .",
    "test": "vitest",
    "test:e2e": "playwright test",
    "prepare": "husky"
  }
}
```

强制接入：

- **ESLint**：`eslint-config-next` + `@typescript-eslint` + `eslint-plugin-tailwindcss`
- **Prettier**：配合 `prettier-plugin-tailwindcss` 自动排序类名
- **Husky + lint-staged**：pre-commit 跑 `lint --fix` + `prettier --write` + `typecheck`
- **Commitlint**：遵循 Conventional Commits

`.lintstagedrc.json` 示例：

```json
{
  "*.{ts,tsx}": ["eslint --fix", "prettier --write"],
  "*.{json,md,css}": ["prettier --write"]
}
```

### 4.5 Git 工作流

采用 **简化版 Git Flow**：

```
main         ← 受保护，仅通过 PR 合入，每次合入即可发布
└── develop  ← 集成分支，PR 默认目标
     ├── feat/<scope>-<short-desc>
     ├── fix/<scope>-<short-desc>
     ├── chore/<…>
     └── docs/<…>
```

#### 4.5.1 分支命名

- `feat/lore-search` — 新功能
- `fix/editor-cursor-jump` — Bug 修复
- `refactor/content-loader` — 重构
- `docs/development-md` — 文档
- `chore/deps-bump` — 杂项

#### 4.5.2 Commit 规范（Conventional Commits）

```
<type>(<scope>): <subject>

<body>

<footer>
```

- **type**：`feat | fix | docs | style | refactor | perf | test | chore | build | ci`
- **scope**：模块名（`lore` / `scripts` / `review` / `infra` …）
- **subject**：祈使句、≤ 50 字、不加句号

示例：

```
feat(scripts): 支持剧本章节版本对比

- 新增 diff 视图组件
- frontmatter 增加 version 字段

Closes #42
```

#### 4.5.3 PR 流程

1. 从 `develop` 拉分支，完成开发。
2. 本地通过 `pnpm lint && pnpm typecheck && pnpm test` 全绿后再推送。
3. 在 PR 描述里勾选自检清单（见 `.github/pull_request_template.md`）。
4. 至少 1 位 reviewer 通过 + CI 通过才能合入；合入方式统一用 **Squash & Merge**。
5. 合入后及时删除远程分支。

#### 4.5.4 .gitignore 重点

```
.env*.local
.next/
node_modules/
coverage/
playwright-report/
.DS_Store
content/.cache/
```

### 4.6 测试策略

- **单元测试（Vitest）**：覆盖 `lib/` 与 `features/*/hooks.ts`、`api.ts`，目标行覆盖率 ≥ 70%。
- **组件测试（Vitest + Testing Library）**：覆盖编辑器、审稿表单等交互重的组件。
- **E2E（Playwright）**：覆盖 3 条主流程——"打开剧本 → 编辑 → 保存"、"提交审稿 → 采纳"、"查看世界观 → 跳转引用"。
- CI 中失败即阻断合入。

---

## 5. Claude Code 协作工作流

> 这一节是这份文档的重点：把 Cowork 阶段沉淀下来的方法论（`协作对齐清单.md`、`项目流程与关键节点.md` 等）映射到 Claude Code 的能力上，让 AI 真正成为团队的一员而不是"随手问的搜索框"。
>
> 本节与 `CLAUDE.md` 配套阅读：`CLAUDE.md` 是给 Claude 看的硬约束，本节是给人看的"为什么"与"怎么用"。

### 5.0 工作流总纲（Six Principles）

所有协作必须围绕这六条准则展开，它们也直接写在 `CLAUDE.md` §2 中作为 Claude 的硬约束：

| # | 原则 | 一句话 |
| --- | --- | --- |
| 1 | **Plan Mode Default** | 非简单任务先进 Plan 模式，方向不对立即重规划 |
| 2 | **Subagent Strategy** | 大胆委派 subagent，一个 agent 只做一件事 |
| 3 | **Self-Improvement Loop** | 被纠错就写进 `tasks/lessons.md`，新会话开始先回顾 |
| 4 | **Verification Before Done** | 没跑通不算完成；改动要过 staff-level review |
| 5 | **Demand Elegance** | 交付前先质疑自己："还有更优雅的方案吗？" |
| 6 | **Autonomous Bug Fixing** | 收到 bug 直接修，不要等用户手把手指引 |

配套的**核心原则**：Simplicity First / No Laziness / Minimal Impact——任何改动都按这三条衡量。

### 5.1 Task Management 六步流程

非简单任务严格按以下顺序进行，整套流程依托 `tasks/todo.md` + `tasks/lessons.md` 这两份"活文档"：

1. **Plan First** — 计划写入 `tasks/todo.md`，每条都是 `- [ ]` 可勾选项。
2. **Verify Plan** — 实施前先和用户/同事确认计划（即便对方没要求，也复述一遍再开工）。
3. **Track Progress** — 边做边把 `- [ ]` 改成 `- [x]`。
4. **Explain Changes** — 每一步给出**高层次**的改动摘要，不要复述 diff。
5. **Document Results** — 在 `tasks/todo.md` 末尾追加 `## Review` 段：最终方案、影响范围、遗留事项。
6. **Capture Lessons** — 被纠错后立即在 `tasks/lessons.md` 追加一条"现象→根因→规则"。

`tasks/todo.md` 与 `tasks/lessons.md` **纳入 git**，是项目的一部分；每次新分支开始前先扫一眼 lessons。

模板见 `CLAUDE.md` §8，也可以直接执行 `/init-tasks` 命令一次性生成。

### 5.2 三层指令文件

| 层 | 文件 | 作用 | 是否提交仓库 |
| --- | --- | --- | --- |
| 个人 | `~/.claude/CLAUDE.md` | 你的全局偏好 | 否 |
| 项目 | `<repo>/CLAUDE.md` | 项目约定、所有协作者共享 | **是** |
| 子模块 | `<repo>/src/features/<x>/CLAUDE.md` | 模块特定的注意事项 | 是 |

**`<repo>/CLAUDE.md` 必备内容**（见随附模板 `CLAUDE.md`）：

- 项目目标与边界
- 技术栈与版本
- 常用命令（pnpm 脚本）
- 目录约定与命名规范
- 提交规范
- 禁忌（例如：不要修改 `content/` 软链、不要直接写 main 分支）

### 5.3 自定义 Slash Commands

在 `.claude/commands/` 下放置项目专属命令，所有协作者共享。

示例：`.claude/commands/new-feature.md`

```markdown
---
description: 按模板新建一个 feature 切片目录
allowed-tools: [Write, Edit, Bash]
---

请按以下规范在 `src/features/$ARGUMENTS/` 下创建：

- api.ts：导出 fetcher 与 mutation 函数
- hooks.ts：导出 React Query hooks
- types.ts：导出 TypeScript 类型
- components/index.ts：占位
- index.ts：聚合 re-export

并在 `src/features/index.ts` 中追加 barrel export。
完成后用 `pnpm typecheck` 验证。
```

调用：在 Claude Code 中输入 `/new-feature lore-search`。

推荐预置命令清单：

| 命令 | 作用 |
| --- | --- |
| `/init-tasks` | 在 `tasks/` 下生成 `todo.md` 与 `lessons.md` 初始模板 |
| `/new-feature <name>` | 新建 feature 切片 |
| `/new-route <path>` | 新建一条带 layout 的路由 |
| `/sync-content` | 从 `idb-流程/` 同步 MD 到 `content/` |
| `/review-pr` | 在本地按清单做一次 PR 自审 |
| `/capture-lesson` | 把刚才的纠错追加到 `tasks/lessons.md` |
| `/release-notes` | 基于近期 commits 生成发布说明 |

### 5.4 Subagents（子代理）

把高频但费上下文的任务委派给 subagent，呼应 §5.0 的 **Subagent Strategy**。在 `.claude/agents/` 下定义。

推荐子代理：

- **`Plan`**：复杂需求的拆解与方案对比，输出可勾选 todo 列表。
- **`Explore`**：跨文件搜索定位，只读、不写。
- **`reviewer`**：在 PR 阶段按 `审稿系统/` 的"自检表"做一遍代码 + 文档审查。
- **`content-curator`**：负责扫描 `content/`，校验 frontmatter，统计字数与状态。
- **`script-typist`**：把口语化大纲转换成符合 `剧本/` 模板的章节稿。
- **`refactor-scout`**：扫描重复逻辑，提出抽取建议，**不直接动手**。

调用规范：**一个 subagent 只做一件事**；在 PR 描述里写明"已使用 `reviewer` 子代理预审"，并把摘要贴入 PR。

### 5.5 与 Cowork 内容仓库的衔接

- `idb-流程/` 是**创作源仓库**，结构以 Markdown 为主，由作者/编辑维护。
- `idb-workbench/content/` 是**前端只读视图**，通过软链或同步脚本与上游对齐。
- **写入方向**：前端编辑剧本时，写入对象始终是 `idb-流程/剧本/<chapter>.md`，由 `scripts/sync-content.ts` 保证一致性。
- **禁止**：前端代码内 hardcode 任何剧情内容；所有"内容"都从 `content/` 读取。

### 5.6 一次典型的"人机协作"开发流（与六步流程对齐）

以"新增剧本章节对比视图"为例：

1. **Plan First** — 把需求贴进 Claude Code，要求它进入 Plan 模式，先复述、列问题、提方案，再把计划写入 `tasks/todo.md`。
2. **Verify Plan** — 人工审一遍 todo，必要时让它重写；**方向不对就停下来重规划，不要硬推**。
3. **拉分支** — `git checkout -b feat/scripts-diff-view`；如果并行多任务，用 `git worktree` 避免冲突（见 §5.8）。
4. **骨架先行** — 让 Claude Code 用 `/new-feature scripts-diff` 生成切片骨架，人工确认目录。
5. **Track Progress** — 逐项实现，每完成一个子任务在 `tasks/todo.md` 把 `- [ ]` 改成 `- [x]`，并跑一次 `pnpm typecheck`。
6. **Demand Elegance** — 合入前停一下："还有更优雅的方案吗？" 简单修复跳过这一步。
7. **Verification** — 调用 `reviewer` 子代理，按审稿系统的清单跑一遍；本地必须 `pnpm lint && pnpm typecheck && pnpm test` 全绿。
8. **提交** — `git commit -m "feat(scripts): ..."`，Husky 自动跑 lint。
9. **Document Results** — 在 `tasks/todo.md` 末尾追加 `## Review` 段。
10. **PR** — 推送、开 PR，把 `reviewer` 摘要贴进描述；评审中如有被纠错，立即执行 `/capture-lesson` 写入 `tasks/lessons.md`。

### 5.7 Compounding Engineering — Code Review 即训练

- PR Review 时在评论里 `@claude`，让它把这次的经验**自动追加到 `CLAUDE.md` 或 `tasks/lessons.md`**。
- 通过 Claude Code GitHub Action 实现自动化（在 `.github/workflows/claude-review.yml` 中配置）。
- Review 不只是抓 bug，更是在持续训练你的开发系统——错过一次就少一次复利。
- **黄金法则：Claude 一旦做错，立刻把规则加进 `CLAUDE.md`，让它下次不再犯。**

最小可用的 workflow 片段（仅示意，按团队凭据补全）：

```yaml
# .github/workflows/claude-review.yml
name: Claude PR Review
on:
  pull_request:
    types: [opened, synchronize]
  issue_comment:
    types: [created]
jobs:
  review:
    if: contains(github.event.comment.body, '@claude') || github.event_name == 'pull_request'
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: anthropics/claude-code-action@v1
        with:
          anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
```

### 5.8 并行多会话（Parallel Sessions）

- 终端里可以同时开多个 Claude Code 会话，**每个会话挂在独立的 `git worktree` 下**，避免互相覆盖文件。
  ```bash
  git worktree add ../idb-workbench-feat-diff feat/scripts-diff-view
  git worktree add ../idb-workbench-fix-cursor fix/editor-cursor-jump
  ```
- 浏览器里再开几个 claude.ai/code 会话承担轻量任务（如文案润色、frontmatter 校验）。
- 给 VS Code 标签编号 1–5，配合系统通知，谁需要输入就跳过去。
- 早上从手机起轻量会话拉清单，到桌面端再接着干——上下文通过 `tasks/todo.md` 衔接。

### 5.9 模型选择

- **优先使用最强模型 + Thinking 模式**（推荐 Opus 系列）。
- 表面更慢、更贵，但引导成本低、工具使用更准，**总体反而更快**。
- 轻量任务（commit message、文案润色、frontmatter 整理）可以下沉到更便宜的模型/子代理。

### 5.10 协作禁忌（写进 CLAUDE.md）

- ❌ 不要让 Claude Code 直接 `git push --force` 或操作 `main`。
- ❌ 不要让 Claude Code 修改 `.env.local` 或任何包含密钥的文件。
- ❌ 不要让 Claude Code 跨 feature 进行"大扫除式"重构——必须先有 issue 与对齐。
- ❌ 不要在没看 diff 的情况下接受任何超过 200 行的改动。
- ❌ 不要跳过 §5.1 的六步流程，即使任务"看起来很简单"。
- ✅ 任何 Claude 生成的代码合入前都必须本地跑通 `pnpm lint && pnpm typecheck && pnpm test`（对应 §5.0 第 4 条 Verification Before Done）。
- ✅ 被纠错就写 `tasks/lessons.md`，新会话开始先回顾——这是复利的起点。

---

## 6. 附录

### 6.1 推荐学习路径

| 主题 | 资源 |
| --- | --- |
| Next.js App Router | 官方 Learn 课程（learn.nextjs.org） |
| React Server Components | React 官方 RFC + Vercel 博客 |
| TanStack Query v5 | 官方 Quick Start |
| TipTap | 官方 Guide + Examples |
| Claude Code | docs.claude.com/claude-code |

### 6.2 常见问题

**Q：Markdown 编辑器选型？**
A：TipTap + `@tiptap/extension-markdown` 用于"所见即所得"剧本编辑；纯 MD 浏览用 `react-markdown` + 自定义渲染器即可。

**Q：要不要做后端？**
A：MVP 阶段可只跑 Next.js Route Handlers + 文件系统读写。多人写作出现冲突再考虑引入 SQLite/Postgres + 简单 API 服务。

**Q：内容文件多语言怎么办？**
A：在 frontmatter 加 `lang` 字段，目录上不分语言；UI 层做切换。

**Q：Claude Code 误删文件怎么办？**
A：所有破坏性操作（删除、重命名）必须经过 Git；养成"小步提交"的习惯，配合 GitLens 一键回滚。

**Q：`tasks/todo.md` 和 GitHub Issues 是什么关系？**
A：Issues 用于"对外"——记录需求、bug、长期跟踪；`tasks/todo.md` 是"对内"——当前会话/分支的可勾选执行清单，结束即归档进 `## Review` 段落。一个 Issue 可能对应多个 `todo.md` 周期。

**Q：`tasks/lessons.md` 会无限膨胀吗？**
A：会，所以每月做一次合并：把同类经验合并为一条规则，再决定哪些应该升格写进 `CLAUDE.md`。原则是 `CLAUDE.md` 保持 ≤ 250 行的精简度。

### 6.3 路线图（建议）

| 阶段 | 时间 | 目标 |
| --- | --- | --- |
| M0 · 基建 | 第 1 周 | 项目初始化、CI、CLAUDE.md、内容同步脚本 |
| M1 · 浏览 | 第 2–3 周 | 世界观库、剧本只读视图、搜索 |
| M2 · 编辑 | 第 4–5 周 | 剧本编辑器、版本对比、自动保存 |
| M3 · 审稿 | 第 6–7 周 | 审稿中心、状态流转、与剧本视图打通 |
| M4 · 可视化 | 第 8 周 | 角色关系图、时间线 |
| M5 · 协作打磨 | 第 9 周+ | 性能、移动适配、多人冲突合并 |

---

_最后更新：2026-05-15 · 维护：marx_
