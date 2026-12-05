"""
Reto 6 — Validador de CSV
==========================

ANTES DE EMPEZAR: reto 05; excepciones (02 y 03, bloque 3, lección 02).

CÓMO TRABAJAR: antes de escribir código, anota en un comentario qué entra, qué sale y
    tres casos de prueba. Al terminar, comprueba los tres.

REPASO: `logging` apareció en 03, bloque 3, lección 02. Sustituye a `print`
    para dejar constancia de lo que pasa, con nivel de gravedad:

        import logging

        logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
        logger = logging.getLogger(__name__)

        logger.info("Fila válida")        # sale: INFO Fila válida
        logger.warning("Fila sospechosa") # sale: WARNING Fila sospechosa
        logger.error("Fila rechazada")    # sale: ERROR Fila rechazada
        logger.debug("Detalle")           # no sale: DEBUG está por debajo de INFO

    Ejecuta ese ejemplo antes de empezar y cambia `level` a `logging.DEBUG`.

El CSV de entrada debe tener las columnas:

    id, name, age, email

Tu programa debe detectar registros con:
    - Columnas faltantes
    - Edades inválidas (no numéricas, negativas o mayores a 120)
    - Emails vacíos o sin formato válido
    - IDs duplicados

Estructura de archivos:

    challenges/
    └── reto_06_validador_csv/
        ├── data/
        │   └── users_dirty.csv   <- CSV con datos mixtos (válidos e inválidos)
        ├── output/
        │   ├── valid_records.csv   <- Registros que pasaron la validación
        │   ├── invalid_records.csv <- Registros que fallaron la validación
        │   └── errors.log          <- Detalle de cada error encontrado
        └── reto_06_validador_csv.py

Formato de errors.log (ejemplo):

    [ERROR] Fila 2: email vacío — {id: 2, name: Ana, age: 25, email: ""}
    [ERROR] Fila 4: ID duplicado — id=1
    [ERROR] Fila 5: edad inválida — age=-5

Prácticas:
    - Validación de datos
    - Separación de registros válidos e inválidos
    - Logging de errores
    - Manejo de excepciones

Nota: Este reto es muy bueno para un perfil de Data Engineering.
"""

import csv
import os


# Tu código aquí
