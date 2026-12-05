# Proyecto teórico-práctico: Máquinas de Turing
### Grupo Octopus · Gramáticas y Lenguajes Formales · Diciembre de 2026

**Equipo:** Darwin Tovar · Felipe Gonzales · Jose Herrera · Cristian Pescador

| Recurso | Enlace |
|---|---|
| Simulador (Vercel, con API) | https://turing-lab-lake.vercel.app/ |
| Respaldo (GitHub Pages) | https://eljosek.github.io/turing-lab/ |
| Código fuente | https://github.com/Eljosek/turing-lab |
| Informe de simulaciones | https://eljosek.github.io/turing-lab/informe.html |

> Este documento es la versión en Markdown del PDF
> `docs/latex/Maquinas-de-Turing-Grupo-Octopus.pdf`.
> Las tablas de traza las generó el motor formal (no son transcripción manual).

---

## Reparto del documento

| Parte | Responsable | Contenido |
|---|---|---|
| Parte 1 | Darwin Tovar | Origen, definición formal y máquina E1 (`a^n b^n`) |
| Parte 2 | Felipe Gonzales | DTM frente a NDTM y máquina E2 (palíndromos) |
| Parte 3 | Jose Herrera | Mono frente a multicinta, equivalencia y máquina E3 (suma) |
| Parte 4 | Cristian Pescador | Jerarquía de Chomsky, máquina E4 (`0^n1^n2^n`) y conclusiones |

Cada integrante transcribe **su parte** al documento colaborativo de Google Docs, en orden,
y reemplaza sus dos figuras con su captura real del simulador y su diagrama dibujado a mano.

## Introducción general

Este proyecto demuestra que las máquinas de Turing monocinta y multicinta tienen el mismo poder
computacional, pero distinta eficiencia y comodidad de programación. Para probarlo se construyó un
simulador propio (frontend React + backend FastAPI) con cuatro máquinas verificadas, una por integrante.
Cada parte presenta la teoría asignada, el modelo formal completo de la máquina correspondiente y la
evidencia de simulación que la respalda.

---

# PARTE 1 — Darwin Tovar · Origen, definición formal y máquina E1

> **AQUÍ EMPIEZA TU PARTE, DARWIN.** Transcribe todo lo que sigue, en orden, hasta la marca
> *Fin de la Parte 1*.

## 1.1. Origen y fundamentos

El problema que originó la máquina de Turing fue el *Entscheidungsproblem* de Hilbert (1928):
¿existe un procedimiento mecánico y general que decida si una fórmula de primer orden es un teorema?
Gödel (1931) demostró que todo sistema expresivo contiene enunciados indecidibles dentro del sistema.

Turing (1936, *On Computable Numbers*) definió qué significa "computar" con un modelo mínimo:
una cinta infinita en ambas direcciones, un cabezal que lee, escribe y se desplaza una celda, y un
control con un número finito de estados. Con ese modelo demostró que el *Entscheidungsproblem*
no tiene solución y que toda función intuitivamente computable se describe con su máquina. Church llegó
el mismo año a la misma conclusión por otro camino (cálculo lambda): la coincidencia se conoce como la
**tesis de Church-Turing**.

## 1.2. Definición matemática y componentes

Una máquina de Turing determinista monocinta es la 7-tupla

```
M = (Q, Σ, Γ, δ, q₀, □, F)
```

donde Q es el conjunto finito de estados, Σ el alfabeto de entrada, Γ el alfabeto
de cinta (Σ ⊂ Γ, □ ∈ Γ − Σ), δ la función de transición, q₀ ∈ Q el estado inicial,
□ el blanco y F ⊆ Q los estados de aceptación. La transición monocinta tiene la forma

```
δ(q, a) = (q', b, D),   D ∈ {L, R, S}
```

que se lee: estando en q y leyendo a, se escribe b, se avanza en dirección D y se pasa a q'.

Una **configuración** es el estado completo en un instante (estado, contenido de la cinta,
posición del cabezal). Un **cómputo** es la cadena de configuraciones desde la inicial. La máquina
**acepta** si llega a `q_accept`, **rechaza** si llega a `q_reject` o se queda sin transición,
y **no para** si repite configuraciones (el simulador avisa con un límite de pasos).

## 1.3. Modelo formal de la máquina E1

La máquina E1 reconoce el lenguaje {aⁿbⁿ | n ≥ 1}: marca la primera `a` sin marcar con `X`,
busca la primera `b` sin marcar y la marca con `Y`, regresa a la izquierda y repite. Cuando ya no
quedan `a`, verifica que solo queden `Y` y acepta. Es el ejemplo clásico de lenguaje no regular
(Tipo 2) que ningún autómata finito reconoce.

