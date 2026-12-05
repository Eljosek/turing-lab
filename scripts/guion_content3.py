# -*- coding: utf-8 -*-
"""Diapositivas 14–19 del guion."""

SLIDES_C = [
    {
        "n": 14, "block": "Bloque 4 · Cristian Pescador", "who": "Habla Cristian Pescador · Chomsky",
        "time": "~60 s", "title": "Cada lenguaje, su máquina",
        "paras": [
            "La jerarquía de Chomsky ordena los lenguajes por la máquina que los reconoce. Tipo 3, regular: autómata finito. Tipo 2, libre de contexto: autómata de pila. Tipo 1, sensible al contexto: autómata con cinta acotada. Tipo 0, recursivamente enumerable: máquina de Turing.",
            "E1 y E2 son Tipo 2. E4, 0ⁿ1ⁿ2ⁿ, es Tipo 1: no es libre de contexto porque exige contar tres bloques. E3 no es un lenguaje: es una función que suma. La MT es el modelo más potente de la jerarquía; aun así hay problemas que no decide, como el halting.",
            "Cada nivel hacia abajo es una máquina más débil; subir en la pirámide es ganar memoria.",
        ],
        "cue": "Recorrer la pirámide de arriba abajo. Señalar E1/E2 en Tipo 2 y E4 en Tipo 1.",
        "key": "Cada nivel hacia abajo es más débil.",
        "next": "Diapositiva 15 · 0ⁿ1ⁿ2ⁿ: tres conteos, tres cintas.",
    },
    {
        "n": 15, "block": "Bloque 4 · Cristian Pescador", "who": "Habla Cristian Pescador · Ejemplo E4",
        "time": "~85 s", "title": "0ⁿ1ⁿ2ⁿ: tres conteos, tres cintas",
        "paras": [
            "E4 usa tres cintas como tres contadores. La cinta 1 conserva la entrada. La cinta 2 cuenta los ceros. Por cada 1, la máquina consume un cero de la cinta 2 y deja un 1 en la cinta 3. Por cada 2, consume un 1 de la cinta 3. Acepta si las tres fases consumen exactamente la misma cantidad.",
            "Corre <b>001122</b>: acepta en 11 pasos. <b>000111222</b>: acepta en 14. Y <b>00112</b> rechaza en 10: los conteos no coinciden.",
            "¿Por qué no es libre de contexto? Un autómata de pila tiene una sola pila: compara dos bloques, no tres. El lema de bombeo para LIC no puede preservar las tres igualdades al mismo tiempo. Por eso E4 es el ejemplo que justifica subir a la máquina de Turing.",
        ],
        "cue": "Demo E4: <b>001122</b> paso a paso; <b>000111222</b> rápido; <b>00112</b> rechazo. Mostrar las cintas 2 y 3.",
        "key": "Tres conteos no caben en una pila.",
        "next": "Diapositiva 16 · Un motor formal, dos implementaciones.",
    },
    {
        "n": 16, "block": "Bloque 4 · Cristian Pescador", "who": "Habla Cristian Pescador · Ingeniería",
        "time": "~40 s", "title": "Un motor formal, dos implementaciones", "long": True,
        "paras": [
            "El simulador no es una animación: ejecuta la tupla, registra cada configuración y explica cada paso. Hay dos implementaciones con la misma semántica.",
            "El frontend, React y TypeScript, dibuja cintas, narrador, tabla y comparador. El backend, FastAPI y Pydantic, valida la 7-tupla y expone /api/simulate. La interfaz simula primero en el navegador y consulta la API después; si la API falla, sigue funcionando. Comparten el contrato de traza.",
            "Validamos 72 transiciones y 14 casos. No es una maqueta: es un laboratorio.",
        ],
        "cue": "Señalar el diagrama de arquitectura: frontend, API, espejo local y contrato de traza.",
        "key": "Dos motores, una sola semántica.",
        "next": "Diapositiva 17 · Lo que se puede hacer.",
    },
    {
        "n": 17, "block": "Bloque 4 · Cristian Pescador", "who": "Habla Cristian Pescador · Laboratorio",
        "time": "~25 s", "title": "Lo que se puede hacer",
        "paras": [
            "El laboratorio permite ejecutar paso a paso, ver delta en tres vistas, comparar dos máquinas con la misma entrada y exportar la traza a Markdown.",
            "Los cuatro diagramas son interactivos: se arrastran, resaltan el estado activo y aíslan transiciones. Todo está en turing-lab-lake.vercel.app.",
        ],
        "cue": "Demo opcional: un paso, cambiar de vista, comparador, exportar. Si no hay tiempo, señalar las capturas.",
        "key": "No es solo mirar: se puede experimentar.",
        "next": "Diapositiva 18 · Cuatro conclusiones.",
    },
    {
        "n": 18, "block": "Cierre · Todos", "who": "Cada integrante dice su conclusión · Todos en cámara",
        "time": "~40 s", "title": "Cuatro conclusiones",
        "paras": [
            "Cuatro conclusiones. <b>Darwin</b>: computar es manipular símbolos con reglas finitas; la cinta es la memoria sin límite. <b>Felipe</b>: el no determinismo no añade poder; añade una forma de explorar. <b>Jose</b>: la multicinta no cambia qué se computa; cambia cuánto cuesta. <b>Cristian</b>: la jerarquía ubica cada lenguaje y cada máquina; la MT es el techo de la jerarquía.",
            "Y una idea de grupo: una máquina tan simple explica por qué computar tiene límites. Cuatro máquinas, 72 transiciones, 14 casos, dos motores.",
        ],
        "cue": "Todos en cámara. Cada uno dice su frase sin leer. Cerrar con los cuatro números.",
        "key": "Simple no significa limitado.",
        "next": "Diapositiva 19 · Gracias.",
    },
    {
        "n": 19, "block": "Cierre · Todos", "who": "Habla Darwin Tovar · Todos en cámara",
        "time": "~5 s", "title": "Gracias",
        "paras": [
            "Gracias. El simulador, el documento y el código están abiertos. Cada traza publicada salió del motor formal, no de una transcripción manual.",
            "Si quieren probarlo, está en turing-lab-lake.vercel.app; el respaldo y el código están en los enlaces de la diapositiva. Quedamos atentos a sus preguntas.",
        ],
        "cue": "Dejar la diapositiva. Sonreír. Abrir el turno de preguntas.",
        "key": "Todo reproducible: cada traza salió del motor.",
        "next": "Fin del guion · Preguntas del jurado.",
    },
]
