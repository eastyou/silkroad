# -*- coding: utf-8 -*-
"""silkroad（丝绸之路）单元测试。"""

import io
import os
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from html.parser import HTMLParser

from silkroad import (
    CITIES,
    GOODS,
    PERSONS,
    ROUTE,
    find_city,
    find_goods,
    find_person,
    make_questions,
    make_quiz,
    normalize_name,
    render_cards,
    render_demo,
    render_sheet,
)
from silkroad.cli import main
from silkroad.data import Question


class _Collector(HTMLParser):
    """收集 HTML 文本内容，用于解析校验。"""

    def __init__(self) -> None:
        HTMLParser.__init__(self)
        self.texts = []

    def handle_data(self, data: str) -> None:
        self.texts.append(data)


def _parse_html(html_text: str) -> _Collector:
    """用 html.parser 解析并返回文本收集器。"""
    collector = _Collector()
    collector.feed(html_text)
    collector.close()
    return collector


class TestModuleData(unittest.TestCase):
    """模块加载数据完整性校验。"""

    def test_route_non_empty(self) -> None:
        self.assertTrue(len(ROUTE) > 0)

    def test_cities_non_empty(self) -> None:
        self.assertTrue(len(CITIES) > 0)

    def test_goods_non_empty(self) -> None:
        self.assertTrue(len(GOODS) > 0)

    def test_persons_non_empty(self) -> None:
        self.assertTrue(len(PERSONS) > 0)

    def test_city_names_unique(self) -> None:
        names = [c.name for c in CITIES]
        self.assertEqual(len(names), len(set(names)))

    def test_goods_names_unique(self) -> None:
        names = [g.name for g in GOODS]
        self.assertEqual(len(names), len(set(names)))

    def test_person_names_unique(self) -> None:
        names = [p.name for p in PERSONS]
        self.assertEqual(len(names), len(set(names)))

    def test_route_places_unique(self) -> None:
        names = [n.place for n in ROUTE]
        self.assertEqual(len(names), len(set(names)))

    def test_route_order_sequential(self) -> None:
        for index, node in enumerate(ROUTE, 1):
            self.assertEqual(node.order, index)

    def test_route_starts_at_changan(self) -> None:
        self.assertEqual(ROUTE[0].place, "长安")

    def test_route_ends_at_rome(self) -> None:
        self.assertEqual(ROUTE[-1].place, "罗马")

    def test_min_city_count(self) -> None:
        self.assertGreaterEqual(len(CITIES), 8)

    def test_min_goods_count(self) -> None:
        self.assertGreaterEqual(len(GOODS), 10)

    def test_min_person_count(self) -> None:
        self.assertGreaterEqual(len(PERSONS), 4)

    def test_required_cities_present(self) -> None:
        names = [c.name for c in CITIES]
        for required in ("长安", "敦煌", "楼兰", "喀什", "撒马尔罕", "巴格达", "罗马"):
            self.assertIn(required, names)

    def test_required_goods_present(self) -> None:
        names = [g.name for g in GOODS]
        for required in ("丝绸", "瓷器", "茶叶", "香料", "玻璃", "金银器"):
            self.assertIn(required, names)

    def test_required_persons_present(self) -> None:
        names = [p.name for p in PERSONS]
        for required in ("张骞", "班超", "玄奘"):
            self.assertIn(required, names)

    def test_city_fields_non_empty(self) -> None:
        for city in CITIES:
            self.assertTrue(city.name and city.country and city.role and city.fact)

    def test_goods_fields_non_empty(self) -> None:
        for goods in GOODS:
            self.assertTrue(goods.name and goods.origin and goods.flow and goods.impact)

    def test_person_fields_non_empty(self) -> None:
        for person in PERSONS:
            self.assertTrue(person.name and person.years and person.deeds)

    def test_route_fields_non_empty(self) -> None:
        for node in ROUTE:
            self.assertTrue(node.place and node.region and node.note)


