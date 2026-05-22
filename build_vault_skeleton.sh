#!/bin/bash
# ============================================================
# build_vault_skeleton.sh
# 用途:为 mnemosyne-vault 一次性建立完整骨架文件夹
# 框架:PARA(外层)+ IDB IP(内层)
# 版本:v1.0 · 对位 mnemosyne-vault-结构方案-v2.1
# ============================================================
#
# 使用方法:
#   1. 把本脚本复制到 Obsidian vault 根目录(放在跟"1-项目 Projects"同级的位置)
#   2. 打开 Terminal,cd 到 vault 根目录
#   3. 运行:chmod +x build_vault_skeleton.sh && ./build_vault_skeleton.sh
#
# 特性:
#   - 幂等(可以重复运行,已存在的文件夹会跳过)
#   - 安全检测(确认在 vault 根目录才执行)
#   - 不动现有内容(只建新文件夹,不动文件)
#   - 完成后给统计报告

set -e  # 任何错误立即退出

# === 颜色定义 ===
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
BLUE='\033[0;34m'
NC='\033[0m'

# === 安全检测:确认在 vault 根目录 ===
echo ""
echo "============================================="
echo "  mnemosyne-vault 骨架建立脚本 v1.0"
echo "============================================="
echo ""

VAULT="$(pwd)"
echo -e "${BLUE}当前目录:${NC} $VAULT"
echo ""

if [ ! -d ".obsidian" ] && [ ! -d "1-项目 Projects" ] && [ ! -d "1-项目" ]; then
    echo -e "${RED}❌ 错误:这里看起来不像 Obsidian vault 根目录${NC}"
    echo ""
    echo "检测条件(三选一):"
    echo "  - 存在 .obsidian/ 目录(Obsidian 标识)"
    echo "  - 存在 '1-项目 Projects/' 目录"
    echo "  - 存在 '1-项目/' 目录"
    echo ""
    echo "请确认你在正确的 vault 根目录后再运行。"
    exit 1
fi

echo -e "${GREEN}✓ 通过 vault 根目录检测${NC}"
echo ""

# === 计数器 ===
CREATED=0
EXISTED=0

# === 辅助函数:创建目录(幂等)===
make_dir() {
    if [ -d "$1" ]; then
        echo -e "  ${YELLOW}⊙ 已存在${NC} $1"
        EXISTED=$((EXISTED + 1))
    else
        mkdir -p "$1"
        echo -e "  ${GREEN}✓ 新建${NC} $1"
        CREATED=$((CREATED + 1))
    fi
}

# === 0-Home(仪表盘 + 全局入口)===
echo -e "${BLUE}[0-Home]${NC}"
make_dir "0-Home"
echo ""

# === 1-项目 Projects ===
echo -e "${BLUE}[1-项目 Projects]${NC}"
make_dir "1-项目 Projects/IDB"
make_dir "1-项目 Projects/_跨故事-平台改造任务"
echo ""

# === 2-领域 Areas ===
echo -e "${BLUE}[2-领域 Areas]${NC}"
make_dir "2-领域 Areas/IDB-IP/_canon"
make_dir "2-领域 Areas/IDB-IP/_admin/_claude/commands"
make_dir "2-领域 Areas/IDB-IP/_admin/_claude/rules"
make_dir "2-领域 Areas/IDB-IP/校准基准集-候选"
make_dir "2-领域 Areas/AI 工作流治理"
echo ""

# === 3-资源 Resources ===
echo -e "${BLUE}[3-资源 Resources]${NC}"
make_dir "3-资源 Resources/平台层-方法论银行"
make_dir "3-资源 Resources/平台层-人才库"
make_dir "3-资源 Resources/平台层-审稿系统"
make_dir "3-资源 Resources/平台层-工作流文档/_claude模板/commands"
make_dir "3-资源 Resources/平台层-工作流文档/_task模板"
make_dir "3-资源 Resources/平台层-工作流文档/_示例故事模板"
make_dir "3-资源 Resources/平台层-lessons-全局"
make_dir "3-资源 Resources/外部参考"
echo ""

# === 4-归档 Archives ===
echo -e "${BLUE}[4-归档 Archives]${NC}"
# 当前年月作为归档批次时间戳
ARCHIVE_DATE=$(date +%Y-%m)
make_dir "4-归档 Archives/IDB-旧打包副本-${ARCHIVE_DATE}"
make_dir "4-归档 Archives/IDB-历史移交包"
make_dir "4-归档 Archives/IDB-旧打包"
make_dir "4-归档 Archives/平台改造-历史方案"
make_dir "4-归档 Archives/模板-旧版人才库"
echo ""

# === 9-Inbox(新位 · 与既有 Inbox/ 并存)===
echo -e "${BLUE}[9-Inbox]${NC}"
make_dir "9-Inbox"
if [ -d "Inbox" ]; then
    echo -e "  ${YELLOW}⚠ 检测到现有 'Inbox/' 目录${NC}"
    echo -e "    本脚本不动它(为防止 Obsidian 反链断裂)"
    echo -e "    后续步骤 4 会指导你把 Inbox/ 内容合并到 9-Inbox/ 并清理"
fi
echo ""

# === _templates(Obsidian Templater 模板存放点)===
echo -e "${BLUE}[_templates]${NC}"
make_dir "_templates"
echo ""

# === 完成报告 ===
echo "============================================="
echo -e "${GREEN}骨架建立完成!${NC}"
echo "============================================="
echo "  新建文件夹: ${CREATED}"
echo "  已存在跳过: ${EXISTED}"
echo ""
echo "下一步:"
echo "  1. 在 Obsidian 里刷新 vault(快捷键 Cmd+R 或重启 Obsidian)"
echo "  2. 确认左侧文件树出现所有新文件夹"
echo "  3. 回 chat 报告'步骤 3 完成',我给步骤 4:把生成的 9 份文件移到对应位置"
echo ""