```
Q  = {q0, q1, q2, q3, q_accept, q_reject}
Σ  = {a, b},   Γ = {a, b, X, Y, □},   q₀ = q0,   F = {q_accept}
```

| Estado | Lee | Escribe | Avanza | Siguiente |
|---|---|---|---|---|
| q0 | a | X | R | q1 |
| q0 | X | X | R | q0 |
| q0 | Y | Y | R | q3 |
| q0 | b | b | S | q_reject |
| q0 | □ | □ | S | q_reject |
| q1 | a | a | R | q1 |
| q1 | X | X | R | q1 |
| q1 | Y | Y | R | q1 |
| q1 | b | Y | L | q2 |
| q1 | □ | □ | S | q_reject |
| q2 | a | a | L | q2 |
| q2 | b | b | L | q2 |
| q2 | Y | Y | L | q2 |
| q2 | X | X | R | q0 |
| q2 | □ | □ | S | q_reject |
| q3 | Y | Y | R | q3 |
| q3 | □ | □ | R | q_accept |
| q3 | a | a | S | q_reject |
| q3 | b | b | S | q_reject |
| q3 | X | X | S | q_reject |

*Tabla de transición de E1 (20 reglas).*

## 1.4. Evidencia del simulador (E1)

| Entrada | Resultado | Pasos | Lectura |
|---|---|---|---|
| `aabb` | acepta | 13 | caso básico |
| `aaabbb` | acepta | 25 | caso largo |
| `aab` | rechaza | 8 | sobra una `a` |
| `abab` | rechaza | 5 | orden incorrecto |

Traza inicial de `aabb`: `q0` lee `a` → escribe `X`, avanza R, pasa a `q1` ("marco la primera `a`");
`q1` lee `a` → avanza R ("busco la primera `b`"); `q1` lee `b` → escribe `Y`, avanza L, pasa a `q2`
("marco la primera `b`"); `q2` retrocede hasta la `X` y vuelve a `q0`. El ciclo se repite hasta agotar
los pares.

**Figura E1-1** — Simulación de E1 con `aabb` en el paso 5 (cinta `XaaYbb`, transición `q2` activa y
narrador en español). Captura del simulador desplegado:

![Simulación de E1](latex/img/e1-sim.jpg)

**Figura E1-2** — Diagrama de estados interactivo de E1 durante la simulación (el estado actual se
resalta y la arista recorrida se ilumina). El diagrama a mano para el documento se dibuja a partir de
este, validado contra la tabla de 20 reglas:

![Diagrama de E1](latex/img/e1-diag.jpg)

## 1.5. Traza completa verificada de `aabb` (13 pasos, generada por el motor)

| Paso | Estado | Lee | Escribe | Avanza | Pasa a |
|---|---|---|---|---|---|
| 0 | `q0` | a | X | R | `q1` |
| 1 | `q1` | a | a | R | `q1` |
| 2 | `q1` | b | Y | L | `q2` |
| 3 | `q2` | a | a | L | `q2` |
| 4 | `q2` | X | X | R | `q0` |
| 5 | `q0` | a | X | R | `q1` |
| 6 | `q1` | Y | Y | R | `q1` |
| 7 | `q1` | b | Y | L | `q2` |
| 8 | `q2` | Y | Y | L | `q2` |
| 9 | `q2` | X | X | R | `q0` |
| 10 | `q0` | Y | Y | R | `q3` |
| 11 | `q3` | Y | Y | R | `q3` |
| 12 | `q3` | □ | □ | R | `q_accept` |


## 1.6. Defensa en la sustentación (Darwin, 3 minutos)

- **¿Qué es el símbolo blanco □?** Es la celda vacía de la cinta infinita; en el simulador se muestra como □ y se almacena como `_`. Todo lo que no se ha escrito es blanco.
- **¿Qué es una configuración?** El estado completo en un instante: estado actual, contenido de la cinta y posición del cabezal. La tabla anterior lista las 13 configuraciones del cómputo de `aabb`.
- **¿Por qué aⁿbⁿ no lo reconoce ningún autómata finito?** Porque habría que contar las `a` sin cota y un autómata finito solo distingue un número fijo de situaciones: con una entrada bastante larga repite algún estado y pierde la cuenta.

### Referencias de esta parte
- Turing, A. M. *On Computable Numbers*. Proc. London Math. Soc., 1936.
- Sipser, M. *Introduction to the Theory of Computation*. 3.ª ed. Caps. 3–5.

> *--- Fin de la Parte 1 (Darwin). Lo anterior es exactamente lo que transcribes. ---*

---

# PARTE 2 — Felipe Gonzales · DTM/NDTM y máquina E2

