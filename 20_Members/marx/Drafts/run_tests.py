#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
run_tests.py — entity_scan + style_linter 的确定性回归测试套件(零依赖)

【这是什么】
  把前两轮实测里"手动 bash 验证过"的用例固化成可重复的 unittest 回归:
    · entity_scan:别名冲突 / 孤儿 / 跨实体子串污染 / narration-only 剥元文本 / 别名拆分
    · style_linter:翻译腔判红 / 干净短句判过 / 虚词密度 / 句长 / 对白占比 / 确定性
    · 两个"实测中修掉的真 bug"专门立回归桩,改坏立刻红:
        REG-1  对白识别必须认直引号 "..."(初版只认全角,恒为 0)
        REG-2  narration-only 必须剥掉表格行(否则元标签"女主"虚高)
    · 端到端:style_linter 失败稿退出码=2(当门用)、真实正文不报错

【为什么】 提案反复要求"确定性回归断言 / run_eval.py";被修复的问题→永久 eval 用例。
  LLM-judge 会漂移,这层只放**确定性**断言,可重复、可 CI。

【跨平台】 Python 3.8+ 纯标准库(unittest),零依赖。入口写 python。
【用法】 python run_tests.py            # 跑全部,退出码 0=全绿
        python run_tests.py -v         # 详细
