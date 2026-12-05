# 🔗 Joins — Combinar DataFrames

> **Objetivo:** Aprender a unir dos DataFrames usando diferentes tipos de join, igual que en SQL.
>
> **Antes de empezar:** fase 5 de la [ruta guiada](../../01_ruta_sparksql/README.md). Este reto no enseña nada nuevo: es práctica de lo visto ahí.
>
> **Cómo trabajar:** escribe tu versión de cada reto a partir del enunciado y predice el resultado. El código de referencia está plegado debajo de cada reto: ábrelo solo después, para comparar.

> ⚡ **Práctica con Big Data (Opcional):** Si quieres trabajar con datasets reales de **100,000 registros** en formato Parquet, puedes cargar los archivos pregenerados con:
> ```python
> df_empleados = spark.read.parquet("./datos/empleados.parquet")
> df_departamentos = spark.read.parquet("./datos/departamentos.parquet")
> ```

---

## Datasets de práctica

```python
from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.appName("Joins").getOrCreate()

# DataFrame de empleados
empleados_data = [
    (1, "Ana",    101),
    (2, "Luis",   102),
    (3, "Carla",  101),
    (4, "Pedro",  103),
    (5, "Sofía",  999),  # ← dept_id que NO existe en departamentos
]
df_empleados = spark.createDataFrame(empleados_data, ["id", "nombre", "dept_id"])

# DataFrame de departamentos
departamentos_data = [
    (101, "Ingeniería",  "CDMX"),
    (102, "Marketing",   "Bogotá"),
    (103, "Ventas",      "Buenos Aires"),
    (104, "RRHH",        "Lima"),  # ← departamento sin empleados
]
df_departamentos = spark.createDataFrame(departamentos_data, ["dept_id", "nombre_dept", "ciudad"])
```

---

## Reto 1 — INNER JOIN

El `inner join` devuelve **solo las filas que tienen coincidencia en ambos DataFrames**.

1. Une `df_empleados` con `df_departamentos` usando `dept_id` como clave.
2. Muestra el resultado con `nombre`, `nombre_dept` y `ciudad`.
3. ¿Cuántas filas devuelve? ¿Por qué Sofía y RRHH no aparecen?

<details>
<summary>✅ Código de referencia (ábrelo solo después de escribir el tuyo)</summary>

```python
df_empleados.join(df_departamentos, on="dept_id", how="inner") \
    .select("nombre", "nombre_dept", "ciudad") \
    .show()
```

</details>

---

## Reto 2 — LEFT JOIN

El `left join` devuelve **todas las filas del DataFrame izquierdo**, y `null` donde no hay coincidencia en el derecho.

1. Realiza un left join entre `df_empleados` y `df_departamentos`.
2. Muestra todas las columnas.
3. ¿Por qué Sofía aparece pero con valores `null` en `nombre_dept` y `ciudad`?

<details>
<summary>✅ Código de referencia (ábrelo solo después de escribir el tuyo)</summary>

```python
df_empleados.join(df_departamentos, on="dept_id", how="left").show()
```

</details>

---

## Reto 3 — RIGHT JOIN y FULL OUTER JOIN

1. **Right join:** Realiza un right join para que todos los departamentos aparezcan, incluso `RRHH` que no tiene empleados.
2. **Full outer join:** Realiza un full outer join. ¿Qué combinación de filas ves? Verifica que tanto Sofía como RRHH aparecen.

<details>
<summary>✅ Código de referencia (ábrelo solo después de escribir el tuyo)</summary>

```python
# Right join
df_empleados.join(df_departamentos, on="dept_id", how="right").show()

# Full outer join
df_empleados.join(df_departamentos, on="dept_id", how="full").show()
```

</details>

---

## Reto 4 — JOIN con Múltiples Condiciones y Columnas Ambiguas

Cuando ambos DataFrames tienen columnas con el **mismo nombre** (como `nombre`), debes especificar de cuál DataFrame tomas la columna.

1. Realiza un inner join entre `df_empleados` y `df_departamentos` sobre `dept_id`.
2. Selecciona `df_empleados["nombre"]` y `df_departamentos["nombre_dept"]` explícitamente para evitar ambigüedad.
3. Añade una condición extra: filtra solo los empleados con `id > 1`.

<details>
<summary>✅ Código de referencia (ábrelo solo después de escribir el tuyo)</summary>