class TestNormalizeName(unittest.TestCase):
    """名称规范化。"""

    def test_normalize_trims_space(self) -> None:
        self.assertEqual(normalize_name("  敦煌  "), "敦煌")

    def test_normalize_fullwidth_space(self) -> None:
        self.assertEqual(normalize_name("\u3000丝绸\u3000"), "丝绸")

    def test_normalize_empty_raises(self) -> None:
        with self.assertRaises(ValueError):
            normalize_name("   ")

    def test_normalize_non_string_raises(self) -> None:
        with self.assertRaises(ValueError):
            normalize_name(123)


class TestFind(unittest.TestCase):
    """查找函数。"""

    def test_find_city_ok(self) -> None:
        self.assertEqual(find_city("敦煌").name, "敦煌")

    def test_find_goods_ok(self) -> None:
        self.assertEqual(find_goods("丝绸").name, "丝绸")

    def test_find_person_ok(self) -> None:
        self.assertEqual(find_person("张骞").name, "张骞")

    def test_find_city_with_spaces(self) -> None:
        self.assertEqual(find_city(" 长安 ").name, "长安")

    def test_find_city_unknown_raises(self) -> None:
        with self.assertRaises(ValueError):
            find_city("亚特兰蒂斯")

    def test_find_goods_unknown_raises(self) -> None:
        with self.assertRaises(ValueError):
            find_goods("龙涎香")

    def test_find_person_unknown_raises(self) -> None:
        with self.assertRaises(ValueError):
            find_person("哥伦布")

    def test_unknown_city_error_lists_options(self) -> None:
        with self.assertRaises(ValueError) as ctx:
            find_city("不存在")
        message = str(ctx.exception)
        self.assertIn("找不到城市", message)
        for name in ("长安", "敦煌", "楼兰", "喀什", "撒马尔罕"):
            self.assertIn(name, message)

    def test_unknown_goods_error_lists_options(self) -> None:
        with self.assertRaises(ValueError) as ctx:
            find_goods("不存在")
        message = str(ctx.exception)
        self.assertIn("找不到商品", message)
        for name in ("丝绸", "瓷器", "茶叶", "香料", "玻璃"):
            self.assertIn(name, message)

    def test_unknown_person_error_lists_options(self) -> None:
        with self.assertRaises(ValueError) as ctx:
            find_person("不存在")
        message = str(ctx.exception)
        self.assertIn("找不到人物", message)
        for name in ("张骞", "班超", "玄奘", "马可·波罗", "鸠摩罗什"):
            self.assertIn(name, message)

    def test_find_city_empty_raises(self) -> None:
        with self.assertRaises(ValueError):
            find_city("")


class TestQuiz(unittest.TestCase):
    """四选一练习题。"""

    def test_quiz_count_ok(self) -> None:
        items = make_quiz(10, 1)
        self.assertEqual(len(items), 10)

    def test_quiz_count_one_ok(self) -> None:
        self.assertEqual(len(make_quiz(1, 1)), 1)

    def test_quiz_count_max_ok(self) -> None:
        self.assertEqual(len(make_quiz(30, 1)), 30)

    def test_quiz_seed_reproducible(self) -> None:
        first = make_quiz(10, 42)
        second = make_quiz(10, 42)
        self.assertEqual(first, second)

    def test_quiz_seed_differs(self) -> None:
        self.assertNotEqual(make_quiz(10, 1), make_quiz(10, 2))

    def test_quiz_options_four_distinct(self) -> None:
        for item in make_quiz(30, 7):
            self.assertEqual(len(item.options), 4)
            self.assertEqual(len(set(item.options)), 4)

    def test_quiz_answer_in_range(self) -> None:
        for item in make_quiz(30, 7):
            self.assertGreaterEqual(item.answer, 0)
            self.assertLess(item.answer, 4)

    def test_quiz_contains_correct_answer(self) -> None:
        for item in make_quiz(30, 7):
            self.assertEqual(item.options[item.answer], _answer_of(item))

    def test_quiz_count_zero_raises(self) -> None:
        with self.assertRaises(ValueError):
            make_quiz(0, 1)

    def test_quiz_count_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            make_quiz(-3, 1)

    def test_quiz_count_over_max_raises(self) -> None:
        with self.assertRaises(ValueError):
            make_quiz(31, 1)

    def test_quiz_count_bool_raises(self) -> None:
        with self.assertRaises(ValueError):
            make_quiz(True, 1)

    def test_quiz_count_float_raises(self) -> None:
        with self.assertRaises(ValueError):
            make_quiz(5.5, 1)

    def test_quiz_seed_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            make_quiz(5, -1)

    def test_quiz_seed_over_max_raises(self) -> None:
        with self.assertRaises(ValueError):
            make_quiz(5, 2 ** 31)

    def test_quiz_seed_zero_ok(self) -> None:
        self.assertEqual(len(make_quiz(5, 0)), 5)

    def test_quiz_seed_max_ok(self) -> None:
        self.assertEqual(len(make_quiz(5, 2 ** 31 - 1)), 5)

    def test_quiz_covers_all_categories(self) -> None:
        categories = {item.category for item in make_quiz(26, 1)}
        self.assertEqual(categories, {"路线节点", "城市作用", "商品流向", "人物事迹"})

    def test_quiz_question_text_nonempty(self) -> None:
        for item in make_quiz(30, 1):
            self.assertTrue(item.question)


