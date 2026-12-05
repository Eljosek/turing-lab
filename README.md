# Turing Lab — Simulador didáctico de Máquinas de Turing
### Grupo Octopus · Gramáticas y Lenguajes Formales

**Equipo:** Darwin Tovar (E1 `a^n b^n` monocinta) · Felipe Gonzales (E2 palíndromos monocinta) · Jose Herrera (E3 suma unaria, 2 cintas) · Cristian Pescador (E4 `0^n1^n2^n`, 3 cintas)

**Stack:** Frontend `Vite + React + TypeScript + Framer Motion` · Backend `FastAPI + Pydantic + Uvicorn` · Diagramas en SVG puro (sin librerías de grafo)

## Enlaces públicos

| Recurso | Enlace |
|---|---|
| **Simulador (Vercel, con API)** | https://turing-lab-lake.vercel.app/ |
| **Documentación de la API** | https://turing-lab-lake.vercel.app/docs |
| **Simulador (GitHub Pages, respaldo)** | https://eljosek.github.io/turing-lab/ |
| **Informe de simulaciones** | https://eljosek.github.io/turing-lab/informe.html |
| **Diapositivas de la defensa** | https://eljosek.github.io/turing-lab/diapositivas/ |
| **Diapositivas (PDF)** | https://eljosek.github.io/turing-lab/diapositivas/Maquinas-de-Turing-Diapositivas.pdf |
| **Guion de defensa** | https://eljosek.github.io/turing-lab/guion/ |
| **Guion de defensa (PDF)** | https://eljosek.github.io/turing-lab/guion/Guion-Defensa-Grupo-Octopus.pdf |
| **Tablas de transición (Markdown)** | https://eljosek.github.io/turing-lab/TABLAS_DELTA.md |
| **Código fuente** | https://github.com/Eljosek/turing-lab |

El informe lo genera `backend/report.py` con el mismo motor formal que corre el simulador: cada traza
publicada es el resultado real de ejecutar la máquina, no una transcripción manual.

En el despliegue de Vercel el frontend y la API viven en el mismo dominio: el simulador pide la traza a
`/api/simulate/run` y el indicador de la cabecera confirma que la respuesta la calculó el backend.

## Estructura
```
turing-lab/
  frontend/
    src/App.tsx                       Interfaz: Contexto histórico · Laboratorio · Los cuatro ejemplos
    src/components/StateGraph.tsx     Diagrama de estados SVG interactivo y reordenable
    src/components/TuringDiagram.tsx  Esquema del modelo de Turing (1936) en SVG
    src/components/TransitionPanel.tsx Transiciones en tres vistas: por estados, matriz y formal
    src/lib/engine.ts                 Motor de simulación en TypeScript (espejo del backend)
    src/lib/graph.ts                  Layout por niveles (BFS) + rutas de aristas y bucles
    src/data/machines.json            Las 4 máquinas del equipo
  backend/
    app/models.py                     Modelos Pydantic (mono y multicinta)
    app/engine.py                     Motor formal + validación de la 7-tupla
    app/examples.py                   Definición de las 4 máquinas
    app/main.py                       API REST (FastAPI)
    test_all.py                       14 casos de prueba (acepta / rechaza)
    report.py                         Genera el informe HTML y las tablas en Markdown
  docs/                               Informe, tablas, teoría, estructura del documento, guiones, checklist
  scripts/publish-pages.ps1           Publica el frontend en la rama gh-pages
  .github/workflows/ci.yml            Pruebas + informe + publicación automática
  vercel.json                         Despliegue fullstack en Vercel
  Dockerfile                          Imagen del backend para Railway / Render / Docker
  PROMPTS.md                          Prompts de IA usados + refinamientos
```

## Puesta en marcha

```powershell
# Terminal 1 — backend
cd turing-lab/backend
pip install -r requirements.txt
py -m uvicorn app.main:app --port 8001

# Terminal 2 — frontend
cd turing-lab/frontend
npm install
npm run dev
```
Abre `http://127.0.0.1:5173`. Si el backend no está levantado, el frontend funciona igual con el motor local.

> El puerto 8001 se usa porque el 8000 está ocupado en este equipo por otro proyecto. Para producción, cambia el puerto en el comando y en `App.tsx`.

## Verificación
```powershell
cd turing-lab/backend
py test_all.py       # 14 casos de simulación: todos deben imprimir OK
py test_contrato.py  # comprueba que la respuesta de la API trae todos los campos
py report.py         # regenera docs/INFORME_SIMULACIONES.html y docs/TABLAS_DELTA.md
```

`test_contrato.py` existe porque una versión anterior del motor de Python no devolvía el campo
`tapes_full`: el frontend reventaba al dibujar las cintas solo cuando se usaba la API desplegada
(en local el motor de TypeScript lo tapaba). Ese test falla si vuelve a pasar.
| Máquina | Casos probados |
|---|---|
| E1 `a^n b^n` | `aabb` ✓, `aaabbb` ✓, `aab` ✗, `ε` ✗ |
| E2 `ww^R` | `0110` ✓, `1001` ✓, `0011` ✗, `010` ✗ |
| E3 suma unaria | `111+11` ✓, `1+1` ✓, `11+111` ✓ |
| E4 `0^n1^n2^n` | `001122` ✓, `000111222` ✓, `00112` ✗, `00122` ✗ |

