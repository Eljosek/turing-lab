"""Modelos Pydantic para Maquinas de Turing mono y multicinta."""
from __future__ import annotations
from typing import List, Literal, Optional, Union
from pydantic import BaseModel, Field

Move = Literal["L", "R", "S"]
Blank = "_"


class MonoTransition(BaseModel):
    state: str
    read: str = Field(description="Simbolo leido, '_' es blanco, '*' es comodin")
    next: str
    write: str
    move: Move


class MultiTransition(BaseModel):
    state: str
    reads: List[str] = Field(description="Un simbolo por cinta. '*' comodin")
    next: str
    writes: List[str]
    moves: List[Move]


class MachineDefinition(BaseModel):
    id: str
    name: str
    description: str = ""
    author: str = ""
    type: Literal["mono", "multi"] = "mono"
    num_tapes: int = 1
    Q: List[str]
    Sigma: List[str]
    Gamma: List[str]
    blank: str = "_"
    q0: str
    q_accept: str = "q_accept"
    q_reject: str = "q_reject"
    transitions: List[Union[MonoTransition, MultiTransition]] = []
    # Para multicinta las transiciones usan reads/writes/moves.
    # Para monocinta usan read/write/move.


class SimulateRequest(BaseModel):
    machine: Optional[MachineDefinition] = None
    machine_id: Optional[str] = None
    input: str = ""
    # Para multicinta: inputs por cinta. Si se deja vacio se usa `input` en cinta 0.
    inputs: Optional[List[str]] = None
    max_steps: int = 2000


class TraceStep(BaseModel):
    step: int
    state: str
    reads: List[str]
    writes: List[str]
    moves: List[str]
    next_state: str
    heads: List[int]
    # Indice del cabezal dentro de la ventana mostrada (para resaltar la celda).
    head_idx: List[int] = []
    # Ventana de celdas que se muestra por cinta (con el blanco como _).
    tapes_window: List[str]
    # Contenido completo de cada cinta al terminar este paso.
    tapes_full: List[str] = []
    explanation: str
    halted: bool = False


class SimulateResponse(BaseModel):
    accepted: bool
    reason: str
    steps_taken: int
    final_state: str
    final_tapes: List[str]
    trace: List[TraceStep]
    loop_suspected: bool = False
