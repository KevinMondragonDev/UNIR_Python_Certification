# 05 — Ingeniería de datos

⬅️ Vienes de: [04 Retos de Python](../04_retos_de_python) · ➡️ Sigues con: [06 Spark](../06_spark)

Lo que separa «sé Python» de «puedo construir y mantener un pipeline». Una sección previa de SQL y ocho secciones más, cada una dividida en microsecciones cortas y cerrada con un NightBuild.

## La ruta

| # | Sección | Microsecciones, en orden | Lecciones | Tiempo | Cierra con |
|---|---|---|---|---|---|
| 00 | [SQL y PostgreSQL](00_sql_y_postgresql) | consultas básicas → joins y ventanas → tablas y transacciones | 3 | 7 h | Sin proyecto: se aplica en el de la sección 01 |
| 01 | [Ingesta de datos](01_ingesta_de_datos) | archivos y formatos → bases de datos → web y apis → parquet | 7 | 12.5 h | `DevSandbox-ingesta-multifuente` (5–6 h) |
| 02 | [Limpieza y eficiencia](02_limpieza_y_eficiencia) | limpieza → eficiencia → polars | 5 | 9 h | `DevSandbox-calidad-de-datos` (6–8 h) |
| 03 | [Ingeniería de software](03_ingenieria_de_software) | git → paquetes, pruebas y Docker | 5 | 9 h | `DevSandbox-limpiador` (5–6 h) |
| 04 | [Pipelines](04_pipelines) | etl y carga → orquestacion | 3 | 7.5 h | `NightBuilds-pipeline-banco` (8–10 h) |
| 05 | [Patrones de diseño](05_patrones_de_diseno) | patrones de codigo → patrones de datos | 3 | 6.5 h | `NightBuilds-mini-framework-etl` (8–10 h) |
| 06 | [APIs con FastAPI](06_apis_con_fastapi) | construir → probar | 4 | 7.5 h | `NightBuilds-api-banco` (8–10 h) |
| 07 | [Nube con Floci](07_nube_con_floci) | conceptos → almacenamiento → eventos y computo → diseno | 6 | 11.5 h | `NightBuilds-data-lake-eventos` (10–12 h) |
| 08 | [Python tipado y arquitectura limpia](08_python_tipado_y_arquitectura_limpia) | tipado → arquitectura → analisis sintactico | 5 | 11 h | `NightBuilds-guardia-de-prompts` (10–12 h) |

Sigue el orden: cada sección usa lo de las anteriores, y dentro de cada una las lecciones están numeradas de corrido. Cada carpeta de sección tiene su propio `README.md` con el paso a paso.

En total, unas **81.5 h de lecciones** y unas 70 h de NightBuilds: cuatro o cinco meses a 10 h por semana. No avances a la sección siguiente con el NightBuild a medias.

## Qué sabrás hacer al terminar

Resultados comprobables: cada uno se demuestra con el NightBuild de su sección y se evalúa con [`RUBRICA.md`](../RUBRICA.md).

| Sección | Al terminar podrás… |
|---|---|
| 00 | **Consultar** una base de datos con SQL, **crear** tablas que rechazan datos incorrectos y **modificar** datos dentro de una transacción |
| 01 | **Extraer** datos de archivos, PostgreSQL y APIs REST de forma repetible, manejando fallos de red y sin exponer credenciales |
| 02 | **Diagnosticar** un conjunto de datos sucio, **justificar** cada decisión de limpieza y **medir** el rendimiento de tu código |
| 03 | **Empaquetar** código para que otra persona lo instale, **probarlo** con pytest y **colaborar** con ramas y pull requests |
| 04 | **Construir** un pipeline idempotente con validación y logging, y **orquestarlo** con Airflow |
| 05 | **Reconocer** cuándo un patrón resuelve un problema real y **diseñar** un pipeline que crece sin reescribirse |
| 06 | **Servir** datos con una API en capas, validada y probada sin base de datos |
| 07 | **Diseñar** una arquitectura de datos en la nube, **defender** cada decisión y **reproducirla** en local |
| 08 | **Escribir** Python que pasa un comprobador de tipos estricto, **organizar** un proyecto en capas que una herramienta vigila y **validar** entradas con una gramática |

## Cómo se estudia cada lección

Todas las lecciones tienen la misma forma. Trabájalas **en este orden**, sin saltarte nada:

| # | Qué haces | Por qué funciona |
|---|---|---|
| 1 | **Calentamiento:** 3 preguntas sobre lo anterior, por escrito y sin mirar | Recuperar de memoria fija más que releer |
| 2 | Lee *Aprenderás* y *Concepto* de **un** paso | Una sola idea nueva cada vez |
| 3 | **Predice** qué imprimirá el ejemplo antes de ejecutarlo | El error de predicción señala justo lo que no entiendes |
| 4 | Ejecuta y compara con la *salida esperada* | Corrección inmediata |
| 5 | **Tu turno**, justo debajo y en el mismo archivo | Del ejemplo resuelto a hacerlo tú, con poca ayuda |
| 6 | *Comprueba* y responde *Reflexiona* con tus palabras | Explicar el porqué es lo que permite aplicarlo en otro contexto |
| 7 | **Reto de la lección**, al terminar todos los pasos | Juntar las ideas sin guía |

Después, al cerrar la sección, el **NightBuild** ([`NIGHTBUILDS.md`](../NIGHTBUILDS.md)): un problema nuevo y completo, sin pasos marcados, que se evalúa con [`RUBRICA.md`](../RUBRICA.md). Y durante semanas, el **repaso espaciado y mezclado** ([`REPASO.md`](../REPASO.md)).

