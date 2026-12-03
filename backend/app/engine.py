"""Motor de simulacion de MT deterministas (y NDTM via BFS opcional).

Soporta:
- Monocinta y multicinta (1-3 cintas)
- Comodin '*' en lectura (didactico, se documenta como azucar sintactico)
- Traza con explicacion en espanol para el narrador pedagogico
- Detector simple de loops (repeticion de configuracion)
"""
from __future__ import annotations
from typing import Dict, List, Tuple
from .models import MachineDefinition


def _norm_move(m: str) -> str:
    m = (m or "S").upper()
    return m if m in ("L", "R", "S") else "S"


def _match(pattern: str, actual: str) -> bool:
    return pattern == "*" or pattern == actual


def _match_reads(patterns: List[str], actuals: List[str]) -> bool:
    if len(patterns) != len(actuals):
        return False
    return all(_match(p, a) for p, a in zip(patterns, actuals))


SPAN = 14  # ventana visible por cinta para la traza


class Tapes:
    def __init__(self, num_tapes: int, blank: str, inputs: List[str]):
        self.blank = blank
        self.cells: List[Dict[int, str]] = [{} for _ in range(num_tapes)]
        self.heads: List[int] = [0 for _ in range(num_tapes)]
        for i, s in enumerate(inputs):
            if i >= num_tapes:
                break
            for j, ch in enumerate(s):
                if ch != blank:
                    self.cells[i][j] = ch

    def read(self, i: int) -> str:
        return self.cells[i].get(self.heads[i], self.blank)

    def write(self, i: int, sym: str):
        if sym == self.blank:
            self.cells[i].pop(self.heads[i], None)
        else:
            self.cells[i][sym and self.heads[i]] = sym

    def move(self, i: int, m: str):
        m = _norm_move(m)
        if m == "L":
            self.heads[i] -= 1
        elif m == "R":
            self.heads[i] += 1

    def window(self, i: int, span: int = SPAN) -> str:
        h = self.heads[i]
        d = self.cells[i]
        min_c = min(d.keys()) if d else 0
        max_c = max(d.keys()) if d else 0
        start = min(min_c - 4, h - 6)
        end = max(max_c + 4, h + 6)
        out = []
        for p in range(start, end + 1):
            out.append(d.get(p, self.blank))
        return "".join(out)

    def head_idx(self, i: int) -> int:
        h = self.heads[i]
        d = self.cells[i]
        min_c = min(d.keys()) if d else 0
        max_c = max(d.keys()) if d else 0
        start = min(min_c - 4, h - 6)
        end = max(max_c + 4, h + 6)
        return h - start

    def full_string(self, i: int) -> str:
        d = self.cells[i]
        if not d:
            return ""
        lo, hi = min(d.keys()), max(d.keys())
        s = "".join(d.get(p, self.blank) for p in range(lo, hi + 1))
        return s.strip(self.blank) or ""


DIR_ES = {"L": "izquierda (L)", "R": "derecha (R)", "S": "quieto (S)"}


def explain(state, reads, writes, moves, nxt, num_tapes) -> str:
    if num_tapes == 1:
        r, w, m = reads[0], writes[0], moves[0]
        if state == nxt:
            cont = "permanezco en el mismo estado"
        else:
            cont = f"paso al estado `{nxt}`"
        if r == w and m == "S":
            return f"En `{state}` leo `{r}`: no cambio nada y {cont}."
        return f"En `{state}` leo `{r}`, escribo `{w}`, me muevo a {DIR_ES.get(m, m)} y {cont}."
    parts = ", ".join(f"cinta{i+1} `{r}`→`{w}` {m}" for i, (r, w, m) in enumerate(zip(reads, writes, moves)))
    return f"En `{state}` leo/escribo [{parts}] y paso a `{nxt}`."


def find_transition(machine: MachineDefinition, state: str, reads: List[str]):
    """Devuelve lista de transiciones aplicables (para NDTM: >1)."""
    out = []
    for t in machine.transitions:
        d = t.model_dump() if hasattr(t, "model_dump") else dict(t)
        if d.get("state") != state:
            continue
        if machine.type == "mono" or machine.num_tapes == 1:
            pat = [d.get("read", "*")]
            nxt, wr, mv = d["next"], [d.get("write", reads[0])], [d.get("move", "S")]
        else:
            pat = list(d.get("reads", []))
            nxt, wr, mv = d["next"], list(d.get("writes", [])), list(d.get("moves", []))
        if _match_reads(pat, reads):
            out.append((d, nxt, wr, mv, pat))
    return out


