"""
API REST del simulador Turing Lab.

Las rutas se registran dos veces: con el prefijo `/api` y sin él. Así el
backend responde igual si Vercel lo enruta preservando la ruta original
(`/api/health`) o si la sirve desde la raíz del servicio (`/health`).
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from .models import MachineDefinition, SimulateRequest, SimulateResponse
from .engine import simulate, validate_machine
from . import examples as ex

app = FastAPI(title="Turing Lab API", version="1.0",
              description="Simulador didactico de MT monocinta y multicinta - Gramatica y Lenguajes Formales")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], allow_methods=["*"], allow_headers=["*"],
)


@app.get("/api/health")
@app.get("/health")
def health():
    return {"ok": True, "service": "turing-lab"}


@app.get("/")
@app.get("/api")
def index():
    return {
        "service": "Turing Lab API",
        "grupo": "Grupo Octopus",
        "docs": "/docs",
        "endpoints": [
            "GET  /api/health",
            "GET  /api/machines",
            "GET  /api/machines/{id}",
            "POST /api/machines/validate",
            "POST /api/simulate/run",
            "POST /api/compare",
        ],
    }


@app.get("/api/machines")
@app.get("/machines")
def list_machines():
    return [m.model_dump() for m in ex.get_all()]


@app.get("/api/machines/{mid}")
@app.get("/machines/{mid}")
def get_machine(mid: str):
    m = ex.get_by_id(mid)
    if not m:
        raise HTTPException(404, f"No existe {mid}")
    return m.model_dump()


class ValidateResp(BaseModel):
    valid: bool
    errors: list = []
    warnings: list = []


@app.post("/api/machines/validate", response_model=ValidateResp)
@app.post("/machines/validate", response_model=ValidateResp)
def validate(m: MachineDefinition):
    return validate_machine(m)


@app.post("/api/simulate/run", response_model=SimulateResponse)
@app.post("/simulate/run", response_model=SimulateResponse)
def run(req: SimulateRequest):
    machine = req.machine or (ex.get_by_id(req.machine_id) if req.machine_id else None)
    if machine is None:
        raise HTTPException(400, "Envia machine o machine_id valido")
    if isinstance(machine, dict):
        machine = MachineDefinition(**machine)
    inputs = req.inputs if req.inputs else [req.input]
    res = simulate(machine, inputs, req.max_steps)
    return res


class CompareReq(BaseModel):
    input: str = ""
    inputs: Optional[list] = None
    machine_id_a: str = "E1_anbn"
    machine_id_b: str = "E4_0n1n2n"
    max_steps: int = 2000


@app.post("/api/compare")
@app.post("/compare")
def compare(req: CompareReq):
    ma = ex.get_by_id(req.machine_id_a)
    mb = ex.get_by_id(req.machine_id_b)
    if not ma or not mb:
        raise HTTPException(400, "IDs invalidos")
    inputs = req.inputs if req.inputs else [req.input]
    ra = simulate(ma, inputs, req.max_steps)
    rb = simulate(mb, inputs, req.max_steps)
    return {
        "a": {"id": ma.id, "steps": ra["steps_taken"], "accepted": ra["accepted"]},
        "b": {"id": mb.id, "steps": rb["steps_taken"], "accepted": rb["accepted"]},
        "conclusion": f"{ma.id} uso {ra['steps_taken']} pasos, {mb.id} uso {rb['steps_taken']} pasos. Misma potencia, distinta eficiencia.",
    }
