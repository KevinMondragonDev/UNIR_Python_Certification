# 🐍 UNIR · Certificación de Python para Big Data

[![CI](https://github.com/KevinMondragonDev/UNIR-Certification-Python/actions/workflows/ci.yml/badge.svg)](https://github.com/KevinMondragonDev/UNIR-Certification-Python/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![PySpark](https://img.shields.io/badge/pyspark-3.5%20%7C%204.x-orange)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

Repositorio de estudio y práctica para la certificación de Python del programa de **Maestría en Big Data (UNIR)**.

Va de los fundamentos del lenguaje hasta la **ingeniería de datos** (ingesta, Parquet, limpieza, pipelines, patrones de diseño, APIs, nube en local) y el **procesamiento distribuido con PySpark**. Está pensado para seguirse en orden, paso a paso: cada bloque combina teoría breve, ejercicios y retos, y **cada módulo cierra con un proyecto en su propio repositorio**, un ETL o una API: un **DevSandbox** si es pequeño (hasta 8 h) o un **NightBuilds** si es grande.

---

## 🗺️ Ruta de aprendizaje

Los módulos están numerados **en el orden en que se estudian**. Cada carpeta tiene un `README.md` que dice de dónde vienes, qué haces paso a paso y a dónde sigues. Empieza por el 01 y no saltes.

```
01 Fundamentos ─► 02 Funciones y POO ─► 03 Python para datos ─► 04 Retos de Python
                                                                        │
08 Capstone ◄─ 07 Retos de integración ◄─ 06 Spark ◄─ 05 Ingeniería de datos
```

| # | Módulo | Qué aprendes | Cierra con |
|---|---|---|---|
| 01 | [`01_fundamentos/`](01_fundamentos) | Primeros pasos, listas, tuplas, diccionarios, sets, condicionales y bucles | `DevSandbox-estado-de-cuenta` |
| 02 | [`02_funciones_y_poo/`](02_funciones_y_poo) | Funciones, excepciones y clases | `DevSandbox-validador-de-datos` |
| 03 | [`03_python_para_datos/`](03_python_para_datos) | Python a fondo, NumPy, pandas, series de tiempo, Matplotlib, Seaborn y Plotly | `DevSandbox-tipo-de-cambio` |
| 04 | [`04_retos_de_python/`](04_retos_de_python) | 14 retos de dificultad creciente: validación, logs, refactorización, ETL, calidad e incremental | `DevSandbox-monitor-de-logs` |
| 05 | [`05_ingenieria_de_datos/`](05_ingenieria_de_datos) | **SQL y PostgreSQL**, ingesta, **Parquet**, limpieza, Polars, Git, pytest, ETL/ELT, Airflow, patrones de diseño, FastAPI, AWS en local, Python tipado y arquitectura limpia | Un proyecto por sección: tres DevSandbox y cinco NightBuilds |
| 06 | [`06_spark/`](06_spark) | PySpark de cero a clúster: ruta guiada en diez fases y retos por tema | `NightBuilds-lakehouse-spark` |
| 07 | [`07_retos_de_integracion/`](07_retos_de_integracion) | Seis retos que mezclan Python, S3 y Spark | `NightBuilds-ingesta-s3` |
| 08 | [`08_capstone/`](08_capstone) | Ocho lecciones de preparación (modelado dimensional, dbt, D3.js, catálogo, producción, embeddings, eventos, control de acceso) y seis retos de la industria: data lake, data warehouse, ETL a producción, RAG local, tiempo real y gobierno de datos | El reto que elijas, con API y D3.js |
| 99 | [`99_notas/`](99_notas) | Cómo se aprende, comandos de inicio y convenciones de código | Referencia |

### Cómo se avanza

1. **Abre el `README.md` de la carpeta** y sigue su «paso a paso» en orden.
2. **Sigue las partes de cada lección:** calentamiento sin mirar, explicación con ejemplos (predice, ejecuta, compara), práctica guiada y reto. El reto calificado no trae solución: cuando termines, pide una revisión.
   Ningún reto califica algo que no se haya enseñado antes. Las reglas están en [`99_notas/como_se_aprende.md`](99_notas/como_se_aprende.md) y el orden de los conceptos, en [`MAPA_DE_CONCEPTOS.md`](MAPA_DE_CONCEPTOS.md).
3. **Cierra el módulo con su NightBuild**, en su propio repositorio. Reglas en [`NIGHTBUILDS.md`](NIGHTBUILDS.md); evaluación en [`RUBRICA.md`](RUBRICA.md).
4. **Repasa.** [`REPASO.md`](REPASO.md) organiza el repaso espaciado con preguntas de todos los módulos.

### ⚡ Módulo 06 — Spark

Tiene dos partes, en este orden:

**`01_ruta_sparksql/`**: la ruta guiada, en 10 fases. Cada fase tiene ejemplos ejecutables, `ejercicios.py`, `reto.py`, `solucion_reto.py` y `validar.py`.

| Fase | Tema |
|---|---|
| 01 | Arquitectura (driver, executors, cluster manager), lazy evaluation, DAG |
| 02–03 | RDDs, pair RDDs, `reduceByKey` vs `groupByKey`, acumuladores y broadcast |
| 04–05 | DataFrames, esquemas, joins, window functions, pivot, nulos |
| 06–07 | Spark SQL: vistas, CTEs, subqueries, window en SQL, `explain()`, arrays y structs |
| 08 | **Optimización:** particiones, narrow vs wide, shuffle, `repartition`/`coalesce`, broadcast vs sort-merge join, **AQE**, skew y salting, caché, UDFs y Pandas UDFs |
| 09 | Proyecto integrador E2E modular: ingesta → limpieza → transformación → SQL → escritura particionada |
| 10 | **Despliegue en clúster:** `spark-submit`, client vs cluster, dimensionamiento de executors, memoria, Spark UI, clúster standalone local y con Docker |

**`02_retos_por_tema/`**: 11 retos cortos, uno por API, para practicar desde cero lo visto en la ruta.

---

## 🚀 Configuración

### Opción A — Conda (recomendada: incluye Java para Spark)

```bash
conda env create -f environment.yml
conda activate desarrollo
```

### Opción B — pip

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
java -version          # Spark necesita Java 17 o superior
```

Ese es el **entorno general**, y sirve para casi todo el programa. Solo Airflow, dbt y la lección de embeddings usan un entorno propio, y cada DevSandbox o NightBuild lleva el suyo: el detalle está en [`99_notas/entornos.md`](99_notas/entornos.md).

Comprueba la instalación:

```bash
python -c "import pyspark; print(pyspark.__version__)"
```

---

## ▶️ Cómo usarlo

```bash
# Ejercicios de Python: abre el archivo, completa "# Tu código aquí" y ejecútalo
python 03_python_para_datos/01_core_python/01_funciones/01_definicion_funciones.py

# Ruta de Spark: genera los datasets una vez
cd 06_spark/01_ruta_sparksql
python datasets/generar_datasets.py

# Estudia una fase y valida tu avance
python fase_08_optimizacion_y_udfs/02_particionamiento.py
python fase_08_optimizacion_y_udfs/validar.py

# Reporte global de tu avance (validadores de cada fase)
python supervision/test_global.py
python supervision/test_global.py --fase 8 9 10

# Comprobar que todo el material de referencia funciona (lo mismo que ejecuta la CI)
python supervision/smoke_test.py

# Clúster Spark real en tu máquina (fase 10), sin Docker
./fase_10_despliegue_cluster/cluster_local.sh start     # UI: http://localhost:8080
spark-submit --master spark://127.0.0.1:7077 --total-executor-cores 4 \
    fase_10_despliegue_cluster/01_job_spark_submit.py --salida /tmp/reporte
./fase_10_despliegue_cluster/cluster_local.sh stop
```

---

## 📁 Estructura

```
.
├── README.md                           Empieza aquí
├── NIGHTBUILDS.md · RUBRICA.md · REPASO.md   Reglas, evaluación y repaso de todo el programa
├── MAPA_DE_CONCEPTOS.md                Dónde se enseña y dónde se evalúa cada concepto
├── 01_fundamentos/
│   ├── 00_primeros_pasos/
│   ├── 01_estructuras_de_datos/        01_listas … 05_gran_integrador
│   ├── 02_control_de_flujo/            01_condicionales … 06_practica_mezclada
│   └── 03_devsandbox/
├── 02_funciones_y_poo/                 01_funciones, 02_excepciones, 03_poo, 04_gran_integrador, 05_devsandbox
├── 03_python_para_datos/
│   ├── 01_core_python/                 01_funciones, 02_organizacion_y_poo, 03_python_avanzado
│   ├── 02_analisis_datos/              01_numpy.py … 07_series_de_tiempo.py
│   ├── 03_visualizacion/               01_matplotlib.py … 06_proyecto_eda_visual.py
│   └── 04_devsandbox_tipo_de_cambio.md
├── 04_retos_de_python/                 reto_01 … reto_14 y devsandbox_monitor_de_logs.md
├── 05_ingenieria_de_datos/             SQL y ocho secciones, cada una con microsecciones y su NightBuild
│   ├── 00_sql_y_postgresql/            consultas · joins y ventanas · tablas y transacciones
│   ├── 01_ingesta_de_datos/            archivos y formatos · bases de datos · web y APIs · Parquet
│   ├── 02_limpieza_y_eficiencia/       limpieza · eficiencia · Polars
│   ├── 03_ingenieria_de_software/      Git · paquetes, pruebas y Docker
│   ├── 04_pipelines/                   ETL y carga · orquestación
│   ├── 05_patrones_de_diseno/          patrones de código · patrones de datos
│   ├── 06_apis_con_fastapi/            construir · probar
│   ├── 07_nube_con_floci/              conceptos · almacenamiento · eventos y cómputo · diseño, IAM y costo
│   ├── 08_python_tipado_y_arquitectura_limpia/   tipado · arquitectura · análisis sintáctico
│   └── datos/                          CSV de práctica y banco.sql (PostgreSQL)
├── 06_spark/
│   ├── 01_ruta_sparksql/               fase_01 … fase_10, datasets/ y supervision/
│   ├── 02_retos_por_tema/              01_spark_session … 11_gran_integrador
│   └── 03_devsandbox/
├── 07_retos_de_integracion/            reto_15 … reto_20 y nightbuilds_ingesta_s3.md
├── 08_capstone/                        00_preparacion/, seis retos de la industria y datos/
├── 99_notas/                           como_se_aprende.md, entornos.md, comandos_de_inicio.md, convenciones.md
├── 00_pruebas/                         Sandbox para probar código suelto
├── .github/workflows/ci.yml            CI: sintaxis + smoke test de PySpark
├── requirements.txt                    Dependencias pip
├── environment.yml                     Entorno Conda (Python 3.10 + Java 17)
└── LICENSE                             MIT
```

### Convención de nombres

- Carpetas y archivos en `snake_case` con prefijo `NN_` (ver [`99_notas/convenciones.md`](99_notas/convenciones.md)).
- El prefijo fija el **orden de estudio**. Vuelve a empezar en `01` dentro de cada carpeta, salvo en las lecciones del módulo 05, que se numeran de corrido dentro de su sección (lección 1 a N) aunque estén repartidas en microsecciones.
- `99_notas` queda siempre al final como material de referencia.

---

## 🛠️ Tecnologías

**Python 3.10+** · **NumPy** · **Pandas** · **Polars** · **Matplotlib** · **Seaborn** · **Plotly** · **PySpark** · **Apache Arrow** · **PostgreSQL** · **SQLAlchemy** · **FastAPI** · **pytest** · **Airflow** · **boto3** · **Conda** · **Docker** (para Floci, el emulador local de AWS, y para el clúster de la fase 10)

---

## ✅ Integración continua

En cada push, GitHub Actions:

1. Compila todos los `.py` del repositorio.
2. Ejecuta `06_spark/01_ruta_sparksql/supervision/smoke_test.py` con Java 17 y Python 3.10. Corre los ejemplos de cada fase, las soluciones de los retos, el pipeline del proyecto integrador con su validador y el job de producción de la fase 10.

Los `ejercicios.py` y los validadores de alumno no forman parte de la CI, porque dependen de que completes tu código.

---

## 📄 Licencia

[MIT](LICENSE) © Kevin Mondragón Fresco

---

## 👤 Autor

**Kevin Mondragón Fresco**
Programa de Maestría en Big Data — UNIR
