# Checklist de entrega — Grupo Octopus

## Obligatorios en Classroom
- [ ] **Documento colaborativo** (Google Docs) con teoría, modelos matemáticos, diagramas, tablas, ejemplos, conclusiones y bibliografía
- [ ] **Simulador** desplegado (enlace público) + repositorio con el código
- [ ] **Código fuente** en el repositorio (frontend + backend)
- [ ] **PROMPTS.md** con los prompts originales y refinados + herramienta + validación
- [ ] **Video** con participación de los 4 integrantes (simulador + pizarra digital)
- [ ] **Enlaces de acceso** a todos los recursos, con permisos revisados

## Teoría (reparto)
- [ ] Darwin — Origen, fundamentos y definición matemática (7-tupla, configuración, halt)
- [ ] Felipe — DTM vs NDTM (árbol de cómputo, aceptación existencial)
- [ ] Jose — Mono vs Multi + equivalencia computacional
- [ ] Cristian — Relación con la jerarquía de Chomsky + conclusiones

## Diagramas (a mano, NO generados por IA — el profe los valida)
- [ ] E1 `a^n b^n` — diagrama de estados en Excalidraw/draw.io
- [ ] E2 palíndromos `ww^R` — idem
- [ ] E3 suma unaria (2 cintas) — idem
- [ ] E4 `0^n1^n2^n` (3 cintas) — idem
- [ ] Esquema del modelo de Turing (cinta, cabezal, control) — idem
- [ ] Pirámide de Chomsky con E1–E4 ubicados

## Verificación de simulaciones
- [ ] `py backend/test_all.py` → 14/14 OK (pegar la salida al documento)
- [ ] Cada instancia grabada en video con: acepta, acepta largo, rechaza

## Video (guiones en `docs/GUIONES_VIDEO.md`)
- [ ] Intro grupal 45 s (habla Darwin)
- [ ] Darwin 3.5 min — fundamentos + E1
- [ ] Felipe 3.5 min — DTM/NDTM + E2
- [ ] Jose 3.5 min — mono/multi + E3
- [ ] Cristian 3.5 min + cierre — Chomsky + E4
- [ ] Cada uno muestra su máquina en el simulador Y su diagrama en pizarra

## Sustentación voluntaria (3 dic) → +0.3
- [ ] Operar el simulador en vivo, sin ayuda
- [ ] Dibujar el diagrama en pizarra digital
- [ ] Responder la pregunta asignada

## Preguntas que pueden caer
| Integrante | Pregunta |
|---|---|
| Darwin | ¿Qué es el símbolo blanco □? ¿Qué es una configuración? |
| Felipe | ¿Cómo se acepta en una NDTM? ¿Cambia el conjunto de lenguajes? |
| Jose | ¿Cómo se demuestra la equivalencia mono ↔ multi? ¿Por qué O(n²)? |
| Cristian | ¿Por qué `0^n1^n2^n` no es independiente del contexto? |
