"""
Genera el informe de simulaciones del proyecto.

Produce dos artefactos:
  docs/TABLAS_DELTA.md         tablas de transiciones en Markdown (para el documento)
  docs/INFORME_SIMULACIONES.html informe navegable con trazas y diagramas

Se ejecuta con:
    py backend/report.py
"""
from __future__ import annotations

import html
import os
from typing import Dict, List

from app.engine import simulate, validate_machine
from app.examples import get_all

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")

SYM = lambda s: "&#9633;" if s == "_" else html.escape(s)  # noqa: E731

CASES = {
    "E1_anbn": [("aabb", True), ("aaabbb", True), ("aab", False), ("abab", False)],
    "E2_palindromo": [("0110", True), ("1001", True), ("0011", False), ("010", False)],
    "E3_suma": [("111+11", True), ("1+1", True), ("11+111", True)],
    "E4_0n1n2n": [("001122", True), ("000111222", True), ("00112", False), ("00122", False)],
}


# ---------------------------------------------------------------- SVG
NODE_W, NODE_H = 104, 42


def _declutter(points, w=72, h=26):
    """Separa verticalmente las etiquetas que se solapan."""
    out = [(x, y) for (x, y) in points]
    for _ in range(140):
        moved = False
        for i in range(len(out)):
            for j in range(i + 1, len(out)):
                ax, ay = out[i]
                bx, by = out[j]
                if abs(ax - bx) < w and abs(ay - by) < h:
                    d = -1 if ay <= by else 1
                    push = (h - abs(ay - by)) / 2 + 1.5
                    out[i] = (ax, ay + d * push)
                    out[j] = (bx, by - d * push)
                    moved = True
        if not moved:
            break
    return out


def build_graph(Q, q0, edges):
    """Layout por niveles (BFS) y dibujo SVG del diagrama de estados."""
    level = {q0: 0}
    queue = [q0]
    while queue:
        cur = queue.pop(0)
        for e in edges:
            if e["from"] == cur and e["to"] not in level:
                level[e["to"]] = level[cur] + 1
                queue.append(e["to"])
    maxl = max(level.values())
    for q in Q:
        level.setdefault(q, maxl + 1)

    buckets: Dict[int, List[str]] = {}
    for q in Q:
        buckets.setdefault(level[q], []).append(q)
    levels = sorted(buckets)
    COL_W, ROW_H = 195, 104
    tallest = max(len(buckets[l]) for l in levels)
    total_h = (tallest - 1) * ROW_H
    pos = {}
    for li, l in enumerate(levels):
        qs = buckets[l]
        h = (len(qs) - 1) * ROW_H
        for qi, q in enumerate(qs):
            pos[q] = (115 + li * COL_W, 80 + total_h / 2 + qi * ROW_H - h / 2)

    W = 115 * 2 + (len(levels) - 1) * COL_W
    H = 80 * 2 + total_h + 30

    # aristas: agrupar por par para separar las paralelas
    pair_count, pair_total = {}, {}
    for e in edges:
        key = (e["from"], e["to"])
        pair_count[key] = pair_count.get(key, 0) + 1
    for e in edges:
        pair_total[(e["from"], e["to"])] = pair_count[(e["from"], e["to"])]

    seen = {}
    raw_labels = []
    prepared = []
    for e in edges:
        key = (e["from"], e["to"])
        idx = seen.get(key, 0)
        seen[key] = idx + 1
        total = pair_total[key]
        ax, ay = pos[e["from"]]
        bx, by = pos[e["to"]]
        if e["from"] == e["to"]:
            lift = 36 + idx * 34
            x1, x2 = ax - NODE_W / 2 + 14, ax + NODE_W / 2 - 14
            y = ay - NODE_H / 2
            d = (f"M {x1:.0f} {y:.0f} C {x1 - 20:.0f} {y - lift:.0f} "
                 f"{x2 + 20:.0f} {y - lift:.0f} {x2:.0f} {y:.0f}")
            label = (ax, y - 22 - idx * 34)
        else:
            dx, dy = bx - ax, by - ay
            dist = max((dx * dx + dy * dy) ** 0.5, 1)
            r = NODE_W / 2 + 3
            x1, y1 = ax + dx / dist * r, ay + dy / dist * r
            x2, y2 = bx - dx / dist * r, by - dy / dist * r
            off = (idx - (total - 1) / 2) * 42 if total > 1 else 0
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2 + off
            d = f"M {x1:.0f} {y1:.0f} Q {mx:.0f} {my:.0f} {x2:.0f} {y2:.0f}"
            label = (mx, my - 7)
        raw_labels.append(label)
        prepared.append((e, d, label))

    labels = _declutter(raw_labels)

    out = [f'<svg viewBox="0 0 {W:.0f} {H:.0f}" class="dg" role="img">',
           '<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" '
           'markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" '
           'fill="#4b5573"/></marker></defs>']
    for (e, d, _), (lx, ly) in zip(prepared, labels):
        out.append(f'<path d="{d}" fill="none" stroke="#4b5573" stroke-width="1.6" marker-end="url(#ar)"/>')
        out.append(f'<text x="{lx:.0f}" y="{ly:.0f}" class="el" text-anchor="middle">{html.escape(e["label"])}</text>')

    for q in Q:
        x, y = pos[q]
        cls = "nd"
        if q == q0:
            cls += " start"
        if q == "q_accept":
            cls += " acc"
        if q == "q_reject":
            cls += " rej"
        rx = 22 if q in ("q_accept", "q_reject") else 5
        out.append(
            f'<g class="{cls}"><rect x="{x - NODE_W / 2:.0f}" y="{y - NODE_H / 2:.0f}" '
            f'width="{NODE_W}" height="{NODE_H}" rx="{rx}"/>'
            f'<text x="{x:.0f}" y="{y + 6:.0f}" text-anchor="middle">{html.escape(q)}</text></g>'
        )
        if q == q0:
            out.append(f'<circle cx="{x - NODE_W / 2 - 9:.0f}" cy="{y:.0f}" r="4" fill="#d8a548"/>')
    out.append("</svg>")
    return "\n".join(out)