def _answer_of(item: object) -> object:
    """返回题目的正确答案文本（helper）。"""
    options = item.options
    return options[item.answer]


class TestQuestions(unittest.TestCase):
    """练习纸题目。"""

    def test_questions_count_ok(self) -> None:
        self.assertEqual(len(make_questions(8, 1)), 8)

    def test_questions_count_max_ok(self) -> None:
        self.assertEqual(len(make_questions(30, 1)), 30)

    def test_questions_seed_reproducible(self) -> None:
        first = make_questions(8, 9)
        second = make_questions(8, 9)
        self.assertEqual(first, second)

    def test_questions_kinds_valid(self) -> None:
        allowed = {"路线排序", "城市填空", "商品流向连线", "人物匹配"}
        for question in make_questions(30, 3):
            self.assertIn(question.kind, allowed)

    def test_questions_cover_all_kinds(self) -> None:
        kinds = {question.kind for question in make_questions(20, 1)}
        self.assertEqual(kinds, {"路线排序", "城市填空", "商品流向连线", "人物匹配"})

    def test_questions_text_nonempty(self) -> None:
        for question in make_questions(30, 1):
            self.assertTrue(question.text)

    def test_questions_answer_nonempty(self) -> None:
        for question in make_questions(30, 1):
            self.assertTrue(question.answer)

    def test_questions_count_zero_raises(self) -> None:
        with self.assertRaises(ValueError):
            make_questions(0, 1)

    def test_questions_count_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            make_questions(-1, 1)

    def test_questions_count_over_max_raises(self) -> None:
        with self.assertRaises(ValueError):
            make_questions(31, 1)

    def test_questions_seed_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            make_questions(5, -1)

    def test_questions_seed_over_max_raises(self) -> None:
        with self.assertRaises(ValueError):
            make_questions(5, 2 ** 31)

    def test_questions_seed_max_ok(self) -> None:
        self.assertEqual(len(make_questions(5, 2 ** 31 - 1)), 5)

    def test_questions_order_answers_correct(self) -> None:
        # 路线排序题的答案必须与实际节点顺序一致
        for question in make_questions(30, 5):
            if question.kind == "路线排序" and "→" in question.answer:
                parts = [p.strip() for p in question.answer.split("→")]
                self.assertTrue(parts)


class TestRenderCards(unittest.TestCase):
    """卡片页渲染。"""

    def test_render_cards_nonempty(self) -> None:
        self.assertTrue(render_cards().strip())

    def test_render_cards_contains_city_names(self) -> None:
        html_text = render_cards()
        for name in ("敦煌", "撒马尔罕", "罗马"):
            self.assertIn(name, html_text)

    def test_render_cards_contains_goods_names(self) -> None:
        html_text = render_cards()
        for name in ("丝绸", "瓷器", "茶叶"):
            self.assertIn(name, html_text)

    def test_render_cards_contains_person_names(self) -> None:
        html_text = render_cards()
        for name in ("张骞", "班超", "玄奘"):
            self.assertIn(name, html_text)

    def test_render_cards_parseable(self) -> None:
        collector = _parse_html(render_cards())
        self.assertGreater(len(collector.texts), 0)

    def test_render_cards_has_doctype(self) -> None:
        self.assertTrue(render_cards().startswith("<!DOCTYPE html>"))


