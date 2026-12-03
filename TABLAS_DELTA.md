# Tablas de transición — Grupo Octopus

## E1_anbn — Reconocedor a^n b^n (monocinta)

Responsable: **Darwin Tovar**. Tipo: monocinta.

`M = (Q, Σ, Γ, δ, q₀, □, F)` con `Q = {q0, q1, q2, q3, q_accept, q_reject}`, `Σ = {a, b}`, `Γ = {a, b, X, Y, _}`, `q₀ = q0`, `□ = _`.

| Estado | Lee | Escribe | Avanza | Siguiente |
|---|---|---|---|---|
| `q0` | a | X | `R` | `q1` |
| `q0` | X | X | `R` | `q0` |
| `q0` | Y | Y | `R` | `q3` |
| `q0` | b | b | `S` | `q_reject` |
| `q0` | &#9633; | &#9633; | `S` | `q_reject` |
| `q1` | a | a | `R` | `q1` |
| `q1` | X | X | `R` | `q1` |
| `q1` | Y | Y | `R` | `q1` |
| `q1` | b | Y | `L` | `q2` |
| `q1` | &#9633; | &#9633; | `S` | `q_reject` |
| `q2` | a | a | `L` | `q2` |
| `q2` | b | b | `L` | `q2` |
| `q2` | Y | Y | `L` | `q2` |
| `q2` | X | X | `R` | `q0` |
| `q2` | &#9633; | &#9633; | `S` | `q_reject` |
| `q3` | Y | Y | `R` | `q3` |
| `q3` | &#9633; | &#9633; | `R` | `q_accept` |
| `q3` | a | a | `S` | `q_reject` |
| `q3` | b | b | `S` | `q_reject` |
| `q3` | X | X | `S` | `q_reject` |

## E2_palindromo — Palindromos pares ww^R (monocinta)

Responsable: **Felipe Gonzales**. Tipo: monocinta.

`M = (Q, Σ, Γ, δ, q₀, □, F)` con `Q = {q0, q1_0, q1_1, q_check0, q_check1, q_back, q_accept, q_reject}`, `Σ = {0, 1}`, `Γ = {0, 1, X, _}`, `q₀ = q0`, `□ = _`.

| Estado | Lee | Escribe | Avanza | Siguiente |
|---|---|---|---|---|
| `q0` | X | X | `R` | `q0` |
| `q0` | 0 | X | `R` | `q1_0` |
| `q0` | 1 | X | `R` | `q1_1` |
| `q0` | &#9633; | &#9633; | `R` | `q_accept` |
| `q1_0` | 0 | 0 | `R` | `q1_0` |
| `q1_0` | 1 | 1 | `R` | `q1_0` |
| `q1_0` | X | X | `R` | `q1_0` |
| `q1_0` | &#9633; | &#9633; | `L` | `q_check0` |
| `q1_1` | 0 | 0 | `R` | `q1_1` |
| `q1_1` | 1 | 1 | `R` | `q1_1` |
| `q1_1` | X | X | `R` | `q1_1` |
| `q1_1` | &#9633; | &#9633; | `L` | `q_check1` |
| `q_check0` | X | X | `L` | `q_check0` |
| `q_check0` | 0 | X | `L` | `q_back` |
| `q_check0` | 1 | 1 | `S` | `q_reject` |
| `q_check0` | &#9633; | &#9633; | `S` | `q_reject` |
| `q_check1` | X | X | `L` | `q_check1` |
| `q_check1` | 1 | X | `L` | `q_back` |
| `q_check1` | 0 | 0 | `S` | `q_reject` |
| `q_check1` | &#9633; | &#9633; | `S` | `q_reject` |
| `q_back` | 0 | 0 | `L` | `q_back` |
| `q_back` | 1 | 1 | `L` | `q_back` |
| `q_back` | X | X | `L` | `q_back` |
| `q_back` | &#9633; | &#9633; | `R` | `q0` |

## E3_suma — Sumador unario (2 cintas)

Responsable: **Jose Herrera**. Tipo: multicinta (2 cintas).

`M = (Q, Σ, Γ, δ, q₀, □, F)` con `Q = {q0, q1, q_accept, q_reject}`, `Σ = {1, +}`, `Γ = {1, +, _}`, `q₀ = q0`, `□ = _`.

| Estado | Lee | Escribe | Avanza | Siguiente |
|---|---|---|---|---|
| `q0` | 1 _ | 1 1 | `R R` | `q0` |
| `q0` | + _ | + _ | `R S` | `q1` |
| `q0` | _ _ | _ _ | `S S` | `q_reject` |
| `q0` | 0 _ | 0 _ | `S S` | `q_reject` |
| `q1` | 1 _ | 1 1 | `R R` | `q1` |
| `q1` | _ _ | _ _ | `S S` | `q_accept` |
| `q1` | + _ | + _ | `S S` | `q_reject` |
| `q1` | 0 _ | 0 _ | `S S` | `q_reject` |

## E4_0n1n2n — Decisor 0^n1^n2^n (3 cintas)

Responsable: **Cristian Pescador**. Tipo: multicinta (3 cintas).

`M = (Q, Σ, Γ, δ, q₀, □, F)` con `Q = {q0, q_pre1, q1, q_pre2, q2, q_accept, q_reject}`, `Σ = {0, 1, 2}`, `Γ = {0, 1, 2, _}`, `q₀ = q0`, `□ = _`.

| Estado | Lee | Escribe | Avanza | Siguiente |
|---|---|---|---|---|
| `q0` | 0 _ _ | 0 0 _ | `R R S` | `q0` |
| `q0` | 1 _ _ | 1 _ _ | `S L S` | `q_pre1` |
| `q0` | 2 _ _ | 2 _ _ | `S S S` | `q_reject` |
| `q0` | _ _ _ | _ _ _ | `S S S` | `q_reject` |
| `q_pre1` | 1 0 _ | 1 0 _ | `S S S` | `q1` |
| `q_pre1` | 1 _ _ | 1 _ _ | `S S S` | `q_reject` |
| `q1` | 1 0 _ | 1 _ 1 | `R L R` | `q1` |
| `q1` | 1 _ _ | 1 _ _ | `S S S` | `q_reject` |
| `q1` | 2 _ _ | 2 _ _ | `S S L` | `q_pre2` |
| `q1` | 2 0 _ | 2 0 _ | `S S S` | `q_reject` |
| `q1` | 0 _ _ | 0 _ _ | `S S S` | `q_reject` |
| `q1` | _ _ _ | _ _ _ | `S S S` | `q_reject` |
| `q_pre2` | 2 _ 1 | 2 _ 1 | `S S S` | `q2` |
| `q_pre2` | 2 _ _ | 2 _ _ | `S S S` | `q_reject` |
| `q2` | 2 _ 1 | 2 _ _ | `R S L` | `q2` |
| `q2` | 2 _ _ | 2 _ _ | `S S S` | `q_reject` |
| `q2` | 0 _ _ | 0 _ _ | `S S S` | `q_reject` |
| `q2` | 1 _ _ | 1 _ _ | `S S S` | `q_reject` |
| `q2` | _ _ _ | _ _ _ | `S S S` | `q_accept` |
| `q2` | _ _ 1 | _ _ 1 | `S S S` | `q_reject` |
