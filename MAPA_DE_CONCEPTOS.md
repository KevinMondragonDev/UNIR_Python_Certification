# 🗺️ Mapa de conceptos

Dónde se **enseña** cada concepto y dónde se **evalúa por primera vez**. Sirve para comprobar la regla del curso: no se califica nada que no se haya enseñado. Las reglas completas están en [`99_notas/como_se_aprende.md`](99_notas/como_se_aprende.md).

**Cómo leerlo:** una lección solo puede calificar conceptos que aparezcan **más arriba** en este mapa o en su propia fila. Si vas a añadir o cambiar una lección, comprueba aquí que no pide nada de una fila posterior, y añade los conceptos nuevos.

## Módulo 01 — Fundamentos

| Concepto | Se enseña en | Primer reto calificado |
|---|---|---|
| Variables, `print()`, tipos (`str`, `int`, `float`, `bool`) | `00_primeros_pasos` | La ficha del estudiante |
| Aritmética (`+ - * / // % **`), `+=` | `00_primeros_pasos` | La ficha del estudiante |
| Comparaciones, `and`, `or`, `not` | `00_primeros_pasos` | La ficha del estudiante |
| Texto: `.strip()`, `.upper()`, `.lower()`, `.split()`, `.startswith()`, `.replace()` | `00_primeros_pasos` | La ficha del estudiante |
| f-strings y formato `:.2f` | `00_primeros_pasos` | La ficha del estudiante |
| `int()`, `float()`, `str()`, `input()`, comentarios | `00_primeros_pasos` | La ficha del estudiante |
| Listas: índice, `len()`, modificar, `.append()`, `.insert()`, `.pop()`, `.remove()`, `in` | `01_estructuras_de_datos/01_listas` | La lista de invitados |
| Tuplas: inmutabilidad, anidación, desempaquetado, slicing, concatenación, `(x,)` | `01_estructuras_de_datos/02_tuplas` | Coordenadas GPS |
| Diccionarios: acceso, agregar, modificar, `del`, `in`, `.get()`, `.keys()`, `.values()`, `sum()`, `list()` | `01_estructuras_de_datos/03_diccionarios` | El inventario |
| Sets: `set()`, `.add()`, `.discard()`, `sorted()`, operadores `\| & - ^` | `01_estructuras_de_datos/04_sets` | Usuarios únicos |
| Elegir la estructura adecuada y combinarlas | `01_estructuras_de_datos/05_gran_integrador` | La biblioteca |
| `if`, `elif`, `else`, anidado, comparación encadenada | `02_control_de_flujo/01_condicionales` | La taquilla del cine |
| `for`, acumulador, contador, «mayor hasta ahora» | `02_control_de_flujo/02_bucle_for` | El boletín de calificaciones |
| `range()`, `enumerate()`, recorrer por índices, `.items()`, desempaquetar en el `for` | `02_control_de_flujo/02_bucle_for` | El boletín de calificaciones |
| Contar con un diccionario (`d[x] = d.get(x, 0) + 1`) | `02_control_de_flujo/02_bucle_for` | El monitor de logs |
| `while`, actualización del estado, bucle infinito | `02_control_de_flujo/03_bucle_while` | ¿Cuántas vueltas? |
| `break`, `continue`, bandera, `while True` | `02_control_de_flujo/04_break_continue` | El monitor de logs |
| Programa guiado por acciones (bucle + decisiones + estado) | `02_control_de_flujo/05_gran_integrador` | El cajero automático |
| Estructuras de datos con bucles; `round()` | `02_control_de_flujo/06_practica_mezclada` | Sin rúbrica (autoevaluación) |
| Archivos: `with open()`, `import csv`, `csv.DictReader`, `\n` | `03_devsandbox`, «Lo nuevo que necesitas» | DevSandbox estado de cuenta |
| Ordenar tuplas con `sorted(..., reverse=True)`, alinear con `:<10` y `:>8.2f` | `03_devsandbox`, «Lo nuevo que necesitas» | DevSandbox estado de cuenta |

## Módulo 02 — Funciones, excepciones y POO

| Concepto | Se enseña en | Primer reto calificado |
|---|---|---|
| `def`, parámetros, argumentos, `return`, `None` | `01_funciones` | Calculadora de costos de nube |
| Valores por defecto, argumentos con nombre, devolver varios valores, variables locales | `01_funciones` | Calculadora de costos de nube |
| Excepciones, `try / except`, `as`, `raise`, orden de los `except`, `else`, `finally` | `02_excepciones` | El servidor resiliente |
| `class`, `__init__`, `self`, atributos, métodos, `__str__` | `03_poo` | Motor de videojuego |
| Herencia, `super().__init__()`, sobrescribir métodos | `03_poo` | Motor de videojuego |
| Excepción propia (`class MiError(Exception): pass`) | `03_poo` | El analista de texto |
| Clase que valida y lanza; quien la usa captura | `04_gran_integrador` | El analista de texto |
| Clase base cuyas hijas implementan un método, `NotImplementedError` | `05_devsandbox`, «Lo nuevo que necesitas» | DevSandbox validador de datos |
| `csv.DictWriter`, `sys.argv`, `FileNotFoundError` | `05_devsandbox`, «Lo nuevo que necesitas» | DevSandbox validador de datos |