```python
df_empleados.join(df_departamentos, on="dept_id", how="inner") \
    .filter(col("id") > 1) \
    .select(
        df_empleados["nombre"].alias("empleado"),
        df_departamentos["nombre_dept"].alias("departamento"),
        col("ciudad"),
    ) \
    .show()
```

</details>

---

## Reto 5 — SELF JOIN (Join de un DataFrame consigo mismo)

> Útil para comparar filas dentro del mismo conjunto de datos, como encontrar empleados del mismo departamento.

<details>
<summary>✅ Código de referencia (ábrelo solo después de escribir el tuyo)</summary>

```python
df_a = df_empleados.alias("a")
df_b = df_empleados.alias("b")

df_a.join(df_b, on="dept_id", how="inner") \
    .filter(col("a.id") != col("b.id")) \
    .select(
        col("a.nombre").alias("empleado_1"),
        col("b.nombre").alias("empleado_2"),
        col("a.dept_id"),
    ) \
    .show()
```

</details>

---

## Resumen de tipos de Join

| Tipo         | Clave `how=`   | Descripción                                                        |
|--------------|----------------|--------------------------------------------------------------------|
| Inner Join   | `"inner"`      | Solo filas con coincidencia en **ambos** DataFrames                |
| Left Join    | `"left"`       | Todas las filas del **izquierdo**, `null` si no hay coincidencia   |
| Right Join   | `"right"`      | Todas las filas del **derecho**, `null` si no hay coincidencia     |
| Full Outer   | `"full"`       | Todas las filas de **ambos**, `null` donde no hay coincidencia     |
| Left Anti    | `"left_anti"`  | Solo filas del izquierdo que **NO** tienen coincidencia            |
| Left Semi    | `"left_semi"`  | Solo filas del izquierdo que **SÍ** tienen coincidencia (sin cols del derecho) |

---

## Conceptos clave

| Concepto              | Descripción                                                     |
|-----------------------|-----------------------------------------------------------------|
| `.join(df, on, how)`  | Une dos DataFrames por la columna `on` con el tipo `how`        |
| Columna ambigua       | Cuando ambos DFs tienen la misma columna; usa `df["col"]`       |
| `.alias("nombre")`    | Da un alias temporal a un DataFrame para resolver ambigüedades  |
| `left_anti`           | Equivalente al `NOT IN` de SQL                                  |

---

## 🧠 Reto Extra — El Auditor de Datos

> Aquí no hay código de ejemplo. Resuélvelo por tu cuenta y usa las pistas solo si te atoras.

Eres auditor de calidad y necesitas responder:

1. ¿Qué empleados tienen un `dept_id` que **no existe**? Usa un `left_anti`.
2. ¿Qué departamentos **no tienen empleados**? Usa también un `left_anti` (piensa en cuál DataFrame va a la izquierda).
3. Cuenta los empleados **por departamento**, incluyendo los que tienen **0**.

**Resultado esperado (punto 3):**

```
+-----------+-------------+
|nombre_dept|num_empleados|
+-----------+-------------+
| Ingeniería|            2|
|  Marketing|            1|
|     Ventas|            1|
|       RRHH|            0|
+-----------+-------------+
```

> ⚠️ **La trampa:** si usas `count("*")`, RRHH aparecerá con **1** en vez de 0. Antes de buscar la solución, explica **por qué**.

4. **Predice y luego comprueba:** agrega una fila duplicada a `df_departamentos`, `(101, "Ingeniería", "Guadalajara")`, y vuelve a hacer el inner join del Reto 1. ¿Cuántas filas devuelve ahora? ¿Qué le pasó a Ana y a Carla? ¿Cómo detectarías este problema **antes** del join?

**Pregunta para pensar:** `df_departamentos` es diminuto comparado con una tabla de empleados de 100 millones de filas. Investiga `F.broadcast()`. ¿Qué evita y cuándo **no** deberías usarlo?

<details>
<summary>💡 Pista</summary>

- Punto 3: haz el join **desde** `df_departamentos` con `how="left"` y cuenta una columna que venga de empleados: `count("id")`. `count(col)` ignora los `null`; `count("*")` cuenta filas.
- Punto 4: un `groupBy("dept_id").count().filter("count > 1")` revela las claves duplicadas.
- `broadcast` envía la tabla pequeña completa a cada executor y así evita el *shuffle* de la tabla grande.

</details>
