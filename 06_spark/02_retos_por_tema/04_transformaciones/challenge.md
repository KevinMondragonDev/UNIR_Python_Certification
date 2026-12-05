# 🔀 Transformaciones — Seleccionar, Filtrar y Transformar Columnas

> **Objetivo:** Dominar las transformaciones más usadas en el día a día de un Data Engineer: `select`, `filter`, `withColumn`, `alias`, `drop` y más.
>
> **Antes de empezar:** fase 4 de la [ruta guiada](../../01_ruta_sparksql/README.md). Este reto no enseña nada nuevo: es práctica de lo visto ahí.
>
> **Cómo trabajar:** escribe tu versión de cada reto a partir del enunciado y predice el resultado. El código de referencia está plegado debajo de cada reto: ábrelo solo después, para comparar.

> ⚡ **Práctica con Big Data (Opcional):** Si quieres trabajar con un dataset real de **100,000 registros** en formato Parquet, puedes cargar el archivo pregenerado con:
>
> ```python
> df = spark.read.parquet("./datos/empleados.parquet")
> ```

---

## Dataset de práctica|

Usa este DataFrame en todos los retos:

```python
from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.appName("Transformaciones").getOrCreate()

data = [
    ("Ana",    32, "Ingeniería",  75000.0, "México"),
    ("Luis",   28, "Marketing",   55000.0, "Colombia"),
    ("Carla",  35, "Ingeniería",  90000.0, "México"),
    ("Pedro",  41, "Ventas",      60000.0, "Argentina"),
    ("Sofía",  29, "Marketing",   58000.0, "Colombia"),
    ("Jorge",  22, "Ingeniería",  45000.0, "México"),
    ("María",  38, "Ventas",      72000.0, "Argentina"),
]

schema = ["nombre", "edad", "departamento", "salario", "pais"]
df = spark.createDataFrame(data, schema)
df.show()
```

---

## Reto 1 — `select` y `alias`

1. Selecciona solo las columnas `nombre` y `salario`.
2. Selecciona `nombre`, `salario` y crea una columna `salario_mensual` que sea el salario anual dividido entre 12. Usa `col("salario") / 12`.
3. Renombra `departamento` como `area` usando `.alias("area")`.
4. Prueba ambas sintaxis equivalentes:
   ```python
   df.select("nombre", "salario")          # con string
   df.select(col("nombre"), col("salario")) # con col()
   ```

---

## Reto 2 — `filter` y `where`

> `filter()` y `where()` son equivalentes en Spark. Úsalos indistintamente.

1. Filtra los empleados con `salario > 60000`.
2. Filtra los empleados del departamento `"Ingeniería"` **y** con `edad < 35`.
3. Filtra los empleados de `"México"` **o** `"Argentina"`.
4. Filtra los empleados cuyo nombre **empiece con "M"** usando `.startswith("M")`.
5. Filtra los empleados cuyo `salario` esté **entre** 55000 y 75000 usando `.between()`.

<details>
<summary>✅ Código de referencia (ábrelo solo después de escribir el tuyo)</summary>

```python
# Ejemplos de sintaxis
df.filter(col("salario") > 60000)
df.filter((col("departamento") == "Ingeniería") & (col("edad") < 35))
df.where(col("pais").isin("México", "Argentina"))
```

</details>

---

## Reto 3 — `withColumn` (Añadir y Modificar Columnas)

1. **Añade** una columna `salario_mensual` = `salario / 12`.
2. **Añade** una columna `es_senior` que sea `True` si `edad >= 35`, `False` si no. Usa `col("edad") >= 35`.
3. **Añade** una columna `categoria_sueldo` con lógica condicional usando `when` / `otherwise`:

   ```python
   from pyspark.sql.functions import when

   df.withColumn("categoria_sueldo",
       when(col("salario") >= 80000, "Alto")
       .when(col("salario") >= 60000, "Medio")
       .otherwise("Bajo")
   )
   ```

4. **Modifica** la columna `nombre` para que esté en mayúsculas usando `upper(col("nombre"))`.

---

## Reto 4 — `drop`, `withColumnRenamed` y `orderBy`

