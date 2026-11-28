# -*- coding: utf-8 -*-
"""丝绸之路（初中历史）核心数据与题目生成。

内容为教学简史，仅选取教材常见的路线、城市、商品与人物，
不展开政治与宗教细节。
"""

import random
from dataclasses import dataclass
from typing import Any, List, Sequence, Tuple


@dataclass
class RouteNode:
    """陆上丝绸之路路线节点。"""

    order: int
    place: str
    region: str
    note: str


@dataclass
class City:
    """丝路关键城市。"""

    name: str
    country: str
    role: str
    fact: str


@dataclass
class Goods:
    """丝路主要商品。"""

    name: str
    origin: str
    flow: str
    impact: str


@dataclass
class Person:
    """丝路历史人物。"""

    name: str
    years: str
    deeds: str


@dataclass
class QuizItem:
    """四选一练习题。"""

    category: str
    question: str
    options: List[str]
    answer: int


@dataclass
class Question:
    """练习纸题目。"""

    kind: str
    text: str
    answer: str


ROUTE: List[RouteNode] = [
    RouteNode(1, "长安", "中国·关中", "东方起点，汉唐都城，各国使节与商队从这里出发。"),
    RouteNode(2, "河西走廊", "中国·甘肃", "连接中原与西域的咽喉通道，武威、张掖等绿洲城相继兴起。"),
    RouteNode(3, "敦煌", "中国·甘肃", "丝路东段枢纽，莫高窟壁画与藏经洞文书见证往来商旅。"),
    RouteNode(4, "楼兰", "西域·塔里木盆地", "罗布泊附近的绿洲城邦，丝路南北两道在此汇合。"),
    RouteNode(5, "撒马尔罕", "中亚·河中地区", "粟特商人的重要城市，东西方货物在此中转。"),
    RouteNode(6, "巴格达", "西亚·两河流域", "西亚贸易中心，连接陆路商道与海路商道。"),
    RouteNode(7, "罗马", "地中海沿岸", "丝路西端的重要城市，东方货物经此进入地中海世界。"),
]

ROUTE_SEGMENTS: List[Tuple[str, str, str]] = [
    ("长安", "河西走廊", "出关中平原，沿黄河西岸北上进入甘肃，即河西走廊的起点。"),
    ("河西走廊", "敦煌", "沿走廊一路西行，穿越绿洲与戈壁，抵达丝路重镇敦煌。"),
    ("敦煌", "楼兰", "出敦煌进入西域，经玉门关、阳关，抵达罗布泊附近的楼兰。"),
    ("楼兰", "撒马尔罕", "经西域翻越葱岭（帕米尔），进入中亚河中地区，抵达撒马尔罕。"),
    ("撒马尔罕", "巴格达", "由中亚继续西行，经波斯进入两河流域，抵达巴格达。"),
    ("巴格达", "罗马", "由西亚北上或西进，经地中海沿岸商路抵达罗马。"),
]

CITIES: List[City] = [
    City("长安", "中国（今陕西西安一带）", "丝绸之路东方起点，汉唐都城，各国使节与商队云集", "唐代长安城遗址出土波斯银币与西域风格器物，见证丝路往来"),
    City("敦煌", "中国（今甘肃敦煌）", "丝路东段咽喉，东西方文化交汇的枢纽", "莫高窟壁画与藏经洞文书保存大量丝路资料"),
    City("楼兰", "西域（今新疆罗布泊附近）", "绿洲城邦，丝路南道与北道交汇处", "楼兰古城遗址与“楼兰美女”干尸等考古发现"),
    City("喀什", "西域（今新疆喀什地区）", "丝路南道与北道汇合地，商贸重镇", "玄奘西行曾经过此地，古称“疏勒”"),
    City("撒马尔罕", "中亚（今乌兹别克斯坦）", "河中地区商贸中心，粟特商人活跃", "出土粟特文文书与壁画，印证东西方贸易往来"),
    City("巴格达", "西亚（今伊拉克）", "西亚贸易枢纽，连接陆路与海路商道", "阿拔斯王朝时期商贸繁荣，史书记载丝绸等东方货物"),
    City("罗马", "地中海沿岸（今意大利）", "丝路西端重要城市，东方货物集散地", "罗马贵族竞相穿着丝绸衣物，史称丝绸风靡罗马"),
    City("君士坦丁堡", "地中海沿岸（今土耳其伊斯坦布尔）", "连接欧亚的枢纽城市，丝路西段节点", "拜占庭时期是东西方贸易中心之一"),
    City("于阗", "西域（今新疆和田）", "丝路南道重要绿洲，玉石之乡", "以出产和田玉闻名，也是佛教东传的重要节点"),
    City("洛阳", "中国（今河南洛阳）", "丝路东延的重要城市，与长安并称都城", "北魏迁都洛阳后丝路贸易继续东延"),
]