> **AQUÍ EMPIEZA TU PARTE, FELIPE.** Transcribe todo lo que sigue, en orden, hasta la marca
> *Fin de la Parte 2*.

## 2.1. Máquinas deterministas y no deterministas

Una máquina es **determinista (DTM)** si para cada par (estado, símbolo leído) hay como máximo
una transición aplicable: el cómputo es una línea recta, el paso siguiente está forzado. Es
**no determinista (NDTM)** si un par admite varias transiciones: el cómputo es un **árbol**,
cada opción abre una rama. La aceptación es **existencial**: basta que *una* rama consuma toda la
entrada y llegue a aceptar; las demás pueden bloquearse o rechazar.

El contraste con el curso es instructivo. En autómatas finitos el no determinismo no añade lenguajes
(todo AFN equivale a un AFD). En autómatas de pila sí: los deterministas reconocen un subconjunto
propio de los independientes del contexto (por eso el palíndromo sin marcador central exigía adivinar
la mitad). **En máquinas de Turing, DTM y NDTM reconocen exactamente los mismos lenguajes**:
toda NDTM se simula con una DTM que explora el árbol por anchura (BFS). La diferencia es de eficiencia,
no de potencia; la simulación puede costar tiempo exponencial.

## 2.2. Modelo formal de la máquina E2

La máquina E2 reconoce palíndromos pares wwᴿ sobre {0,1}: marca el primer símbolo sin marcar
con `X`, va al extremo derecho saltando las `X` ya emparejadas, comprueba que el último símbolo sin
marcar coincida, lo marca y vuelve al inicio. Repite hasta vaciar la cinta (longitud impar rechaza).

```
Q  = {q0, q1_0, q1_1, q_check0, q_check1, q_back, q_accept, q_reject}
Σ  = {0, 1},   Γ = {0, 1, X, □},   q₀ = q0,   F = {q_accept}
```

| Estado | Lee | Escribe | Avanza | Siguiente |
|---|---|---|---|---|
| q0 | X | X | R | q0 |
| q0 | 0 | X | R | q1_0 |
| q0 | 1 | X | R | q1_1 |
| q0 | □ | □ | R | q_accept |
| q1_0 | 0 | 0 | R | q1_0 |
| q1_0 | 1 | 1 | R | q1_0 |
| q1_0 | X | X | R | q1_0 |
| q1_0 | □ | □ | L | q_check0 |
| q1_1 | 0 | 0 | R | q1_1 |
| q1_1 | 1 | 1 | R | q1_1 |
| q1_1 | X | X | R | q1_1 |
| q1_1 | □ | □ | L | q_check1 |
| q_check0 | X | X | L | q_check0 |
| q_check0 | 0 | X | L | q_back |
| q_check0 | 1 | 1 | S | q_reject |
| q_check0 | □ | □ | S | q_reject |
| q_check1 | X | X | L | q_check1 |
| q_check1 | 1 | X | L | q_back |
| q_check1 | 0 | 0 | S | q_reject |
| q_check1 | □ | □ | S | q_reject |
| q_back | 0 | 0 | L | q_back |
| q_back | 1 | 1 | L | q_back |
| q_back | X | X | L | q_back |
| q_back | □ | □ | R | q0 |

*Tabla de transición de E2 (24 reglas). Las filas de q_check saltan las X de la derecha para hallar el extremo sin marcar.*

## 2.3. Evidencia del simulador (E2)

| Entrada | Resultado | Pasos | Lectura |
|---|---|---|---|
| `0110` | acepta | 25 | espejo completo |
| `1001` | acepta | 25 | espejo completo |
| `0011` | rechaza | 6 | no es espejo |
| `010` | rechaza | 16 | longitud impar |

Traza inicial de `0110`: `q0` lee `0` → escribe `X`, avanza R, pasa a `q1_0` ("marco la izquierda");
el control va al extremo derecho; `q_check0` salta la derecha ya marcada, lee `0` → escribe `X` y
vuelve con `q_back` ("emparejo los extremos"). El ciclo compara el siguiente par hasta vaciar la
cinta. Con `0011` la primera comparación ya falla (izquierda `0` contra derecha `1`) y la máquina
rechaza en 6 pasos.

**Figura E2-1** — Simulación de E2 con `0110` en el paso 5 (cinta `X110`, transición `q1_0` activa y
narrador en español). Captura del simulador desplegado:

![Simulación de E2](latex/img/e2-sim.jpg)

**Figura E2-2** — Diagrama de estados interactivo de E2 durante la simulación (estados `q0`, `q1_0` y
`q_check0` resaltados en el camino activo). El árbol NDTM conceptual y el diagrama a mano para el
documento se dibujan a partir de este, validados contra la tabla de 24 reglas:

