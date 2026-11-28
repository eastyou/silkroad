# -*- coding: utf-8 -*-
"""丝绸之路 HTML / SVG 渲染（卡片、练习纸、示意图）。

全部使用字符串拼接与 html.escape，不依赖第三方库。
"""

import html
from typing import List, Sequence, Tuple

from silkroad.data import CITIES, GOODS, PERSONS, ROUTE, Question


def _esc(text: str) -> str:
    """转义 HTML 文本。"""
    return html.escape(text)


def _esc_br(text: str) -> str:
    """转义并把换行转成 <br>。"""
    return html.escape(text).replace("\n", "<br>") if text else ""


_CARD_STYLE = (
    "<style>\n"
    "body{font-family:'PingFang SC','Microsoft YaHei',sans-serif;margin:24px;background:#f7f4ec;color:#333}\n"
    "h1{color:#8b5a2b;text-align:center}\n"
    ".intro{text-align:center;color:#666;margin-bottom:20px}\n"
    ".grid{display:flex;flex-wrap:wrap;gap:16px;justify-content:center}\n"
    ".card{width:240px;height:200px;perspective:800px;cursor:pointer}\n"
    ".card .face{position:absolute;width:100%;height:100%;border:1px solid #d9c9a3;border-radius:10px;"
    "box-shadow:0 2px 6px rgba(0,0,0,.15);display:flex;flex-direction:column;justify-content:center;"
    "align-items:center;padding:12px;box-sizing:border-box;transition:transform .4s;backface-visibility:hidden;background:#fff}\n"
    ".card .front{background:#8b5a2b;color:#fff}\n"
    ".card .front h3{margin:0;font-size:22px}\n"
    ".card .front .tag{margin-top:8px;font-size:12px;background:rgba(255,255,255,.25);border-radius:8px;padding:2px 10px}\n"
    ".card .back{transform:rotateY(180deg);align-items:flex-start;color:#333}\n"
    ".card:hover .face.front{transform:rotateY(180deg)}\n"
    ".card:hover .face.back{transform:rotateY(360deg)}\n"
    ".back p{margin:4px 0;font-size:13px;line-height:1.5}\n"
    ".back b{color:#8b5a2b}\n"
    "</style>\n"
)


def _card_html(tag: str, name: str, pairs: Sequence[Tuple[str, str]]) -> str:
    """生成一张翻转卡片（正面名称，背面要点）。"""
    back_parts = []
    for label, value in pairs:
        back_parts.append("<p><b>%s：</b>%s</p>" % (_esc(label), _esc(value)))
    parts = [
        '<div class="card">',
        '<div class="face front"><h3>%s</h3><span class="tag">%s</span></div>' % (_esc(name), _esc(tag)),
        '<div class="face back">%s</div>' % "".join(back_parts),
        "</div>",
    ]
    return "".join(parts)


def render_cards() -> str:
    """生成城市/商品/人物混合学习卡片页。"""
    parts: List[str] = []
    parts.append("<!DOCTYPE html>")
    parts.append('<html lang="zh-CN">')
    parts.append("<head>")
    parts.append('<meta charset="utf-8">')
    parts.append("<title>丝绸之路学习卡片</title>")
    parts.append(_CARD_STYLE)
    parts.append("</head>")
    parts.append("<body>")
    parts.append("<h1>丝绸之路学习卡片</h1>")
    parts.append('<p class="intro">城市、商品与人物混合卡片：正面为名称，背面为要点。悬停卡片可翻转查看。</p>')
    parts.append('<div class="grid">')
    for city in CITIES:
        parts.append(_card_html("城市", city.name, [("位置", city.country), ("作用", city.role), ("文物或史实", city.fact)]))
    for goods in GOODS:
        parts.append(_card_html("商品", goods.name, [("产地", goods.origin), ("主要流向", goods.flow), ("影响", goods.impact)]))
    for person in PERSONS:
        parts.append(_card_html("人物", person.name, [("年代", person.years), ("事迹", person.deeds)]))
    parts.append("</div>")
    parts.append("</body></html>")
    return "\n".join(parts)


_SHEET_STYLE = (
    "<style>\n"
    "body{font-family:'PingFang SC','Microsoft YaHei',sans-serif;margin:0 auto;width:210mm;padding:20mm;color:#333}\n"
    "h1{color:#8b5a2b;text-align:center;margin-bottom:4px}\n"
    ".meta{text-align:center;color:#666;font-size:14px;margin-bottom:18px}\n"
    ".question{border:1px dashed #d9c9a3;border-radius:8px;padding:12px 14px;margin-bottom:14px;page-break-inside:avoid}\n"
    ".qtext{font-size:15px;line-height:1.7;margin:0 0 12px}\n"
    ".qtext b{color:#8b5a2b}\n"
    ".lines{border-bottom:1px solid #999;height:26px}\n"
    ".answers{border:1px solid #8b5a2b;border-radius:8px;padding:12px 16px;margin-top:24px;page-break-before:always}\n"
    ".answers h2{color:#8b5a2b;margin-top:0}\n"
    ".answers p{font-size:14px;line-height:1.8;margin:4px 0}\n"
    "@media print{body{width:auto}}\n"
    "</style>\n"
)


