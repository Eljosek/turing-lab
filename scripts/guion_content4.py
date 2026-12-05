# -*- coding: utf-8 -*-
"""Preguntas probables y checklist final."""

QA_PAGES = [
    {
        "kicker": "Preguntas probables · 1 de 2",
        "title": "Lo que pueden <em>preguntar</em>",
        "lede": "No hace falta memorizar: reconozcan la pregunta y respondan en dos o tres frases. Si no saben, digan qué parte del modelo la responde y ofrezcan verificarlo en el simulador.",
        "next": "Página A2 · Jose, Cristian y preguntas generales.",
        "groups": [
            {
                "name": "Darwin · fundamentos",
                "items": [
                    {"q": "¿El blanco es un símbolo de entrada?", "a": "No. □ pertenece a Γ, no a Σ. En el simulador se muestra como □ y se almacena como guion bajo; la cinta vacía no forma parte de la cadena."},
                    {"q": "¿Qué pasa si la máquina entra en bucle?", "a": "Si repite una configuración, en una máquina determinista no sale de ahí. El backend marca loop_suspected; el frontend corta a los 900 pasos. Ninguno decide el halting."},
                    {"q": "¿Parar y aceptar es lo mismo?", "a": "No. Parar es que no haya transición aplicable; aceptar es detenerse en un estado de F. Una máquina puede parar rechazando."},
                    {"q": "¿La cinta infinita existe físicamente?", "a": "No; es una idealización. Modela una memoria que crece tanto como haga falta, sin el límite fijo de un autómata."},
                    {"q": "¿La tesis de Church–Turing es un teorema?", "a": "No; es una tesis sobre el alcance de lo computable. Lo que sí se demuestra es que varios modelos independientes —máquinas de Turing, cálculo lambda— definen la misma clase de funciones."},
                ],
            },
            {
                "name": "Felipe · no determinismo",
                "items": [
                    {"q": "¿Cómo acepta una máquina no determinista?", "a": "De forma existencial: basta que una rama llegue a un estado de aceptación. Las demás pueden bloquearse o rechazar."},
                    {"q": "¿Una NDTM tiene más poder que una DTM?", "a": "No. Toda NDTM se simula con una DTM que recorre el árbol en anchura. El costo puede ser exponencial, pero los lenguajes son los mismos."},
                    {"q": "¿E2 es no determinista?", "a": "No; es determinista. Usa la idea de adivinar el centro: como no puede, va y vuelve marcando pares. El árbol es conceptual, para explicar por qué funciona."},
                ],
            },
        ],
    },
    {
        "kicker": "Preguntas probables · 2 de 2",
        "title": "Preguntas <em>incómodas</em>",
        "lede": "Estas son las que más riesgo tienen. Respiren, respondan corto y no improvisen una teoría nueva. Si la respuesta es técnica, ofrezcan la demo o el informe.",
        "next": "Página A3 · Checklist de último minuto.",
        "groups": [
            {
                "name": "Jose · multicinta",
                "items": [
                    {"q": "¿Cómo se prueba la equivalencia multicinta–monocinta?", "a": "Con una simulación: se codifican las k cintas en una sola con delimitadores y pistas; cada paso se simula barriendo la zona usada. Si la multicinta tarda t, la monocinta tarda O(t²)."},
                    {"q": "Entonces, ¿la multicinta sirve?", "a": "Sí: no da más poder, pero separa entrada, trabajo y salida, reduce pasos y hace el algoritmo más legible. En E3, la suma queda en 8 reglas y 7 pasos."},
                    {"q": "¿La suma unaria es un lenguaje?", "a": "No; es una función total de 1*+1* a 1*. La máquina no decide pertenencia: transforma la cinta y deja el resultado."},
                ],
            },
            {
                "name": "Cristian · Chomsky y límites",
                "items": [
                    {"q": "¿Por qué 0ⁿ1ⁿ2ⁿ no es libre de contexto?", "a": "Porque exige tres conteos iguales y un autómata de pila solo tiene una pila. El lema de bombeo para LIC no puede preservar las tres igualdades al mismo tiempo."},
                    {"q": "¿E4 es Tipo 1 o Tipo 0?", "a": "Es sensible al contexto, Tipo 1: un autómata con cinta acotada lo reconoce. Una máquina de Turing también, porque el Tipo 0 contiene al Tipo 1. Lo importante es que está por encima de los libres de contexto."},
                    {"q": "¿Qué es el problema de halting?", "a": "La pregunta de si una máquina cualquiera se detiene con una entrada dada. Turing demostró que no existe una máquina que lo decida para todos los casos. El límite de pasos del simulador es una salvaguarda práctica, no una solución."},
                ],
            },
            {
                "name": "General · proyecto",
                "items": [
                    {"q": "¿Qué verificaron exactamente?", "a": "14 casos de aceptación y rechazo, 72 transiciones y dos motores independientes. test_all.py pasa 14/14 y test_contrato.py comprueba que la traza tenga todos los campos."},
                    {"q": "¿Qué papel tuvo la IA?", "a": "OpenCode con Muse Spark 1.3 Contributor, variante XHIGH, en modos Plan y Build. Los prompts y validaciones están en PROMPTS.md; las decisiones, la verificación y las conclusiones son del equipo."},
                ],
            },
        ],
    },
]

CHECK = {
    "title": "Checklist de <em>último minuto</em>",
    "lede": "Todo lo que necesita estar listo antes de decir la primera palabra. Si algo falla, el guion sigue: el simulador también corre en el navegador.",
    "before": [
        "Presentación abierta en la diapositiva 01, en pantalla completa.",
        "Simulador abierto en E1, E2, E3 y E4, cada uno en su pestaña.",
        "Backend respondiendo; si no, el motor local del frontend hace el trabajo.",
        "Cronómetro en 15:30; el bloque completo es 16:00.",
        "Este PDF descargado y abierto en otra ventana o en el celular.",
        "Enlaces copiados: Vercel, GitHub, informe y /docs.",
    ],
    "fail": [
        "Si la API no responde: sigan con el motor local. No depuren en vivo.",
        "Si una demo se traba: muestren la captura y digan «la traza completa está en el informe».",
        "Si van tarde: acorten la demo de E1/E2 y la diapositiva 17; nunca el cierre.",
    ],
    "no": [
        "«La MT es más rápida.» → Es más expresiva.",
        "«La multicinta puede más.» → Puede lo mismo, más cómodo.",
        "«0ⁿ1ⁿ2ⁿ solo lo decide una MT.» → Es Tipo 1; una MT también.",
        "«El blanco es de entrada.» → □ ∈ Γ, no ∈ Σ.",
    ],
    "ai": [
        "Herramienta: OpenCode + Muse Spark 1.3 Contributor, variante XHIGH.",
        "Modos: Plan para diseñar, Build para implementar; iteramos planificar → construir → verificar.",
        "Todo está en PROMPTS.md; las conclusiones y la validación son del equipo.",
    ],
    "stats": [
        {"n": "4", "l": "máquinas"},
        {"n": "72", "l": "transiciones"},
        {"n": "14", "l": "casos"},
        {"n": "2", "l": "motores"},
        {"n": "19", "l": "diapositivas"},
        {"n": "15:30", "l": "minutos"},
    ],
    "pron": "<b>Turing</b> (TU-ring) · <b>Gödel</b> (GUÉ-del) · <b>Chomsky</b> (CHOM-ski) · <b>Entscheidungsproblem</b> (ent-SHÁI-dungs-pro-blem).",
}