1. **Elimina** la columna `pais` con `.drop("pais")`.
2. **Renombra** `departamento` a `area` con `.withColumnRenamed("departamento", "area")`.
3. **Ordena** el DataFrame por `salario` de mayor a menor con `.orderBy(col("salario").desc())`.
4. **Ordena** por `departamento` ascendente y luego por `salario` descendente:
   ```python
   df.orderBy(col("departamento").asc(), col("salario").desc())
   ```

---

## Reto 5 — Encadenamiento de Transformaciones

> En Spark se pueden encadenar múltiples transformaciones en una sola expresión. Esto es más eficiente y legible.

Crea un pipeline que, en una sola cadena:

1. Filtre empleados de `"Ingeniería"` con `salario > 50000`.
2. Añada la columna `salario_mensual`.
3. Seleccione solo `nombre`, `edad` y `salario_mensual`.
4. Ordene por `salario_mensual` descendente.
5. Muestre el resultado.

<details>
<summary>✅ Código de referencia (ábrelo solo después de escribir el tuyo)</summary>

```python
df \
    .filter((col("departamento") == "Ingeniería") & (col("salario") > 50000)) \
    .withColumn("salario_mensual", col("salario") / 12) \
    .select("nombre", "edad", "salario_mensual") \
    .orderBy(col("salario_mensual").desc()) \
    .show()
```

</details>

---

## Conceptos clave

| Transformación         | Descripción                                         |
| ---------------------- | --------------------------------------------------- |
| `.select(*cols)`       | Proyecta columnas específicas                       |
| `.filter(condicion)`   | Filtra filas según una condición booleana           |
| `.where(condicion)`    | Alias de `filter`                                   |
| `.withColumn(n, expr)` | Añade o reemplaza una columna con una expresión     |
| `.drop(*cols)`         | Elimina columnas del DataFrame                      |
| `.withColumnRenamed`   | Renombra una columna                                |
| `.orderBy(*cols)`      | Ordena el DataFrame por columnas                    |
| `col("nombre")`        | Referencia a una columna para usarla en expresiones |
| `when().otherwise()`   | Lógica condicional equivalente a `CASE WHEN` en SQL |

---

## 🧠 Reto Extra — El Comité de Bonos

> Aquí no hay código de ejemplo. Resuélvelo por tu cuenta y usa las pistas solo si te atoras.

Recursos Humanos te pide un reporte con el dataset de práctica:

1. Agrega la columna `dif_vs_promedio`: la diferencia entre el salario de cada empleado y el **promedio global** de salarios.
2. Agrega la columna `bono` con estas reglas:
   - `Ingeniería` → 10% del salario.
   - `Ventas` → 15% si el salario es **mayor a 65000**; si no, 5%.
   - Cualquier otro departamento → 5%.
3. Agrega `etiqueta` con el formato `"ANA (MX)"`: nombre en mayúsculas y código de país (`México → MX`, `Colombia → CO`, `Argentina → AR`).
4. Muestra **solo** a quienes ganan **por encima del promedio**, ordenados por `dif_vs_promedio` descendente.

**Resultado esperado (punto 4):**

```
+------+-----------+---------------+-------+-------------+
|nombre|    salario|dif_vs_promedio|   bono|     etiqueta|
+------+-----------+---------------+-------+-------------+
| Carla|    90000.0|        25000.0| 9000.0|   CARLA (MX)|
|   Ana|    75000.0|        10000.0| 7500.0|     ANA (MX)|
| María|    72000.0|         7000.0|10800.0|   MARÍA (AR)|
+------+-----------+---------------+-------+-------------+
```

**Preguntas para pensar:**
- El promedio global es un único número, pero `withColumn` trabaja fila por fila. ¿Cómo llevas ese número a cada fila?
- Imagina que tienes que transformar **200 columnas** y lo haces con un `for` que llama a `withColumn` 200 veces. ¿Por qué esto es lento? ¿Qué alternativa con `select` usarías?

<details>
<summary>💡 Pista</summary>

- Puedes calcular el promedio con `df.select(avg("salario")).first()[0]` y usarlo con `lit()`. Una alternativa más "Spark" es una ventana sin partición: `avg("salario").over(Window.partitionBy())`.
- `when` acepta condiciones combinadas: `(col("departamento") == "Ventas") & (col("salario") > 65000)`.
- Para la etiqueta: `concat`, `upper`, `lit` y un `when` (o `create_map`) para el código de país.

</details>
