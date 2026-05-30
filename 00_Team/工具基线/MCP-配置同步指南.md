---
type: team-baseline-doc
target: .claude/mcp.json
template: mcp.example.json
created: 2026-05-27
owner: marx
previous_owner: ff4551987（已退场 2026-05-30）
status: draft
---

# MCP 配置同步指南

> 配套模板：`mcp.example.json`（同目录,非 .md 资产,Obsidian 通过文件浏览器打开）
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

## 六、Windows 用户专项注意

团队里 20+ Windows 用户，下面这些坑都踩过，照做能省半小时排错。

### 6.1 `.claude` 是「点目录」，资源管理器默认不显示

Windows 文件浏览器默认隐藏以 `.` 开头的文件夹。**两种办法看到它**：

- 顶部「查看 → 显示 → 隐藏的项目」勾上（一次设置长期有效）
- 或在地址栏**直接输** `.claude` 回车，跳进去

如果你看不到，不代表它不存在——`Test-Path .claude` 在 PowerShell 里能验证。

### 6.2 千万别用记事本（Notepad）编辑 `.claude/mcp.json`

Notepad 保存时可能加 **UTF-8 BOM（字节顺序标记 `EF BB BF`）**，MCP 解析器会报 `Unexpected token` 直接 401 不上。推荐编辑器（任选）：

- **VS Code**（首选，能看出 BOM；右下角点编码即可重存）
- **Notepad++**（菜单 → 编码 → 转为 UTF-8 **无 BOM**）
- **Sublime Text**

如果怀疑文件被 BOM 污染了，PowerShell 一行检测：

```powershell
[System.IO.File]::ReadAllBytes(".claude/mcp.json")[0..2] -join " "
# 输出 239 187 191 = 有 BOM，要去掉
# 输出别的（比如 123 ... 对应 `{`）= 干净
```

去 BOM：用 VS Code 打开 → 右下角点 `UTF-8 with BOM` → 选 `Save with Encoding → UTF-8`（不带 BOM）。

### 6.3 PowerShell 路径写法

- 正斜杠 `/` 和反斜杠 `\` 都可以，但**整条路径用引号包起来**最稳：`"00_Team/工具基线/mcp.example.json"`
- `Copy-Item` 是内置命令，**不受** PowerShell 执行策略限制，无须 `Set-ExecutionPolicy`
- 在 vault 根目录执行；不确定当前在哪：`Get-Location`

### 6.4 Vault root 到底在哪

「vault root」= 你 `git clone` 出来的那一级，特征是**该目录里能看到 `.git/`**（也是隐藏的，参见 6.1）。

**不是**：
- ❌ OneDrive / 坚果云 / 百度云同步盘的根目录
- ❌ `Documents/` 本身
- ❌ Obsidian 安装目录

典型路径示例：`C:\Users\你的用户名\Documents\company-brain\`。

### 6.5 WSL 用户的特别提醒

如果你**在 WSL 里 clone**了 vault，路径会有两套：

| 从哪边看 | 路径长这样 |
|---|---|
| Windows / Obsidian / PowerShell | `\\wsl$\Ubuntu\home\you\company-brain\` |
| WSL bash | `/home/you/company-brain/` |
| 反过来：在 WSL 里访问 Windows 端 | `/mnt/c/Users/...` |

**强烈建议二选一固定**——要么 vault 完全在 Windows 端（推荐），要么完全在 WSL 端。混着用迟早 `.claude/mcp.json` 在一边、Claudian 读另一边，token 永远配不通。

### 6.6 改完之后怎么让 Claudian 看到

PowerShell 写完 `.claude/mcp.json` 不会自动生效。在 Obsidian 里：

`Ctrl + P` → 输入 `reload` → 选 **Reload app without saving**

（Windows 是 `Ctrl + P`，不是 mac 的 `Cmd + P`。）

### 6.7 真碰到问题怎么报

Lark 里发 `@marx`，附上：

1. PowerShell 跑 `cat .claude/mcp.json`（**先把 token 部分打 `***` 遮住**）
2. Claudian 报错截图
3. 6.2 那条 BOM 检测命令的输出

90% 的 Windows 端"配不通"都是 BOM + 错路径，照这三步直接定位。

## 七、Changelog

| 日期 | 改动 | 需要全员同步 |
|---|---|---|
| 2026-05-27 | 初版：纳入 `vault-media`（远程图/视频 MCP） | 仅新成员 |
| 2026-05-27 | §二 配置命令改为跨平台（mac/Win/Python 三种），符合 CLAUDE.md §5.x | 否（仅文档兼容性） |
| 2026-05-27 | 新增 §六「Windows 用户专项注意」（BOM / 隐藏目录 / WSL / 编辑器选择等） | 是 —— Windows 用户务必扫一眼，尤其 §6.2 BOM |
