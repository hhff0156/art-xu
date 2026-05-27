#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
run_eval.py · 真实结果测试 / 回归(Phase 2 的"②确定性单测"引擎)

对一个 skill 的 eval 用例集跑**确定性断言**:拿用例输入 → 跑 skill 得真实输出 → 断言全绿才算没回归。
这是"增益留得住"的锁,也防 LLM-judge 刷分。

用法:
  # 用例已存了"参照输出"(回归对照),直接断言:
  python3 run_eval.py <skill名>
  # 现场跑 skill 拿输出(headless):用 --runner,把用例输入喂进 stdin,取 stdout 当输出
  python3 run_eval.py <skill名> --runner 'claude -p --append-system-prompt "用 {skill} skill"'
用例格式见 [[evals规范]] §3;断言 op 词表见本文件 ASSERT_OPS。

断言 op 词表(用例 `## ② 确定性断言` 块里每行一条):
  contains: <子串>           输出须包含
  not_contains: <子串>       输出不得包含
  regex: <正则>              输出整体匹配
  regex_line1: <正则>        首行匹配
  line1_max: <N>             首行字符数 ≤ N
  min_len: <N> / max_len: <N> 输出总字符数
  is_json                    输出可被 json.loads
  equals_file: <相对路径>     输出等于参照文件(golden,仅唯一答案的 skill)
"""
import os, sys, re, json, argparse, subprocess, pathlib

BASE = pathlib.Path(__file__).resolve().parent.parent


def parse_case(text):
    def sect(title):
        m = re.search(rf"##\s*{re.escape(title)}\s*\n(.*?)(?=\n##\s|\Z)", text, re.S)
        return m.group(1).strip() if m else ""
    fm = {}
    if text.lstrip().startswith("---"):
        for line in text.split("---", 2)[1].splitlines():
            if ":" in line:
                k, v = line.split(":", 1); fm[k.strip()] = v.strip().strip('"')
    asserts = []
    block = sect("② 确定性断言") or sect("确定性断言")
    for line in block.splitlines():
        line = line.strip().lstrip("-").strip()
        if not line or line.startswith("`") and line.endswith("`"):
            line = line.strip("`")
        if ":" in line:
            op, arg = line.split(":", 1); asserts.append((op.strip(), arg.strip()))
        elif line in ("is_json",):
            asserts.append((line, None))
    return {"fm": fm, "input": sect("输入"), "asserts": asserts,
            "judge": sect("① LLM-judge 判据") or sect("LLM-judge 判据"),
            "golden": sect("参照输出")}


def run_assert(op, arg, out, case_dir):
    line1 = out.splitlines()[0] if out.splitlines() else ""
    try:
        if op == "contains":      return arg in out
        if op == "not_contains":  return arg not in out
        if op == "regex":         return re.search(arg, out) is not None
        if op == "regex_line1":   return re.search(arg, line1) is not None
        if op == "line1_max":     return len(line1) <= int(arg)
        if op == "min_len":       return len(out) >= int(arg)
        if op == "max_len":       return len(out) <= int(arg)
        if op == "is_json":
            json.loads(out); return True
        if op == "equals_file":
            return out.strip() == (case_dir / arg).read_text(encoding="utf-8").strip()
    except Exception:
        return False
    return None  # 未知 op


def get_output(case, runner):
    if runner:
        p = subprocess.run(runner, shell=True, input=case["input"],
                           capture_output=True, text=True, timeout=600)
        return p.stdout.strip()
    # 无 runner:用例若带"参照输出"则拿它当被测输出(纯断言自检),否则跳过
    return case.get("golden") or None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("skill")
    ap.add_argument("--runner", default=None, help="现场跑 skill 的命令;输入走 stdin,输出取 stdout")
    a = ap.parse_args()

    evdir = BASE / "队列" / a.skill / "evals"
    cases = sorted(evdir.glob("*.md")) if evdir.exists() else []
    if not cases:
        sys.exit(f"✗ {a.skill} 没有 eval 用例({evdir})。被修复的 field report 应转成这里的用例(见 evals规范 §5)。")

    total = passed = failed = skipped = 0
    print(f"=== run_eval · {a.skill} · {len(cases)} 用例 ===")
    for cf in cases:
        case = parse_case(cf.read_text(encoding="utf-8"))
        cid = case["fm"].get("case_id", cf.stem)
        out = get_output(case, a.runner)
        if out is None:
            print(f"  [{cid}] ⏭ 跳过(无 --runner 也无参照输出,无法取真实输出)"); skipped += 1; continue
        print(f"  [{cid}] 输出 {len(out)} 字 · {len(case['asserts'])} 断言")
        for op, arg in case["asserts"]:
            total += 1
            r = run_assert(op, arg, out, cf.parent)
            if r is True:
                passed += 1; print(f"      ✅ {op}: {arg or ''}")
            elif r is None:
                print(f"      ❓ 未知 op:{op}")
            else:
                failed += 1; print(f"      ❌ {op}: {arg or ''}")
        if case["judge"]:
            print(f"      ① LLM-judge 判据(需人工/judge 跑):{case['judge'][:80]}")
    print(f"\n断言:{passed}/{total} 通过,{failed} 失败,{skipped} 用例跳过(缺真实输出)。")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