## Módulo 03 — Python para datos

Cada lección enseña su tema en la sección «TEORÍA» y lo evalúa en sus propios ejercicios.

| Concepto | Se enseña en |
|---|---|
| `*args`, `**kwargs` | `01_funciones/03_parametros_indeterminados.py` |
| Docstrings y type hints | `01_funciones/05_documentar_funciones.py` |
| Funciones integradas: `zip()`, `isinstance()`, `map()`, `filter()`, `min()`, `max()`, `abs()` | `01_funciones/06_funciones_builtin.py` |
| Funciones anónimas (`lambda`) y `sorted(key=...)` | `01_funciones/07_funciones_anonimas.py` |
| Módulos y paquetes; `math`, `random`, `datetime`, `collections`, `os`, `json` | `02_organizacion_y_poo/01_modulos_paquetes.py` |
| Encapsulamiento, polimorfismo | `02_organizacion_y_poo/02_poo_basico.py` |
| `@property`, `@classmethod`, `@staticmethod`, clases abstractas | `02_organizacion_y_poo/03_poo_avanzado.py` |
| Métodos mágicos (`__eq__`, `__hash__`, `__len__`, `__enter__`…); `time.perf_counter()`, `time.sleep()` | `02_organizacion_y_poo/04_poo_dunder_methods.py` |
| Patrones de diseño; decoradores de función | `02_organizacion_y_poo/05_poo_patrones_diseno.py` |
| Expresiones regulares | `03_python_avanzado/01_expresiones_regulares.py` |
| Excepciones a fondo; `logging` | `03_python_avanzado/02_errores_excepciones.py` |
| Comprensiones de lista, diccionario y set; expresiones generadoras | `03_python_avanzado/03_comprension_listas.py` |
| NumPy | `02_analisis_datos/01` y `02` |
| pandas, CSV con pandas, EDA, series de tiempo | `02_analisis_datos/03` a `07` |
| Matplotlib, Seaborn, Plotly | `03_visualizacion/01` a `06` |

**Excepciones de orden conocidas** (están avisadas en la cabecera de cada lección, con la instrucción de qué hacer):

| Lección | Qué pide antes de tiempo | Qué se hace |
|---|---|---|
| `01_funciones/02_parametros.py`, reto 6 | `**kwargs` (lección 03) | El reto se deja para después de la lección 03 |
| `01_funciones/05_documentar_funciones.py`, ejercicio 2 | Una comprensión de lista (bloque 3) | Solo hay que documentarla; la cabecera explica cómo leerla |
| `01_funciones/06_funciones_builtin.py`, ejercicio 2 y reto 6 | `map()`/`filter()` con lambda (lección 07) | Ejercicio 2 con `for`; el reto, después de la lección 07 |
| `02_organizacion_y_poo/05_poo_patrones_diseno.py`, ejercicio 4 | Decoradores de función | La cabecera trae un ejemplo resuelto |

## Módulo 04 — Retos de Python

No tiene teoría: es práctica mezclada de los módulos 01 a 03. Cada reto declara sus prerrequisitos en «ANTES DE EMPEZAR». Lo que ningún módulo anterior enseña se explica en la cabecera del reto que lo usa por primera vez, bajo «LO NUEVO».

| Concepto | Se enseña en |
|---|---|
| `.title()` | `reto_04`, «LO NUEVO» |
| YAML con PyYAML | `reto_09`, «LO NUEVO» |
| `pathlib` e idempotencia | `reto_14`, «LO NUEVO» |

## Módulo 05 — Ingeniería de datos

Cada lección declara «ANTES DE EMPEZAR», abre con un calentamiento y enseña por pasos con salida esperada. El detalle por sección está en [`05_ingenieria_de_datos/README.md`](05_ingenieria_de_datos/README.md).

| Sección | Enseña |
|---|---|
| `00_sql_y_postgresql` | `SELECT`, `WHERE`, `NULL`, agregaciones, `GROUP BY`, `HAVING`, `JOIN`, `LEFT JOIN`, subconsultas, CTE, funciones de ventana, `CREATE TABLE`, restricciones, transacciones, UPSERT, índices y `EXPLAIN` |
| `01_ingesta_de_datos` | Excel y otros formatos, SQL y bases de datos, web y JSON, APIs REST, Parquet |
| `02_limpieza_y_eficiencia` | Diagnóstico y limpieza, eficiencia, Polars |
| `03_ingenieria_de_software` | Git, paquetes, estilo, pytest, Docker y Docker Compose |
| `04_pipelines` | ETL y ELT, carga, monitoreo, Airflow |
| `05_patrones_de_diseno` | Patrones de código y de datos |
| `06_apis_con_fastapi` | Construir y probar una API |
| `07_nube_con_floci` | S3, SQS, SNS, Lambda, DynamoDB, diseño de arquitecturas, políticas de IAM y estimación de costo, en local |
| `08_python_tipado_y_arquitectura_limpia` | Tipado, arquitectura limpia, análisis sintáctico |

