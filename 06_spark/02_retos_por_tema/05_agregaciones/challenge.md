# 📊 Agregaciones — groupBy, agg y Funciones de Resumen

> **Objetivo:** Aprender a agrupar datos y calcular métricas de resumen como conteos, sumas, promedios, máximos y mínimos.
>
> **Antes de empezar:** fase 5 de la [ruta guiada](../../01_ruta_sparksql/README.md). Este reto no enseña nada nuevo: es práctica de lo visto ahí.
>
> **Cómo trabajar:** escribe tu versión de cada reto a partir del enunciado y predice el resultado. El código de referencia está plegado debajo de cada reto: ábrelo solo después, para comparar.

> ⚡ **Práctica con Big Data (Opcional):** Si quieres trabajar con un dataset real de **100,000 registros** en formato Parquet, puedes cargar el archivo pregenerado con:
> ```python
> df = spark.read.parquet("./datos/ventas_trimestrales.parquet")
> ```

---

## Dataset de práctica

```python
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count, sum, avg, max, min, round

spark = SparkSession.builder.appName("Agregaciones").getOrCreate()

data = [
    ("Ana",    "Ingeniería",  75000.0, "Q1", 2024),
    ("Luis",   "Marketing",   55000.0, "Q1", 2024),
    ("Carla",  "Ingeniería",  90000.0, "Q2", 2024),
    ("Pedro",  "Ventas",      60000.0, "Q1", 2024),
    ("Sofía",  "Marketing",   58000.0, "Q2", 2024),
    ("Jorge",  "Ingeniería",  45000.0, "Q2", 2024),
    ("María",  "Ventas",      72000.0, "Q1", 2024),
    ("Ricardo","Marketing",   63000.0, "Q1", 2024),
    ("Elena",  "Ventas",      81000.0, "Q2", 2024),
]

schema = ["nombre", "departamento", "salario", "trimestre", "anio"]
df = spark.createDataFrame(data, schema)
```

---

## Reto 1 — `groupBy` + Funciones de Agregación

1. Agrupa por `departamento` y calcula:
   - El **número de empleados** (`count`).
   - El **salario promedio** (`avg`), redondeado a 2 decimales.
   - El **salario máximo** (`max`).
   - El **salario mínimo** (`min`).

2. Usa `.agg()` para aplicar múltiples funciones en una sola operación:

<details>
<summary>✅ Código de referencia (ábrelo solo después de escribir el tuyo)</summary>

```python
df.groupBy("departamento").agg(
    count("nombre").alias("num_empleados"),
    round(avg("salario"), 2).alias("salario_promedio"),
    max("salario").alias("salario_max"),
    min("salario").alias("salario_min"),
).show()
```

</details>

---

## Reto 2 — Agrupación por Múltiples Columnas

1. Agrupa por `departamento` **y** `trimestre`.
2. Calcula la suma total de salarios por grupo con `sum("salario")`.
3. Ordena el resultado por `departamento` y luego por `trimestre`.

<details>
<summary>✅ Código de referencia (ábrelo solo después de escribir el tuyo)</summary>

```python
df.groupBy("departamento", "trimestre") \
    .agg(sum("salario").alias("total_salarios")) \
    .orderBy("departamento", "trimestre") \
    .show()
```

</details>

---

## Reto 3 — `countDistinct` y `sumDistinct`

1. Cuenta cuántos **departamentos únicos** existen en el DataFrame usando `countDistinct`.
2. Cuenta cuántos **trimestres únicos** aparecen.

<details>
<summary>✅ Código de referencia (ábrelo solo después de escribir el tuyo)</summary>

```python
from pyspark.sql.functions import countDistinct

df.select(
    countDistinct("departamento").alias("departamentos_unicos"),
    countDistinct("trimestre").alias("trimestres_unicos"),
).show()
```

</details>

---

## Reto 4 — Agregar con `pivot` (Tabla Cruzada)

El **pivot** convierte valores de una columna en columnas separadas, ideal para reportes.

1. Agrupa por `departamento`, pivota por `trimestre` y suma los salarios:

<details>
<summary>✅ Código de referencia (ábrelo solo después de escribir el tuyo)</summary>

```python
df.groupBy("departamento") \
    .pivot("trimestre", ["Q1", "Q2"]) \
    .agg(sum("salario")) \
    .show()
```

</details>

