# -*- coding: utf-8 -*-
"""丝绸之路（初中历史）命令行入口。"""

import argparse
import sys
from typing import Optional, Sequence

from silkroad.data import (
    ROUTE,
    ROUTE_SEGMENTS,
    find_city,
    find_goods,
    find_person,
    make_questions,
    make_quiz,
)
from silkroad.render import render_cards, render_demo, render_sheet


def _ensure_utf8_console() -> None:
    """尝试把 stdout / stderr 重配为 utf-8，失败则忽略。"""
    for stream in (sys.stdout, sys.stderr):
        if not hasattr(stream, "reconfigure"):
            continue
        try:
            stream.reconfigure(encoding="utf-8")
        except (ValueError, OSError):
            pass


def _write_file(path: str, content: str) -> None:
    """以 utf-8 写文件，OSError 转成中文 ValueError。"""
    try:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(content)
    except OSError as exc:
        raise ValueError("写入文件失败：%s" % exc)


def _cmd_route(args: argparse.Namespace) -> int:
    """输出陆上丝绸之路主干路线与各段说明。"""
    lines = ["陆上丝绸之路主干路线（由东向西，共%d站）：" % len(ROUTE)]
    for node in ROUTE:
        lines.append("第%d站 %s（%s）：%s" % (node.order, node.place, node.region, node.note))
    lines.append("")
    lines.append("各段走向说明：")
    for a, b, desc in ROUTE_SEGMENTS:
        lines.append("%s → %s：%s" % (a, b, desc))
    lines.append("")
    lines.append("全程大致由东向西，连接中国、中亚、西亚与地中海沿岸，是古代东西方交流的重要通道。")
    print("\n".join(lines))
    return 0


def _cmd_city(args: argparse.Namespace) -> int:
    """输出城市信息。"""
    city = find_city(args.name)
    print("城市：%s" % city.name)
    print("位置：%s" % city.country)
    print("作用：%s" % city.role)
    print("文物或史实：%s" % city.fact)
    return 0


def _cmd_goods(args: argparse.Namespace) -> int:
    """输出商品信息。"""
    goods = find_goods(args.name)
    print("商品：%s" % goods.name)
    print("产地：%s" % goods.origin)
    print("主要流向：%s" % goods.flow)
    print("影响：%s" % goods.impact)
    return 0


def _cmd_person(args: argparse.Namespace) -> int:
    """输出人物信息。"""
    person = find_person(args.name)
    print("人物：%s" % person.name)
    print("年代：%s" % person.years)
    print("事迹：%s" % person.deeds)
    return 0


def _cmd_quiz(args: argparse.Namespace) -> int:
    """输出四选一练习题与答案。"""
    items = make_quiz(args.count, args.seed)
    letters = ("A", "B", "C", "D")
    for index, item in enumerate(items, 1):
        print("第%d题（%s）：%s" % (index, item.category, item.question))
        for option_index, option in enumerate(item.options):
            print("%s. %s" % (letters[option_index], option))
        print("答案：%s" % letters[item.answer])
        print("")
    return 0


def _cmd_cards(args: argparse.Namespace) -> int:
    """生成混合学习卡片页。"""
    _write_file(args.output, render_cards())
    print("已生成卡片页：%s" % args.output)
    return 0


def _cmd_sheet(args: argparse.Namespace) -> int:
    """生成 A4 练习纸，可附带参考答案页。"""
    questions = make_questions(args.count, args.seed)
    _write_file(args.output, render_sheet(questions, args.answers))
    print("已生成练习纸：%s（共%d题）" % (args.output, len(questions)))
    return 0


def _cmd_demo(args: argparse.Namespace) -> int:
    """生成 SVG 路线示意图与双向交流示例页。"""
    _write_file(args.output, render_demo())
    print("已生成示意图：%s" % args.output)
    return 0


def _build_parser() -> argparse.ArgumentParser:
    """构建命令行参数解析器。"""
    parser = argparse.ArgumentParser(
        prog="silkroad",
        description="初中历史：丝绸之路知识查询与学习工具（教学简史，不展开政治与宗教细节）",
    )
    sub = parser.add_subparsers(dest="command", metavar="子命令")

    p_route = sub.add_parser("route", help="输出陆上丝绸之路主干路线与各段说明")
    p_route.set_defaults(func=_cmd_route)

    p_city = sub.add_parser("city", help="查询关键城市信息")
    p_city.add_argument("--name", required=True, help="城市名称，如：敦煌")
    p_city.set_defaults(func=_cmd_city)

    p_goods = sub.add_parser("goods", help="查询主要商品信息")
    p_goods.add_argument("--name", required=True, help="商品名称，如：丝绸")
    p_goods.set_defaults(func=_cmd_goods)

    p_person = sub.add_parser("person", help="查询历史人物信息")
    p_person.add_argument("--name", required=True, help="人物名称，如：张骞")
    p_person.set_defaults(func=_cmd_person)

    p_quiz = sub.add_parser("quiz", help="生成四选一练习题")
    p_quiz.add_argument("--count", type=int, default=5, help="题目数量（1-30），默认 5")
    p_quiz.add_argument("--seed", type=int, default=1, help="随机种子（0-2^31-1），默认 1")
    p_quiz.set_defaults(func=_cmd_quiz)

    p_cards = sub.add_parser("cards", help="生成城市/商品/人物混合卡片页")
    p_cards.add_argument("-o", "--output", required=True, help="输出 HTML 文件路径")
    p_cards.set_defaults(func=_cmd_cards)

    p_sheet = sub.add_parser("sheet", help="生成 A4 练习纸")
    p_sheet.add_argument("--count", type=int, default=8, help="题目数量（1-30），默认 8")
    p_sheet.add_argument("--seed", type=int, default=1, help="随机种子（0-2^31-1），默认 1")
    p_sheet.add_argument("-o", "--output", required=True, help="输出 HTML 文件路径")
    p_sheet.add_argument("--answers", action="store_true", help="附带参考答案页")
    p_sheet.set_defaults(func=_cmd_sheet)

    p_demo = sub.add_parser("demo", help="生成 SVG 路线示意图与双向交流示例页")
    p_demo.add_argument("-o", "--output", required=True, help="输出 HTML 文件路径")
    p_demo.set_defaults(func=_cmd_demo)

    return parser


def _run(args: argparse.Namespace) -> int:
    """按子命令分发执行，成功返回 0。"""
    if args.command is None:
        raise ValueError("请指定子命令：route / city / goods / person / quiz / cards / sheet / demo")
    return args.func(args)


def main(argv: Optional[Sequence[str]] = None) -> int:
    """命令行主入口。"""
    _ensure_utf8_console()
    try:
        parser = _build_parser()
        args = parser.parse_args(argv)
        return _run(args)
    except (TypeError, ValueError) as exc:
        print("错误：%s" % exc, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