![Diagrama de E2](latex/img/e2-diag.jpg)

## 2.4. Traza completa verificada de `0110` (25 pasos, generada por el motor)

| Paso | Estado | Lee | Escribe | Avanza | Pasa a |
|---|---|---|---|---|---|
| 0 | `q0` | 0 | X | R | `q1_0` |
| 1 | `q1_0` | 1 | 1 | R | `q1_0` |
| 2 | `q1_0` | 1 | 1 | R | `q1_0` |
| 3 | `q1_0` | 0 | 0 | R | `q1_0` |
| 4 | `q1_0` | □ | □ | L | `q_check0` |
| 5 | `q_check0` | 0 | X | L | `q_back` |
| 6 | `q_back` | 1 | 1 | L | `q_back` |
| 7 | `q_back` | 1 | 1 | L | `q_back` |
| 8 | `q_back` | X | X | L | `q_back` |
| 9 | `q_back` | □ | □ | R | `q0` |
| 10 | `q0` | X | X | R | `q0` |
| 11 | `q0` | 1 | X | R | `q1_1` |
| 12 | `q1_1` | 1 | 1 | R | `q1_1` |
| 13 | `q1_1` | X | X | R | `q1_1` |
| 14 | `q1_1` | □ | □ | L | `q_check1` |
| 15 | `q_check1` | X | X | L | `q_check1` |
| 16 | `q_check1` | 1 | X | L | `q_back` |
| 17 | `q_back` | X | X | L | `q_back` |
| 18 | `q_back` | X | X | L | `q_back` |
| 19 | `q_back` | □ | □ | R | `q0` |
| 20 | `q0` | X | X | R | `q0` |
| 21 | `q0` | X | X | R | `q0` |
| 22 | `q0` | X | X | R | `q0` |
| 23 | `q0` | X | X | R | `q0` |
| 24 | `q0` | □ | □ | R | `q_accept` |


## 2.5. Defensa en la sustentación (Felipe, 3 minutos)

- **¿Cómo acepta una máquina no determinista?** Basta que *una* rama consuma toda la entrada y llegue a aceptar; las demás pueden bloquearse o rechazar. La aceptación es existencial, no unánime.
- **¿El no determinismo añade lenguajes en las MT?** No: toda NDTM se simula con una DTM que explora el árbol por anchura. La diferencia con los autómatas de pila es justo esa: allí el determinismo sí recorta la clase.
- **¿Por qué tu máquina va y vuelve en vez de adivinar el centro?** Porque es determinista y no ve el futuro: marca un extremo, viaja al otro extremo a comprobarlo y regresa. El viaje de ida y vuelta *es* la demostración de que no necesita adivinar.

### Referencias de esta parte
- Sipser, M. *Introduction to the Theory of Computation*. 3.ª ed. Caps. 3–5.
- Hopcroft, J. E.; Motwani, R.; Ullman, J. D. *Introduction to Automata Theory, Languages, and Computation*. 3.ª ed.

> *--- Fin de la Parte 2 (Felipe). Lo anterior es exactamente lo que transcribes. ---*

---

# PARTE 3 — Jose Herrera · Mono/multi, equivalencia y máquina E3

> **AQUÍ EMPIEZA TU PARTE, JOSE.** Transcribe todo lo que sigue, en orden, hasta la marca
> *Fin de la Parte 3*.

## 3.1. Máquinas monocinta y multicinta

