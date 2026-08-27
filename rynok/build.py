# -*- coding: utf-8 -*-
"""Собирает страницу рынка услуг: data.json + template.html -> ../rynok.html.

Страница живёт в общей вёрстке презентации (assets/style.css), поэтому лежит
в корне рядом с остальными разделами, а исходники — здесь.
"""
import json, pathlib

HERE = pathlib.Path(__file__).parent
D = json.load(open(HERE / "data.json", encoding="utf-8"))


def nm(v):
    return f"{v:,}".replace(",", " ")


def streams():
    tr = []
    for s in sorted(D["streams"], key=lambda x: -x["demand"]):
        pill = ('<span class="tag">пассив</span>' if s["passive"]
                else '<span class="tag g">наш человек</span>')
        tr.append(
            f'<tr><td>{s["name"]}<small>{s["top"]}</small></td>'
            f'<td class="num">{nm(s["demand"])}</td>'
            f'<td class="q">{s["price"]}</td>'
            f'<td class="q">{s["role"]}<br>{s["work"]}</td>'
            f'<td class="num">{s["margin"]}<br><span class="tag">{s["margin_src"]}</span></td>'
            f'<td class="q">{s["repeat"]}</td>'
            f'<td>{pill}</td></tr>')
    total = sum(s["demand"] for s in D["streams"])
    tr.append(f'<tr class="total"><td><strong>Всего</strong></td>'
              f'<td class="num"><strong>{nm(total)}</strong></td>'
              f'<td colspan="5"></td></tr>')
    return ('<table class="streams"><thead><tr><th>Направление</th><th class="num">Запросов в месяц</th>'
            '<th>Цена у конкурентов</th><th>Наша роль и работа</th>'
            '<th class="num">Наша маржа с заказа</th><th>Повторяется</th><th></th>'
            f'</tr></thead><tbody>{"".join(tr)}</tbody></table>')


def prices():
    tr = "".join(
        f'<tr><td><strong>{p["what"]}</strong></td><td class="num">{p["cheap"]}</td>'
        f'<td class="num"><strong>{p["typ"]}</strong></td><td class="num">{p["dear"]}</td>'
        f'<td class="q">{p["src"]}</td></tr>' for p in D["prices_check"])
    return ('<table style="min-width:640px"><thead><tr><th>Что</th><th class="num">Дёшево, ₽</th>'
            '<th class="num">Типично, ₽</th><th class="num">Дорого, ₽</th>'
            f'<th>На чём посчитано</th></tr></thead><tbody>{tr}</tbody></table>')


h = (HERE / "template.html").read_text(encoding="utf-8")
for tag, html in (("STREAMS", streams()), ("PRICES", prices())):
    assert f"<!--{tag}-->" in h, tag
    h = h.replace(f"<!--{tag}-->", html)
(HERE.parent / "rynok.html").write_text(h, encoding="utf-8")

total = sum(s["demand"] for s in D["streams"])
passive = sum(s["demand"] for s in D["streams"] if s["passive"])
print("направлений:", len(D["streams"]), "· запросов всего:", nm(total))
print("на пассиве:", nm(passive), "· своими руками:", nm(total - passive))
print("позиций в прайсе:", len(D["prices_check"]))