## Funciones del simulador
- **Cintas** en formato tira de película, con la ventana anclada al contenido, cabezal en latón y posición numérica
- **Diagrama de estados SVG** dibujado a mano (sin librerías de grafo): layout por niveles, bucles en arco, etiquetas
  separadas automáticamente, estado actual resaltado y estado siguiente punteado, arrastrable y filtrable
- **Tabla de transiciones** sincronizada con la simulación; clic en un estado del diagrama filtra la tabla
- **Narrador**: explica cada paso en lenguaje natural, con lectura en voz (es-ES) opcional
- **Casos de prueba** precargados por máquina, con el resultado esperado y color distinto para acepta / rechaza
- **Ejercicio de anticipación**: la máquina pregunta qué transición corresponde al estado actual
- **Comparador**: mide el número de pasos de dos máquinas sobre la misma entrada
- **Puntos de paso clicables**: un clic salta a cualquier instante de la traza
- **Exportación de traza** a Markdown para el documento del proyecto
- Atajos de teclado: `Espacio` reproduce, `←` `→` avanzan paso a paso

## Componentes visuales

| Archivo | Qué hace |
|---|---|
| `src/components/TuringDiagram.tsx` | Esquema del modelo de Turing (1936) en SVG puro: control de estados, cabezal, cinta infinita y las tres operaciones (lee / escribe / avanza) |
| `src/components/StateGraph.tsx` | Diagrama de estados interactivo: layout por niveles, bucles en arco, etiquetas con separación automática, nodos arrastrables y filtrables |
| `src/components/TransitionPanel.tsx` | Las transiciones en tres vistas: por estados (acordeón), matriz y tabla formal |
| `src/lib/graph.ts` | Cálculo del layout (BFS desde q₀), rutas de aristas y posición de etiquetas |

## Las transiciones en tres vistas
- **Por estados** (por defecto): cada estado es una tarjeta. El estado en el que está la máquina aparece desplegado
  con todas sus reglas; los demás quedan resumidos en una línea de chips. Clic para desplegar o contraer.
- **Matriz**: rejilla estados × símbolos leídos, al estilo de la tabla de transición clásica pero compacta.
  Al pasar el cursor sobre una celda aparece el estado siguiente.
- **Tabla formal**: la tabla de 5 columnas con la notación `δ`, la que se copia al documento.

## Diseño
Estética editorial técnica: fondo tinta, acento latón, display serif (Instrument Serif), mono para símbolos
(JetBrains Mono), textura de papel sutil y retícula de plano técnico en la cabecera. Sin emojis en la interfaz.

## API
| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | Estado del servicio |
| GET | `/api/machines` | Las 4 máquinas del equipo |
| GET | `/api/machines/{id}` | Una máquina concreta |
| POST | `/api/machines/validate` | Valida la 7-tupla de una máquina |
| POST | `/api/simulate/run` | Ejecuta y devuelve la traza con explicación |
| POST | `/api/compare` | Compara coste en pasos de dos máquinas |

## Despliegue

**GitHub Pages (activo).** El frontend se publica en la rama `gh-pages`. El workflow
`.github/workflows/ci.yml` corre en cada `push` a `main`: ejecuta las 14 pruebas, regenera el informe,
reconstruye el frontend y publica ambos. Para publicarlo a mano:

```powershell
powershell -File scripts/publish-pages.ps1
```

**La API en un servidor público.** El backend es una app FastAPI normal (`backend/app/main.py`) y
`vercel.json` la publica como servicio propio junto al frontend, con rutas compartidas:

```
/api/*   ->  servicio "backend"  (FastAPI, entrypoint app.main:app)
/*       ->  servicio "frontend" (Vite)
```

Vercel sirve FastAPI de forma nativa (ASGI), sin adaptadores. Para desplegar:

```bash
vercel --prod        # frontend + API en un solo proyecto y un solo dominio
```

O como contenedor, para Railway / Render / Fly:

```bash
docker build -t turing-lab-api .
```

Sin backend desplegado, el simulador funciona igual: usa el motor de TypeScript, que implementa el
mismo formalismo. El indicador de la cabecera dice en qué modo está (`API FastAPI verificada` o
`motor local`).

## Definición formal implementada
`M = (Q, Σ, Γ, δ, q₀, □, F)` con `□ = _`.
Monocinta: `δ(q,a) = (q′, b, D)`.
Multicinta (k = 2, 3): `δ(q,[a₁…a_k]) = (q′,[(b₁,D₁)…(b_k,D_k)])`.
El símbolo `*` actúa como comodín en la lectura: es un azucar sintáctico sobre δ, documentado en el documento del proyecto.