GOODS: List[Goods] = [
    Goods("丝绸", "中国", "由中国向西输出至中亚、西亚与欧洲", "中国最具代表性的丝路商品，罗马人以穿丝绸为风尚，丝路因此得名"),
    Goods("瓷器", "中国", "由中国向西输出至西亚与欧洲", "中国瓷器工艺高超，深受沿线国家喜爱，成为“中国”的代名词之一"),
    Goods("茶叶", "中国", "由中国向西向北传播", "茶文化随丝路传播，日后形成全球饮茶习惯"),
    Goods("香料", "南亚与阿拉伯地区", "来自南亚与阿拉伯地区，向各方流动", "胡椒、肉桂等香料贵重如金，是丝路贸易的重要货物"),
    Goods("玻璃", "西亚与地中海沿岸", "由西亚与地中海沿岸向东输入中国", "罗马与波斯玻璃器传入中国，影响中国玻璃工艺"),
    Goods("金银器", "西亚与中亚", "由西亚与中亚向东输入中国", "金银器皿与钱币传入中国，反映丝路贸易的繁荣"),
    Goods("玉石", "西域（今新疆和田）", "由西域向东输入中国内地", "和田玉自古输入中原，是丝路南道重要商品"),
    Goods("纸张", "中国", "由中国向西传播至中亚与欧洲", "造纸术西传，纸逐渐取代羊皮纸，推动文化交流"),
    Goods("珍珠", "波斯湾与印度洋沿岸", "由波斯湾与印度洋沿岸输入中国与罗马", "珍珠是贵族喜爱的装饰，也是丝路贵重货物"),
    Goods("良马", "中亚与西域", "由中亚与西域向东输入中国", "汉唐大量引入西域良马，改良马种并促进交通与军事"),
    Goods("葡萄", "西亚与中亚", "由西亚与中亚向东传入中国", "葡萄种植与酿酒技术经丝路传入中国"),
    Goods("乐器", "中亚与西亚", "由中亚与西亚向东传入中国", "琵琶、胡琴等乐器经丝路传入，丰富中国音乐文化"),
]

PERSONS: List[Person] = [
    Person("张骞", "西汉（约公元前2世纪）", "奉汉武帝之命两次出使西域，开辟通往西域的通道，史称“凿空”，带回西域见闻，促进东西方交流"),
    Person("班超", "东汉（约公元1世纪）", "出使并经营西域三十余年，恢复汉朝与西域的联系，巩固丝路南道安全"),
    Person("玄奘", "唐代（公元7世纪）", "西行取经，沿丝路到达天竺（今印度），历时十余年，著《大唐西域记》记录沿途见闻"),
    Person("马可·波罗", "元代（公元13世纪）", "经陆上丝路来到中国，著《马可·波罗行纪》，向欧洲介绍东方见闻"),
    Person("鸠摩罗什", "东晋十六国时期（公元4世纪）", "西域龟兹高僧，经丝路来到中国内地翻译佛经，推动佛教传播"),
]


def _check_unique(names: Sequence[str], kind: str) -> None:
    """校验名称列表非空且互不重复。"""
    seen = set()
    for name in names:
        if not name:
            raise ValueError("%s名称不能为空" % kind)
        if name in seen:
            raise ValueError("%s名称重复：%s" % (kind, name))
        seen.add(name)


