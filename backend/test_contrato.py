"""
Prueba de contrato: la respuesta de la API debe traer todos los campos que el
frontend usa para dibujar las cintas. Si falta alguno, el simulador se rompe
al renderizar (este test ya detecto que faltaban tapes_full y head_idx).
"""
import json
import urllib.request

from app.examples import get_by_id
from app.engine import simulate
from app.main import app

# Campos que el frontend lee de cada paso de la traza.
CAMPOS_REQUERIDOS = [
    "step", "state", "reads", "writes", "moves", "next_state",
    "heads", "head_idx", "tapes_window", "tapes_full", "explanation",
]


def test_modelo_expone_los_campos():
    """El modelo Pydantic no debe descartar ningun campo de la traza."""
    from app.models import TraceStep

    for c in CAMPOS_REQUERIDOS:
        assert c in TraceStep.model_fields, f"El modelo TraceStep no declara '{c}'"


def test_serializacion_incluye_los_campos():
    """La traza serializada debe traer todos los campos."""
    m = get_by_id("E1_anbn")
    res = simulate(m, ["aabb"], 900)
    assert res["trace"], "La traza esta vacia"
    paso = res["trace"][0]
    for c in CAMPOS_REQUERIDOS:
        assert c in paso, f"El paso de la traza no trae '{c}'"
    assert len(paso["tapes_full"]) == len(paso["tapes_window"]), (
        "tapes_full y tapes_window deben tener el mismo numero de cintas"
    )
    assert len(paso["head_idx"]) == len(paso["heads"]), (
        "head_idx y heads deben tener el mismo numero de cintas"
    )


def test_respuesta_http_json():
    """La respuesta real del endpoint debe incluir los campos."""
    from fastapi.testclient import TestClient

    client = TestClient(app)
    r = client.post("/api/simulate/run", json={"machine_id": "E1_anbn", "input": "aabb"})
    assert r.status_code == 200, f"La API devolvio {r.status_code}"
    data = r.json()
    assert data["accepted"] is True
    assert data["trace"], "La respuesta no trae traza"
    paso = data["trace"][0]
    faltantes = [c for c in CAMPOS_REQUERIDOS if c not in paso]
    assert not faltantes, f"La respuesta JSON no trae: {faltantes}"
    assert paso["tapes_full"], "tapes_full no puede venir vacio"


def test_ruta_con_y_sin_prefijo():
    """La API responde igual con y sin el prefijo /api."""
    from fastapi.testclient import TestClient

    client = TestClient(app)
    for path in ("/api/health", "/health"):
        r = client.get(path)
        assert r.status_code == 200, f"{path} devolvio {r.status_code}"
        assert r.json()["ok"] is True


if __name__ == "__main__":
    fallos = 0
    for nombre, fn in sorted(globals().items()):
        if nombre.startswith("test_") and callable(fn):
            try:
                fn()
                print(f"OK   {nombre}")
            except AssertionError as e:
                fallos += 1
                print(f"FALLO {nombre}: {e}")
    print("---")
    print("Todo correcto" if not fallos else f"{fallos} prueba(s) fallan")
    raise SystemExit(1 if fallos else 0)
