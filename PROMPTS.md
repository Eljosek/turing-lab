# PROMPTS.md — Registro de uso de inteligencia artificial
### Grupo Octopus · Proyecto Máquinas de Turing · Gramáticas y Lenguajes Formales

## Principio que seguimos
La IA aceleró el andamiaje y la revisión de código. **No** generó los diagramas ni las tablas de transición: esas se
construyeron a mano y se validaron contra el motor. La comprensión se demuestra en la sustentación, donde cada
integrante opera su máquina y responde preguntas sin leer.

## Herramientas
- **Opencode** con modelo MiniMax M3.1 Flash (asistente de desarrollo integrado en el editor)
- **Claude** (generación inicial de la estructura del proyecto)

---

## Prompt 1 — Arquitectura del proyecto

**Original**
> "quiero algo didactico, algo pedagogico, algo muy genial"

**Refinado**
> "Diseña un simulador de máquinas de Turing para un proyecto académico: frontend Vite + React + TypeScript con
> cintas animadas, narrador en español y modo paso a paso; backend FastAPI con validación formal de la 7-tupla y
> simulación con traza; cuatro máquinas, dos monocinta y dos multicinta, una por integrante. Interfaz sobria,
> estilo documento universitario, sin estética de plantilla."

**Herramienta:** Opencode
**Validación:** `npm run build` sin errores; `py test_all.py` con 14 casos en verde; revisión manual de cada transición.

---

## Prompt 2 — Motor formal

**Original**
> "simulador monocinta y multicinta"

**Refinado**
> "Implementa M = (Q, Σ, Γ, δ, q₀, □, F) donde δ para monocinta es δ(q,a) = (q′, b, D) y para multicinta de k cintas
> es δ(q,[a₁…a_k]) = (q′,[(b₁,D₁)…]). La traza debe incluir la explicación de cada paso en español: qué estado,
> qué símbolo lee, qué escribe, a dónde se mueve y por qué. Detecta configuraciones repetidas para señalar posibles
> bucles. Aplica el mismo formalismo en el backend (Python) y en el frontend (TypeScript)."

**Herramienta:** Opencode
**Validación:** contraste de ambos motores con las mismas 14 entradas; ambos coinciden en resultado accepted/rejected
y en el número de pasos.

---

## Prompt 3 — Corrección del ejemplo de suma (pensamiento crítico)

**Original**
> "sumador binario en 2 cintas"

**Refinado**
> "El ejemplo que generaste suma mal: al recorrer la entrada de izquierda a derecha y copiar bits, no alineas las
> columnas, así que el acarreo no se puede calcular. Analiza el error y propón el ejemplo correcto que ilustre la
> ventaja de la multicinta de forma que se pueda verificar."

**Resultado:** se descartó la suma binaria y se adoptó la **suma unaria** `1ⁿ + 1ᵐ → 1ⁿ⁺ᵐ`, que es el ejemplo
clásico de Sipser: la cinta 1 contiene la entrada y la cinta 2 recibe el resultado mientras la máquina copia cada
`1` saltando el `+`. Es verificable de un vistazo y demuestra la utilidad de la segunda cinta.

**Herramienta:** Opencode
**Validación:** `111+11 → 11111`, `1+1 → 11`, `11+111 → 11111`, `1111+111 → 1111111`.

---

## Prompt 4 — Diagrama de estados interactivo

**Original**
> "es posible crear así como diagramas o dibujos de la máquina de Turing"

**Refinado**
> "Genera el diagrama de estados en SVG puro, sin librerías: los estados se ordenan por nivel mediante un recorrido
> en anchura desde q₀; las aristas son curvas con su etiqueta (símbolo leído, símbolo escrito, dirección); los
> bucles se dibujan como arcos por encima del nodo; el nodo activo se rellena; el nodo siguiente se marca con línea
> punteada. Los estados se pueden arrastrar para reorganizar el diagrama y se puede hacer clic para aislar sus
> transiciones. Las etiquetas no deben superponerse."

**Herramienta:** Opencode
**Validación:** comprobación automática en el navegador del solapamiento entre etiquetas (resultado: 0 solapamientos
en las cuatro máquinas) y comprobación de que el `viewBox` se ajusta al contenido dibujado.

---

## Prompt 5 — Rediseño de la interfaz

**Original**
> "no se ve bien, no es nada visual, no quiero que se vea con tanta IA porque se ve full vibecodeado, mejora esa
> interfaz"

**Refinado**
> "Reescribe la interfaz con una estética de documento universitario: fondo papel cálido, tipografía serif para
> títulos, un único azul como acento, bordes finos, sin degradados decorativos, sin emojis en la interfaz y sin
> tarjetas de colores saturados. Añade una pestaña de contexto histórico con una línea de tiempo de 1936 a 1956,
> un esquema SVG del modelo de Turing y una tabla comparativa con el autómata finito y el autómata de pila."

**Herramienta:** Opencode
**Validación:** inspección de las tres pestañas en el navegador y comprobación de que no hay errores de consola.

---

## Lo que NO hicimos con IA
- Los **diagramas de estados para el documento** se dibujan en Excalidraw o draw.io, a mano, y se validan contra las
  tablas δ del simulador.
- Las **fichas de cada máquina** (definición formal, casos, trazas) se revisan individualmente.
- Las **conclusiones y la bibliografía** son del equipo.

## Declaración
El uso de IA está documentado tal como lo exige la rúbrica: cada prompt original, su refinamiento, la herramienta
empleada y la validación humana correspondiente. La apropiación de los conceptos se demuestra en el video y en la
sustentación del 3 de diciembre.
