# 🧱 dbt básico

> **Objetivo:** gestionar las transformaciones SQL de un warehouse con dbt: modelos que dependen unos de otros, pruebas de datos que frenan la carga y documentación generada.
> **Tiempo:** 2.5 h · **Antes de empezar:** [modelado dimensional](01_modelado_dimensional.md), Docker ([lección de Docker y Compose](../../05_ingenieria_de_datos/03_ingenieria_de_software/02_paquetes_y_pruebas/05_docker_y_compose.md)) y ELT (`05_ingenieria_de_datos/04_pipelines`, lección 1)
> **La necesita:** reto 2 del capstone

**Cómo usar esta lección:** se hace en la terminal, en una carpeta nueva **fuera de este repositorio**. Comprobado con dbt 1.12 y PostgreSQL 17. Escribe los archivos, no los pegues.

**Calentamiento (sin mirar apuntes):**
1. ETL frente a ELT: ¿dónde se transforma en cada uno?
2. ¿Qué es la granularidad de una tabla de hechos?
3. ¿Qué diferencia hay entre una vista y una tabla?

---

## Paso 1 — Qué es dbt y qué no es

**Concepto:** dbt es la «T» de ELT. **No extrae ni carga datos**: parte de tablas que ya están en la base y ejecuta ahí tus `SELECT`. Tú escribes cada transformación como un archivo `.sql` con una sola consulta (un **modelo**) y dbt se encarga de:

- crear la tabla o la vista (tú no escribes `CREATE TABLE`);
- ejecutar los modelos **en el orden correcto**, según quién depende de quién;
- probar los datos y **detenerse** si una prueba falla;
- generar la documentación con el linaje.

Instalación y una base para practicar (puerto 5434 para no chocar con otro PostgreSQL).

Desde la raíz de este repositorio, crea el **entorno propio** de dbt (por qué va aparte: [`99_notas/entornos.md`](../../99_notas/entornos.md)):

```bash
python -m venv ~/dbt-venv && source ~/dbt-venv/bin/activate
pip install -r 08_capstone/00_preparacion/requirements-dbt.txt
```

Después, en la carpeta donde vayas a trabajar:

```bash
docker run -d --name pg_dbt -e POSTGRES_USER=dbt -e POSTGRES_PASSWORD=dbt -e POSTGRES_DB=tienda -p 5434:5432 postgres:17-alpine
mkdir -p tienda/models/staging tienda/models/marts tienda/seeds tienda/tests && cd tienda
```

---

## Paso 2 — El proyecto y la conexión

`dbt_project.yml` (qué es el proyecto y cómo se materializa cada carpeta):

```yaml
name: tienda
version: "1.0.0"
profile: tienda

models:
  tienda:
    staging:
      +materialized: view
    marts:
      +materialized: table
```

`profiles.yml` (a qué base se conecta):

```yaml
tienda:
  target: dev
  outputs:
    dev:
      type: postgres
      host: localhost
      port: 5434
      user: dbt
      password: dbt
      dbname: tienda
      schema: analitica
      threads: 2
```

```bash
export DBT_PROFILES_DIR=.
dbt debug
```

**Debes ver**, al final:

```
Connection test: [OK connection ok]
All checks passed!
```

> En un proyecto real `profiles.yml` no lleva la contraseña escrita: se lee con `"{{ env_var('DBT_PASSWORD') }}"`.

---

## Paso 3 — Datos de partida y el primer modelo

**Concepto:** un **seed** es un CSV pequeño que dbt carga como tabla. Sirve para practicar y para tablas de referencia; los datos de verdad los carga tu pipeline en un esquema `raw`.

`seeds/raw_ventas.csv`:

```
venta_id,fecha,cliente,producto,categoria,cantidad,precio
1,2025-03-10,ana,café,bebidas,2,95.0
2,2025-03-10,luis,pan,comida,1,40.0
3,2025-11-02,ana,té,bebidas,1,60.0
4,2026-02-15,ana,café,bebidas,3,95.0
5,2026-02-20,luis,galleta,comida,4,25.0
```

`models/staging/stg_ventas.sql` (limpia y pone tipos; una fila sigue siendo una venta):

```sql
select
    venta_id,
    cast(fecha as date) as fecha,
    cliente,
    producto,
    categoria,
    cantidad,
    cantidad * precio as importe
from {{ ref('raw_ventas') }}
```

`models/marts/ventas_por_categoria.sql` (el indicador que consume el negocio):

```sql
select
    extract(year from fecha)::int as anio,
    categoria,
    sum(importe) as total
from {{ ref('stg_ventas') }}
group by 1, 2
```

`{{ ref('nombre') }}` es la pieza clave: en lugar de escribir el nombre de una tabla, **declaras de qué modelo dependes**. Con eso dbt deduce el orden de ejecución y dibuja el linaje.

---

## Paso 4 — Pruebas de datos

**Concepto:** una prueba de dbt es una consulta que **debe devolver cero filas**. Las cuatro genéricas cubren casi todo: `unique`, `not_null`, `accepted_values` y `relationships` (que cada valor exista en otra tabla).

`models/schema.yml`:

```yaml
version: 2

models:
  - name: stg_ventas
    description: Una fila por venta, con el importe ya calculado.
    columns:
      - name: venta_id
        description: Identificador de la venta.
        data_tests:
          - unique
          - not_null
      - name: categoria
        data_tests:
          - accepted_values:
              arguments:
                values: ["bebidas", "comida"]

  - name: ventas_por_categoria
    description: Total vendido por año y categoría.
```

Una regla de negocio propia se escribe como un archivo en `tests/`. Devuelve las filas que **incumplen**:

`tests/importe_positivo.sql`:

```sql
select venta_id, importe
from {{ ref('stg_ventas') }}
where importe <= 0
```

