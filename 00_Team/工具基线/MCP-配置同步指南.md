---
type: team-baseline-doc
target: .claude/mcp.json
template: mcp.example.json
created: 2026-05-27
owner: ff4551987
status: draft
---

# MCP 配置同步指南

> 配套模板：[[mcp.example.json]]
> 目标本机文件：`<VAULT_ROOT>/.claude/mcp.json`（**已被 .gitignore，token 不会进 git**）

## 一、为什么 `.claude/mcp.json` 不进 git

`.gitignore` 第 22 行：

```
.claude/mcp.json
```

理由：该文件包含 `Bearer <token>`，token 是**按人发放**的，进 git 会:
1. 在公开/半公开仓库泄露
2. 不同成员之间相互覆盖

所以：**模板进 git（本目录），实际配置只在每人本机**。

## 二、新成员首次配置

**步骤**：

1. 把 `00_Team/工具基线/mcp.example.json` 复制到 vault 根目录下的 `.claude/mcp.json`
2. 用任意编辑器打开 `.claude/mcp.json`，把 `<YOUR_VAULT_MEDIA_TOKEN>` 换成你的 token（token 申领见下面第三节）
3. 重启 Claude Code / Claudian

**命令速查**（按 CLAUDE.md §5.x 跨平台基线，分平台给出；最稳的是直接用 Obsidian 文件浏览器或资源管理器**手动复制**，0 风险）：

- **macOS / Linux / git-bash**：
  ```bash
  cd "<VAULT_ROOT>"
  mkdir -p .claude && cp 00_Team/工具基线/mcp.example.json .claude/mcp.json
  ```
- **Windows PowerShell**：
  ```powershell
  cd "<VAULT_ROOT>"
  New-Item -ItemType Directory -Force .claude | Out-Null
  Copy-Item "00_Team/工具基线/mcp.example.json" ".claude/mcp.json"
  ```
- **跨平台 Python 一行**（推荐给写脚本场景）：
  ```bash
  python -c "import pathlib,shutil; pathlib.Path('.claude').mkdir(exist_ok=True); shutil.copy('00_Team/工具基线/mcp.example.json','.claude/mcp.json')"
  ```

## 三、token 怎么来

| Server | 用途 | 申领方式 |
|---|---|---|
| `vault-media` | 生图（GPT-image-2）/ 生视频（Seedance 2.0）/ COS 公读托管 | 找 vault 管理员（marx）在 Lark 私聊申请，附上你的成员目录名（如 `ff4551987`） |

> 安全提示：token 拿到后**只**填到本机 `.claude/mcp.json`，**不要**贴到群、不要写进笔记、不要进 git。

## 四、验证是否生效

让 Claudian 跑一句：

> 帮我生成一张「日落下的麦田」测试图

如果几秒内回了 `![](https://trbucket-….cos.ap-shanghai.myqcloud.com/...)`，说明 `vault-media` 已经通了。

如果报 `Authorization` 或 `401`：token 错了或过期，重申。

## 五、团队升级流程（老成员）

当团队 MCP 服务有变（新增 server / 换 endpoint / 改 header），按这个顺序：

1. 改 `00_Team/工具基线/mcp.example.json`
2. 在本文末尾加一条 changelog
3. 在 Lark 团队群里 `@所有人` 发一条「MCP 模板升级，请同步」
4. 各成员对比新模板 → 改本机 `.claude/mcp.json`

## 六、Changelog

| 日期 | 改动 | 需要全员同步 |
|---|---|---|
| 2026-05-27 | 初版：纳入 `vault-media`（远程图/视频 MCP） | 仅新成员 |
| 2026-05-27 | §二 配置命令改为跨平台（mac/Win/Python 三种），符合 CLAUDE.md §5.x | 否（仅文档兼容性） |
