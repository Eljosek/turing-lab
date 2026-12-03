# Fundamentación teórica — Máquinas de Turing
### Grupo Octopus · Gramáticas y Lenguajes Formales
<!-- Documento base para pegar en el documento colaborativo de Google Docs.
     Cada sección indica su responsable. Revisar y firmar antes de entregar. -->

## 1. Origen y fundamentos (responsable: Darwin Tovar)

### 1.1. El problema que lo originó todo
En 1900 David Hilbert propuso una lista de 23 problemas abiertos, y en 1928 formuló con precisión el
*Entscheidungsproblem* (problema de la decisión): ¿existe un procedimiento mecánico y general que determine si
una fórmula de la lógica de primer orden es un teorema? No se pedía resolver un teorema concreto, sino un método
que sirviera para todos.

En 1931 Kurt Gödel demostró sus teoremas de incompletitud: en todo sistema formal suficientemente expresivo hay
enunciados verdaderos que no se pueden probar dentro del sistema. El sueño de una matemática completamente
mecanizable quedó tocado, pero faltaba la noción precisa de "procedimiento mecánico".

### 1.2. Turing 1936
Alan Turing publicó *On Computable Numbers, with an Application to the Entscheidungsproblem* (1936). Su estrategia
fue definir primero qué significa "computar" mediante un modelo abstracto y mínimo:

- Una **cinta** dividida en celdas, infinita en ambas direcciones, con un símbolo por celda.
- Un **cabezal** que en cada instante lee el símbolo bajo él, escribe uno nuevo y se desplaza una celda a la
  izquierda o a la derecha.
- Un **control finito** con un número fijo de estados que decide qué hacer según el estado actual y el símbolo leído.

Con ese modelo demostró dos cosas: (a) que toda función "intuitivamente computable" se puede describir con su
máquina, y (b) que el *Entscheidungsproblem* no tiene solución: ninguna máquina puede decidirlo. Ese mismo año,
Alonzo Church llegó a la misma conclusión por otro camino (el cálculo lambda). La coincidencia se conoce como la
**tesis de Church-Turing**: todo lo computable lo computa una máquina de Turing.

### 1.3. Por qué importa hoy
La máquina de Turing no es una computadora real: es el patrón contra el que se mide qué significa computar. De ella
salen la arquitectura de von Neumann (programa almacenado), la noción de algoritmo, las clases de complejidad (P, NP)
y el límite fundamental de la computación (el problema de halting, sección 6).

---

## 2. Definición matemática y componentes (responsable: Darwin Tovar)

### 2.1. La 7-tupla
Una máquina de Turing (determinista, monocinta) es la 7-tupla:

```
M = (Q, Σ, Γ, δ, q₀, □, F)
```

| Símbolo | Nombre | Qué es | En nuestro proyecto |
|---|---|---|---|
| `Q` | Estados | Conjunto finito de estados del control | 4 a 8 según la máquina |
| `Σ` | Alfabeto de entrada | Símbolos permitidos en la cadena inicial | `a,b` / `0,1` / `1,+` / `0,1,2` |
| `Γ` | Alfabeto de cinta | `Σ` más los símbolos auxiliares de trabajo | `Σ ∪ {X, Y, □}` |
| `δ` | Transición | Regla: estado + símbolo leído → estado + símbolo escrito + movimiento | `δ(q,a) = (q′, b, D)` |
| `q₀` | Estado inicial | Donde empieza cada cómputo | `q0` |
| `□` | Blanco | Celda vacía; en el simulador se muestra como `□` y se almacena como `_` | `_` |
| `F` | Finales | Estados de aceptación (aquí: `q_accept`; el rechazo usa `q_reject`) | `{q_accept}` |

Exigimos `Σ ⊆ Γ`, `□ ∈ Γ − Σ`, `q₀ ∈ Q`, `F ⊆ Q`.

### 2.2. Configuración, cómputo y parada
Una **configuración** es el estado completo de la máquina en un instante: `(estado, contenido de las cintas,
posición de los cabezales)`. Un **paso** aplica una regla de `δ` y produce la siguiente configuración. El
**cómputo** es la cadena de configuraciones desde la inicial (cabezal al inicio, resto en blanco).

