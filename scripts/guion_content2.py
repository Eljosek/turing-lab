# -*- coding: utf-8 -*-
"""Diapositivas 8–13 del guion."""

SLIDES_B = [
    {
        "n": 8, "block": "Transición · Felipe Gonzales", "who": "Habla Felipe Gonzales",
        "time": "~15 s", "title": "Elegir o adivinar",
        "paras": [
            "Darwin mostró una máquina que sabe exactamente qué hacer. ¿Y si en un punto hubiera varias jugadas posibles? Ahí aparece el no determinismo. No es otra máquina física: es otra forma de especificar una búsqueda. <b>La transición deja de ser función y pasa a ser relación.</b>",
        ],
        "pull": "La transición deja de ser función: ahora es una relación.",
        "cue": "Pausa. Cambiar de expositor. Bajar el tono en «¿y si no lo supiera?».",
        "key": "No determinismo: la transición deja de ser función.",
        "next": "Diapositiva 09 · Una máquina, muchas historias.",
    },
    {
        "n": 9, "block": "Bloque 2 · Felipe Gonzales", "who": "Habla Felipe Gonzales · Determinismo",
        "time": "~55 s", "title": "Una máquina, muchas historias",
        "paras": [
            "En una máquina determinista, cada estado y símbolo tienen una sola configuración siguiente: el cómputo es una línea. En una no determinista hay varias: el cómputo es un árbol. Cada rama es una historia posible.",
            "La aceptación es existencial: basta que una rama acepte; las que se bloquean o entran en bucle no invalidan el resultado. El matiz importante: <b>no determinismo no es más poder</b>. Toda máquina no determinista se simula con una determinista que recorre el árbol en anchura. El precio es tiempo, puede crecer exponencialmente; el conjunto de lenguajes es el mismo.",
            "Por eso el no determinismo es una herramienta de especificación, no una máquina más potente.",
        ],
        "cue": "Dibujar el árbol en el aire: raíz, tres ramas, una ✓ y dos ✕. Marcar la aceptación existencial.",
        "key": "Aceptación existencial: basta una rama.",
        "next": "Diapositiva 10 · wwᴿ: leer hacia atrás.",
    },
    {
        "n": 10, "block": "Bloque 2 · Felipe Gonzales", "who": "Habla Felipe Gonzales · Ejemplo E2",
        "time": "~90 s", "title": "wwᴿ: leer hacia atrás",
        "paras": [
            "E2 reconoce palíndromos pares sobre {0,1}: cadenas de la forma wwᴿ. Si pudiera adivinar el centro, bastaría comparar las dos mitades. Pero es determinista: marca el primer símbolo, va al extremo derecho, compara con el último sin marcar, lo marca y vuelve. Repite hasta el centro.",
            "Corre <b>0110</b>: el 0 de la izquierda coincide con el 0 de la derecha; el 1 con el 1; acepta en 25 pasos. <b>1001</b> también acepta. <b>0011</b> rechaza en 6: el primer 0 no coincide con el último 1.",
            "El no determinismo adivinaría el centro; el determinista lo busca bordeando la cadena. En la tabla se ve cada pareja marcada. Nunca se mueve al azar: cada paso está forzado por delta.",
        ],
        "cue": "Demo E2: <b>0110</b> paso a paso; <b>1001</b> rápido; <b>0011</b> rechazo. Iluminar la tabla δ.",
        "key": "El no determinismo adivinaría el centro; el determinista lo busca.",
        "next": "Diapositiva 11 · Pensar en paralelo.",
    },
    {
        "n": 11, "block": "Transición · Jose Herrera", "who": "Habla Jose Herrera",
        "time": "~15 s", "title": "Pensar en paralelo",
        "paras": [
            "Felipe tenía una cinta y un cabezal. Ahora damos el salto: <b>k cintas y k cabezales</b> en la misma máquina. La intuición es separar entrada, trabajo y salida. Anticipo la tesis: más cintas no cambian qué se computa; cambian cuánto cuesta y cuán legible es el algoritmo.",
        ],
        "pull": "Una cinta con marcas simula k cintas.",
        "cue": "Pausa. Cambiar de expositor. Señalar las dos cintas de la figura.",
        "key": "Más cintas: comodidad, no poder.",
        "next": "Diapositiva 12 · Más cintas, el mismo poder.",
    },
    {
        "n": 12, "block": "Bloque 3 · Jose Herrera", "who": "Habla Jose Herrera · Multicinta",
        "time": "~55 s", "title": "Más cintas, el mismo poder",
        "paras": [
            "En multicinta, delta lee k símbolos, escribe k símbolos y mueve k cabezales de forma independiente. Acá la cinta 1 guarda <b>111+11</b> y la cinta 2 acumula <b>11111</b>. La entrada no se toca; el resultado queda a la vista.",
            "¿Y el poder? No cambia: k cintas se simulan en una sola con delimitadores y marcas. El costo es cuadrático: si la multicinta tarda t, la monocinta tarda del orden de t al cuadrado. Mismo conjunto de lenguajes, distinta eficiencia.",
            "La multicinta no es trampa: es una forma más cómoda de escribir el mismo algoritmo. E3 lo hace con 8 reglas y 7 pasos.",
        ],
        "cue": "Señalar la tupla multicinta y la línea de equivalencia. Escribir O(t²) si hay pizarra.",
        "key": "Mismo conjunto de lenguajes; O(t²) de costo.",
        "next": "Diapositiva 13 · 1ⁿ + 1ᵐ: sumar moviendo símbolos.",
    },
    {
        "n": 13, "block": "Bloque 3 · Jose Herrera", "who": "Habla Jose Herrera · Ejemplo E3",
        "time": "~90 s", "title": "1ⁿ + 1ᵐ: sumar moviendo símbolos", "long": True,
        "paras": [
            "E3 suma unaria con dos cintas. La cinta 1 tiene <b>111+11</b>; la cinta 2 arranca vacía. Recorre la cinta 1 de izquierda a derecha: copia cada 1 a la cinta 2, salta el + sin escribir, y sigue con el segundo bloque. Al llegar al blanco, acepta.",
            "La cinta 2 queda con <b>11111</b>: cinco unos, 3 + 2. Son 7 pasos. Con <b>1+1</b> son 4 y queda 11. No hay acarreo ni tabla de sumar: <b>sumar es juntar</b>. La segunda cinta es el espacio de trabajo, y el resultado queda separado y visible.",
            "Si abrimos el comparador, lanzamos la misma entrada en dos máquinas y vemos cuántos pasos cuesta cada una: el poder es el mismo; el costo, no.",
        ],
        "cue": "Demo E3: <b>111+11</b> paso a paso; <b>1+1</b> rápido; abrir el comparador si el tiempo alcanza.",
        "key": "Sumar es juntar: no hay acarreo.",
        "next": "Diapositiva 14 · Cada lenguaje, su máquina.",
    },
]
