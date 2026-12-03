"""
Captura todas las rutas /api/* para la aplicación FastAPI.
Ver `index.py` para la explicación. Mismo handler, distinto prefijo de ruta.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "backend"))

from app.main import app  # noqa: E402

try:
    from mangum import Mangum
    handler = Mangum(app, lifespan="off")
except Exception:  # pragma: no cover
    handler = app