## Módulo 06 — Spark

| Concepto | Se enseña en | Se practica en (`02_retos_por_tema`) |
|---|---|---|
| Arquitectura, evaluación perezosa, `SparkSession` | Fase 1 | `01_spark_session` |
| RDDs, transformaciones, acciones, pair RDDs, acumuladores, broadcast | Fases 2 y 3 | `02_rdds` |
| DataFrames: crear, seleccionar, filtrar, columnas | Fase 4 | `03_dataframes`, `04_transformaciones` |
| Agregaciones, joins, ventanas, nulos, pivot | Fase 5 | `05_agregaciones`, `06_joins`, `09_datos_nulos` |
| Spark SQL: vistas, CTE, subconsultas, ventanas, `explain()`, arrays y structs | Fases 6 y 7 | `07_spark_sql`, `08_funciones_builtin` |
| Optimización: particiones, shuffle, caché, UDF, AQE, skew | Fase 8 | Reto 18 (módulo 07) |
| Pipeline de punta a punta, escritura particionada | Fase 9 | `10_lectura_escritura`, `11_gran_integrador` |
| `spark-submit`, clúster, Spark UI | Fase 10 | NightBuild del módulo |

## Módulo 07 — Retos de integración

No enseña conceptos nuevos: integra los módulos 05 y 06. Cada reto declara de qué lecciones depende en «ANTES DE EMPEZAR». Los requisitos ambiguos del reto 20 son intencionados: lo que se evalúa es preguntar, suponer con criterio y documentar.

## Módulo 08 — Capstone

Los retos integran los módulos 01 a 07 y las lecciones de [`08_capstone/00_preparacion/`](08_capstone/00_preparacion), que enseñan lo que ningún módulo anterior cubre.

| Concepto | Se enseña en | Retos que lo evalúan |
|---|---|---|
| Hechos, dimensiones, granularidad, claves sustitutas, SCD tipo 2 aplicado, cifras de control | `01_modelado_dimensional.md` | 1, 2 y 3 |
| dbt: modelos, `ref()`, pruebas de datos, `dbt build`, documentación, modelos incrementales | `02_dbt_basico.md` | 2 |
| D3.js: `data`/`join`, escalas, ejes, leer de una API (CORS), interacción y actualización | `03_d3_basico.md` | Todos |
| Catálogo de Glue, tablas externas particionadas, consultas con Athena | `04_catalogo_y_sql_sobre_s3.md` | 1 y 6 |
| Infraestructura como código, Secrets Manager, Step Functions (`Retry`, `Catch`), logs estructurados, integración continua, guía de operación | `05_de_script_a_produccion.md` | 3 |
| Embeddings, similitud del coseno, `pgvector`, troceado, evaluación de la recuperación | `06_embeddings_y_busqueda_vectorial.md` | 4 |
| Redis Streams, grupos de consumidores, ventanas por hora del evento, generadores (`yield`), Server-Sent Events | `07_flujos_de_eventos.md` | 5 |
| Roles, permisos por columna, vistas enmascaradas, seguridad por filas, retención, detección de datos personales | `08_control_de_acceso_y_datos_personales.md` | 6 y 3 |

**No se exige** (sin lección; solo aparece como alternativa o en «Súbelo de nivel»): generación con un modelo de lenguaje local, Kinesis, Iceberg, Kafka, Terraform, MongoDB.

## Proyectos (DevSandbox y NightBuilds)

Cada proyecto tiene una sección «Antes de empezar» con sus prerrequisitos y un calentamiento. Lo que un proyecto usa y ninguna lección explica va en su sección «Lo nuevo que necesitas»:

| Proyecto | Lo nuevo que explica |
|---|---|
| `DevSandbox-estado-de-cuenta` (01) | Archivos, `csv.DictReader`, ordenar tuplas, alinear columnas |
| `DevSandbox-validador-de-datos` (02) | Clase base con hijas, `csv.DictWriter`, `sys.argv`, `FileNotFoundError` |
| `DevSandbox-tipo-de-cambio` (03) | `pd.read_json` desde una URL y cómo abrir la respuesta |
| `DevSandbox-monitor-de-logs` (04) | Leer un archivo línea a línea; `grep -c` y `wc -l` |
| `NightBuilds-pipeline-banco` (05/04) | `argparse`, `python -m`, qué es un *backfill* |
| `NightBuilds-guardia-de-prompts` (05/08) | Base64; matriz de confusión, precisión y exhaustividad |