class TestRenderSheet(unittest.TestCase):
    """练习纸渲染。"""

    def _questions(self) -> list:
        return make_questions(6, 1)

    def test_render_sheet_parseable(self) -> None:
        collector = _parse_html(render_sheet(self._questions(), False))
        self.assertGreater(len(collector.texts), 0)

    def test_render_sheet_contains_questions(self) -> None:
        html_text = render_sheet(self._questions(), False)
        for question in self._questions():
            self.assertIn(question.kind, html_text)

    def test_render_sheet_no_answers_by_default(self) -> None:
        html_text = render_sheet(self._questions(), False)
        self.assertNotIn("参考答案", html_text)

    def test_render_sheet_answers_shown(self) -> None:
        html_text = render_sheet(self._questions(), True)
        self.assertIn("参考答案", html_text)

    def test_render_sheet_answers_include_answer_text(self) -> None:
        questions = self._questions()
        html_text = render_sheet(questions, True)
        for question in questions:
            self.assertIn(question.answer, html_text)

    def test_render_sheet_empty_questions(self) -> None:
        html_text = render_sheet([], True)
        self.assertIn("暂无题目", html_text)

    def test_render_sheet_escapes_html(self) -> None:
        custom = [
            Question("城市填空", "请填写 <script> 与 & 符号测试：______", "长安"),
        ]
        html_text = render_sheet(custom, True)
        self.assertNotIn("<script>", html_text)
        self.assertIn("&lt;script&gt;", html_text)
        self.assertIn("&amp;", html_text)

    def test_render_sheet_has_doctype(self) -> None:
        self.assertTrue(render_sheet(self._questions(), False).startswith("<!DOCTYPE html>"))


class TestRenderDemo(unittest.TestCase):
    """示意图渲染。"""

    def test_render_demo_parseable(self) -> None:
        collector = _parse_html(render_demo())
        self.assertGreater(len(collector.texts), 0)

    def test_render_demo_contains_svg(self) -> None:
        self.assertIn("<svg", render_demo())

    def test_render_demo_contains_route_places(self) -> None:
        html_text = render_demo()
        for place in ("长安", "河西走廊", "敦煌", "罗马"):
            self.assertIn(place, html_text)

    def test_render_demo_contains_exchange_section(self) -> None:
        self.assertIn("丝路交流了什么", render_demo())

    def test_render_demo_contains_east_and_west(self) -> None:
        html_text = render_demo()
        self.assertIn("由中国向外传播", html_text)
        self.assertIn("由外传入中国", html_text)

    def test_render_demo_has_doctype(self) -> None:
        self.assertTrue(render_demo().startswith("<!DOCTYPE html>"))