---

## Paso 5 — `dbt build`: todo, en orden

```bash
dbt build
```

**Debes ver**, al final:

```
7 of 7 OK created sql table model analitica.ventas_por_categoria ............... [SELECT 4 in 0.04s]
Completed successfully
Done. PASS=7 WARN=0 ERROR=0 SKIP=0 NO-OP=0 REUSED=0 TOTAL=7
```

Son 7 pasos: 1 seed, 1 vista, 4 pruebas y 1 tabla. Fíjate en el orden: las pruebas de `stg_ventas` se ejecutan **antes** de construir la tabla que depende de él.

```bash
docker exec pg_dbt psql -U dbt -d tienda -c "select * from analitica.ventas_por_categoria order by 1,2"
```

```
 anio | categoria | total
------+-----------+-------
 2025 | bebidas   |   250
 2025 | comida    |    40
 2026 | bebidas   |   285
 2026 | comida    |   100
(4 rows)
```

---

## Paso 6 — Romperlo a propósito

Añade una fila mala al final de `seeds/raw_ventas.csv`:

```
6,2026-03-01,ana,agua,limpieza,1,0
```

```bash
dbt build
```

**Debes ver:**

```
4 of 7 FAIL 1 importe_positivo ................................................. [FAIL 1 in 0.04s]
3 of 7 FAIL 1 accepted_values_stg_ventas_categoria__bebidas__comida ............ [FAIL 1 in 0.04s]
7 of 7 SKIP relation analitica.ventas_por_categoria ............................ [SKIP]
Done. PASS=4 WARN=0 ERROR=2 SKIP=1 NO-OP=0 REUSED=0 TOTAL=7
```

Dos pruebas detectan la fila y la tabla del negocio **no se reconstruye** (`SKIP`): se queda con los datos buenos de la ejecución anterior. Eso es lo que significa «calidad de datos como freno». Borra la fila mala antes de seguir.

👉 **Tu turno 6:** añade una fila con un `venta_id` repetido. ¿Qué prueba falla ahora?

---

## Paso 7 — Documentación y linaje

```bash
dbt docs generate
dbt docs serve
```

**Debes ver** que se crean `target/index.html`, `target/manifest.json` y `target/catalog.json`, y que el navegador abre un sitio con cada modelo, sus columnas, sus descripciones y un grafo `raw_ventas → stg_ventas → ventas_por_categoria`.

---

## Paso 8 — Un modelo incremental: cargar solo lo nuevo

**Concepto:** una tabla de hechos grande no se reconstruye entera cada día. Un modelo **incremental** añade solo las filas nuevas. `is_incremental()` es verdadero cuando la tabla ya existe; `{{ this }}` es la propia tabla; `unique_key` evita duplicados si una fila vuelve a llegar.

`models/marts/fct_ventas.sql`:

```sql
{{ config(materialized='incremental', unique_key='venta_id') }}

select venta_id, fecha, cliente, producto, importe
from {{ ref('stg_ventas') }}

{% if is_incremental() %}
where fecha > (select max(fecha) from {{ this }})
{% endif %}
```

Ejecuta `dbt build` tres veces: dos seguidas y una tercera después de añadir al seed la fila `6,2026-03-01,ana,agua,bebidas,1,20`.

**Debes ver**, en la línea de `fct_ventas` de cada ejecución:

```
OK created sql incremental model analitica.fct_ventas ................... [SELECT 5 in 0.05s]
OK created sql incremental model analitica.fct_ventas ................... [INSERT 0 0 in 0.10s]
OK created sql incremental model analitica.fct_ventas ................... [INSERT 0 1 in 0.09s]
```

La primera crea la tabla con 5 filas, la segunda no inserta nada (relanzar no duplica) y la tercera inserta solo la fila nueva. `dbt build --full-refresh` la reconstruye desde cero.

👉 **Tu turno 8:** una venta del 2025 llega con retraso, cuando la tabla ya tiene ventas de 2026. ¿La carga este filtro? ¿Qué cambiarías?

---

## Para ir más lejos

Estos dos temas no son necesarios para el reto 2 (el historial de segmentos se puede construir con SQL a partir de `cambios_segmento.csv`), pero son la forma habitual de hacerlo en dbt:

| Tema | Para qué | Dónde |
|---|---|---|
| Snapshots | Que dbt construya por ti una dimensión con historial (SCD tipo 2) | [docs.getdbt.com: snapshots](https://docs.getdbt.com/docs/build/snapshots) |
| Fuentes (`sources`) | Declarar las tablas del esquema `raw` que carga tu pipeline | [docs.getdbt.com: sources](https://docs.getdbt.com/docs/build/sources) |

Al terminar: `docker rm -f pg_dbt`.

## Reto de la lección

Sin mirar los pasos: añade un seed `raw_clientes.csv` (`cliente,ciudad`), un modelo `stg_clientes` y un modelo `ventas_por_ciudad`. Añade una prueba `relationships` para que toda venta tenga un cliente que exista.

**Comprueba:**

- [ ] `dbt build` termina con `ERROR=0`.
- [ ] Una venta de un cliente que no está en `raw_clientes.csv` hace fallar la prueba.
- [ ] El total de `ventas_por_ciudad` coincide con el de `ventas_por_categoria` (cifra de control).
- [ ] El linaje en `dbt docs` muestra los dos orígenes.

## Lo que debes poder explicar

- [ ] Qué hace dbt y qué no hace.
- [ ] Para qué sirve `ref()` y qué pasa si escribes el nombre de la tabla a mano.
- [ ] Vista frente a tabla frente a incremental: cuándo cada una.
- [ ] Qué devuelve una prueba cuando todo está bien.
- [ ] Qué le pasa a un modelo cuando falla una prueba del modelo del que depende.