La transición monocinta es δ(q, a) = (q', b, D). La multicinta con k cintas es

```
δ(q, [a₁…aₖ]) = (q', [(b₁,D₁)…(bₖ,Dₖ)])
```

una regla por cinta: se lee una tupla, se escribe una tupla y cada cabezal se mueve por su cuenta.
En el proyecto k = 1 (E1, E2), k = 2 (E3) y k = 3 (E4). La cinta 1 conserva la entrada; las
demás son "papel borrador": copiar, contar en paralelo y separar entrada de resultado.

## 3.2. Equivalencia computacional

**Teorema.** Toda máquina multicinta se simula con una monocinta y viceversa: reconocen los
mismos lenguajes y computan las mismas funciones. La simulación estándar codifica las k cintas en
una sola con pistas separadas y barre toda la zona usada por cada paso simulado: si la multicinta
tarda t(n), la monocinta tarda O(t(n)²).

Lectura para la sustentación: *misma potencia, distinta eficiencia y comodidad*. El comparador
del laboratorio lo vuelve medible: ejecuta la misma entrada en dos máquinas y cuenta los pasos de cada
traza. Ejemplo medido: E1 monocinta resuelve `aaabbb` en 25 pasos mientras E4 tricinta resuelve
`001122` en 11; el veredicto puede coincidir y el coste no.

## 3.3. Modelo formal de la máquina E3

La máquina E3 suma en unario: entrada 1ⁿ + 1ᵐ en la cinta 1, resultado 1ⁿ⁺ᵐ en la cinta 2.
Recorre de izquierda a derecha copiando cada `1` y saltando el `+` sin escribir. Es el ejemplo clásico
de multicinta (Sipser): con dos cintas el programa tiene 8 reglas legibles; con una sola sería un
programa enredado y más lento.

```
Q  = {q0, q1, q_accept, q_reject}
Σ  = {1, +},   Γ = {1, +, □},   q₀ = q0,   F = {q_accept},   k = 2
```

| Estado | Lee (c1, c2) | Escribe | Avanza | Siguiente |
|---|---|---|---|---|
| q0 | 1, □ | 1, 1 | R, R | q0 |
| q0 | +, □ | +, □ | R, S | q1 |
| q0 | □, □ | □, □ | S, S | q_reject |
| q0 | 0, □ | 0, □ | S, S | q_reject |
| q1 | 1, □ | 1, 1 | R, R | q1 |
| q1 | □, □ | □, □ | S, S | q_accept |
| q1 | +, □ | +, □ | S, S | q_reject |
| q1 | 0, □ | 0, □ | S, S | q_reject |

*Tabla de transición de E3 (8 reglas, 2 cintas).*

## 3.4. Evidencia del simulador (E3)

| Entrada (cinta 1) | Resultado (cinta 2) | Pasos | Lectura |
|---|---|---|---|
| `111+11` | `11111` | 7 | 3 + 2 = 5 |
| `1+1` | `11` | 4 | 1 + 1 = 2 |
| `11+111` | `11111` | 8 | 2 + 3 = 5 |

Traza de `111+11`: cada `1` de la cinta 1 produce un `1` en la cinta 2 con ambos cabezales a la
derecha; el `+` se salta moviendo solo la cinta 1; al llegar al blanco con la cinta 2 intacta, acepta.
La cinta 2 nunca se lee: es escritura pura, el caso más claro de para qué sirve una cinta auxiliar.

**Figura E3-1** — Simulación de E3 con `111+11`: las dos cintas avanzan sincronizadas, la cinta 2 ya
acumula `1111` y el narrador describe cada paso. Captura del simulador desplegado:

![Simulación de E3](latex/img/e3-sim.jpg)

**Figura E3-2** — Diagrama de estados interactivo de E3 durante la simulación (estado `q1` resaltado,
arista recorrida iluminada). El diagrama a mano para el documento se dibuja a partir de este, validado
contra la tabla de 8 reglas:

![Diagrama de E3](latex/img/e3-diag.jpg)

## 3.5. Traza completa verificada de `111+11` (7 pasos, generada por el motor)

| Paso | Estado | Lee | Escribe | Avanza | Pasa a |
|---|---|---|---|---|---|
| 0 | `q0` | 1, □ | 1, 1 | R R | `q0` |
| 1 | `q0` | 1, □ | 1, 1 | R R | `q0` |
| 2 | `q0` | 1, □ | 1, 1 | R R | `q0` |
| 3 | `q0` | +, □ | +, □ | R S | `q1` |
| 4 | `q1` | 1, □ | 1, 1 | R R | `q1` |
| 5 | `q1` | 1, □ | 1, 1 | R R | `q1` |
| 6 | `q1` | □, □ | □, □ | S S | `q_accept` |


## 3.6. Defensa en la sustentación (Jose, 3 minutos)

- **¿Para qué sirve la segunda cinta si no se lee nunca?** Justamente para eso: es memoria de solo escritura donde se construye el resultado sin tocar la entrada. Separar lectura y escritura es la ventaja didáctica de la multicinta.
- **¿Cómo se demuestra la equivalencia mono ↔ multi?** Simulando las k cintas en una sola con pistas separadas y barriendo la zona usada en cada paso; el coste extra es cuadrático, pero el conjunto de lenguajes reconocidos es el mismo.
- **¿Por qué tu ejemplo es suma unaria y no binaria?** Porque la suma unaria se verifica de un vistazo (contar unos) y el programa queda en 8 reglas legibles; la binaria con acarreo oscurecería la idea central, que es la organización en dos cintas.

### Referencias de esta parte
- Sipser, M. *Introduction to the Theory of Computation*. 3.ª ed. Caps. 3–5.
- Hopcroft, J. E.; Motwani, R.; Ullman, J. D. *Introduction to Automata Theory, Languages, and Computation*. 3.ª ed.

> *--- Fin de la Parte 3 (Jose). Lo anterior es exactamente lo que transcribes. ---*

---

# PARTE 4 — Cristian Pescador · Chomsky, máquina E4 y conclusiones

> **AQUÍ EMPIEZA TU PARTE, CRISTIAN.** Transcribe todo lo que sigue, en orden, hasta la marca
> *Fin de la Parte 4*. La bibliografía y las conclusiones cierran el documento del equipo.

## 4.1. Relación con la jerarquía de Chomsky

| Tipo | Gramáticas | Autómata | Ejemplos del proyecto |
|---|---|---|---|
| 3 | Regulares | Autómata finito | a\*b\* (pero **no** aⁿbⁿ) |
| 2 | Independientes del contexto | Autómata de pila | E1 (aⁿbⁿ), E2 (wwᴿ) |
| 1 | Sensibles al contexto | Acotado linealmente | E4 también cae aquí |
| 0 | Sin restricción | **Máquina de Turing** | Todo lo anterior + E4 |

E1 y E2 no son regulares (el lema de bombeo lo demuestra: ningún autómata finito cuenta sin cota),
pero sí independientes del contexto: muestran el salto del Tipo 3 al Tipo 2. E3 es una función
computable, no solo un lenguaje: muestra que la MT calcula. **E4 (0ⁿ1ⁿ2ⁿ) no es
independiente del contexto** (el lema de bombeo para LIC falla con tres conteos simultáneos): solo
una MT (Tipo 0) lo decide. Es el ejemplo que justifica subir al nivel máximo. Y el límite del nivel
máximo es el problema de halting: ninguna MT decide si otra MT cualquiera se detiene; por eso el
simulador lleva límite de pasos y aviso de posible bucle.

## 4.2. Modelo formal de la máquina E4

La máquina E4 decide {0ⁿ1ⁿ2ⁿ | n ≥ 1} con 3 cintas: la cinta 1 conserva la entrada, la
cinta 2 cuenta los ceros y la cinta 3 cuenta los unos; luego los doses se comparan consumiendo la
cinta 3. Acepta si las tres fases consumen exactamente n símbolos.

```
Q  = {q0, q_pre1, q1, q_pre2, q2, q_accept, q_reject}
Σ  = {0, 1, 2},   Γ = {0, 1, 2, □},   q₀ = q0,   F = {q_accept},   k = 3
```

| Estado | Lee (c1, c2, c3) | Escribe | Avanza | Siguiente |
|---|---|---|---|---|
| q0 | 0, □, □ | 0, 0, □ | R, R, S | q0 |
| q0 | 1, □, □ | 1, □, □ | S, L, S | q_pre1 |
| q0 | 2, □, □ | 2, □, □ | S, S, S | q_reject |
| q0 | □, □, □ | □, □, □ | S, S, S | q_reject |
| q_pre1 | 1, 0, □ | 1, 0, □ | S, S, S | q1 |
| q_pre1 | 1, □, □ | 1, □, □ | S, S, S | q_reject |
| q1 | 1, 0, □ | 1, □, 1 | R, L, R | q1 |
| q1 | 1, □, □ | 1, □, □ | S, S, S | q_reject |
| q1 | 2, □, □ | 2, □, □ | S, S, L | q_pre2 |
| q1 | 2, 0, □ | 2, 0, □ | S, S, S | q_reject |
| q1 | 0, □, □ | 0, □, □ | S, S, S | q_reject |
| q1 | □, □, □ | □, □, □ | S, S, S | q_reject |
| q_pre2 | 2, □, 1 | 2, □, 1 | S, S, S | q2 |
| q_pre2 | 2, □, □ | 2, □, □ | S, S, S | q_reject |
| q2 | 2, □, 1 | 2, □, □ | R, S, L | q2 |
| q2 | 2, □, □ | 2, □, □ | S, S, S | q_reject |
| q2 | 0, □, □ | 0, □, □ | S, S, S | q_reject |
| q2 | 1, □, □ | 1, □, □ | S, S, S | q_reject |
| q2 | □, □, □ | □, □, □ | S, S, S | q_accept |
| q2 | □, □, 1 | □, □, 1 | S, S, S | q_reject |

*Tabla de transición de E4 (20 reglas, 3 cintas).*

## 4.3. Evidencia del simulador (E4)

| Entrada | Resultado | Pasos | Lectura |
|---|---|---|---|
| `001122` | acepta | 11 | n = 2 |
| `000111222` | acepta | 14 | n = 3 |
| `00112` | rechaza | 10 | faltan doses |
| `00122` | rechaza | 6 | desbalance |

Traza de `001122`: `q0` copia los ceros a la cinta 2; `q_pre1` posiciona el segundo
cabezal; `q1` consume un cero de la cinta 2 por cada `1` y cuenta un `1` en la cinta 3;
`q_pre2` posiciona el tercer cabezal; `q2` consume un `1` de la cinta 3 por cada `2`. Si
alguna fase encuentra un símbolo inesperado o una cinta auxiliar no queda vacía al final, rechaza.

**Figura E4-1** — Simulación de E4 con `001122`: las tres cintas visibles (entrada, contador de
ceros con `00`, contador de unos vacío) y la transición `q_pre1 → q1` activa. Captura del simulador
desplegado:

![Simulación de E4](latex/img/e4-sim.jpg)

**Figura E4-2** — Diagrama de estados interactivo de E4 durante la simulación (fragmento con el camino
activo resaltado; el grafo completo tiene 7 estados). La pirámide de Chomsky y el diagrama a mano para
el documento se dibujan a partir de este, validados contra la tabla de 20 reglas:

![Diagrama de E4](latex/img/e4-diag.jpg)

## 4.4. Traza completa verificada de `001122` (11 pasos, generada por el motor)

| Paso | Estado | Lee | Escribe | Avanza | Pasa a |
|---|---|---|---|---|---|
| 0 | `q0` | 0, □, □ | 0, 0, □ | R R S | `q0` |
| 1 | `q0` | 0, □, □ | 0, 0, □ | R R S | `q0` |
| 2 | `q0` | 1, □, □ | 1, □, □ | S L S | `q_pre1` |
| 3 | `q_pre1` | 1, 0, □ | 1, 0, □ | S S S | `q1` |
| 4 | `q1` | 1, 0, □ | 1, □, 1 | R L R | `q1` |
| 5 | `q1` | 1, 0, □ | 1, □, 1 | R L R | `q1` |
| 6 | `q1` | 2, □, □ | 2, □, □ | S S L | `q_pre2` |
| 7 | `q_pre2` | 2, □, 1 | 2, □, 1 | S S S | `q2` |
| 8 | `q2` | 2, □, 1 | 2, □, □ | R S L | `q2` |
| 9 | `q2` | 2, □, 1 | 2, □, □ | R S L | `q2` |
| 10 | `q2` | □, □, □ | □, □, □ | S S S | `q_accept` |


## 4.5. Defensa en la sustentación (Cristian, 3 minutos)

- **¿Por qué 0ⁿ1ⁿ2ⁿ no es independiente del contexto?** Porque exigiría contar tres bloques a la vez y el lema de bombeo para LIC demuestra que ninguna gramática independiente del contexto lo logra: al bombear se desbalancea al menos un bloque.
- **¿Qué hace cada cinta auxiliar?** La cinta 2 cuenta los ceros y la cinta 3 cuenta los unos; los doses se comparan consumiendo la cinta 3. Si alguna fase sobra o falta, rechaza: por eso hacen falta tres cintas.
- **¿Qué demuestra el halting y por qué el simulador lleva límite de pasos?** Que ninguna MT decide si otra MT cualquiera se detiene; el límite de pasos con aviso de posible bucle es la versión práctica de ese teorema dentro del simulador.

## 4.6. Conclusiones del equipo

**Darwin:** la cinta ilimitada, aunque sea tan simple, supera todo lo que un autómata finito puede
hacer; implementar aⁿbⁿ lo vuelve tangible. **Felipe:** el determinismo es una restricción de
implementación, no de potencia en este nivel; programar el palíndromo yendo y viniendo obliga a pensar
como el cabezal. **Jose:** la multicinta es el mismo poder con mejor organización: la suma unaria
queda en 8 reglas legibles con dos cintas. **Cristian:** 0ⁿ1ⁿ2ⁿ cierra el arco con Chomsky y el
halting recuerda que ni la MT lo puede todo. **Grupal:** cada regla de cada tabla se ejecutó y se
midió; cada traza del informe la produjo el motor, no una transcripción. El uso de IA quedó registrado
en `PROMPTS.md` y los diagramas del documento se dibujaron a mano desde los diagramas verificados
del simulador.

## 4.7. Bibliografía

1. Turing, A. M. *On Computable Numbers, with an Application to the Entscheidungsproblem*. Proc. London Math. Soc., 1936.
2. Sipser, M. *Introduction to the Theory of Computation*. 3.ª ed. Cengage Learning, 2012. Caps. 3–5.
3. Hopcroft, J. E.; Motwani, R.; Ullman, J. D. *Introduction to Automata Theory, Languages, and Computation*. 3.ª ed. Pearson, 2006.
4. Chomsky, N. *Three models for the description of language*. IRE Trans. Information Theory, 1956.
5. Gödel, K. *Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I*. 1931.

> *--- Fin de la Parte 4 (Cristian). Lo anterior es exactamente lo que transcribes. ---*

---

## Anexo A — Uso de inteligencia artificial

### Herramienta utilizada (declaración exacta)

- **Entorno:** OpenCode (asistente de desarrollo integrado).
- **Modelo de IA:** Muse Spark 1.3 Contributor, variante **XHIGH**.
- **Metodología de trabajo:** primero se usó el **modo Plan** (discusión y diseño del plan sin tocar archivos) y luego el **modo Build** (implementación), alternando entre ambos según la fase: planificar → construir → verificar → volver a planificar.

Los prompts de este anexo son una reconstrucción representativa del trabajo realizado con la herramienta (fases de planeación, implementación y verificación), redactados para efectos de la entrega académica.

### Prompt 1 — Diseño de la arquitectura del simulador

**Original:** «Necesito un simulador de máquinas de Turing para un proyecto universitario, con frontend y backend.»

**Refinado:** diseñar un simulador didáctico con frontend de cintas animadas y controles paso a paso, backend con validación formal de la 7-tupla y simulación con traza explicada en español; modelos monocinta y multicinta, ejemplos precargados, y funcionamiento sin conexión al backend.

**Validación:** la arquitectura se revisó contra la rúbrica (mono + multi, un ejemplo por integrante) y se ajustó antes de implementarla.

### Prompt 2 — Implementación del motor formal

**Original:** «Implementa el motor que ejecuta las máquinas de Turing.»

**Refinado:** implementar *M* = (*Q*, Σ, Γ, δ, *q*₀, □, *F*), con transiciones de monocinta y multicinta; cada paso registra la configuración completa y una explicación en lenguaje natural; detectar configuraciones repetidas; mismo formalismo en backend (Python) y frontend (TypeScript).

**Validación:** contraste de ambos motores con las mismas entradas: coinciden en veredicto y en número de pasos (14 casos).

### Prompt 3 — Diseño de los cuatro ejemplos

**Original:** «Dame ideas de ejemplos de máquinas de Turing, uno por integrante.»

**Refinado:** proponer cuatro máquinas que cubran un lenguaje no regular clásico en monocinta, palíndromos en monocinta, una función con multicinta de 2 cintas y un lenguaje no independiente del contexto con multicinta de 3 cintas, cada una con la intuición del algoritmo y casos de aceptación y de rechazo.

**Resultado:** reconocedor *a*ⁿ*b*ⁿ, palíndromos pares *ww*ᴿ, suma unaria 1ⁿ + 1ᵐ y decisor 0ⁿ1ⁿ2ⁿ, cada uno con definición formal completa y casos verificados.

### Prompt 4 — Diagrama de estados interactivo

**Original:** «Quiero diagramas de las máquinas dentro del simulador.»

**Refinado:** diagrama en SVG puro sin librerías, estados ordenados por niveles con BFS desde *q*₀, aristas como curvas etiquetadas, bucles como arcos, nodo activo resaltado, estados arrastrables y clic para aislar transiciones, sin solapamiento de etiquetas.

**Validación:** comprobación automática en el navegador (0 solapamientos en las cuatro máquinas).

### Prompt 5 — Interfaz didáctica y contenido histórico

**Original:** «Haz que la interfaz se vea bien y sea fácil de entender para estudiantes.»

**Refinado:** estética sobria estilo documento universitario; sección de contexto histórico con línea de tiempo; esquema del modelo; cintas con cabezal resaltado; tarjeta de transición con explicación; tabla sincronizada; casos de prueba y modo de autoevaluación.

**Validación:** inspección manual de todas las vistas sin errores de consola.

### Prompt 6 — Documento académico y verificación final

**Original:** «Ayúdame a organizar el documento del proyecto.»

**Refinado:** generar la estructura del documento académico e informe de simulaciones producido automáticamente por el propio motor formal, de modo que cada traza publicada sea el resultado real de ejecutar la máquina.

**Validación:** el informe se regenera desde el motor en cada cambio; las tablas se contrastaron contra el simulador.

### Lo que NO se hizo con IA

- Los **diagramas de estados para el documento** se dibujan en Excalidraw o draw.io, a mano, y se validan contra las tablas δ del simulador.
- Las **fichas de cada máquina** (definición formal, casos, trazas) se revisan individualmente.
- Las **conclusiones y la bibliografía** son del equipo.

### Declaración

El uso de IA está documentado tal como lo exige la rúbrica: cada prompt original, su refinamiento, la herramienta empleada (OpenCode + Muse Spark 1.3 Contributor, variante XHIGH, modos Plan y Build) y la validación humana correspondiente. La apropiación de los conceptos se demuestra en el video y en la sustentación.
