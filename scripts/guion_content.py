# -*- coding: utf-8 -*-
"""Portada, mapa y diapositivas 1–7 del guion."""

COVER = {
    "kick": "Grupo Octopus · Gramáticas y Lenguajes Formales · 2026-2",
    "sub": "Máquinas de Turing: lo que dice cada integrante, diapositiva por diapositiva.",
    "time": "15:30 min",
    "slides": "19",
    "blocks": "4 + cierre",
    "team": "<b>Darwin Tovar</b> · <b>Felipe Gonzales</b> · <b>Jose Herrera</b> · <b>Cristian Pescador</b>",
    "foot": "Simulador · <a href=\"https://turing-lab-lake.vercel.app/\">turing-lab-lake.vercel.app</a><br>Código · <a href=\"https://github.com/Eljosek/turing-lab\">github.com/Eljosek/turing-lab</a>",
}

MAP = {
    "title": "Mapa de la <em>sustentación</em>",
    "lede": "Una diapositiva, una página. Primero lo que se dice; después lo que se hace; al final, la idea que debe quedar. Los tiempos de página guían la voz; las demos y transiciones completan el bloque. El bloque reserva 16:00: 15:30 de contenido y 30 s de margen. Si el cronómetro se retrasa, acorten una demo, nunca el cierre.",
    "rows": [
        {"block": "Apertura", "who": "Darwin Tovar", "detail": "La pregunta y el alcance", "slides": "01", "time": "0:00–0:45"},
        {"block": "Recorrido + fundamentos", "who": "Darwin Tovar", "detail": "Siete piezas, un paso, una cinta · E1", "slides": "02–07", "time": "0:45–4:15"},
        {"block": "Decisiones", "who": "Felipe Gonzales", "detail": "No determinismo y aceptación existencial · E2", "slides": "08–10", "time": "4:15–7:45"},
        {"block": "Ingeniería", "who": "Jose Herrera", "detail": "Multicinta, equivalencia y costo · E3", "slides": "11–13", "time": "7:45–11:15"},
        {"block": "Límites", "who": "Cristian Pescador", "detail": "Chomsky, E4, motor y laboratorio", "slides": "14–17", "time": "11:15–14:45"},
        {"block": "Cierre", "who": "Todos", "detail": "Cuatro conclusiones y preguntas", "slides": "18–19", "time": "14:45–15:30"},
    ],
    "howto": [
        {"k": "Dice", "v": "El texto en letra grande es literal. Se puede leer tal cual, con pausas."},
        {"k": "Hace", "v": "La caja beige indica la acción física o la demo que se abre en el simulador."},
        {"k": "Idea", "v": "La línea verde es la frase que el jurado debe recordar."},
    ],
    "rule": "No lean la diapositiva: lean esta página y miren a cámara en las frases clave. Las diapositivas son el apoyo, no el guion. Si graban por bloques, cada bloque empieza y termina en una transición.",
}