La máquina **para** cuando entra en `q_accept` (acepta) o en `q_reject` / sin transición aplicable (rechaza). Si
repite configuraciones, entra en **bucle** y no para: el simulador lo detecta con un límite de pasos y aviso de
posible ciclo.

### 2.3. Ejemplo mínimo leído paso a paso
Con la máquina E1 (`aⁿbⁿ`), entrada `aabb`, el simulador muestra:

```
paso 0: estado q0, lee a → escribe X, mueve R, va a q1   ("marco la primera a")
paso 1: estado q1, lee a → escribe a, mueve R, sigue en q1 ("busco la primera b")
paso 2: estado q1, lee b → escribe Y, mueve L, va a q2   ("marco la primera b")
paso 3: estado q2, lee a → mueve L, sigue en q2          ("vuelvo a la izquierda")
...
paso 12: estado q3, lee □ → acepta
```

Cada paso del informe `INFORME_SIMULACIONES.html` corresponde a una fila de esta forma.

---

## 3. Máquinas deterministas y no deterministas (responsable: Felipe Gonzales)

### 3.1. Definiciones
- **Determinista (DTM):** para cada par `(estado, símbolo leído)` hay **como máximo una** transición aplicable.
  El cómputo es una línea recta: dada la configuración actual, el paso siguiente está forzado.
- **No determinista (NDTM):** para un par puede haber **varias** transiciones. El cómputo es un **árbol**: cada
  opción abre una rama. La máquina **acepta** si **existe al menos una rama** que llegue a aceptar habiendo
  consumido toda la entrada (aceptación existencial). Las demás ramas pueden bloquearse o rechazar.

### 3.2. El contraste con los autómatas de pila
En autómatas finitos, el no determinismo no añade potencia (todo AFN equivale a un AFD). En autómatas de pila sí:
los AP deterministas reconocen un subconjunto propio de los lenguajes independientes del contexto (por eso el
palíndromo sin marcador central necesita no determinismo). **En máquinas de Turing, DTM y NDTM reconocen
exactamente los mismos lenguajes**: toda NDTM se puede simular con una DTM que explore el árbol por anchura (BFS).
La diferencia es de **eficiencia**, no de potencia: la simulación puede costar tiempo exponencial.

### 3.3. Dónde aparece en el proyecto
La máquina E2 (palíndromos pares `wwᴿ`) es determinista, pero su explicación usa la idea no determinista: *si* la
máquina pudiera adivinar dónde está el centro, bastaría comparar mitades. Como no puede, va y vuelve del extremo
al extremo marcando pares con `X`. El diagrama del simulador muestra el árbol conceptual en la pestaña de teoría.

---

## 4. Máquinas monocinta y multicinta (responsable: Jose Herrera)

### 4.1. Definiciones
- **Monocinta (`k = 1`):** `δ : Q × Γ → Q × Γ × {L, R, S}`. Un solo cabezal, una sola cinta.
- **Multicinta (`k = 2, 3`):** `δ : Q × Γᵏ → Q × (Γ × {L, R, S})ᵏ`. Cada cinta tiene su cabezal; en cada paso se
  lee una tupla de símbolos, se escribe una tupla y cada cabezal se mueve por su cuenta.

En el proyecto: E1 y E2 usan 1 cinta; E3 usa 2 cintas (entrada en la cinta 1, resultado en la cinta 2); E4 usa
3 cintas (entrada + dos contadores).

### 4.2. Ejemplo: la suma unaria (E3)
Entrada en cinta 1: `111+11`. La máquina recorre de izquierda a derecha copiando cada `1` a la cinta 2 y saltando
el `+` sin escribir. Al terminar, la cinta 2 contiene `11111` (3 + 2 = 5). La segunda cinta hace de "papel
borrador": permite separar la entrada del resultado, algo incómodo con una sola cinta.

### 4.3. Ejemplo: el contador triple (E4)
Para `0ⁿ1ⁿ2ⁿ`, la cinta 1 conserva la entrada; la cinta 2 cuenta los ceros y la cinta 3 cuenta los unos; luego los
doses se comparan consumiendo la cinta 3. Sin cintas auxiliares habría que reescribir marcas sobre la misma cinta,
con muchas más idas y vueltas.