def render_sheet(questions: Sequence[Question], answers: bool) -> str:
    """生成 A4 练习纸，可选附带参考答案页。"""
    parts: List[str] = []
    parts.append("<!DOCTYPE html>")
    parts.append('<html lang="zh-CN">')
    parts.append("<head>")
    parts.append('<meta charset="utf-8">')
    parts.append("<title>丝绸之路练习纸</title>")
    parts.append(_SHEET_STYLE)
    parts.append("</head>")
    parts.append("<body>")
    parts.append("<h1>丝绸之路练习纸</h1>")
    parts.append('<p class="meta">姓名：____________　日期：____________</p>')
    if not questions:
        parts.append('<p>暂无题目。</p>')
    for index, question in enumerate(questions, 1):
        parts.append('<div class="question">')
        parts.append('<p class="qtext"><b>%d.【%s】</b><br>%s</p>' % (index, _esc(question.kind), _esc_br(question.text)))
        parts.append('<div class="lines"></div>')
        parts.append("</div>")
    if answers:
        parts.append('<section class="answers">')
        parts.append("<h2>参考答案</h2>")
        for index, question in enumerate(questions, 1):
            parts.append("<p><b>%d.</b>%s</p>" % (index, _esc(question.answer)))
        parts.append("</section>")
    parts.append("</body></html>")
    return "\n".join(parts)


_DEMO_STYLE = (
    "<style>\n"
    "body{font-family:'PingFang SC','Microsoft YaHei',sans-serif;margin:24px;background:#f7f4ec;color:#333}\n"
    "h1,h2{color:#8b5a2b}\n"
    ".note{color:#666;font-size:13px}\n"
    ".exchange{display:flex;gap:24px;flex-wrap:wrap;margin-top:16px}\n"
    ".exchange .box{flex:1;min-width:280px;border:1px solid #d9c9a3;border-radius:10px;padding:14px 18px;background:#fff}\n"
    ".exchange h3{margin-top:0}\n"
    ".east h3{color:#b3541e}\n"
    ".west h3{color:#2e6b8a}\n"
    "ul{margin:6px 0 0;padding-left:20px}\n"
    "li{line-height:1.8}\n"
    "</style>\n"
)


def _demo_svg() -> str:
    """生成横向路线示意图 SVG。"""
    parts: List[str] = []
    parts.append('<svg viewBox="0 0 920 240" width="100%" xmlns="http://www.w3.org/2000/svg">')
    parts.append('<defs><marker id="arr" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto">'
                 '<path d="M0,0 L10,5 L0,10 z" fill="#8b5a2b"/></marker></defs>')
    parts.append('<text x="460" y="30" text-anchor="middle" font-size="18" font-weight="bold" fill="#8b5a2b">'
                 '陆上丝绸之路主干路线示意（由东向西，非真实比例）</text>')
    parts.append('<text x="460" y="228" text-anchor="middle" font-size="12" fill="#888">'
                 '长安 — 河西走廊 — 敦煌 — 楼兰（西域）— 撒马尔罕（中亚）— 巴格达（西亚）— 罗马（地中海沿岸）</text>')
    count = len(ROUTE)
    start_x = 70
    step = 130
    y = 125
    for index, node in enumerate(ROUTE):
        x = start_x + index * step
        if index > 0:
            prev_x = start_x + (index - 1) * step
            parts.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#8b5a2b" stroke-width="2" marker-end="url(#arr)"/>'
                         % (prev_x + 16, y, x - 16, y))
        parts.append('<circle cx="%d" cy="%d" r="15" fill="#d4a017" stroke="#8b5a2b" stroke-width="2"/>' % (x, y))
        parts.append('<text x="%d" y="%d" text-anchor="middle" font-size="12" fill="#fff">%d</text>' % (x, y + 4, node.order))
        parts.append('<text x="%d" y="%d" text-anchor="middle" font-size="15" font-weight="bold" fill="#333">%s</text>'
                     % (x, y - 22, _esc(node.place)))
        parts.append('<text x="%d" y="%d" text-anchor="middle" font-size="11" fill="#666">%s</text>'
                     % (x, y + 38, _esc(node.region)))
    parts.append("</svg>")
    return "\n".join(parts)


def render_demo() -> str:
    """生成示意图页：SVG 路线简图与双向交流示例。"""
    east_names = [goods.name for goods in GOODS if goods.origin == "中国"]
    west_names = [goods.name for goods in GOODS if goods.origin != "中国"]
    parts: List[str] = []
    parts.append("<!DOCTYPE html>")
    parts.append('<html lang="zh-CN">')
    parts.append("<head>")
    parts.append('<meta charset="utf-8">')
    parts.append("<title>丝绸之路示意图</title>")
    parts.append(_DEMO_STYLE)
    parts.append("</head>")
    parts.append("<body>")
    parts.append("<h1>丝绸之路示意图</h1>")
    parts.append(_demo_svg())
    parts.append('<p class="note">说明：本图为教学简史示意图，节点间距离不代表真实地理距离。</p>')
    parts.append("<h2>丝路交流了什么</h2>")
    parts.append('<div class="exchange">')
    parts.append('<div class="box east">')
    parts.append("<h3>由中国向外传播</h3>")
    parts.append("<ul><li>%s</li></ul>" % "、".join(_esc(name) for name in east_names))
    parts.append("<p class=\"note\">丝绸、瓷器、茶叶与纸张（造纸术）等，把中国物产与技术带往中亚、西亚与欧洲。</p>")
    parts.append("</div>")
    parts.append('<div class="box west">')
    parts.append("<h3>由外传入中国</h3>")
    parts.append("<ul><li>%s</li></ul>" % "、".join(_esc(name) for name in west_names))
    parts.append("<p class=\"note\">玻璃、金银器、香料、玉石、珍珠、良马、葡萄与乐器等，丰富了中国的物质与文化生活。</p>")
    parts.append("</div>")
    parts.append("</div>")
    parts.append('<p class="note">以上仅作教学简史概述，不展开政治与宗教细节。</p>')
    parts.append("</body></html>")
    return "\n".join(parts)