def _validate_module_data() -> None:
    """模块加载时校验数据完整性。"""
    if not ROUTE:
        raise ValueError("路线数据不能为空")
    for index, node in enumerate(ROUTE, 1):
        if node.order != index:
            raise ValueError("路线节点顺序不连续：第%d个节点的order为%d" % (index, node.order))
        if not node.place or not node.region or not node.note:
            raise ValueError("路线节点字段不能为空：%s" % node.place)
    if not CITIES or not GOODS or not PERSONS:
        raise ValueError("城市/商品/人物数据不能为空")
    _check_unique([node.place for node in ROUTE], "路线节点")
    _check_unique([city.name for city in CITIES], "城市")
    _check_unique([goods.name for goods in GOODS], "商品")
    _check_unique([person.name for person in PERSONS], "人物")
    for city in CITIES:
        if not (city.country and city.role and city.fact):
            raise ValueError("城市字段不能为空：%s" % city.name)
    for goods in GOODS:
        if not (goods.origin and goods.flow and goods.impact):
            raise ValueError("商品字段不能为空：%s" % goods.name)
    for person in PERSONS:
        if not (person.years and person.deeds):
            raise ValueError("人物字段不能为空：%s" % person.name)


_validate_module_data()


def normalize_name(text: str) -> str:
    """去除首尾空白并校验非空，返回规范化名称。"""
    if not isinstance(text, str):
        raise ValueError("名称必须是字符串")
    name = text.strip()
    if not name:
        raise ValueError("名称不能为空")
    return name


def _require_int(value: Any, label: str) -> int:
    """校验整数（bool 不算数值，float 必须为整数值）。"""
    if isinstance(value, bool):
        raise ValueError("%s必须是整数" % label)
    if isinstance(value, float):
        if not value.is_integer():
            raise ValueError("%s必须是整数" % label)
        value = int(value)
    if not isinstance(value, int):
        raise ValueError("%s必须是整数" % label)
    return value


def _require_range(value: int, label: str, low: int, high: int) -> int:
    """校验整数范围并返回原值。"""
    if value < low or value > high:
        raise ValueError("%s必须在%d到%d之间" % (label, low, high))
    return value


def find_city(name: str) -> City:
    """按名称查找城市，未知名称抛中文 ValueError 并列出可选名称。"""
    target = normalize_name(name)
    for city in CITIES:
        if city.name == target:
            return city
    names = "、".join(city.name for city in CITIES)
    raise ValueError("找不到城市“%s”，请从以下名称中选择：%s" % (target, names))


def find_goods(name: str) -> Goods:
    """按名称查找商品，未知名称抛中文 ValueError 并列出可选名称。"""
    target = normalize_name(name)
    for goods in GOODS:
        if goods.name == target:
            return goods
    names = "、".join(goods.name for goods in GOODS)
    raise ValueError("找不到商品“%s”，请从以下名称中选择：%s" % (target, names))


def find_person(name: str) -> Person:
    """按名称查找人物，未知名称抛中文 ValueError 并列出可选名称。"""
    target = normalize_name(name)
    for person in PERSONS:
        if person.name == target:
            return person
    names = "、".join(person.name for person in PERSONS)
    raise ValueError("找不到人物“%s”，请从以下名称中选择：%s" % (target, names))


def _route_place_names() -> List[str]:
    """路线节点名称列表。"""
    return [node.place for node in ROUTE]


def _city_names() -> List[str]:
    """城市名称列表。"""
    return [city.name for city in CITIES]


def _goods_names() -> List[str]:
    """商品名称列表。"""
    return [goods.name for goods in GOODS]


def _goods_flows() -> List[str]:
    """商品流向列表。"""
    return [goods.flow for goods in GOODS]


def _person_names() -> List[str]:
    """人物名称列表。"""
    return [person.name for person in PERSONS]


