# Guiones video + sustentación 3 dic (+0.3)
Total 15-16 min. Todos en cámara al inicio/cierre. Pizarra: Excalidraw/OneNote. Simulador: http://localhost:5173 (o Vercel).

## 0. Intro 0:00-0:45 (habla Darwin, todos visibles)
"Somos Darwin, Felipe, Jose, Cristian. Proyecto MT: simulador fullstack FastAPI+React mono y multicinta. Veremos 4 máquinas con trazas verificadas. Links en descripción."

## 1. Darwin 0:45-4:15 — Fundamentos + E1 anbn
- Teoría: Turing 1936, M=(Q,Σ,Γ,δ,q0,□,F), config, halt.
- Pizarra: cabezal + cinta + control.
- Demo E1: tabla δ(q0,a)=(q1,X,R). Corre aabb paso a paso (narrador), aaabbb play, aab rechaza. Contador pasos.
- Cierre: "La cinta es memoria ilimitada, supero al AFD/AP." Entrega a Felipe: "¿y si debe adivinar?"

## 2. Felipe 4:15-7:45 — DTM vs NDTM + E2 palíndromos
- Teoría: 1 opción vs conjunto, árbol BFS, aceptación existencial, mismo poder en MT.
- Pizarra: árbol 0110, rama ok vs atasco.
- Demo E2: explica ida-vuelta. Corre 0110 paso a paso, 1001 rápido, 0011 rechaza. Muestra tabla iluminada.
- Cierre: "Determinista yendo y viniendo; un NDTM adivinaría el centro." Entrega a Jose.

## 3. Jose 7:45-11:15 — Mono vs Multi + E3 suma unaria
- Teoría: δ multi, comodidad copiar/paralelo, equivalencia (multi→mono cuadrático).
- Pizarra: 2 cintas 111+11 → cinta2 11111.
- Demo E3: corre 111+11 paso a paso, 1+1 rápido. Abre Comparador.
- Cierre: "Misma potencia, distinta eficiencia." Entrega a Cristian.

## 4. Cristian 11:15-14:45 — Chomsky + E4 0n1n2n + cierre
- Teoría: Tipo 0, ubica E1-E4, E4 no es LIC.
- Pizarra: pirámide Chomsky + marcas E1-E4.
- Demo E4: explica cintas 2/3 contadores. Corre 001122, 000111222, 00112 rechaza. Exporta traza (copia Markdown al doc).
- Cierre 45s todos: conclusiones + links + "verificamos 14 casos".

## Preguntas probables
- Darwin: ¿□? → blanco _, ¿loop? → repite config, límite pasos.
- Felipe: ¿aceptación NTM? → basta 1 rama.
- Jose: ¿prueba equivalencia? → simula k cintas en 1 con costo cuadrático.
- Cristian: ¿por qué 0n1n2n no es LIC? → lema bombeo LIC falla con 3 conteos.