---

## 5. Diferencias y equivalencia computacional (responsable: Jose Herrera)

### 5.1. Misma potencia, distinta comodidad
**Teorema (equivalencia):** toda máquina multicinta se puede simular con una monocinta y viceversa. Por tanto
reconocen los mismos lenguajes y computan las mismas funciones.

La simulación estándar codifica las `k` cintas en una sola con pistas separadas y simula cada paso barriendo toda
la zona usada. Si la multicinta tarda `t(n)` pasos, la monocinta tarda `O(t(n)²)`: **equivalencia en potencia,
diferencia cuadrática en eficiencia**.

### 5.2. Lo que muestra el simulador
El comparador del laboratorio ejecuta la misma entrada en dos máquinas y cuenta los pasos. Ejemplo típico:

| Entrada | E1 monocinta | E4 tricinta | Lectura |
|---|---|---|---|
| `aaabbb` / `001122` | ~25 pasos | ~11 pasos | Mismo veredicto posible, distinto coste |

La conclusión para la sustentación: *multicinta no reconoce más lenguajes, pero los decide con menos pasos y con
programas más legibles*.

---

## 6. Relación con la jerarquía de Chomsky (responsable: Cristian Pescador)

### 6.1. Los cuatro niveles
| Tipo | Gramáticas | Autómata | Ejemplo del proyecto |
|---|---|---|---|
| Tipo 3 | Regulares | Autómata finito | `a*b*` (pero **no** `aⁿbⁿ`) |
| Tipo 2 | Independientes del contexto | Autómata de pila | `aⁿbⁿ` (E1), palíndromos (E2) |
| Tipo 1 | Sensibles al contexto | Autómata linealmente acotado | `0ⁿ1ⁿ2ⁿ` también cae aquí |
| Tipo 0 | Sin restricción | **Máquina de Turing** | Todo lo anterior + E4 |

### 6.2. Dónde cae cada ejemplo
- **E1 (`aⁿbⁿ`)** y **E2 (`wwᴿ`)**: no son regulares (ningún AFD los reconoce: el lema de bombeo lo demuestra),
  pero sí independientes del contexto. Muestran el salto del Tipo 3 al Tipo 2.
- **E3 (suma unaria)**: es una *función computable*, no solo un lenguaje: muestra que la MT calcula, no solo decide.
- **E4 (`0ⁿ1ⁿ2ⁿ`)**: no es independiente del contexto (el lema de bombeo para LIC falla con tres conteos). Solo
  una MT (Tipo 0) lo decide. Es el ejemplo que justifica subir al nivel máximo.

### 6.3. El límite: el problema de halting
Turing demostró que no existe máquina que decida, para toda máquina `M` y entrada `w`, si `M` se detiene con `w`.
Por eso el simulador lleva límite de pasos y aviso de posible bucle: es la manifestación práctica del teorema.
El Tipo 0 es lo máximo computable, y aun así hay problemas indecidibles.

---

## 7. Modelos formales de las cuatro máquinas

> Notación: `□` es el blanco (almacenado como `_`). `L/R/S` = izquierda / derecha / quieto.

### E1 — Reconocedor `aⁿbⁿ` · monocinta · Darwin Tovar
`Q = {q0, q1, q2, q3, q_accept, q_reject}`, `Σ = {a, b}`, `Γ = {a, b, X, Y, □}`, `q₀ = q0`.
Idea: marca la primera `a` sin marcar con `X`, busca la primera `b` sin marcar y la marca con `Y`, vuelve a la
izquierda y repite. Cuando ya no quedan `a`, verifica que solo queden `Y` y acepta.
Casos: `aabb` ✓ (13 pasos), `aaabbb` ✓ (25 pasos), `aab` ✗, `abab` ✗.