**Resultado esperado:**

```
+------------+-------+-------+
|departamento|     Q1|     Q2|
+------------+-------+-------+
| Ingeniería |  75000| 135000|
|  Marketing |  118000|  58000|
|     Ventas |  132000|  81000|
+------------+-------+-------+
```

---

## Reto 5 — `Window Functions` (Funciones de Ventana)

> Las Window Functions permiten calcular valores relativos al grupo sin colapsar las filas — como el `RANK()` de SQL.

1. Importa `Window` y `rank` desde `pyspark.sql.window` y `pyspark.sql.functions`.
2. Crea una ventana particionada por `departamento` y ordenada por `salario` descendente.
3. Añade una columna `ranking` que numere a los empleados dentro de su departamento por salario.

<details>
<summary>✅ Código de referencia (ábrelo solo después de escribir el tuyo)</summary>

```python
from pyspark.sql.window import Window
from pyspark.sql.functions import rank

ventana = Window.partitionBy("departamento").orderBy(col("salario").desc())

df.withColumn("ranking", rank().over(ventana)).show()
```

</details>

---

## Conceptos clave

| Función              | Descripción                                                      |
|----------------------|------------------------------------------------------------------|
| `.groupBy(*cols)`    | Agrupa filas por los valores de las columnas indicadas           |
| `.agg(*exprs)`       | Aplica múltiples funciones de agregación en un solo paso         |
| `count(col)`         | Cuenta filas (no ignora nulos en columna específica)             |
| `avg(col)`           | Promedio de los valores                                          |
| `sum(col)`           | Suma total de los valores                                        |
| `max(col)` / `min()` | Valor máximo / mínimo                                            |
| `countDistinct(col)` | Cuenta valores únicos                                            |
| `.pivot(col)`        | Convierte valores de una columna en columnas separadas           |
| `Window`             | Define el rango de filas para funciones de ventana               |
| `rank().over(w)`     | Calcula el ranking de cada fila dentro de su ventana             |

---

## 🧠 Reto Extra — Empates y Acumulados

> Aquí no hay código de ejemplo. Resuélvelo por tu cuenta y usa las pistas solo si te atoras.

Agrega este empleado al dataset. Empata en salario con Elena:

```python
("Raúl", "Ventas", 81000.0, "Q1", 2024)
```

1. Para cada departamento, calcula **en la misma consulta** tres columnas: `rank()`, `dense_rank()` y `row_number()`, ordenando por salario descendente. **Antes de ejecutar, predice** qué valor tendrá María en cada una.
2. Obtén **exactamente un** empleado (el mejor pagado) por departamento. ¿Cuál de las tres funciones te garantiza eso? ¿Qué criterio de desempate agregarías entre Elena y Raúl?
3. Agrega `pct_del_depto`: qué porcentaje representa el salario de cada empleado sobre el **total de su departamento**, sin colapsar las filas.
4. Agrega `salario_acumulado`: la suma acumulada del salario dentro de cada departamento, de mayor a menor.
5. Agrega `dif_vs_max`: cuánto le falta a cada empleado para alcanzar al mejor pagado de su departamento.

**Resultado esperado (punto 1, Ventas):**

| nombre | salario | rank | dense_rank | row_number |
|--------|---------|------|------------|------------|
| Elena  | 81000   | 1    | 1          | 1 ó 2      |
| Raúl   | 81000   | 1    | 1          | 1 ó 2      |
| María  | 72000   | 3    | 2          | 3          |
| Pedro  | 60000   | 4    | 3          | 4          |

**Pregunta para pensar:** en el punto 4, si **no** defines el marco de la ventana (`rowsBetween`), Elena y Raúl muestran el **mismo** acumulado (`162000`) en lugar de `81000` y `162000`. ¿Por qué? Investiga la diferencia entre `rowsBetween` y `rangeBetween`.

<details>
<summary>💡 Pista</summary>

- Una misma `Window` puede reutilizarse para varias columnas.
- Para el porcentaje y el máximo usa una ventana **sin** `orderBy`: `Window.partitionBy("departamento")`.
- Acumulado: `Window.partitionBy(...).orderBy(...).rowsBetween(Window.unboundedPreceding, Window.currentRow)`.
- Top-1: filtra `row_number() == 1` y agrega una segunda columna al `orderBy` para que el desempate sea determinista.

</details>
