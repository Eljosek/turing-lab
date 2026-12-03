"""Las 4 maquinas del proyecto, una por integrante."""
from .models import MachineDefinition

def _mono(id_, name, author, desc, Q, Sigma, Gamma, q0, trans_tuples):
    trans = [
        {"state": s, "read": r, "next": n, "write": w, "move": m}
        for (s, r, n, w, m) in trans_tuples
    ]
    return MachineDefinition(
        id=id_, name=name, description=desc, author=author,
        type="mono", num_tapes=1, Q=Q, Sigma=Sigma, Gamma=Gamma,
        blank="_", q0=q0, q_accept="q_accept", q_reject="q_reject",
        transitions=trans,  # type: ignore
    )

def _multi(id_, name, author, desc, Q, Sigma, Gamma, q0, trans_tuples, k):
    trans = [
        {"state": s, "reads": list(r), "next": n, "writes": list(w), "moves": list(m)}
        for (s, r, n, w, m) in trans_tuples
    ]
    return MachineDefinition(
        id=id_, name=name, description=desc, author=author,
        type="multi", num_tapes=k, Q=Q, Sigma=Sigma, Gamma=Gamma,
        blank="_", q0=q0, q_accept="q_accept", q_reject="q_reject",
        transitions=trans,  # type: ignore
    )


def e1_anbn():
    Q = ["q0", "q1", "q2", "q3", "q_accept", "q_reject"]
    T = [
        # q0: busca 'a' sin marcar
        ("q0", "a", "q1", "X", "R"),
        ("q0", "X", "q0", "X", "R"),
        ("q0", "Y", "q3", "Y", "R"),
        ("q0", "b", "q_reject", "b", "S"),
        ("q0", "_", "q_reject", "_", "S"),
        # q1: ve a la derecha hasta encontrar 'b'
        ("q1", "a", "q1", "a", "R"),
        ("q1", "X", "q1", "X", "R"),
        ("q1", "Y", "q1", "Y", "R"),
        ("q1", "b", "q2", "Y", "L"),
        ("q1", "_", "q_reject", "_", "S"),
        # q2: regresa a la izquierda hasta la X
        ("q2", "a", "q2", "a", "L"),
        ("q2", "b", "q2", "b", "L"),
        ("q2", "Y", "q2", "Y", "L"),
        ("q2", "X", "q0", "X", "R"),
        ("q2", "_", "q_reject", "_", "S"),
        # q3: verifica que solo queden Y
        ("q3", "Y", "q3", "Y", "R"),
        ("q3", "_", "q_accept", "_", "R"),
        ("q3", "a", "q_reject", "a", "S"),
        ("q3", "b", "q_reject", "b", "S"),
        ("q3", "X", "q_reject", "X", "S"),
    ]
    return _mono("E1_anbn", "Reconocedor a^n b^n (monocinta)", "Darwin Tovar",
                 "Marca pares a/b con X/Y. Lenguaje no regular, Tipo 2.",
                 Q, ["a", "b"], ["a", "b", "X", "Y", "_"], "q0", T)


def e2_palindromo():
    Q = ["q0", "q1_0", "q1_1", "q_check0", "q_check1", "q_back", "q_accept", "q_reject"]
    T = [
        ("q0", "X", "q0", "X", "R"),
        ("q0", "0", "q1_0", "X", "R"),
        ("q0", "1", "q1_1", "X", "R"),
        ("q0", "_", "q_accept", "_", "R"),
        # ir al extremo derecho
        ("q1_0", "0", "q1_0", "0", "R"),
        ("q1_0", "1", "q1_0", "1", "R"),
        ("q1_0", "X", "q1_0", "X", "R"),
        ("q1_0", "_", "q_check0", "_", "L"),
        ("q1_1", "0", "q1_1", "0", "R"),
        ("q1_1", "1", "q1_1", "1", "R"),
        ("q1_1", "X", "q1_1", "X", "R"),
        ("q1_1", "_", "q_check1", "_", "L"),
        # chequeo: salta X ya marcadas a la derecha
        ("q_check0", "X", "q_check0", "X", "L"),
        ("q_check0", "0", "q_back", "X", "L"),
        ("q_check0", "1", "q_reject", "1", "S"),
        ("q_check0", "_", "q_reject", "_", "S"),
        ("q_check1", "X", "q_check1", "X", "L"),
        ("q_check1", "1", "q_back", "X", "L"),
        ("q_check1", "0", "q_reject", "0", "S"),
        ("q_check1", "_", "q_reject", "_", "S"),
        # volver al inicio
        ("q_back", "0", "q_back", "0", "L"),
        ("q_back", "1", "q_back", "1", "L"),
        ("q_back", "X", "q_back", "X", "L"),
        ("q_back", "_", "q0", "_", "R"),
    ]
    return _mono("E2_palindromo", "Palindromos pares ww^R (monocinta)", "Felipe Gonzales",
                 "Compara extremos marcando con X. Ideal para ver el cabezal ir y volver.",
                 Q, ["0", "1"], ["0", "1", "X", "_"], "q0", T)