# ---------------------------------------------------------------- tablas
def delta_rows(m):
    multi = m.type == "multi" and m.num_tapes > 1
    rows = []
    for t in m.transitions:
        d = t.model_dump() if hasattr(t, "model_dump") else dict(t)
        if multi:
            rows.append((d["state"], " ".join(d["reads"]), " ".join(d["writes"]), " ".join(d["moves"]), d["next"]))
        else:
            rows.append((d["state"], d["read"], d["write"], d["move"], d["next"]))
    return rows


def delta_md(m):
    multi = m.type == "multi" and m.num_tapes > 1
    head = (
        "| Estado | Lee | Escribe | Avanza | Siguiente |\n|---|---|---|---|---|\n"
    )
    body = "".join(
        f"| `{s}` | {SYM(r)} | {SYM(w)} | `{mv}` | `{n}` |\n" for (s, r, w, mv, n) in delta_rows(m)
    )
    return head + body


def edges_of(m):
    multi = m.type == "multi" and m.num_tapes > 1
    out = []
    for t in m.transitions:
        d = t.model_dump() if hasattr(t, "model_dump") else dict(t)
        if multi:
            lab = f"{''.join(d['reads'])}→{''.join(d['writes'])}"
        else:
            lab = f"{d['read']}→{d['write']},{d['move']}"
        out.append({"from": d["state"], "to": d["next"], "label": lab})
    return out