def simulate(machine: MachineDefinition, inputs: List[str], max_steps: int = 2000):
    blank = machine.blank or "_"
    k = max(1, machine.num_tapes if machine.type == "multi" else 1)
    # Normalizar inputs
    if not inputs:
        inputs = [""]
    while len(inputs) < k:
        inputs.append("")
    tapes = Tapes(k, blank, inputs[:k])
    state = machine.q0
    trace = []
    seen = set()
    loop_suspected = False

    for step in range(max_steps):
        reads = [tapes.read(i) for i in range(k)]
        key = (state, tuple(tapes.heads), tuple(sorted((i, p, v) for i, c in enumerate(tapes.cells) for p, v in c.items())))
        if key in seen:
            loop_suspected = True
            break
        seen.add(key)
        if len(seen) > 5000:
            seen.clear()

        if state == machine.q_accept:
            return _pack(True, "Llego al estado de aceptacion.", step, state, tapes, k, trace, loop_suspected)
        if state == machine.q_reject:
            return _pack(False, "Llego al estado de rechazo.", step, state, tapes, k, trace, loop_suspected)

        cands = find_transition(machine, state, reads)
        if not cands:
            # Sin transicion: si estoy en aceptacion implicita? No -> rechaza
            exp = f"En `{state}` leo `{','.join(reads)}` y no hay transicion definida: la maquina se detiene y RECHAZA."
            trace.append({
                "step": step, "state": state, "reads": reads,
                "writes": reads, "moves": ["S"] * k, "next_state": machine.q_reject,
                "heads": list(tapes.heads),
                "head_idx": [tapes.head_idx(i) for i in range(k)],
                "tapes_window": [tapes.window(i) for i in range(k)],
                "tapes_full": [tapes.full_string(i) for i in range(k)],
                "explanation": exp, "halted": True,
            })
            return _pack(False, "Sin transicion aplicable (rechazo por bloqueo).", step + 1, machine.q_reject, tapes, k, trace, loop_suspected)

        # Determinista: toma la primera. Si hay >1, documentamos no-determinismo pero seguimos rama 1.
        d, nxt, wr, mv, pat = cands[0]
        # Normalizar longitudes
        while len(wr) < k:
            wr.append(reads[len(wr)])
        while len(mv) < k:
            mv.append("S")
        mv = [_norm_move(m) for m in mv[:k]]
        wr = wr[:k]
        exp = explain(state, reads, wr, mv, nxt, k)
        if len(cands) > 1:
            exp += f" [Nota NDTM: habia {len(cands)} opciones, se sigue la primera.]"

        for i in range(k):
            tapes.write(i, wr[i])
        for i in range(k):
            tapes.move(i, mv[i])

        trace.append({
            "step": step, "state": state, "reads": reads,
            "writes": wr, "moves": mv, "next_state": nxt,
            "heads": list(tapes.heads),
            "head_idx": [tapes.head_idx(i) for i in range(k)],
            "tapes_window": [tapes.window(i) for i in range(k)],
            "tapes_full": [tapes.full_string(i) for i in range(k)],
            "explanation": exp, "halted": False,
        })
        state = nxt

    # Agoto pasos
    if state == machine.q_accept:
        return _pack(True, "Aceptada dentro del limite de pasos.", max_steps, state, tapes, k, trace, True)
    return _pack(False, f"Limite de {max_steps} pasos alcanzado sin aceptar (posible loop).", max_steps, state, tapes, k, trace, True)


def _pack(accepted, reason, steps, state, tapes, k, trace, loop):
    return {
        "accepted": accepted, "reason": reason, "steps_taken": len(trace),
        "final_state": state, "final_tapes": [tapes.full_string(i) for i in range(k)],
        "trace": trace, "loop_suspected": loop,
    }


def validate_machine(machine: MachineDefinition):
    errors: List[str] = []
    if machine.q0 not in machine.Q:
        errors.append(f"q0 '{machine.q0}' no esta en Q.")
    if machine.q_accept not in machine.Q:
        errors.append(f"q_accept '{machine.q_accept}' no esta en Q.")
    if machine.q_reject not in machine.Q:
        errors.append(f"q_reject '{machine.q_reject}' no esta en Q.")
    k = machine.num_tapes if machine.type == "multi" else 1
    if machine.type == "multi" and not (2 <= k <= 3):
        errors.append("Multicinta debe tener 2 o 3 cintas (didactico).")
    for idx, t in enumerate(machine.transitions):
        d = t.model_dump() if hasattr(t, "model_dump") else dict(t)
        if d.get("state") not in machine.Q:
            errors.append(f"T{idx}: estado '{d.get('state')}' desconocido.")
        if d.get("next") not in machine.Q:
            errors.append(f"T{idx}: siguiente '{d.get('next')}' desconocido.")
        if machine.type == "mono" or k == 1:
            for f in ("read", "write", "move"):
                if f not in d:
                    errors.append(f"T{idx}: falta '{f}'.")
        else:
            for f in ("reads", "writes", "moves"):
                if f not in d or len(d[f]) != k:
                    errors.append(f"T{idx}: '{f}' debe tener {k} elementos.")
    # Chequeo determinismo (advertencia, no error)
    warnings = []
    seen_pairs = {}
    for t in machine.transitions:
        d = t.model_dump() if hasattr(t, "model_dump") else dict(t)
        if machine.type == "mono" or k == 1:
            key = (d["state"], d["read"])
        else:
            key = (d["state"], tuple(d["reads"]))
        if key in seen_pairs and "*" not in str(key):
            warnings.append(f"Posible no-determinismo en {key}.")
        seen_pairs[key] = True
    return {"valid": len(errors) == 0, "errors": errors, "warnings": warnings}
