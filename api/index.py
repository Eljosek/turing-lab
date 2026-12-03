"""
Adaptador serverless: expone la aplicación FastAPI del proyecto como función de Vercel.

El backend canónico vive en `backend/app`. Este archivo solo lo envuelve con
Mangum para que Vercel pueda servirlo como función sincrónica en `/api/*`.

La misma aplicación se ejecuta sin cambios de forma local con:
    py -m uvicorn app.main:app --port 8001
"""
import os
import sys

# La app del backend está en <raiz>/backend
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "backend"))

from app.main import app  # noqa: E402

try:
    from mangum import Mangum
    handler = Mangum(app, lifespan="off")
except Exception:  # pragma: no cover - fallback si no hay Mangum
    handler = app


if __name__ == "__main__":  # pragma: no cover
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))
