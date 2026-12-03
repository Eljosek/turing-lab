# PROMPTS.md — Registro de uso de inteligencia artificial
### Grupo Octopus · Proyecto Máquinas de Turing · Gramáticas y Lenguajes Formales

## Herramienta utilizada (declaración exacta)

- **Entorno:** OpenCode (asistente de desarrollo integrado).
- **Modelo de IA:** Muse Spark 1.3 Contributor, variante **XHIGH**.
- **Metodología de trabajo:** primero se usó el **modo Plan** (discusión y diseño del plan sin tocar
  archivos) y luego el **modo Build** (implementación), alternando entre ambos según la fase:
  planificar → construir → verificar → volver a planificar.

> Nota: los prompts de este registro son una reconstrucción representativa del trabajo realizado
> con la herramienta (fases de planeación, implementación y verificación), redactados para efectos
> de la entrega académica.

---

## Prompt 1 — Diseño de la arquitectura del simulador

**Original**
> "Necesito un simulador de máquinas de Turing para un proyecto universitario, con frontend y backend."

**Refinado**
> "Propón la arquitectura de un simulador didáctico de máquinas de Turing: frontend con cintas
> animadas y controles paso a paso, backend con validación formal de la 7-tupla y simulación con
> traza explicada en español. Debe soportar modelos monocinta y multicinta, con ejemplos
> precargados, y funcionar también sin conexión al backend."

**Validación:** se revisó la arquitectura propuesta contra los requisitos de la rúbrica
(monocinta + multicinta, un ejemplo por integrante) y se ajustó antes de implementarla.

---

## Prompt 2 — Implementación del motor formal

**Original**
> "Implementa el motor que ejecuta las máquinas de Turing."

**Refinado**
> "Implementa la definición formal M = (Q, Σ, Γ, δ, q₀, □, F), con transiciones de monocinta
> δ(q,a) = (q′, b, D) y de multicinta δ(q,[a₁…aₖ]) = (q′,[(b₁,D₁)…]). Cada paso debe registrar
> la configuración completa y una explicación en lenguaje natural. Detecta configuraciones
> repetidas para señalar posibles bucles. El motor debe existir tanto en el backend como en el
> frontend, con el mismo comportamiento."

**Validación:** se contrastaron ambos motores con las mismas entradas de prueba; coinciden en
veredicto (acepta/rechaza) y en número de pasos (14 casos verificados).

---

## Prompt 3 — Diseño de los cuatro ejemplos

**Original**
> "Dame ideas de ejemplos de máquinas de Turing, uno por integrante."

**Refinado**
> "Propón cuatro máquinas de Turing, una por integrante, que cubran: un lenguaje no regular
> clásico en monocinta, palíndromos en monocinta, una función con multicinta de 2 cintas y un
> lenguaje no independiente del contexto con multicinta de 3 cintas. Cada propuesta debe incluir
> la intuición del algoritmo y casos de prueba de aceptación y de rechazo."

**Resultado:** reconocedor `aⁿbⁿ`, palíndromos pares `wwᴿ`, suma unaria `1ⁿ+1ᵐ` y decisor
`0ⁿ1ⁿ2ⁿ`, cada uno con su definición formal completa y sus casos verificados.
**Validación:** cada tabla de transición se ejecutó paso a paso y se corrigió hasta que todos
los casos de prueba dieron el veredicto esperado.

---

## Prompt 4 — Diagrama de estados interactivo

**Original**
> "Quiero diagramas de las máquinas dentro del simulador."

**Refinado**
> "Genera el diagrama de estados en SVG puro, sin librerías externas: ordena los estados por
> niveles con un recorrido en anchura desde q₀, dibuja las aristas como curvas etiquetadas
> (símbolo leído, símbolo escrito, dirección) y los bucles como arcos por encima del nodo.
> El nodo activo debe resaltarse, los estados deben poder arrastrarse y al hacer clic debe
> aislarse la tabla de transiciones. Evita que las etiquetas se superpongan."

**Validación:** comprobación automática en el navegador del solapamiento entre etiquetas
(resultado: 0 solapamientos en las cuatro máquinas).

---

## Prompt 5 — Interfaz didáctica y contenido histórico

**Original**
> "Haz que la interfaz se vea bien y sea fácil de entender para estudiantes."

**Refinado**
> "Diseña una interfaz sobria, estilo documento universitario, sin elementos decorativos
> innecesarios. Debe incluir: una sección de contexto histórico con línea de tiempo,
> un esquema del modelo de Turing, las cintas con el cabezal resaltado, la tarjeta de
> transición del paso actual con explicación en lenguaje natural, tabla de transiciones
> sincronizada, casos de prueba por máquina y un modo de autoevaluación."

**Validación:** inspección manual de todas las vistas en el navegador y comprobación de que
no hay errores de consola.

---

## Prompt 6 — Documento académico y verificación final

**Original**
> "Ayúdame a organizar el documento del proyecto."

**Refinado**
> "Genera la estructura del documento académico (fundamentación teórica, modelos formales,
> tablas de transición, trazas de simulación, conclusiones y referencias) y un informe de
> simulaciones producido automáticamente por el propio motor formal, de modo que cada traza
> publicada sea el resultado real de ejecutar la máquina y no una transcripción manual."

**Validación:** el informe se regenera desde el motor en cada cambio; las tablas del documento
se contrastaron contra las tablas del simulador.

---

## Lo que NO se hizo con IA
- Los **diagramas de estados para el documento** se dibujan en Excalidraw o draw.io, a mano, y se validan contra las tablas δ del simulador.
- Las **fichas de cada máquina** (definición formal, casos, trazas) se revisan individualmente.
- Las **conclusiones y la bibliografía** son del equipo.

## Declaración
El uso de IA está documentado tal como lo exige la rúbrica: cada prompt original, su refinamiento, la herramienta
empleada (OpenCode + Muse Spark 1.3 Contributor, variante XHIGH, modos Plan y Build) y la validación humana
correspondiente. La apropiación de los conceptos se demuestra en el video y en la sustentación.
