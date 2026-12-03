"""Genera las tablas de traza en Markdown y las inserta en el .md final."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.engine import simulate  # noqa: E402
from app.examples import get_by_id  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD = os.path.join(ROOT, "docs", "Maquinas-de-Turing-Grupo-Octopus.md")

SYM = {"_": "□"}


def trace_md(mid: str, inp: str) -> str:
    m = get_by_id(mid)
    res = simulate(m, [inp], 900)
    multi = m.type == "multi" and m.num_tapes > 1
    sep = ", " if multi else " "
    out = [
        "| Paso | Estado | Lee | Escribe | Avanza | Pasa a |",
        "|---|---|---|---|---|---|",
    ]
    for t in res["trace"]:
        reads = sep.join(SYM.get(x, x) for x in t["reads"])
        writes = sep.join(SYM.get(x, x) for x in t["writes"])
        out.append(
            f"| {t['step']} | `{t['state']}` | {reads} | {writes} | "
            f"{' '.join(t['moves'])} | `{t['next_state']}` |"
        )
    return "\n".join(out) + "\n"


JOBS = [
    ("E1_anbn", "aabb", "TRAZA-E1"),
    ("E2_palindromo", "0110", "TRAZA-E2"),
    ("E3_suma", "111+11", "TRAZA-E3"),
    ("E4_0n1n2n", "001122", "TRAZA-E4"),
]

s = open(MD, encoding="utf-8").read()
for mid, inp, marker in JOBS:
    table = trace_md(mid, inp)
    tag = f"<!-- {marker} -->"
    assert tag in s, f"no se encontro {tag}"
    s = s.replace(tag, table)
    print("ok", marker)
open(MD, "w", encoding="utf-8").write(s)
print("MD actualizado")