【治理】 Drafts 草稿;两个被测脚本也在 Drafts。未碰 skills / canon / git。
"""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import entity_scan as es      # noqa: E402
import style_linter as sl     # noqa: E402
import ai_slop_gate as gate   # noqa: E402


def ent(name, aliases):
    """构造一个 entity dict(绕开磁盘,直接测核心逻辑)。"""
    return {"name": name, "aliases": set([name] + list(aliases)), "file": None}


# ───────────────────────── entity_scan ─────────────────────────
class TestEntityScan(unittest.TestCase):

    def test_alias_collision(self):
        ents = [ent("影子", ["阿七"]), ent("沈七", ["阿七"])]
        col = es.alias_collisions(ents)
        self.assertIn("阿七", col)
        self.assertEqual(col["阿七"], ["影子", "沈七"])

    def test_no_false_collision(self):
        ents = [ent("影子", ["小影"]), ent("沈七", ["阿七"])]
        self.assertEqual(es.alias_collisions(ents), {})

    def test_orphan_detection(self):
        ents = [ent("林晓", []), ent("幽灵", [])]
        prose = [("ch1.md", "林晓走过来。")]
        rows = es.scan(ents, prose, linked_check=False)
        orphans = [r["name"] for r in rows if r["total"] == 0]
        self.assertIn("幽灵", orphans)
        self.assertNotIn("林晓", orphans)

    def test_substring_pollution_warns(self):
        ents = [ent("老周", ["周哥"]), ent("周", [])]
        pairs = es.substring_warnings(ents, min_len=1)
        # "周" 是 "周哥"/"老周" 的子串 → 至少一条告警
        self.assertTrue(any(a == "周" for a, ea, b, eb in pairs))

    def test_per_alias_breakdown(self):
        ents = [ent("林雯", ["女主"])]
        prose = [("ch1.md", "林雯。女主。女主。女主。")]
        rows = es.scan(ents, prose, linked_check=False)
        pa = rows[0]["per_alias"]
        self.assertEqual(pa["林雯"], 1)
        self.assertEqual(pa["女主"], 3)
        self.assertEqual(rows[0]["total"], 4)

    def test_count_substring(self):
        total, detail = es.count_in("阿七阿七阿七", {"阿七"})
        self.assertEqual(total, 3)

    # —— REG-2:narration-only 必须剥表格,否则元标签"女主"虚高 ——
    def test_REG2_strip_meta_removes_table(self):
        body = "她慢慢走。\n| 角色 | 女主 |\n## 标题 女主\n> 引用 女主\n正文里没有那个词。"
        stripped = es.strip_meta(body)
        self.assertIn("她慢慢走", stripped)
        self.assertEqual(stripped.count("女主"), 0,
                         "表格/标题/引用里的'女主'应被 strip_meta 全部剥掉")

    def test_strip_meta_keeps_narration(self):
        body = "第一行叙事。\n\n第二行叙事，带「对白」。"
        stripped = es.strip_meta(body)
        self.assertIn("第一行叙事", stripped)
        self.assertIn("对白", stripped)

    def test_extract_aliases_inline(self):
        self.assertEqual(es.extract_aliases('aliases: [小阿, "阿七"]'),
                         ["小阿", "阿七"])

    def test_extract_aliases_block(self):
        fm = "aliases:\n  - 老鬼\n  - 鬼爷\ntags: [x]"
        self.assertEqual(es.extract_aliases(fm), ["老鬼", "鬼爷"])


# ───────────────────────── style_linter ─────────────────────────
TRANSLATIONESE = (
    "他缓慢地、几乎是不情愿地走着，仿佛他的双腿是被某种他自己也无法理解的、"
    "来自远方的力量所牵引着的。那扇被岁月侵蚀了的、油漆早已剥落了的门，"
    "在他的面前静静地矗立着，像是在等待着什么。"
)
CLEAN_SHORT = "她没说话。门开了。风很冷。她笑了一下。走出去。"


class TestStyleLinter(unittest.TestCase):

    def _named(self, asserts):
        return {name: (ok, detail) for name, ok, detail in asserts}

    def test_translationese_fails_function_word_density(self):
        m = sl.measure(TRANSLATIONESE, sl.DEFAULT_CARD)
        a = self._named(sl.assertions(m, sl.DEFAULT_CARD))
        self.assertFalse(a["虚词密度(翻译腔)"][0],
                         "翻译腔样例虚词密度应超上限判红")

    def test_translationese_fails_sentence_length(self):
        m = sl.measure(TRANSLATIONESE, sl.DEFAULT_CARD)
        self.assertGreater(m["平均句字数"], 26,
                           "欧化长句平均句长应明显偏高")

    def test_clean_short_passes_tuned_card(self):
        card = dict(sl.DEFAULT_CARD)
        card.update({"平均句字数": 6, "句长容忍带": 0.6,
                     "虚词密度上限": 0.15, "对白占比": 0.0,
                     "对白占比容忍带": 1.0})
        m = sl.measure(CLEAN_SHORT, card)
        a = self._named(sl.assertions(m, card))
        self.assertTrue(a["平均句长达标"][0])
        self.assertTrue(a["虚词密度(翻译腔)"][0])

    def test_banned_word_hit(self):
        m = sl.measure("他然后走了。其实没什么。", sl.DEFAULT_CARD)
        self.assertIn("然后", m["禁用词命中"])
        self.assertIn("其实", m["禁用词命中"])

    # —— REG-1:对白必须认直引号 "..."(初版只认全角,实测恒为 0)——
    def test_REG1_dialogue_straight_quotes(self):
        m = sl.measure('她转头：“算了。”他说"好"。', sl.DEFAULT_CARD)
        self.assertGreater(m["对白占比"], 0.0,
                           "直引号 \"...\" 与全角“”都应被识别为对白")

    def test_dialogue_fullwidth_corner_quotes(self):
        m = sl.measure("他说「你好」，她答「再见」。", sl.DEFAULT_CARD)
        self.assertGreater(m["对白占比"], 0.0)

    def test_no_dialogue_is_zero(self):
        m = sl.measure("她走了。门关上。天黑了。", sl.DEFAULT_CARD)
        self.assertEqual(m["对白占比"], 0.0)

    def test_determinism(self):
        a = sl.measure(TRANSLATIONESE, sl.DEFAULT_CARD)
        b = sl.measure(TRANSLATIONESE, sl.DEFAULT_CARD)
        self.assertEqual(a, b, "同输入两次度量必须完全一致")

    def test_sentence_split_ignores_empty(self):
        # 纯标点/空白不应算句
        self.assertEqual(sl.split_sentences("。。。\n\n"), [])
        self.assertEqual(len(sl.split_sentences("一句话。又一句！第三句？")), 3)

    def test_load_card_parsing(self):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False,
                                         encoding="utf-8") as f:
            f.write("# 注释\n平均句字数=12\n禁用词=然后, 其实，仿佛\n")
            path = f.name
        card = sl.load_card(path)
        Path(path).unlink()
        self.assertEqual(card["平均句字数"], 12.0)
        self.assertEqual(card["禁用词"], ["然后", "其实", "仿佛"])


# ───────────────────────── ai_slop_gate(杀手锏四)─────────────────────────
# 提案正负 eval(翻译腔必标红 / 干净必通过)
SLOP_TRANSLATIONESE = ("他被那种无法言说的悲伤所笼罩，仿佛整个世界的重量都压在了"
                       "他的肩膀上，这是一个不争的事实。")
SLOP_CLEAN = "他没说话。剑收回鞘里，血珠顺着刃口滴下，一滴，两滴。"
SLOP_PURPLE = "他气宇轩昂，风度翩翩，谈笑风生，挥斥方遒，指点江山，激扬文字。"
# 实测误报根因:动作小句排比(像 跑鞋),绝不能判堆砌
ACTION_CLAUSES = "脚下一滑，摔了一下，她爬起来，她继续跑。"
# 意识流长句(的-稀疏),绝不能判欧化
STREAM = ("她想她要先跑完她想她也不知道为什么先跑完她想可能跑完了"
          "就什么都解决了她想可能她想可能她想可能她想。")


class TestAiSlopGate(unittest.TestCase):

    def test_translationese_flagged(self):
        r = gate.analyze(SLOP_TRANSLATIONESE, gate.DEFAULTS)
        self.assertGreaterEqual(r["套话总数"], 2, "提案要求套话命中 >= 2")
        self.assertIn("翻译腔嫌疑", r["判定"])

    def test_clean_passes(self):
        r = gate.analyze(SLOP_CLEAN, gate.DEFAULTS)
        self.assertEqual(r["判定"], ["通过"], "干净短句不该被误杀")

    def test_purple_flagged(self):
        r = gate.analyze(SLOP_PURPLE, gate.DEFAULTS)
        self.assertGreaterEqual(r["成语式最长run"], 4)
        self.assertIn("堆砌嫌疑", r["判定"])

    def test_bei_suo_detected(self):
        self.assertTrue(gate.BEI_SUO_RE.search("被命运所捉弄"))

    # —— REG-5:成语检测必须排除动作小句(实测 跑鞋 误报根因)——
    def test_REG5_action_clauses_not_purple(self):
        r = gate.analyze(ACTION_CLAUSES, gate.DEFAULTS)
        self.assertNotIn("堆砌嫌疑", r["判定"],
                         "含'她/了/一'的动作小句不是成语轰炸,不能判堆砌")
        self.assertEqual(r["成语式短语数"], 0)

    # —— REG-6:欧化长句必须叠加"的"密度,纯长(意识流)不算 ——
    def test_REG6_stream_not_ouhua(self):
        r = gate.analyze(STREAM, gate.DEFAULTS)
        self.assertEqual(len(r["欧化长句"]), 0,
                         "的-稀疏的意识流长句不是欧化,不能判翻译腔")
        self.assertNotIn("翻译腔嫌疑", r["判定"])

    def test_ouhua_de_heavy_flagged(self):
        # 长(>45字)+ 的-密集(名词化堆叠)才算欧化
        s = ("他被那种无法用任何语言来准确表达的、深深的、无法摆脱的、来自灵魂最深处的、"
             "属于他自己的孤独的情绪所紧紧地包围着的那种难以名状的感觉。")
        r = gate.analyze(s, gate.DEFAULTS)
        self.assertGreaterEqual(len(r["欧化长句"]), 1,
                                f"长+的密集应判欧化;实测句数据 {r['欧化长句']}")

    def test_idiom_like_helper(self):
        self.assertTrue(gate.is_idiom_like("气宇轩昂"))   # 成语
        self.assertFalse(gate.is_idiom_like("她爬起来"))  # 含"她/来"
        self.assertFalse(gate.is_idiom_like("摔了一下"))  # 含"了/一"
        self.assertFalse(gate.is_idiom_like("三个字"))    # 非 4 字

    def test_determinism(self):
        a = gate.analyze(SLOP_TRANSLATIONESE, gate.DEFAULTS)
        b = gate.analyze(SLOP_TRANSLATIONESE, gate.DEFAULTS)
        self.assertEqual(a, b)


# ───────────────────────── 端到端 / 门 ─────────────────────────
class TestGatesEndToEnd(unittest.TestCase):

    def _run(self, script, *args):
        return subprocess.run(
            [sys.executable, str(HERE / script), *args],
            capture_output=True, text=True)

    def test_style_linter_gate_exit2_on_fail(self):
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False,
                                         encoding="utf-8") as f:
            f.write(TRANSLATIONESE)
            path = f.name
        r = self._run("style_linter.py", "--prose", path, "--json")
        Path(path).unlink()
        self.assertEqual(r.returncode, 2, "失败稿应退出码 2(当门用)")

    def test_style_linter_gate_exit0_on_pass(self):
        # 自包含:宽容忍带的卡 + 一段满足它的样例,专测"无失败→退出码 0"的门机制
        # (不依赖具体阈值校准,避免把阈值校准的偶然失败混进门测试)
        prose = '她站在门口看了很久。"你来了。"他轻声说。天色慢慢暗下来。"走吧。"她点头。'
        card_txt = ("平均句字数=8\n句长容忍带=0.9\n虚词密度上限=0.30\n"
                    "对白占比=0.2\n对白占比容忍带=0.9\n禁用词=绝不出现的词\n")
        with tempfile.TemporaryDirectory() as d:
            pp = Path(d) / "p.md"
            cc = Path(d) / "card.txt"
            pp.write_text(prose, encoding="utf-8")
            cc.write_text(card_txt, encoding="utf-8")
            r = self._run("style_linter.py", "--prose", str(pp), "--card", str(cc))
        self.assertEqual(r.returncode, 0,
                         f"宽卡+匹配样例应退出码 0;stdout:\n{r.stdout}")

    def test_entity_scan_runs_on_real_fixture(self):
        story = HERE / "entity_scan-test" / "跑鞋-prose"
        ents = HERE / "entity_scan-test" / "跑鞋-canon试点"
        if not (story.is_dir() and ents.is_dir()):
            self.skipTest("跑鞋 fixture 不在,跳过")
        r = self._run("entity_scan.py", "--story-dir", str(story),
                      "--entity-dir", str(ents), "--narration-only")
        self.assertEqual(r.returncode, 0)
        self.assertIn("出现统计", r.stdout)
        self.assertIn("林晓", r.stdout)

    def test_ai_slop_gate_exit2_on_slop(self):
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False,
                                         encoding="utf-8") as f:
            f.write(SLOP_TRANSLATIONESE)
            path = f.name
        r = self._run("ai_slop_gate.py", "--prose", path, "--json")
        Path(path).unlink()
        self.assertEqual(r.returncode, 2, "AI 味稿应退出码 2(当门用)")

    def test_ai_slop_gate_exit0_on_clean(self):
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False,
                                         encoding="utf-8") as f:
            f.write(SLOP_CLEAN)
            path = f.name
        r = self._run("ai_slop_gate.py", "--prose", path, "--json")
        Path(path).unlink()
        self.assertEqual(r.returncode, 0)

    # —— REG-7(头条):真实人类已审稿必须通过 AI 味门(校准基线)——
    def test_REG7_real_human_prose_passes(self):
        for rel in ("跑鞋-prose/跑鞋小说.md", "充电宝-prose/充电宝小说.md"):
            fx = HERE / "entity_scan-test" / rel
            if not fx.is_file():
                self.skipTest(f"{rel} fixture 不在")
            r = self._run("ai_slop_gate.py", "--prose", str(fx),
                          "--narration-only", "--json")
            self.assertEqual(r.returncode, 0,
                             f"人类已审稿 {rel} 不该被 AI 味门误杀;stdout:\n{r.stdout}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
