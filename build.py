# -*- coding: utf-8 -*-
"""Вставляет 65 настоящих контуров кладбищ в index.html на место <!--CONTOURS-->.

Контуры взяты из cemeteries_outline.geojson основного проекта, нормализованы
в квадрат 100x100 и упрощены. Порядок — по спросу, первые шесть выделены цветом.
"""
import json, math, pathlib, re

HERE = pathlib.Path(__file__).parent
rows = json.load(open(HERE/"assets"/"outlines.json", encoding="utf-8"))

def length(d):
    pts = [tuple(map(float, p.split(","))) for p in
           d.replace("M", "").replace("L", "").replace("z", "").split()]
    return sum(math.dist(pts[i], pts[i+1]) for i in range(len(pts)-1)) + math.dist(pts[-1], pts[0])

parts = []
for i, r in enumerate(rows):
    cls = ' class="lead-shape"' if i < 6 else ""
    ln  = round(length(r["d"]))
    parts.append(
        f'<svg{cls} viewBox="0 0 100 100" style="--i:{i}">'
        f'<title>{r["name"]}</title>'
        f'<path d="{r["d"]}" style="--len:{ln}"/></svg>'
    )

html = (HERE/"index.html").read_text(encoding="utf-8")
block = "".join(parts)
html = re.sub(r'(<div class="contours" aria-hidden="true">).*?(</div>)',
              lambda m: m.group(1) + block + m.group(2), html, flags=re.S)
(HERE/"index.html").write_text(html, encoding="utf-8")
print(f"вставлено контуров: {len(parts)}, выделено: 6")