_QUIZ_POOL: List[Tuple[str, str, str, List[str]]] = [
    ("路线节点", "陆上丝绸之路由东向西的东方起点是？", "长安", _route_place_names()),
    ("路线节点", "丝绸之路西端地中海沿岸的代表节点是？", "罗马", _route_place_names()),
    ("路线节点", "丝路路线中位于中亚河中地区的节点是？", "撒马尔罕", _route_place_names()),
    ("路线节点", "下列节点中处于河西走廊与西域之间衔接地带的是？", "敦煌", _route_place_names()),
    ("路线节点", "陆上丝绸之路主干路线的第2个节点是？", "河西走廊", _route_place_names()),
    ("城市作用", "下列城市中位于地中海沿岸的是？", "罗马", _city_names()),
    ("城市作用", "哪座城市是汉唐都城，也是丝路东方起点？", "长安", _city_names()),
    ("城市作用", "莫高窟与藏经洞所在的丝路城市是？", "敦煌", _city_names()),
    ("城市作用", "粟特商人活跃的中亚商贸中心是？", "撒马尔罕", _city_names()),
    ("城市作用", "位于两河流域的西亚贸易枢纽是？", "巴格达", _city_names()),
    ("城市作用", "玄奘西行曾路过、今新疆的丝路城市是？", "喀什", _city_names()),
    ("城市作用", "以出产和田玉闻名的丝路南道绿洲城市是？", "于阗", _city_names()),
    ("城市作用", "拜占庭时期连接欧亚的枢纽城市是？", "君士坦丁堡", _city_names()),
    ("商品流向", "丝绸之路因哪种商品而得名？", "丝绸", _goods_names()),
    ("商品流向", "下列哪种商品由西亚与地中海沿岸向东输入中国？", "玻璃", _goods_names()),
    ("商品流向", "下列哪种商品原产于中国并沿丝路西传？", "瓷器", _goods_names()),
    ("商品流向", "下列商品中来自南亚与阿拉伯地区的是？", "香料", _goods_names()),
    ("商品流向", "下列商品中产自西域（今新疆）的是？", "玉石", _goods_names()),
    ("商品流向", "瓷器沿丝路的主要流向是？", "由中国向西输出至西亚与欧洲", _goods_flows()),
    ("商品流向", "葡萄种植与酿酒技术经丝路传入中国，其流向是？", "由西亚与中亚向东传入中国", _goods_flows()),
    ("商品流向", "汉唐时期引入西域良马，其商品流向是？", "由中亚与西域向东输入中国", _goods_flows()),
    ("人物事迹", "两次出使西域、史称“凿空”的是？", "张骞", _person_names()),
    ("人物事迹", "经营西域三十余年的东汉人物是？", "班超", _person_names()),
    ("人物事迹", "西行取经并著《大唐西域记》的是？", "玄奘", _person_names()),
    ("人物事迹", "著《马可·波罗行纪》向欧洲介绍东方的是？", "马可·波罗", _person_names()),
    ("人物事迹", "经丝路来到中国内地译经的西域高僧是？", "鸠摩罗什", _person_names()),
]