# ---------------------------------------------------------------- informe
def build_html(machines):
    parts = [
        "<!doctype html><html lang='es'><head><meta charset='utf-8'>",
        "<meta name='viewport' content='width=device-width,initial-scale=1'>",
        "<title>Informe de simulaciones · Grupo Octopus</title><style>",
        """
        :root{--bg:#0b0d13;--panel:#141824;--line:#2a3350;--txt:#edeff6;--mut:#8b93aa;
        --brass:#d8a548;--teal:#56cfc0;--rose:#e2798f}
        *{box-sizing:border-box}
        body{margin:0;background:var(--bg);color:var(--txt);
        font-family:Inter,'Segoe UI',system-ui,sans-serif;line-height:1.6}
        .wrap{max-width:1080px;margin:0 auto;padding:34px 22px 70px}
        h1{font-family:'EB Garamond',Georgia,serif;font-weight:400;font-size:38px;margin:0}
        h2{font-family:'EB Garamond',Georgia,serif;font-weight:400;font-size:27px;margin:0 0 6px}
        h3{font-size:16px;margin:22px 0 8px;color:var(--brass);font-weight:600}
        .sub{color:var(--mut);margin:4px 0 26px}
        .card{background:var(--panel);border:1px solid var(--line);border-radius:12px;
        padding:22px 26px;margin-bottom:20px}
        .meta{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0 4px}
        .meta span{border:1px solid var(--line);border-radius:999px;padding:4px 12px;
        font-family:'JetBrains Mono',monospace;font-size:12px;color:#c3c9da}
        .meta i{font-style:italic;color:var(--brass);font-weight:700;margin-right:7px}
        table{width:100%;border-collapse:collapse;font-size:14px;margin-top:8px}
        th,td{border:1px solid #232b44;padding:8px 11px;text-align:left}
        th{background:#1b2136;font-size:11px;text-transform:uppercase;letter-spacing:.08em;color:var(--mut)}
        td.mono{font-family:'JetBrains Mono',monospace}
        .dg{width:100%;height:auto;background:#090b11;border:1px solid var(--line);
        border-radius:10px;padding:10px;margin:8px 0}
        .dg .nd rect{fill:#1a1f2e;stroke:#3b4358;stroke-width:1.5}
        .dg .nd text{font-family:'JetBrains Mono',monospace;font-size:14px;fill:#c3c9da}
        .dg .nd.start rect{stroke:#d8a548;stroke-width:2}
        .dg .nd.acc rect{fill:rgba(86,207,192,.14);stroke:#56cfc0;stroke-width:2}
        .dg .nd.acc text{fill:#56cfc0}
        .dg .nd.rej rect{fill:rgba(226,121,143,.13);stroke:#e2798f;stroke-width:2}
        .dg .nd.rej text{fill:#e2798f}
        .dg .el{font-family:'JetBrains Mono',monospace;font-size:11px;fill:#8b93aa}
        .case{border:1px solid var(--line);border-radius:10px;padding:14px 16px;margin:10px 0;
        background:#0f1322}
        .case h4{margin:0 0 4px;font-family:'JetBrains Mono',monospace;font-size:19px;color:var(--brass)}
        .ok{color:var(--teal);font-weight:700} .bad{color:var(--rose);font-weight:700}
        .trace{font-family:'JetBrains Mono',monospace;font-size:12.5px;width:100%;
        border-collapse:collapse;margin-top:8px}
        .trace td,.trace th{padding:6px 9px;border-color:#1e2540}
        .trace td.hot{color:var(--brass)}
        .foot{color:var(--mut);font-size:12.5px;text-align:center;margin-top:30px}
        code{background:#0f1322;border:1px solid var(--line);border-radius:4px;padding:1px 6px}
        """,
        "</style></head><body><div class='wrap'>",
        "<h1>Informe de simulaciones</h1>",
        "<p class='sub'>Grupo Octopus &middot; Máquinas de Turing &middot; Gramáticas y Lenguajes Formales</p>",
        "<p class='sub'>Este informe lo genera el mismo motor formal que corre el simulador: "
        "cada traza listed below es el resultado real de ejecutar la máquina, no una transcripción manual.</p>",
    ]

    total_cases = 0
    for m in machines:
        v = validate_machine(m)
        cases = CASES.get(m.id, [])
        parts.append("<div class='card'>")
        parts.append(f"<h2>{html.escape(m.id)} &mdash; {html.escape(m.name)}</h2>")
        parts.append(f"<p class='sub'>{html.escape(m.description)} &middot; Responsable: <b>{html.escape(m.author)}</b></p>")
        parts.append(
            "<div class='meta'>"
            f"<span><i>Q</i>{len(m.Q)} estados</span>"
            f"<span><i>&Sigma;</i>{html.escape(' '.join(m.Sigma))}</span>"
            f"<span><i>&Gamma;</i>{html.escape(' '.join(m.Gamma))}</span>"
            f"<span><i>q&#8320;</i>{html.escape(m.q0)}</span>"
            f"<span><i>&#9633;</i>blanco</span>"
            f"<span><i>&#9881;</i>{'válida' if v['valid'] else 'CON ERRORES'}</span>"
            "</div>"
        )
        parts.append("<h3>Diagrama de estados</h3>")
        parts.append(build_graph(m.Q, m.q0, edges_of(m)))
        parts.append("<h3>Tabla de transiciones &delta;</h3><table><thead><tr>"
                     "<th>Estado</th><th>Lee</th><th>Escribe</th><th>Avanza</th><th>Siguiente</th>"
                     "</tr></thead><tbody>")
        for (s, r, w, mv, n) in delta_rows(m):
            parts.append(f"<tr><td class='mono'>{html.escape(s)}</td><td class='mono'>{SYM(r)}</td>"
                         f"<td class='mono'>{SYM(w)}</td><td class='mono'>{html.escape(mv)}</td>"
                         f"<td class='mono'>{html.escape(n)}</td></tr>")
        parts.append("</tbody></table>")

        for (inp, expected) in cases:
            total_cases += 1
            res = simulate(m, [inp], 900)
            ok = res["accepted"] == expected
            parts.append("<div class='case'>")
            parts.append(f"<h4>{SYM(inp)} &nbsp; <span class='{'ok' if ok else 'bad'}'>"
                         f"{'resultado correcto: ' + ('ACEPTA' if res['accepted'] else 'RECHAZA')}</span></h4>")
            parts.append(f"<p class='sub'>{res['steps_taken']} pasos &middot; {html.escape(res['reason'])} "
                         f"&middot; estado final <code>{html.escape(res['final_state'])}</code> &middot; "
                         f"cintas: {', '.join('<code>' + html.escape(x or '(vacia)') + '</code>' for x in res['final_tapes'])}</p>")
            parts.append("<table class='trace'><thead><tr><th>#</th><th>Estado</th><th>Lee</th>"
                         "<th>Escribe</th><th>Avanza</th><th>Siguiente</th><th>Explicación</th></tr></thead><tbody>")
            for st in res["trace"]:
                parts.append(
                    f"<tr><td>{st['step']}</td><td class='mono'>{html.escape(st['state'])}</td>"
                    f"<td class='mono'>{SYM(' '.join(st['reads']))}</td>"
                    f"<td class='mono'>{SYM(' '.join(st['writes']))}</td>"
                    f"<td class='mono'>{html.escape(' '.join(st['moves']))}</td>"
                    f"<td class='mono'>{html.escape(st['next_state'])}</td>"
                    f"<td>{html.escape(st['explanation'].replace('`', ''))}</td></tr>"
                )
            parts.append("</tbody></table></div>")
        parts.append("</div>")

    parts.append(
        f"<p class='foot'>Informe generado automáticamente por <code>backend/report.py</code> a partir del motor formal. "
        f"{total_cases} simulaciones verificadas &middot; Grupo Octopus.</p>"
    )
    parts.append("</div></body></html>")
    return "\n".join(parts), total_cases


