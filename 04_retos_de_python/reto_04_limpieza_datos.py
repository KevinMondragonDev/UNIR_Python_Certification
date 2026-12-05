"""
Reto 4 — Limpieza de datos
============================

ANTES DE EMPEZAR: métodos de texto (01, reto 0) y `None` (02, reto de funciones).

CÓMO TRABAJAR: antes de escribir código, anota en un comentario qué entra, qué sale y
    tres casos de prueba. Al terminar, comprueba los tres.

LO NUEVO: `.title()` pone en mayúscula la primera letra de cada palabra:
    `"ana ruiz".title()` devuelve `"Ana Ruiz"`.

Dado:

    names = [
        " kevin ",
        "ANA",
        " Luis",
        "",
        "  Pedro",
        None
    ]

Devuelve:

    ["Kevin", "Ana", "Luis", "Pedro"]

Reglas de limpieza:
    1. Eliminar espacios al inicio y al final (.strip())
    2. Normalizar capitalización (.title() o .lower() + .title())
    3. Eliminar strings vacíos ("")
    4. Eliminar valores None

Prácticas:
    - None
    - .strip()
    - .lower()
    - .title()
    - Validaciones

Nota: Este reto empieza a parecerse a Data Engineering real.
"""

names = [
    " kevin ",
    "ANA",
    " Luis",
    "",
    "  Pedro",
    None
]


# Tu código aquí
