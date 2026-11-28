# silkroad

[![CI](https://github.com/eastyou/silkroad/actions/workflows/ci.yml/badge.svg)](https://github.com/eastyou/silkroad/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.9%2B-brightgreen.svg)](pyproject.toml)

初中历史「丝绸之路」知识查询与学习工具。内置陆上丝绸之路主干路线、关键城市、主要商品与历史人物，提供路线查询、四选一练习、学习卡片、A4 练习纸与示意图生成。内容为教学简史，仅选取教材常见的路线、城市、商品与人物，不展开政治与宗教细节。零第三方依赖，仅使用 Python 标准库。

## 特性

- 内置陆上丝绸之路主干路线：长安—河西走廊—敦煌—楼兰（西域）—撒马尔罕（中亚）—巴格达（西亚）—罗马（地中海沿岸），含各段走向说明。
- 内置 10 个关键城市，各含国家或地区、在丝路中的作用、文物或史实。
- 内置 12 种主要商品，各含产地、主要流向与影响。
- 内置 5 位历史人物，各含年代与事迹。
- `route` 输出路线节点与各段说明；`city` / `goods` / `person` 按名称查询。
- `quiz` 生成四选一练习题（路线节点、城市作用、商品流向、人物事迹四类），同一种子结果一致。
- `cards` 生成城市/商品/人物混合翻转学习卡片页。
- `sheet` 生成 A4 练习纸（路线排序、城市填空、商品流向连线、人物匹配四类），可选参考答案页。
- `demo` 生成 SVG 路线示意图与「丝路交流了什么」双向交流示例页。
- 全部输出文本经 HTML 转义，可作为库调用，无网络与第三方依赖。

## 安装

本包零第三方依赖，支持 Python 3.9 及以上版本。

```bash
pip install .
```

不执行安装时，也可直接在仓库根目录运行：

```bash
python3 -m silkroad --help
```

## 使用

查看帮助：

```bash
$ python3 -m silkroad --help
usage: silkroad [-h] 子命令 ...

初中历史：丝绸之路知识查询与学习工具（教学简史，不展开政治与宗教细节）

positional arguments:
  子命令
    route     输出陆上丝绸之路主干路线与各段说明
    city      查询关键城市信息
    goods     查询主要商品信息
    person    查询历史人物信息
    quiz      生成四选一练习题
    cards     生成城市/商品/人物混合卡片页
    sheet     生成 A4 练习纸
    demo      生成 SVG 路线示意图与双向交流示例页

optional arguments:
  -h, --help  show this help message and exit
```

输出主干路线与各段说明：

```bash
$ python3 -m silkroad route
陆上丝绸之路主干路线（由东向西，共7站）：
第1站 长安（中国·关中）：东方起点，汉唐都城，各国使节与商队从这里出发。
第2站 河西走廊（中国·甘肃）：连接中原与西域的咽喉通道，武威、张掖等绿洲城相继兴起。
第3站 敦煌（中国·甘肃）：丝路东段枢纽，莫高窟壁画与藏经洞文书见证往来商旅。
第4站 楼兰（西域·塔里木盆地）：罗布泊附近的绿洲城邦，丝路南北两道在此汇合。
第5站 撒马尔罕（中亚·河中地区）：粟特商人的重要城市，东西方货物在此中转。
第6站 巴格达（西亚·两河流域）：西亚贸易中心，连接陆路商道与海路商道。
第7站 罗马（地中海沿岸）：丝路西端的重要城市，东方货物经此进入地中海世界。

各段走向说明：
长安 → 河西走廊：出关中平原，沿黄河西岸北上进入甘肃，即河西走廊的起点。
河西走廊 → 敦煌：沿走廊一路西行，穿越绿洲与戈壁，抵达丝路重镇敦煌。
敦煌 → 楼兰：出敦煌进入西域，经玉门关、阳关，抵达罗布泊附近的楼兰。
楼兰 → 撒马尔罕：经西域翻越葱岭（帕米尔），进入中亚河中地区，抵达撒马尔罕。
撒马尔罕 → 巴格达：由中亚继续西行，经波斯进入两河流域，抵达巴格达。
巴格达 → 罗马：由西亚北上或西进，经地中海沿岸商路抵达罗马。

全程大致由东向西，连接中国、中亚、西亚与地中海沿岸，是古代东西方交流的重要通道。
```

查询城市、商品与人物：

```bash
$ python3 -m silkroad city --name 敦煌
城市：敦煌
位置：中国（今甘肃敦煌）
作用：丝路东段咽喉，东西方文化交汇的枢纽
文物或史实：莫高窟壁画与藏经洞文书保存大量丝路资料

$ python3 -m silkroad goods --name 丝绸
商品：丝绸
产地：中国
主要流向：由中国向西输出至中亚、西亚与欧洲
影响：中国最具代表性的丝路商品，罗马人以穿丝绸为风尚，丝路因此得名

$ python3 -m silkroad person --name 张骞
人物：张骞
年代：西汉（约公元前2世纪）
事迹：奉汉武帝之命两次出使西域，开辟通往西域的通道，史称“凿空”，带回西域见闻，促进东西方交流
```

生成四选一练习题（同一种子结果一致）：

```bash
$ python3 -m silkroad quiz --count 2 --seed 1
第1题（路线节点）：陆上丝绸之路主干路线的第2个节点是？
A. 河西走廊
B. 楼兰
C. 长安
D. 罗马
答案：A

第2题（商品流向）：瓷器沿丝路的主要流向是？
A. 由中国向西传播至中亚与欧洲
B. 由西亚与地中海沿岸向东输入中国
C. 由中亚与西亚向东传入中国
D. 由中国向西输出至西亚与欧洲
答案：D
```

生成学习卡片、练习纸与示意图：

```bash
$ python3 -m silkroad cards -o cards.html
已生成卡片页：cards.html

$ python3 -m silkroad sheet --count 8 --seed 1 -o sheet.html --answers
已生成练习纸：sheet.html（共8题）

$ python3 -m silkroad demo -o demo.html
已生成示意图：demo.html
```

### 参数

| 子命令 | 参数 | 说明 | 默认值 |
| --- | --- | --- | --- |
| `route` | 无 | 输出主干路线与各段说明 | - |
| `city` | `--name` | 城市名称，必填，如：敦煌 | - |
| `goods` | `--name` | 商品名称，必填，如：丝绸 | - |
| `person` | `--name` | 人物名称，必填，如：张骞 | - |
| `quiz` | `--count` | 题目数量，1-30 | 5 |
| `quiz` | `--seed` | 随机种子，0-2^31-1 | 1 |
| `cards` | `-o, --output` | 输出 HTML 文件路径，必填 | - |
| `sheet` | `--count` | 题目数量，1-30 | 8 |
| `sheet` | `--seed` | 随机种子，0-2^31-1 | 1 |
| `sheet` | `-o, --output` | 输出 HTML 文件路径，必填 | - |
| `sheet` | `--answers` | 附带参考答案页 | 关 |
| `demo` | `-o, --output` | 输出 HTML 文件路径，必填 | - |

未知的城市/商品/人物名称、非法数量或种子都会抛出中文 ValueError 并列出可选名称。

### 退出码

| 退出码 | 含义 |
| --- | --- |
| 0 | 命令执行成功 |
| 2 | 输入非法（数量或种子越界、未知名称）或写文件失败 |

## 作为库使用

```python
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

# 数据访问
city = find_city("敦煌")
print(city.country, city.role, city.fact)

# 名称规范化与校验
print(normalize_name(" 丝绸 "))  # 丝绸

# 四选一练习题，同一 seed 结果一致
items = make_quiz(5, seed=1)
for item in items:
    print(item.question, item.options, item.answer)

# 练习纸题目
questions = make_questions(8, seed=1)

# 生成 HTML 页面
html_cards = render_cards()
html_sheet = render_sheet(questions, answers=True)
html_demo = render_demo()
```

## 开发与测试

测试仅使用标准库 unittest，共 110 个测试方法，覆盖数据完整性、名称校验、查找边界（未知名称）、题目生成（数量 1-30、种子范围与可复现性、选项互不相同且含正确答案）、HTML/SVG 可解析性以及全部 8 个子命令（含错误退出码 2）。

```bash
python3 -m unittest discover -s tests -v
```

在 Python 3.9.6 与 3.15.2 两个解释器上验证，用例数一致且全部通过。

## License

[MIT](LICENSE) © 2026 eastyou