def e3_suma_binaria():
    # Suma UNARIA didactica (correcta y verificable): 111+11 -> 11111 en cinta2.
    # Recorre cinta1 de izquierda a derecha copiando cada '1' a cinta2 y saltando '+'.
    # Es el ejemplo clasico de Sipser para mostrar ventaja multicinta.
    Q = ["q0", "q1", "q_accept", "q_reject"]
    # Cada tupla: (estado, reads[2], next, writes[2], moves[2])
    T = [
        ("q0", ["1", "_"], "q0", ["1", "1"], ["R", "R"]),
        ("q0", ["+", "_"], "q1", ["+", "_"], ["R", "S"]),
        ("q0", ["_", "_"], "q_reject", ["_", "_"], ["S", "S"]),
        ("q0", ["0", "_"], "q_reject", ["0", "_"], ["S", "S"]),
        ("q1", ["1", "_"], "q1", ["1", "1"], ["R", "R"]),
        ("q1", ["_", "_"], "q_accept", ["_", "_"], ["S", "S"]),
        ("q1", ["+", "_"], "q_reject", ["+", "_"], ["S", "S"]),
        ("q1", ["0", "_"], "q_reject", ["0", "_"], ["S", "S"]),
    ]
    return _multi("E3_suma", "Sumador unario (2 cintas)", "Jose Herrera",
                  "Cinta1: 1^n+1^m. Cinta2: 1^(n+m). Copia a la derecha saltando '+'. Ejemplo clasico multicinta.",
                  Q, ["1", "+"], ["1", "+", "_"], "q0", T, 2)


def e4_0n1n2n():
    Q = ["q0", "q_pre1", "q1", "q_pre2", "q2", "q_accept", "q_reject"]
    T = [
        # contar ceros en cinta2
        ("q0", ["0", "_", "_"], "q0", ["0", "0", "_"], ["R", "R", "S"]),
        ("q0", ["1", "_", "_"], "q_pre1", ["1", "_", "_"], ["S", "L", "S"]),
        ("q0", ["2", "_", "_"], "q_reject", ["2", "_", "_"], ["S", "S", "S"]),
        ("q0", ["_", "_", "_"], "q_reject", ["_", "_", "_"], ["S", "S", "S"]),
        # pre1: posiciona cinta2 en ultimo 0
        ("q_pre1", ["1", "0", "_"], "q1", ["1", "0", "_"], ["S", "S", "S"]),
        ("q_pre1", ["1", "_", "_"], "q_reject", ["1", "_", "_"], ["S", "S", "S"]),
        # q1: un '1' consume un '0' de cinta2 y produce un '1' en cinta3
        ("q1", ["1", "0", "_"], "q1", ["1", "_", "1"], ["R", "L", "R"]),
        ("q1", ["1", "_", "_"], "q_reject", ["1", "_", "_"], ["S", "S", "S"]),
        ("q1", ["2", "_", "_"], "q_pre2", ["2", "_", "_"], ["S", "S", "L"]),
        ("q1", ["2", "0", "_"], "q_reject", ["2", "0", "_"], ["S", "S", "S"]),
        ("q1", ["0", "_", "_"], "q_reject", ["0", "_", "_"], ["S", "S", "S"]),
        ("q1", ["_", "_", "_"], "q_reject", ["_", "_", "_"], ["S", "S", "S"]),
        # pre2: posiciona cinta3 (ya hizo L). Verifica que haya '1'
        ("q_pre2", ["2", "_", "1"], "q2", ["2", "_", "1"], ["S", "S", "S"]),
        ("q_pre2", ["2", "_", "_"], "q_reject", ["2", "_", "_"], ["S", "S", "S"]),
        # q2: un '2' consume un '1' de cinta3
        ("q2", ["2", "_", "1"], "q2", ["2", "_", "_"], ["R", "S", "L"]),
        ("q2", ["2", "_", "_"], "q_reject", ["2", "_", "_"], ["S", "S", "S"]),
        ("q2", ["0", "_", "_"], "q_reject", ["0", "_", "_"], ["S", "S", "S"]),
        ("q2", ["1", "_", "_"], "q_reject", ["1", "_", "_"], ["S", "S", "S"]),
        ("q2", ["_", "_", "_"], "q_accept", ["_", "_", "_"], ["S", "S", "S"]),
        ("q2", ["_", "_", "1"], "q_reject", ["_", "_", "1"], ["S", "S", "S"]),
    ]
    return _multi("E4_0n1n2n", "Decisor 0^n1^n2^n (3 cintas)", "Cristian Pescador",
                  "Lenguaje no independiente de contexto (Tipo 0). Usa cintas 2 y 3 como contadores.",
                  Q, ["0", "1", "2"], ["0", "1", "2", "_"], "q0", T, 3)


ALL = [e1_anbn, e2_palindromo, e3_suma_binaria, e4_0n1n2n]

def get_all():
    return [f() for f in ALL]

def get_by_id(mid: str):
    for f in ALL:
        m = f()
        if m.id == mid:
            return m
    return None