### E2 — Palíndromos pares `wwᴿ` sobre `{0,1}` · monocinta · Felipe Gonzales
`Q = {q0, q1_0, q1_1, q_check0, q_check1, q_back, q_accept, q_reject}`, `Σ = {0, 1}`, `Γ = {0, 1, X, □}`.
Idea: marca el primer símbolo sin marcar, va al extremo derecho saltando las `X` ya emparejadas, comprueba que el
último símbolo sin marcar coincida, lo marca, y vuelve al inicio. Repite hasta vaciar la cinta.
Casos: `0110` ✓ (25 pasos), `1001` ✓, `0011` ✗, `010` ✗ (longitud impar).

### E3 — Suma unaria `1ⁿ+1ᵐ → 1ⁿ⁺ᵐ` · 2 cintas · Jose Herrera
`Q = {q0, q1, q_accept, q_reject}`, `Σ = {1, +}`, `Γ = {1, +, □}`.
Idea: recorre la cinta 1 de izquierda a derecha copiando cada `1` a la cinta 2; al leer `+` lo salta sin escribir.
Al llegar al blanco, acepta. La cinta 2 termina con la suma.
Casos: `111+11 → 11111` ✓ (7 pasos), `1+1 → 11` ✓, `11+111 → 11111` ✓.

### E4 — Decisor `0ⁿ1ⁿ2ⁿ` · 3 cintas · Cristian Pescador
`Q = {q0, q_pre1, q1, q_pre2, q2, q_accept, q_reject}`, `Σ = {0, 1, 2}`, `Γ = {0, 1, 2, □}`.
Idea: cuenta los ceros en la cinta 2; por cada `1` consume un cero de la cinta 2 y escribe un `1` en la cinta 3;
por cada `2` consume un `1` de la cinta 3. Acepta si las tres fases consumen exactamente `n` símbolos.
Casos: `001122` ✓ (11 pasos), `000111222` ✓ (14 pasos), `00112` ✗, `00122` ✗.

Las tablas δ completas están en `docs/TABLAS_DELTA.md` y las trazas paso a paso en
`docs/INFORME_SIMULACIONES.html` (generado por `backend/report.py` con el motor formal).

---

## 8. Conclusiones

**Darwin:** la máquina de Turing convierte la intuición de "seguir un procedimiento" en un objeto matemático
verificable. Implementar `aⁿbⁿ` me mostró que la memoria ilimitada, aunque sea tan simple como una cinta, supera
todo lo que un autómata finito puede hacer.

**Felipe:** el determinismo es una restricción de implementación, no de potencia en este nivel: programar el
palíndromo yendo y viniendo me obligó a pensar como el cabezal, y el árbol no determinista me sirvió para explicar
*por qué* el algoritmo hace lo que hace.

**Jose:** la multicinta no es "trampa": es el mismo poder con mejor organización. La suma unaria queda en 8 reglas
legibles con dos cintas; en una sola sería un programa enredado y más lento. La equivalencia mono ↔ multi deja de
ser un teorema abstracto cuando se miden los pasos.

**Cristian:** `0ⁿ1ⁿ2ⁿ` cierra el arco con Chomsky: hay lenguajes que exigen contar tres cosas a la vez y solo una
MT los decide. Y el halting recuerda que ni siquiera la MT lo puede todo.

**Grupal:** el simulador no es el fin sino el medio de verificación. Cada regla de cada tabla se ejecutó y se
midió; cada traza del informe la produjo el motor, no una transcripción. El uso de IA quedó registrado en
`PROMPTS.md` con sus validaciones, y los diagramas del documento se dibujaron a mano a partir de los diagramas
interactivos verificados del simulador.

---

## 9. Referencias

1. Turing, A. M. *On Computable Numbers, with an Application to the Entscheidungsproblem*. Proc. London Math. Soc., 1936.
2. Sipser, M. *Introduction to the Theory of Computation*. 3.ª ed. Cengage Learning, 2012. Caps. 3–5.
3. Hopcroft, J. E.; Motwani, R.; Ullman, J. D. *Introduction to Automata Theory, Languages, and Computation*. 3.ª ed. Pearson, 2006.
4. Chomsky, N. *Three models for the description of language*. IRE Trans. Information Theory, 1956.
5. Gödel, K. *Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I*. 1931.
6. Documentación del proyecto: `INFORME_SIMULACIONES.html` (trazas verificadas), `TABLAS_DELTA.md` (tablas δ), código en https://github.com/Eljosek/turing-lab.
