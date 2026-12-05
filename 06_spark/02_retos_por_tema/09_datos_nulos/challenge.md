# 🕳️ Manejo de Datos Nulos — `null`, `NaN` y Datos Faltantes

> **Objetivo:** Detectar, analizar y resolver datos nulos o faltantes en DataFrames de Spark, una de las tareas más frecuentes en Data Engineering.
>
> **Antes de empezar:** fase 5 de la [ruta guiada](../../01_ruta_sparksql/README.md). Este reto no enseña nada nuevo: es práctica de lo visto ahí.
>
> **Cómo trabajar:** escribe tu versión de cada reto a partir del enunciado y predice el resultado. El código de referencia está plegado debajo de cada reto: ábrelo solo después, para comparar.

> ⚡ **Práctica con Big Data (Opcional):** Si quieres trabajar con un dataset real de **100,000 registros** en formato Parquet, puedes cargar el archivo pregenerado con:
> ```python
> df = spark.read.parquet("./datos/empleados_nulos.parquet")
> ```

---

## ¿Por qué son tan importantes los nulos?

En pipelines reales, los datos casi nunca llegan limpios. Valores `null` pueden venir de:
- Joins que no encuentran coincidencia.
- Archivos CSV con celdas vacías.
- APIs que no retornan todos los campos.
- Errores de ingesta de datos.

Un `null` no manejado puede **propagar errores silenciosos** a través de todo el pipeline.

---

## Dataset de práctica

```python
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, isnan, when, count

spark = SparkSession.builder.appName("Nulos").getOrCreate()

data = [
    ("Ana",   32,   "Ingeniería", 75000.0),
    ("Luis",  None, "Marketing",  55000.0),
    ("Carla", 35,   None,         90000.0),
    ("Pedro", 41,   "Ventas",     None),
    ("Sofía", None, None,         58000.0),
    ("Jorge", 22,   "Ingeniería", float("nan")),  # NaN ≠ null
    (None,    38,   "Ventas",     72000.0),
]

schema = ["nombre", "edad", "departamento", "salario"]
df = spark.createDataFrame(data, schema)
df.show()
```

---

## Reto 1 — Detectar Nulos

1. Usa `.isNull()` para filtrar filas donde `nombre` es nulo.
2. Usa `.isNotNull()` para filtrar filas donde `salario` **no** es nulo.
3. Crea un **reporte de nulos por columna** que muestre cuántos nulos hay en cada una:

<details>
<summary>✅ Código de referencia (ábrelo solo después de escribir el tuyo)</summary>

```python
# Reporte de nulos por columna
df.select([
    count(when(col(c).isNull(), c)).alias(c)
    for c in df.columns
]).show()
```

</details>

4. Detecta los valores `NaN` (Not a Number) en la columna `salario` usando `isnan()`:
<details>
<summary>✅ Código de referencia (ábrelo solo después de escribir el tuyo)</summary>

```python
from pyspark.sql.functions import isnan
df.filter(isnan(col("salario"))).show()
```

</details>

> ⚠️ `null` y `NaN` son cosas distintas en Spark. `isNull()` no detecta `NaN`.

---

## Reto 2 — Eliminar Filas con Nulos (`dropna`)

1. Elimina **todas** las filas que tengan al menos un nulo: `.na.drop()`.
2. Elimina solo las filas donde **todas** las columnas sean nulas: `.na.drop(how="all")`.
3. Elimina filas donde `nombre` **o** `salario` sean nulos:
   ```python
   df.na.drop(subset=["nombre", "salario"])
   ```
4. Elimina filas que tengan **menos de 3 valores no nulos** usando `thresh`:
   ```python
   df.na.drop(thresh=3)
   ```

---

## Reto 3 — Rellenar Nulos (`fillna` / `na.fill`)

1. Rellena todos los nulos de strings con `"Desconocido"` y de números con `0`.
2. Rellena nulos **por columna específica** con valores distintos:
   ```python
   df.na.fill({
       "nombre":        "Sin Nombre",
       "edad":           0,
       "departamento":  "Sin Asignar",
       "salario":        0.0,
   }).show()
   ```
3. Rellena nulos numéricos con el **promedio** de la columna usando `withColumn` + `avg`:
   ```python
   from pyspark.sql.functions import avg

   promedio_salario = df.select(avg("salario")).first()[0]
   df.withColumn("salario",
       when(col("salario").isNull(), promedio_salario)
       .otherwise(col("salario"))
   ).show()
   ```