La ayuda baja a propósito: ejemplo resuelto → tu turno → reto → NightBuild. Si un «tu turno» te resulta fácil, vas bien; si el NightBuild te cuesta, también: ahí es donde se aprende.

Ningún ejercicio, reto ni NightBuild trae solución. Cuando termines uno, pide una revisión: se hace con preguntas, no dándote la respuesta.

### Cuándo dar por dominada una sección

- Respondes su banco de [`REPASO.md`](../REPASO.md) sin mirar, una semana después de terminarla.
- Rehaces el reto de cualquier lección con el archivo en blanco.
- Explicas tu NightBuild en 5 minutos y respondes sus «preguntas para defenderlo».

## Preparación

```bash
pip install -r requirements.txt                 # desde la raíz del repositorio

# PostgreSQL: crea la base de práctica (una sola vez)
createdb -U postgres banco_python
psql -U postgres -d banco_python -f 05_ingenieria_de_datos/datos/banco.sql
export PGPASSWORD="tu_clave"                    # nunca en el código

# Floci, el emulador local de AWS (sección 07; necesita Docker)
cd 05_ingenieria_de_datos/07_nube_con_floci && docker compose up -d
```

Airflow (sección 04) se instala en un entorno virtual **aparte**: su lección explica cómo. Qué partes del programa usan el entorno general y cuáles uno propio está en [`99_notas/entornos.md`](../99_notas/entornos.md).

### Si usas Windows

Los comandos están escritos para macOS y Linux. En Windows usa **WSL2** (Ubuntu) para todo el módulo: Airflow no funciona en Windows nativo y Docker Desktop se integra con WSL2. Dentro de WSL2 los comandos son los mismos. Si prefieres PowerShell para las secciones 01 a 03: `.venv\Scripts\Activate.ps1` en lugar de `source .venv/bin/activate`, `$env:PGPASSWORD = "tu_clave"` en lugar de `export`, y una carpeta tuya en lugar de `/tmp` o `~`.

## Datos

| Archivo | Contenido |
|---|---|
| `datos/movimientos.csv` | 400 movimientos limpios, julio a septiembre de 2026 |
| `datos/transacciones_sucias.csv` | 1,560 transacciones con defectos, enero a septiembre de 2026 |
| `datos/banco.sql` | Tablas `clientes` y `cuentas` para PostgreSQL |
| `datos/generar_datos.py` | Regenera todo. **No lo abras antes del DevSandbox de calidad de datos** |

Son datos sintéticos de práctica. Son pequeños a propósito: caben en la cabeza. Cuando el volumen importa (la microsección de Parquet, Spark y el capstone), las lecciones generan cientos de miles de filas o usan conjuntos públicos en Parquet.

## Correspondencia con el track «Data Engineer in Python» de DataCamp

| Curso del track | Dónde está |
|---|---|
| Understanding Cloud Computing | `07_nube_con_floci/01_conceptos` |
| Introduction / Intermediate Python for Developers | Módulos `01_fundamentos`, `02_funciones_y_poo` y `03_python_para_datos` |
| Introduction to Importing Data in Python | `03_python_para_datos/02_analisis_datos/05_csv.py` · `01_ingesta_de_datos`, lecciones 1 y 2 |
| Intermediate Importing Data in Python | `01_ingesta_de_datos`, lección 3 |
| Introduction to APIs in Python | `01_ingesta_de_datos`, lección 4 |
| Cleaning Data in Python | `02_limpieza_y_eficiencia/01_limpieza` |
| Writing Efficient Python Code | `02_limpieza_y_eficiencia/02_eficiencia` |
| Streamlined Data Ingestion with pandas | `01_ingesta_de_datos`, lecciones 1 a 3 |
| Introduction to Git / Intermediate Git | `03_ingenieria_de_software/01_git` |
| Software Engineering Principles in Python | `03_ingenieria_de_software/02_paquetes_y_pruebas` |
| ETL and ELT in Python | `04_pipelines/01_etl_y_carga` |
| Introduction to Apache Airflow in Python | `04_pipelines/02_orquestacion` |

Fuera del track y añadido aquí: Parquet a fondo, Polars, patrones de diseño, FastAPI, la nube con Floci, Python tipado, arquitectura limpia y análisis sintáctico.

## Para quien mantiene el material

`verificar_lecciones.py` ejecuta todas las lecciones y comprueba que imprimen lo que dice su «salida esperada». Úsalo después de cambiar una lección o de actualizar una biblioteca.

## PROGRESO

Marca una casilla cuando tu trabajo esté **revisado**, no solo escrito.

- [ ] 00 SQL y PostgreSQL · 3 lecciones
- [ ] 01 Ingesta de datos · 7 lecciones
- [ ] 01 Ingesta de datos · `DevSandbox-ingesta-multifuente`
- [ ] 02 Limpieza y eficiencia · 5 lecciones
- [ ] 02 Limpieza y eficiencia · `DevSandbox-calidad-de-datos`
- [ ] 03 Ingeniería de software · 5 lecciones
- [ ] 03 Ingeniería de software · `DevSandbox-limpiador`
- [ ] 04 Pipelines · 3 lecciones
- [ ] 04 Pipelines · `NightBuilds-pipeline-banco`
- [ ] 05 Patrones de diseño · 3 lecciones
- [ ] 05 Patrones de diseño · `NightBuilds-mini-framework-etl`
- [ ] 06 APIs con FastAPI · 4 lecciones
- [ ] 06 APIs con FastAPI · `NightBuilds-api-banco`
- [ ] 07 Nube con Floci · 6 lecciones
- [ ] 07 Nube con Floci · `NightBuilds-data-lake-eventos`
- [ ] 08 Python tipado y arquitectura limpia · 5 lecciones
- [ ] 08 Python tipado y arquitectura limpia · `NightBuilds-guardia-de-prompts`