def main():
    machines = get_all()
    os.makedirs(DOCS, exist_ok=True)

    # Markdown de tablas
    md = ["# Tablas de transición — Grupo Octopus", ""]
    for m in machines:
        multi = m.type == "multi" and m.num_tapes > 1
        md.append(f"## {m.id} — {m.name}")
        md.append("")
        md.append(f"Responsable: **{m.author}**. Tipo: {'monocinta' if not multi else f'multicinta ({m.num_tapes} cintas)'}.")
        md.append("")
        md.append(f"`M = (Q, Σ, Γ, δ, q₀, □, F)` con `Q = {{{', '.join(m.Q)}}}`, "
                  f"`Σ = {{{', '.join(m.Sigma)}}}`, `Γ = {{{', '.join(m.Gamma)}}}`, `q₀ = {m.q0}`, `□ = _`.")
        md.append("")
        md.append(delta_md(m).rstrip())
        md.append("")
    with open(os.path.join(DOCS, "TABLAS_DELTA.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(md))

    # Informe HTML
    html_doc, n = build_html(machines)
    with open(os.path.join(DOCS, "INFORME_SIMULACIONES.html"), "w", encoding="utf-8") as fh:
        fh.write(html_doc)

    print(f"Informe generado: {n} simulaciones verificadas")
    print(f"  docs/INFORME_SIMULACIONES.html")
    print(f"  docs/TABLAS_DELTA.md")


if __name__ == "__main__":
    main()
