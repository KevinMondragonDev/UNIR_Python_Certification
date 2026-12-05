# 🚀 NightBuild — Pipeline diario del banco

**Repositorio:** `NightBuilds-pipeline-banco` · **Tipo:** ETL orquestado · **Tiempo:** 8–10 h · **Después de:** lecciones 1 a 3 de esta sección

> Reglas, README y lista de cierre: [`NIGHTBUILDS.md`](../../NIGHTBUILDS.md). **No hay solución: el diseño es tuyo.**

## El caso

El reporte de compras en dólares se ha vuelto diario. Ya no vale ejecutarlo a mano: hace falta un pipeline que extraiga, limpie, cargue en PostgreSQL y se programe solo. Y que se pueda relanzar sin miedo.

## Qué practicas

| Lección | Dónde aparece |
|---|---|
| ETL y ELT | La decisión de dónde transformar |
| Carga y monitoreo | Idempotencia, validación antes de cargar, logging |
| Airflow | El DAG diario y el backfill |

## Antes de empezar

**Necesitas:** lecciones 1 a 3 de esta sección, pytest (`03_ingenieria_de_software`, lección 4) y tus DevSandbox de ingesta y de calidad.

**Calentamiento** (por escrito y sin mirar apuntes):

1. ETL frente a ELT: ¿dónde se transforma en cada uno?
2. Define «idempotente» y da dos recetas para conseguirlo en una carga.
3. ¿Por qué entre tareas de Airflow viajan rutas y no DataFrames?

Si un hito te pide algo que no aparece en esas lecciones ni en este documento, es un fallo del material: anótalo y avisa. No cuenta en tu contra.

## Lo nuevo que necesitas

Lo que este proyecto usa y ninguna lección anterior explica. Predice, ejecuta y compara.

### Parámetros desde la terminal con `argparse`

El hito 2 pide `python -m pipeline --fecha 2026-08-15`. `argparse` (viene con Python) convierte lo escrito en la terminal en variables y genera la ayuda (`--help`) sola:

```python
import argparse

analizador = argparse.ArgumentParser(description="Pipeline diario del banco")
analizador.add_argument("--fecha", required=True, help="Día a procesar, AAAA-MM-DD")

argumentos = analizador.parse_args(["--fecha", "2026-08-15"])
print(argumentos.fecha)
```

```
2026-08-15
```

En tu programa llamas a `analizador.parse_args()` sin lista: así lee lo que se escribió en la terminal.

`python -m pipeline` ejecuta el **paquete** `pipeline`: Python busca y ejecuta el archivo `pipeline/__main__.py`. Ahí va la lectura de argumentos y la llamada a tu función principal.

### Qué es un *backfill*

Es ejecutar el pipeline para **fechas pasadas**. Es lo que hace Airflow con `catchup=True` (lección 3): crea una ejecución por cada intervalo entre `start_date` y hoy. Solo es seguro si la carga es idempotente, y por eso el hito 3 va antes que el 5.

## Hitos

**Hito 1 — Diseño.** Antes de escribir código: un diagrama con fuentes, capas (raw, limpia, analítica), tablas y tareas.
*Comprueba:* alguien que no conoce el proyecto lo entiende con el diagrama.

**Hito 2 — Un día, a mano.** `python -m pipeline --fecha 2026-08-15` extrae, limpia y carga dos tablas en el esquema `analitica`:
`gasto_diario_categoria` (fecha, categoría, nº de compras, total MXN, total USD) y `resumen_cliente` (cliente, segmento, nº de cuentas, total gastado, ticket promedio, última compra).
*Comprueba:* las dos tablas cuadran con una consulta SQL escrita por ti.

**Hito 3 — Relanzable.** La carga es idempotente (borrar e insertar, o UPSERT: decide y justifícalo).
*Comprueba:* tres ejecuciones del mismo día dejan las mismas filas que una.

**Hito 4 — No cargar basura.** Si una validación falla, el pipeline se detiene **antes** de cargar y lo deja en el log.
*Comprueba:* con un archivo roto, las tablas quedan como estaban.

**Hito 5 — Orquestado.** Un DAG diario de Airflow con una tarea por etapa, reintentos y dependencias explícitas.
*Comprueba:* un backfill de 7 días de agosto de 2026 deja 7 días de datos; repetirlo deja los mismos.

**Hito 6 — Probado.** Las transformaciones tienen tests con datos pequeños y sin base de datos.
*Comprueba:* `pytest` pasa con PostgreSQL apagado.

## Preguntas para defenderlo

- ¿ETL o ELT? ¿Dónde ocurre aquí la transformación y por qué?
- ¿Qué pasa si el tipo de cambio de hoy todavía no está publicado?
- Si detienes PostgreSQL a mitad de una ejecución, ¿qué queda cargado? ¿Cómo lo sabes?
- ¿Qué parte no escalaría a 100 millones de filas al día?

## Súbelo de nivel

- Zona raw en S3 sobre **Floci**.
- La transformación en PySpark, comparada con la de pandas (`06_spark`).