---

## Reto 4 — Reemplazar Valores (`replace`)

1. Reemplaza el string `"Ingeniería"` por `"Engineering"` en la columna `departamento`.
2. Reemplaza el valor `0` por `None` en la columna `edad`.

<details>
<summary>✅ Código de referencia (ábrelo solo después de escribir el tuyo)</summary>

```python
df.na.replace("Ingeniería", "Engineering", subset=["departamento"]).show()
```

</details>

---

## Reto 5 — `coalesce`: El Primer Valor No Nulo

La función `coalesce` devuelve el **primer valor no nulo** de una lista de columnas. Es ideal para combinar fuentes de datos.

<details>
<summary>✅ Código de referencia (ábrelo solo después de escribir el tuyo)</summary>

```python
from pyspark.sql.functions import coalesce, lit

data_coalesce = [
    ("Ana",  None,    "Salario B"),
    ("Luis", "Sal A", None),
    (None,   None,    None),
]
df_c = spark.createDataFrame(data_coalesce, ["nombre", "fuente_a", "fuente_b"])

df_c.withColumn("fuente_final",
    coalesce(col("fuente_a"), col("fuente_b"), lit("Sin fuente"))
).show()
```

</details>

---

## Conceptos clave

| Función / Método          | Descripción                                                       |
|---------------------------|-------------------------------------------------------------------|
| `.isNull()`               | Filtra filas donde la columna es `null`                           |
| `.isNotNull()`            | Filtra filas donde la columna NO es `null`                        |
| `isnan(col)`              | Detecta valores `NaN` (flotantes inválidos)                       |
| `.na.drop(how, thresh)`   | Elimina filas con nulos según criterio                            |
| `.na.fill(value / dict)`  | Rellena nulos con un valor fijo o por columna                     |
| `.na.replace(old, new)`   | Reemplaza valores específicos                                     |
| `coalesce(*cols)`         | Devuelve el primer valor no nulo de una lista de columnas         |
| `when().otherwise()`      | Lógica condicional para tratar nulos en `withColumn`              |

---

## 🧠 Reto Extra — La Trampa del `NaN`

> Aquí no hay código de ejemplo. Resuélvelo por tu cuenta y usa las pistas solo si te atoras.

Vuelve al **paso 3 del Reto 3** (rellenar `salario` con el promedio) y ejecútalo con el dataset original. Revisa con atención el valor de `promedio_salario`.

1. **Diagnostica:** ¿qué valor obtuviste para el promedio? ¿Por qué? ¿Qué le pasó a Pedro al "rellenarlo"?
2. **Arregla el reporte de nulos:** modifica el reporte del Reto 1 para que cuente `null` **o** `NaN`, pero aplica `isnan` **solo** a las columnas numéricas (descúbrelas con `df.dtypes`, sin escribirlas a mano).
3. **Normaliza:** convierte todos los `NaN` de `salario` en `null` reales.
4. **Imputación global:** recalcula el promedio y rellena. Debe dar **70000.0**.
5. **Imputación por grupo:** en lugar del promedio global, rellena cada salario nulo con el **promedio de su departamento** (sin colapsar filas). ¿Qué pasa con los empleados cuyo `departamento` también es nulo?

**Resultado esperado (punto 5):**

| nombre | departamento | salario original | salario imputado |
|--------|--------------|------------------|------------------|
| Pedro  | Ventas       | null             | 72000.0          |
| Jorge  | Ingeniería   | NaN              | 75000.0          |

**Pregunta para pensar:** imputar con el promedio "arregla" los nulos, pero cambia la distribución de los datos. ¿En qué casos sería **peor** imputar que eliminar la fila? ¿Y si la columna fuera el saldo de una cuenta bancaria?

<details>
<summary>💡 Pista</summary>

- En Spark, cualquier operación aritmética con `NaN` da `NaN`, incluido `avg`.
- `when(isnan(col("salario")), None).otherwise(col("salario"))` convierte `NaN` en `null`.
- Columnas numéricas: `[c for c, t in df.dtypes if t in ("int", "bigint", "double", "float")]`.
- Por grupo: `avg("salario").over(Window.partitionBy("departamento"))` + `coalesce`.

</details>
