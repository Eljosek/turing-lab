"""Genera las tablas de trazas completas para el LaTeX (datos reales del motor).

Uso: py gen_trazas.py   (desde backend/)
Escribe: ../docs/latex/trazas_e1.tex ... trazas_e4.tex
Cada archivo define un longtable listo para \input{}.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.engine import simulate  # noqa: E402
from app.examples import get_by_id  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "latex")

SYM = {"_": r"$\square$"}


def tex(s: str) -> str:
    """Texto monoespaciado con guiones bajos escapados."""
    return s.replace("_", r"\_")


def cell(s: str) -> str:
    return SYM.get(s, s)


def trace_table(mid: str, inp: str, label: str) -> str:
    m = get_by_id(mid)
    res = simulate(m, [inp], 900)
    multi = m.type == "multi" and m.num_tapes > 1
    sep = "," if multi else r"\,"
    lines = [
        r"\begin{center}",
        r"\small",
        r"\begin{longtable}{clllll}",
        r"\toprule",
        r"Paso & Estado & Lee & Escribe & Avanza & Pasa a \\",
        r"\midrule",
        r"\endhead",
    ]
    for t in res["trace"]:
        reads = sep.join(cell(x) for x in t["reads"])
        writes = sep.join(cell(x) for x in t["writes"])
        moves = ",".join(t["moves"])
        lines.append(
            f"{t['step']} & \\texttt{{{tex(t['state'])}}} & {reads} & {writes} & "
            f"\\texttt{{{moves}}} & \\texttt{{{tex(t['next_state'])}}} \\\\"
        )
    lines += [
        r"\bottomrule",
        f"\\caption{{Traza completa de \\texttt{{{inp}}} "
        f"({'acepta' if res['accepted'] else 'rechaza'} en {res['steps_taken']} pasos).}}",
        f"\\label{{{label}}}",
        r"\end{longtable}",
        r"\end{center}",
    ]
    return "\n".join(lines) + "\n"


JOBS = [
    ("E1_anbn", "aabb", "tab:traza-e1", "trazas_e1.tex"),
    ("E2_palindromo", "0110", "tab:traza-e2", "trazas_e2.tex"),
    ("E3_suma", "111+11", "tab:traza-e3", "trazas_e3.tex"),
    ("E4_0n1n2n", "001122", "tab:traza-e4", "trazas_e4.tex"),
]

for mid, inp, label, fname in JOBS:
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as fh:
        fh.write(trace_table(mid, inp, label))
    print("ok", fname)
