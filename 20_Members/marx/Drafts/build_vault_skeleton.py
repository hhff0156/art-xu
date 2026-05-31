#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# ============================================================
# build_vault_skeleton.py  (跨平台 Python 重写 · 取代 build_vault_skeleton.sh)
# 用途:为 mnemosyne-vault 一次性建立完整骨架文件夹
# 框架:PARA(外层)+ IDB IP(内层)
# 版本:v1.0-py · 对位 build_vault_skeleton.sh v1.0 / mnemosyne-vault-结构方案-v2.1
# 重写动因:CLAUDE.md §5.x —— 团队共享脚本禁 bash,须 Python/Node 跨平台。
# ============================================================
#
# 使用方法:
#   1. 把本脚本放到 Obsidian vault 根目录(跟 "1-项目 Projects" 同级)
#   2. cd 到 vault 根目录
#   3. 运行:python build_vault_skeleton.py   (mac 同学自行 alias python=python3)
#
# 特性(与 .sh 一致):
#   - 幂等(重复运行,已存在文件夹会跳过)
#   - 安全检测(确认在 vault 根目录才执行)
#   - 不动现有内容(只建新文件夹,不动文件)
#   - 完成后给统计报告
import sys
from datetime import datetime
from pathlib import Path

# === 颜色(非 TTY 或 Windows 旧终端自动降级为无色,保证跨平台不乱码)===
_USE_COLOR = sys.stdout.isatty() and not (sys.platform.startswith("win"))


def c(code, s):
    return f"\033[{code}m{s}\033[0m" if _USE_COLOR else s


GREEN = lambda s: c("0;32", s)
YELLOW = lambda s: c("1;33", s)
RED = lambda s: c("0;31", s)
BLUE = lambda s: c("0;34", s)

created = 0
existed = 0


def make_dir(rel):
    """幂等创建目录。"""
    global created, existed
    p = Path(rel)
    if p.is_dir():
        print(f"  {YELLOW('⊙ 已存在')} {rel}")
        existed += 1
    else:
        p.mkdir(parents=True, exist_ok=True)
        print(f"  {GREEN('✓ 新建')} {rel}")
        created += 1


def main():
    print()
    print("=============================================")
    print("  mnemosyne-vault 骨架建立脚本 v1.0-py")
    print("=============================================")
    print()

    vault = Path.cwd()
    print(f"{BLUE('当前目录:')} {vault}")
    print()

    # === 安全检测:确认在 vault 根目录(三选一)===
    if not (Path(".obsidian").is_dir() or Path("1-项目 Projects").is_dir() or Path("1-项目").is_dir()):
        print(RED("❌ 错误:这里看起来不像 Obsidian vault 根目录"))
        print()
        print("检测条件(三选一):")
        print("  - 存在 .obsidian/ 目录(Obsidian 标识)")
        print("  - 存在 '1-项目 Projects/' 目录")
        print("  - 存在 '1-项目/' 目录")
        print()
        print("请确认你在正确的 vault 根目录后再运行。")
        sys.exit(1)

    print(GREEN("✓ 通过 vault 根目录检测"))
    print()

    # === 0-Home(仪表盘 + 全局入口)===
    print(BLUE("[0-Home]"))
    make_dir("0-Home")
    print()

    # === 1-项目 Projects ===
    print(BLUE("[1-项目 Projects]"))
    make_dir("1-项目 Projects/IDB")
    make_dir("1-项目 Projects/_跨故事-平台改造任务")
    print()

    # === 2-领域 Areas ===
    print(BLUE("[2-领域 Areas]"))
    make_dir("2-领域 Areas/IDB-IP/_canon")
    make_dir("2-领域 Areas/IDB-IP/_admin/_claude/commands")
    make_dir("2-领域 Areas/IDB-IP/_admin/_claude/rules")
    make_dir("2-领域 Areas/IDB-IP/校准基准集-候选")
    make_dir("2-领域 Areas/AI 工作流治理")
    print()

    # === 3-资源 Resources ===
    print(BLUE("[3-资源 Resources]"))
    make_dir("3-资源 Resources/平台层-方法论银行")
    make_dir("3-资源 Resources/平台层-人才库")
    make_dir("3-资源 Resources/平台层-审稿系统")
    make_dir("3-资源 Resources/平台层-工作流文档/_claude模板/commands")
    make_dir("3-资源 Resources/平台层-工作流文档/_task模板")
    make_dir("3-资源 Resources/平台层-工作流文档/_示例故事模板")
    make_dir("3-资源 Resources/平台层-lessons-全局")
    make_dir("3-资源 Resources/外部参考")
    print()

    # === 4-归档 Archives ===
    print(BLUE("[4-归档 Archives]"))
    archive_date = datetime.now().strftime("%Y-%m")  # 当前年月作归档批次时间戳
    make_dir(f"4-归档 Archives/IDB-旧打包副本-{archive_date}")
    make_dir("4-归档 Archives/IDB-历史移交包")
    make_dir("4-归档 Archives/IDB-旧打包")
    make_dir("4-归档 Archives/平台改造-历史方案")
    make_dir("4-归档 Archives/模板-旧版人才库")
    print()

    # === 9-Inbox(新位 · 与既有 Inbox/ 并存)===
    print(BLUE("[9-Inbox]"))
    make_dir("9-Inbox")
    if Path("Inbox").is_dir():
        print(f"  {YELLOW('⚠ 检测到现有 Inbox/ 目录')}")
        print("    本脚本不动它(为防止 Obsidian 反链断裂)")
        print("    后续步骤 4 会指导你把 Inbox/ 内容合并到 9-Inbox/ 并清理")
    print()

    # === _templates(Obsidian Templater 模板存放点)===
    print(BLUE("[_templates]"))
    make_dir("_templates")
    print()

    # === 完成报告 ===
    print("=============================================")
    print(GREEN("骨架建立完成!"))
    print("=============================================")
    print(f"  新建文件夹: {created}")
    print(f"  已存在跳过: {existed}")
    print()
    print("下一步:")
    print("  1. 在 Obsidian 里刷新 vault(Cmd/Ctrl+R 或重启 Obsidian)")
    print("  2. 确认左侧文件树出现所有新文件夹")
    print("  3. 回 chat 报告'步骤 3 完成',我给步骤 4:把生成的 9 份文件移到对应位置")
    print()


if __name__ == "__main__":
    main()
