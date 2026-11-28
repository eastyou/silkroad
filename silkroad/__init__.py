# -*- coding: utf-8 -*-
"""丝绸之路（初中历史）：教学简史数据查询与学习工具。"""

from silkroad.data import (
    CITIES,
    GOODS,
    PERSONS,
    ROUTE,
    ROUTE_SEGMENTS,
    City,
    Goods,
    Person,
    Question,
    QuizItem,
    RouteNode,
    find_city,
    find_goods,
    find_person,
    make_questions,
    make_quiz,
    normalize_name,
)
from silkroad.render import render_cards, render_demo, render_sheet

__version__ = "0.1.0"

__all__ = [
    "ROUTE",
    "ROUTE_SEGMENTS",
    "CITIES",
    "GOODS",
    "PERSONS",
    "RouteNode",
    "City",
    "Goods",
    "Person",
    "QuizItem",
    "Question",
    "normalize_name",
    "find_city",
    "find_goods",
    "find_person",
    "make_quiz",
    "make_questions",
    "render_cards",
    "render_sheet",
    "render_demo",
    "__version__",
]
