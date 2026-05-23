---
tags: [Claude-Code, LSP, MCP, 配置, 实操]
created: 2026-05-23
aliases: [Claude Code LSP 配置, Claude Code 符号搜索配置]
---

# Claude Code grep + LSP 双模式搜索配置

> [!info] 目标
> 让本机 Claude Code 同时具备:
> - **文本模式**(grep / ripgrep)— 内置,基于 `rg`,已就绪
> - **语义模式**(LSP)— 通过 `mcp-language-server` 桥接,提供 go-to-definition、find references、rename、diagnostics 等符号级能力

详细背景见:[[Claude Code 在大型代码库中的最佳实践]]

---

## 一、原理速览

| 模式 | 底层 | 触发方式 | 典型用途 |
|---|---|---|---|
| **grep** | `ripgrep` | Claude Code 内置 `Grep` 工具 | 文本/正则模糊搜索、关键字定位 |
| **LSP** | language server + `mcp-language-server`(Go) | MCP server,Claude 按需调用 | 同名符号去重、定义/引用跳转、跨文件重构 |

> [!tip] 为什么两个都要
> grep 召回广但噪声大(常见函数名命中几千次);LSP 精确但只看得见"真正的同一符号"。组合后,**先 LSP 找定义/引用,再 grep 兜底找字符串**,在大型代码库里能显著降低噪声并节省上下文。

---

## 二、当前本机环境(已核对)

| 项 | 版本 |
|---|---|
| OS | macOS arm64 (Darwin 25.4.0) |
| Shell | zsh |
| Homebrew | 5.1.12 |
| Node | v26.0.0 |
| Go | **未安装**(需装) |
| Claude Code | 2.1.148 |
| ripgrep | 14.1.1 |

---

## 三、一键安装脚本

> [!warning] 执行前确认
> - 会通过 `brew install go` 安装 Go 工具链(约 200MB)
> - 会通过 `npm i -g` 安装 pyright + typescript-language-server
> - 会修改 `~/.zshrc` 追加 `GOPATH/bin` 到 PATH

```bash
# =============================================================
# Claude Code · grep + LSP 双模式 一键配置脚本
# 适用:macOS + zsh + Homebrew + Node + Claude Code 2.x
# =============================================================
set -e

# ---------- 1) 工具链:Go(用于编译 mcp-language-server) ----------
brew list go >/dev/null 2>&1 || brew install go

# 把 GOPATH/bin 加入 PATH(当前会话 + 持久化)
GOBIN="$(go env GOPATH)/bin"
export PATH="$PATH:$GOBIN"
if ! grep -q "go env GOPATH" ~/.zshrc 2>/dev/null; then
  echo '' >> ~/.zshrc
  echo '# Go binaries (for mcp-language-server)' >> ~/.zshrc
  echo 'export PATH="$PATH:$(go env GOPATH)/bin"' >> ~/.zshrc
fi

# ---------- 2) LSP→MCP 桥:mcp-language-server ----------
go install github.com/isaacphi/mcp-language-server@latest

# ---------- 3) Language Servers(按需删减) ----------
# Python:pyright
npm list -g pyright >/dev/null 2>&1 || npm install -g pyright

# TypeScript / JavaScript:typescript-language-server
npm list -g typescript-language-server >/dev/null 2>&1 \
  || npm install -g typescript typescript-language-server

# Go:gopls(可选)
# go install golang.org/x/tools/gopls@latest

# Rust:rust-analyzer(可选)
# brew list rust-analyzer >/dev/null 2>&1 || brew install rust-analyzer

# ---------- 4) 验证 ----------
echo "---- versions ----"
command -v mcp-language-server && mcp-language-server --help 2>&1 | head -3
command -v pyright-langserver && pyright-langserver --version
command -v typescript-language-server && typescript-language-server --version

echo ""
echo "✅ 全局工具就绪。下一步:进入你的项目目录,按需注册 MCP server。"
```

---

## 四、项目级注册(每个项目一次)

进入目标项目根目录,挑用得到的 language 注册:

```bash
# 必须在项目根目录执行
cd /path/to/your/project
PROJECT_DIR="$(pwd)"

# Python 项目
claude mcp add lsp-python --scope local -- \
  mcp-language-server --workspace "$PROJECT_DIR" \
  --lsp pyright-langserver -- --stdio

# TypeScript / JavaScript 项目
claude mcp add lsp-ts --scope local -- \
  mcp-language-server --workspace "$PROJECT_DIR" \
  --lsp typescript-language-server -- --stdio

# Go 项目
# claude mcp add lsp-go --scope local -- \
#   mcp-language-server --workspace "$PROJECT_DIR" --lsp gopls

# Rust 项目
# claude mcp add lsp-rust --scope local -- \
#   mcp-language-server --workspace "$PROJECT_DIR" --lsp rust-analyzer

# 查看已注册的 MCP servers
claude mcp list
```

> [!note] scope 选择
> - `local`(默认):仅当前用户在此目录下生效 → **推荐,因 LSP 强绑定 workspace**
> - `user`:全局生效(但 workspace 写死后跨项目不便)
> - `project`:写入 `.mcp.json`,团队共享(可能泄露绝对路径,谨慎)

---

## 五、使用与验证

打开 Claude Code 会话后,新一轮会话开始,可通过提示词触发 LSP 工具:

```
请用 LSP 找出 PaymentService.charge 的所有引用,并对比 grep 结果。
```

Claude 会自动选择调用 mcp-language-server 暴露的工具:

| 工具(MCP 提供) | 作用 |
|---|---|
| `definition` | 跳到符号定义 |
| `references` | 列出所有引用位置 |
| `diagnostics` | 当前文件诊断(错误/警告) |
| `rename_symbol` | 跨文件重命名 |
| `hover` | 类型/签名提示 |

> [!important] 首次启动慢是正常的
> language server 首次扫描索引会数十秒到几分钟(取决于代码库大小);之后保持驻留,响应飞快。

---

## 六、卸载 / 排错速查

```bash
# 移除某个 MCP server
claude mcp remove lsp-python

# 查看 MCP 调试日志
claude --mcp-debug

# 重新安装 mcp-language-server
go install github.com/isaacphi/mcp-language-server@latest

# 验证 LSP 二进制可执行
which pyright-langserver typescript-language-server
```

常见问题:

| 现象 | 排查方向 |
|---|---|
| `mcp-language-server: command not found` | 检查 `$GOPATH/bin` 是否在 PATH;`source ~/.zshrc` |
| MCP server 启动后立即退出 | workspace 路径不对,或 language server 二进制不在 PATH |
| 索引不到符号 | 项目缺少 `tsconfig.json` / `pyrightconfig.json` 等配置 |
| Claude 不调用 LSP 工具 | 在 prompt 中明示"使用 LSP/symbol-level search" |

---

## 七、参考

- [mcp-language-server (isaacphi)](https://github.com/isaacphi/mcp-language-server)
- [Claude Code MCP 文档](https://code.claude.com/docs/en/mcp)
- 上游理论:[[Claude Code 在大型代码库中的最佳实践]]