_QUESTION_POOL: List[Question] = [
    Question("路线排序", "请按丝绸之路由东向西的走向，将下列节点按正确顺序填入空格：长安、河西走廊、敦煌、罗马。\n填空：____ → ____ → ____ → ____", "长安 → 河西走廊 → 敦煌 → 罗马"),
    Question("路线排序", "请按丝绸之路由东向西的走向，将下列节点按正确顺序填入空格：敦煌、楼兰、撒马尔罕、巴格达。\n填空：____ → ____ → ____ → ____", "敦煌 → 楼兰 → 撒马尔罕 → 巴格达"),
    Question("路线排序", "请按丝绸之路由东向西的走向，将下列节点按正确顺序填入空格：河西走廊、敦煌、楼兰、撒马尔罕。\n填空：____ → ____ → ____ → ____", "河西走廊 → 敦煌 → 楼兰 → 撒马尔罕"),
    Question("路线排序", "请按丝绸之路由东向西的走向，将下列节点按正确顺序填入空格：楼兰、撒马尔罕、巴格达、罗马。\n填空：____ → ____ → ____ → ____", "楼兰 → 撒马尔罕 → 巴格达 → 罗马"),
    Question("路线排序", "请按由东向西的顺序，为下列7个节点填写序号1-7：长安、罗马、敦煌、撒马尔罕、楼兰、河西走廊、巴格达。\n填空：长安（ ）、河西走廊（ ）、敦煌（ ）、楼兰（ ）、撒马尔罕（ ）、巴格达（ ）、罗马（ ）", "长安1、河西走廊2、敦煌3、楼兰4、撒马尔罕5、巴格达6、罗马7"),
    Question("城市填空", "丝绸之路的东方起点是______。", "长安"),
    Question("城市填空", "______位于今中国甘肃，以莫高窟闻名，是丝路东段咽喉。", "敦煌"),
    Question("城市填空", "楼兰古城遗址位于今______（地区）。", "新疆罗布泊附近"),
    Question("城市填空", "______是丝路南道与北道的汇合地，古称疏勒，位于今新疆。", "喀什"),
    Question("城市填空", "______是粟特商人活跃的中亚商贸中心。", "撒马尔罕"),
    Question("城市填空", "西亚两河流域的贸易枢纽______连接着陆路与海路商道。", "巴格达"),
    Question("城市填空", "______是丝绸之路西端地中海沿岸的重要城市。", "罗马"),
    Question("城市填空", "拜占庭时期连接欧亚的枢纽城市是______。", "君士坦丁堡"),
    Question("城市填空", "以出产和田玉闻名的丝路南道绿洲城市是______。", "于阗"),
    Question("城市填空", "与长安并称都城、丝路东延的重要城市是______。", "洛阳"),
    Question("商品流向连线", "请为下列商品与主要流向连线（填写字母）：\n商品：1.丝绸 2.玻璃 3.香料 4.良马\n流向：甲.由中国向西输出 乙.由西亚与地中海沿岸向东输入中国 丙.来自南亚与阿拉伯地区 丁.由中亚与西域向东输入中国\n连线：1—（ ），2—（ ），3—（ ），4—（ ）", "1—甲，2—乙，3—丙，4—丁"),
    Question("商品流向连线", "请为下列商品与主要流向连线（填写字母）：\n商品：1.瓷器 2.金银器 3.玉石 4.珍珠\n流向：甲.由中国向西输出至西亚与欧洲 乙.由西亚与中亚向东输入中国 丙.由西域向东输入中国内地 丁.由波斯湾与印度洋沿岸输入中国与罗马\n连线：1—（ ），2—（ ），3—（ ），4—（ ）", "1—甲，2—乙，3—丙，4—丁"),
    Question("商品流向连线", "请为下列商品与主要流向连线（填写字母）：\n商品：1.茶叶 2.纸张 3.葡萄 4.乐器\n流向：甲.由中国向西向北传播 乙.由中国向西传播至中亚与欧洲 丙.由西亚与中亚向东传入中国 丁.由中亚与西亚向东传入中国\n连线：1—（ ），2—（ ），3—（ ），4—（ ）", "1—甲，2—乙，3—丙，4—丁"),
    Question("人物匹配", "请为下列人物与事迹连线（填写字母）：\n人物：1.张骞 2.班超 3.玄奘 4.马可·波罗\n事迹：甲.两次出使西域，史称“凿空” 乙.经营西域三十余年 丙.西行取经并著《大唐西域记》 丁.著《马可·波罗行纪》\n连线：1—（ ），2—（ ），3—（ ），4—（ ）", "1—甲，2—乙，3—丙，4—丁"),
    Question("人物匹配", "请为下列人物与事迹连线（填写字母）：\n人物：1.鸠摩罗什 2.玄奘 3.张骞 4.马可·波罗\n事迹：甲.西域高僧来华译经 乙.唐代西行天竺取经 丙.西汉出使西域打通通道 丁.元代来华并著游记\n连线：1—（ ），2—（ ），3—（ ），4—（ ）", "1—甲，2—乙，3—丙，4—丁"),
]


def make_quiz(count: int, seed: int) -> List[QuizItem]:
    """生成 count 道四选一练习题，seed 相同时结果一致。"""
    count = _require_range(_require_int(count, "题目数量"), "题目数量", 1, 30)
    seed = _require_range(_require_int(seed, "随机种子"), "随机种子", 0, 2 ** 31 - 1)
    rng = random.Random(seed)
    pool = _QUIZ_POOL
    if count <= len(pool):
        picked = rng.sample(pool, count)
    else:
        picked = rng.choices(pool, k=count)
    items: List[QuizItem] = []
    for category, question, correct, source in picked:
        others = [item for item in source if item != correct]
        distractors = rng.sample(others, 3)
        options = [correct] + list(distractors)
        rng.shuffle(options)
        items.append(QuizItem(category=category, question=question, options=options, answer=options.index(correct)))
    return items


def make_questions(count: int, seed: int) -> List[Question]:
    """生成 count 道练习纸题目，seed 相同时结果一致。"""
    count = _require_range(_require_int(count, "题目数量"), "题目数量", 1, 30)
    seed = _require_range(_require_int(seed, "随机种子"), "随机种子", 0, 2 ** 31 - 1)
    rng = random.Random(seed)
    pool = _QUESTION_POOL
    if count <= len(pool):
        picked = rng.sample(pool, count)
    else:
        picked = rng.choices(pool, k=count)
    return list(picked)
