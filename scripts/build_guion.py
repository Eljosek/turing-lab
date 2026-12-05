# -*- coding: utf-8 -*-
"""Genera docs/guion/index.html a partir de los textos del guion.

Uso:
    py scripts/build_guion.py

El PDF se obtiene imprimiendo el HTML con Edge/Chrome (ver README).
"""
import os

from guion_css import CSS
from guion_content import COVER, MAP, SLIDES_A
from guion_content2 import SLIDES_B
from guion_content3 import SLIDES_C
from guion_content4 import QA_PAGES, CHECK

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "docs", "guion")
OUT = os.path.join(OUT_DIR, "index.html")

SLIDES = SLIDES_A + SLIDES_B + SLIDES_C


def cover_page(c):
    return f"""
<section class="page cover">
  <div class="inner">
    <div class="kick">{c['kick']}</div>
    <h1>Guion de<br><em>sustentación</em></h1>
    <p class="sub">{c['sub']}</p>
    <div class="rule"></div>
    <div class="meta">
      <div><span>Duración</span><b>{c['time']}</b></div>
      <div><span>Diapositivas</span><b>{c['slides']}</b></div>
      <div><span>Bloques</span><b>{c['blocks']}</b></div>
    </div>
    <div class="team">{c['team']}</div>
    <div class="foot">{c['foot']}</div>
  </div>
  <div class="tape" aria-hidden="true"><span>□</span><span>a</span><span>a</span><span class="on">b</span><span>b</span><span>□</span></div>
</section>
"""


def map_page(m):
    rows = []
    for r in m["rows"]:
        rows.append(
            "<tr><td>{}</td><td><b>{}</b><span>{}</span></td><td>{}</td><td>{}</td></tr>".format(
                r["block"], r["who"], r["detail"], r["slides"], r["time"]
            )
        )
    return f"""
<section class="page">
  <header class="ph"><span>Cómo usar este guion</span><span>Máquinas de Turing · Grupo Octopus</span></header>
  <div class="pbody">
    <h1 class="page-title">{m['title']}</h1>
    <p class="lede">{m['lede']}</p>
    <table class="map">
      <thead><tr><th>Bloque</th><th>Quién</th><th>Diapositivas</th><th>Tiempo</th></tr></thead>
      <tbody>{''.join(rows)}</tbody>
    </table>
    <div class="howto">{"".join(f"<div><b>{h['k']}</b>{h['v']}</div>" for h in m['howto'])}</div>
    <div class="callout"><b>Regla de oro.</b> {m['rule']}</div>
  </div>
  <div class="next"><b>→</b> Cada página siguiente es una diapositiva. Empieza la apertura en la página 01.</div>
  <footer class="pf"><span>Guion de sustentación · Grupo Octopus</span><span>00</span></footer>
</section>
"""


def slide_page(s):
    paras = "\n".join(f"<p>{p}</p>" for p in s["paras"])
    pull = f'<blockquote class="pull">{s["pull"]}</blockquote>' if s.get("pull") else ""
    long_cls = " long" if s.get("long") else ""
    return f"""
<section class="page">
  <header class="ph"><span>{s['block']}</span><span>Máquinas de Turing · Grupo Octopus</span></header>
  <div class="pbody">
    <div class="smeta"><span class="snum">Diapositiva {s['n']:02d} / 19</span><span class="stime">{s['time']}</span></div>
    <h1 class="stitle{long_cls}">{s['title']}</h1>
    <div class="who">{s['who']}</div>
    <div class="say"><div class="lbl">Dice</div>{paras}</div>
    {pull}
    <div class="cue"><div class="lbl">Hace</div><p>{s['cue']}</p></div>
    <div class="key"><b>Idea que debe quedar</b>{s['key']}</div>
  </div>
  <div class="next"><b>→</b> {s['next']}</div>
  <footer class="pf"><span>Guion de sustentación · Grupo Octopus</span><span>{s['n']:02d} / 19</span></footer>
</section>
"""


def qa_page(q, folio):
    groups = []
    for g in q["groups"]:
        items = "".join(f"<div class='qa'><b>{x['q']}</b><p>{x['a']}</p></div>" for x in g["items"])
        groups.append(f"<div class='qgroup'>{g['name']}</div>{items}")
    return f"""
<section class="page">
  <header class="ph"><span>{q['kicker']}</span><span>Máquinas de Turing · Grupo Octopus</span></header>
  <div class="pbody">
    <h1 class="page-title">{q['title']}</h1>
    <p class="lede">{q['lede']}</p>
    {''.join(groups)}
  </div>
  <div class="next"><b>→</b> {q['next']}</div>
  <footer class="pf"><span>Guion de sustentación · Grupo Octopus</span><span>{folio}</span></footer>
</section>
"""


def check_page(c):
    def ul(items, cls=""):
        return "<ul class='{}'>{}</ul>".format(cls, "".join(f"<li>{x}</li>" for x in items))

    stats = "".join(f"<div><b>{x['n']}</b><span>{x['l']}</span></div>" for x in c["stats"])
    return f"""
<section class="page">
  <header class="ph"><span>Checklist de último minuto</span><span>Máquinas de Turing · Grupo Octopus</span></header>
  <div class="pbody">
    <h1 class="page-title">{c['title']}</h1>
    <p class="lede">{c['lede']}</p>
    <div class="check">
      <div><h2>Antes de entrar</h2>{ul(c['before'])}</div>
      <div><h2>Si algo falla</h2>{ul(c['fail'])}</div>
      <div><h2>No decir</h2>{ul(c['no'], 'no')}</div>
      <div><h2>Si preguntan por la IA</h2>{ul(c['ai'])}</div>
    </div>
    <div class="stats">{stats}</div>
    <p class="pron">{c['pron']}</p>
  </div>
  <div class="next"><b>→</b> Respira. Ya está todo verificado. Disfruta la sustentación.</div>
  <footer class="pf"><span>Guion de sustentación · Grupo Octopus</span><span>A3</span></footer>
</section>
"""


html = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Guion de sustentación — Máquinas de Turing — Grupo Octopus</title>
<style>{CSS}</style>
</head>
<body>
{cover_page(COVER)}
{map_page(MAP)}
{''.join(slide_page(s) for s in SLIDES)}
{qa_page(QA_PAGES[0], 'A1')}
{qa_page(QA_PAGES[1], 'A2')}
{check_page(CHECK)}
</body>
</html>
"""

os.makedirs(OUT_DIR, exist_ok=True)
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)
print("escrito:", OUT)
print("páginas:", 2 + len(SLIDES) + len(QA_PAGES) + 1)
