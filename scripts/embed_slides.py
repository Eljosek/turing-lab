"""Incrusta las capturas del simulador en la baraja como data URIs.

Así la baraja es un solo archivo portable: funciona al moverla de carpeta,
al publicarla en GitHub Pages y al exportarla a PDF con Edge/Chrome.

Uso:
    py scripts/embed_slides.py

El script reemplaza, en orden de aparición, las ocho imágenes de la baraja
por las versiones actuales de docs/latex/img/. Es idempotente: se puede
volver a ejecutar después de actualizar una captura.
"""
import base64
import io
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HTML = os.path.join(ROOT, "docs", "diapositivas", "index.html")
IMG = os.path.join(ROOT, "docs", "latex", "img")

# Orden en que aparecen en la baraja: cuatro capturas y cuatro diagramas.
NAMES = [
    "e1-sim.jpg", "e2-sim.jpg", "e3-sim.jpg", "e4-sim.jpg",
    "e1-diag.jpg", "e2-diag.jpg", "e3-diag.jpg", "e4-diag.jpg",
]

SRC = re.compile(r'src="(?:\.\./latex/img/[^"]+|data:image/jpeg;base64,[^"]+)"')


def data_uri(name):
    with open(os.path.join(IMG, name), "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    return 'src="data:image/jpeg;base64,' + b64 + '"'


s = io.open(HTML, encoding="utf-8").read()
matches = list(SRC.finditer(s))
if len(matches) != len(NAMES):
    raise SystemExit(
        "Se esperaban {} imágenes y se encontraron {}. Revisa index.html.".format(
            len(NAMES), len(matches)
        )
    )

parts = []
last = 0
for m, name in zip(matches, NAMES):
    parts.append(s[last:m.start()])
    parts.append(data_uri(name))
    last = m.end()
parts.append(s[last:])

io.open(HTML, "w", encoding="utf-8", newline="").write("".join(parts))
print("incrustadas: {} imágenes".format(len(NAMES)))
print("tamaño final: {:.0f} KB".format(os.path.getsize(HTML) / 1024))