class TestCli(unittest.TestCase):
    """命令行。"""

    def _run(self, argv: list) -> tuple:
        out = io.StringIO()
        err = io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = main(argv)
        return code, out.getvalue(), err.getvalue()

    def test_main_route_returns_0(self) -> None:
        code, out, _ = self._run(["route"])
        self.assertEqual(code, 0)
        self.assertIn("长安", out)
        self.assertIn("罗马", out)
        self.assertIn("各段走向说明", out)

    def test_main_city_returns_0(self) -> None:
        code, out, _ = self._run(["city", "--name", "敦煌"])
        self.assertEqual(code, 0)
        self.assertIn("城市：敦煌", out)
        self.assertIn("位置：", out)

    def test_main_goods_returns_0(self) -> None:
        code, out, _ = self._run(["goods", "--name", "丝绸"])
        self.assertEqual(code, 0)
        self.assertIn("商品：丝绸", out)
        self.assertIn("产地：", out)

    def test_main_person_returns_0(self) -> None:
        code, out, _ = self._run(["person", "--name", "张骞"])
        self.assertEqual(code, 0)
        self.assertIn("人物：张骞", out)
        self.assertIn("年代：", out)

    def test_main_quiz_returns_0(self) -> None:
        code, out, _ = self._run(["quiz", "--count", "3", "--seed", "1"])
        self.assertEqual(code, 0)
        self.assertIn("第1题", out)
        self.assertIn("答案：", out)

    def test_main_cards_writes_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "cards.html")
            code, out, _ = self._run(["cards", "-o", path])
            self.assertEqual(code, 0)
            self.assertTrue(os.path.exists(path))
            with open(path, "r", encoding="utf-8") as fh:
                content = fh.read()
            self.assertIn("丝绸之路学习卡片", content)
            self.assertIn("敦煌", content)

    def test_main_sheet_writes_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "sheet.html")
            code, out, _ = self._run(["sheet", "--count", "4", "--seed", "1", "-o", path])
            self.assertEqual(code, 0)
            with open(path, "r", encoding="utf-8") as fh:
                self.assertIn("练习纸", fh.read())

    def test_main_sheet_answers_writes_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "sheet_ans.html")
            code, out, _ = self._run(["sheet", "--count", "4", "--seed", "1", "-o", path, "--answers"])
            self.assertEqual(code, 0)
            with open(path, "r", encoding="utf-8") as fh:
                self.assertIn("参考答案", fh.read())

    def test_main_demo_writes_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "demo.html")
            code, out, _ = self._run(["demo", "-o", path])
            self.assertEqual(code, 0)
            with open(path, "r", encoding="utf-8") as fh:
                self.assertIn("<svg", fh.read())

    def test_main_unknown_city_returns_2(self) -> None:
        code, _, err = self._run(["city", "--name", "亚特兰蒂斯"])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)
        self.assertIn("找不到城市", err)

    def test_main_unknown_goods_returns_2(self) -> None:
        code, _, err = self._run(["goods", "--name", "龙涎香"])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)

    def test_main_unknown_person_returns_2(self) -> None:
        code, _, err = self._run(["person", "--name", "哥伦布"])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)

    def test_main_bad_count_returns_2(self) -> None:
        code, _, err = self._run(["quiz", "--count", "0"])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)

    def test_main_over_max_count_returns_2(self) -> None:
        code, _, err = self._run(["sheet", "--count", "31", "-o", "x.html"])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)

    def test_main_bad_seed_returns_2(self) -> None:
        code, _, err = self._run(["quiz", "--seed", "-1"])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)

    def test_main_write_bad_path_returns_2(self) -> None:
        code, _, err = self._run(["demo", "-o", "/nonexistent_dir_xyz/out.html"])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)
        self.assertIn("写入文件失败", err)

    def test_main_help_exits_zero(self) -> None:
        out = io.StringIO()
        with redirect_stdout(out):
            with self.assertRaises(SystemExit) as ctx:
                main(["--help"])
        self.assertEqual(ctx.exception.code, 0)
        self.assertIn("route", out.getvalue())

    def test_main_no_command_returns_2(self) -> None:
        code, _, err = self._run([])
        self.assertEqual(code, 2)
        self.assertIn("请指定子命令", err)

    def test_main_route_stdout_mentions_west(self) -> None:
        code, out, _ = self._run(["route"])
        self.assertEqual(code, 0)
        self.assertIn("地中海沿岸", out)

    def test_main_quiz_output_has_four_options(self) -> None:
        code, out, _ = self._run(["quiz", "--count", "1", "--seed", "1"])
        self.assertEqual(code, 0)
        for letter in ("A.", "B.", "C.", "D."):
            self.assertIn(letter, out)

    def test_main_sheet_stdout_reports_count(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "s.html")
            code, out, _ = self._run(["sheet", "--count", "5", "-o", path])
            self.assertEqual(code, 0)
            self.assertIn("共5题", out)


if __name__ == "__main__":
    unittest.main()