SLIDES_A = [
    {
        "n": 1, "block": "Apertura · Todos", "who": "Habla Darwin Tovar · Todos en cámara",
        "time": "0:00–0:45", "title": "Portada",
        "paras": [
            "Buenos días. Somos Darwin, Felipe, Jose y Cristian, del Grupo Octopus. Construimos <b>Turing Lab</b>: un simulador fullstack de máquinas de Turing, con una y varias cintas.",
            "Hoy respondemos una pregunta: <b>¿qué significa exactamente computar?</b> Lo hacemos con cuatro máquinas, cuatro lenguajes y trazas generadas por el propio motor. Esta figura es todo el modelo: una cinta, un cabezal y un control finito. No es una maqueta: es un laboratorio. El simulador, el código y el informe están abiertos. Empezamos por 1936.",
        ],
        "cue": "Todos en cámara. Señalar la figura de la cinta y el control finito. No leer la diapositiva; mirar a cámara en la pregunta.",
        "key": "No es una maqueta: es un laboratorio.",
        "next": "Diapositiva 02 · Cuatro preguntas, una máquina.",
    },
    {
        "n": 2, "block": "Recorrido · Darwin Tovar", "who": "Habla Darwin Tovar",
        "time": "0:45–1:05", "title": "Cuatro preguntas, una máquina",
        "paras": [
            "La charla sigue cuatro preguntas. Primero, qué es computar. Segundo, qué pasa cuando hay que adivinar. Tercero, si conviene tener varias cintas. Y cuarto, dónde cabe todo en Chomsky. Cada bloque responde la pregunta que deja abierto el anterior. Cuatro máquinas, <b>72 transiciones</b>, <b>14 casos</b> y <b>dos motores</b>. Arrancamos.",
        ],
        "cue": "Recorrer con la mano los cuatro bloques; detenerse en el número 72 y seguir. No explicar todavía.",
        "key": "Cada bloque responde la pregunta que deja abierto el anterior.",
        "next": "Diapositiva 03 · Antes de la máquina, la pregunta.",
    },
    {
        "n": 3, "block": "Bloque 1 · Darwin Tovar", "who": "Habla Darwin Tovar · Fundamentos",
        "time": "~40 s", "title": "Antes de la máquina, la pregunta",
        "paras": [
            "En 1928, Hilbert pidió un procedimiento mecánico que decidiera cualquier fórmula de primer orden. En 1931, Gödel mostró que hay verdades que ningún sistema formal alcanza.",
            "Faltaba definir qué es un procedimiento mecánico. Turing lo hizo en 1936: una cinta, un cabezal y reglas finitas. <b>No describió un aparato; describió qué significa seguir un procedimiento.</b> Ese mismo año, Church llegó a la misma clase de funciones con el cálculo lambda. Es la tesis de Church–Turing: todo lo computable lo computa una máquina de Turing.",
        ],
        "cue": "Señalar la línea de tiempo: 1928, 1931, 1936. Bajar el ritmo en «definición operativa».",
        "key": "Turing convierte una intuición en un objeto matemático.",
        "next": "Diapositiva 04 · La máquina, en siete piezas.",
    },
    {
        "n": 4, "block": "Bloque 1 · Darwin Tovar", "who": "Habla Darwin Tovar · Fundamentos",
        "time": "~40 s", "title": "La máquina, en siete piezas",
        "paras": [
            "Todo el modelo cabe en siete piezas. <b>Q</b> son los estados: un conjunto finito, el programa que recuerda la fase. <b>Sigma</b> es el alfabeto de entrada; <b>Gamma</b>, el de la cinta, con las marcas y el blanco.",
            "<b>Delta</b> es la regla: lee, escribe, mueve y cambia de estado. <b>q0</b> es el inicio; el blanco es la celda vacía; <b>F</b> son los finales. Lo importante es lo que no hay: ni pilas, ni registros, ni memoria auxiliar. Lo único ilimitado es la cinta. Por eso el modelo es tan pequeño y tan potente.",
        ],
        "cue": "Recorrer la tupla de izquierda a derecha; señalar Q, Γ, δ, □ y F. No leer cada definición.",
        "key": "Una sola regla local; una sola memoria ilimitada.",
        "next": "Diapositiva 05 · Un paso es una reescritura local.",
    },
    {
        "n": 5, "block": "Bloque 1 · Darwin Tovar", "who": "Habla Darwin Tovar · Fundamentos",
        "time": "~30 s", "title": "Un paso es una reescritura local",
        "paras": [
            "Un paso es una reescritura local. La máquina está en q0, lee a, escribe X, mueve el cabezal a la derecha y pasa a q1. Nada más.",
            "La cinta conserva lo demás: <b>X es la memoria de trabajo</b>. Una configuración es una foto; un cómputo es la película. La máquina para cuando llega a un final o no tiene regla. Si repite una configuración, entró en un bucle: eso detecta el simulador.",
        ],
        "cue": "Hacer el paso sobre la diapositiva: leer a, escribir X, mover R, quedar en q1. Usar las manos para la cinta.",
        "key": "Una configuración es una foto; un cómputo es la película.",
        "next": "Diapositiva 06 · Una cinta vale más que mil estados.",
    },
    {
        "n": 6, "block": "Bloque 1 · Darwin Tovar", "who": "Habla Darwin Tovar · Fundamentos",
        "time": "~30 s", "title": "Una cinta vale más que mil estados",
        "paras": [
            "Un autómata finito no puede contar: no reconoce aⁿbⁿ ni wwᴿ. Un autómata de pila compara dos bloques con una pila, pero no tres. La máquina de Turing escribe marcas en una cinta infinita y las relee cuando quiere: reconoce los tres.",
            "No es más rápida; <b>es más expresiva</b>. Pasar de estados a cinta no es una mejora: es un cambio de clase. El caso más simple es aⁿbⁿ.",
        ],
        "cue": "Señalar las tres filas de la tabla. No decir «más rápida»; decir «más expresiva».",
        "key": "La cinta no es más rápida: es más expresiva.",
        "next": "Diapositiva 07 · aⁿbⁿ: contar sin contador.",
    },
    {
        "n": 7, "block": "Bloque 1 · Darwin Tovar", "who": "Habla Darwin Tovar · Ejemplo E1",
        "time": "~50 s", "title": "aⁿbⁿ: contar sin contador",
        "paras": [
            "E1 cuenta sin contador: la cinta guarda la cuenta. Marco la primera a con X; busco la primera b y la marco con Y; vuelvo al inicio; repito. Si no quedan a ni b, acepto; si sobra alguna, rechazo.",
            "La tabla lo dice: q0 con a escribe X, mueve a la derecha y pasa a q1. Corro <b>aabb</b>: acepta en 13 pasos. <b>aaabbb</b>: acepta en 25. Y <b>aab</b>: rechaza en 8, porque sobra una b.",
            "La cinta es la memoria ilimitada; los estados solo recuerdan la fase. Con esto superamos al AFD y al AP.",
        ],
        "cue": "Demo E1: <b>aabb</b> paso a paso con el narrador; <b>aaabbb</b> en reproducción; <b>aab</b> para el rechazo. Mostrar el contador de pasos.",
        "key": "La cinta es la memoria; los estados solo recuerdan la fase.",
        "next": "Diapositiva 08 · Elegir o adivinar.",
    },
]
