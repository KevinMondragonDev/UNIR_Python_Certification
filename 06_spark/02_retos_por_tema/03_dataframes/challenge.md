# 🗃️ DataFrames — La Estructura Estrella de Spark

> **Objetivo:** Crear DataFrames de distintas formas, explorar su esquema, y comprender cómo Spark organiza los datos en columnas tipadas.
>
> **Antes de empezar:** fase 4 de la [ruta guiada](../../01_ruta_sparksql/README.md). Este reto no enseña nada nuevo: es práctica de lo visto ahí.
>
> **Cómo trabajar:** escribe tu versión de cada reto a partir del enunciado y predice el resultado. El código de referencia está plegado debajo de cada reto: ábrelo solo después, para comparar.

> ⚡ **Práctica con Big Data (Opcional):** Si quieres trabajar con un dataset real de **100,000 registros** en formato Parquet, puedes cargar el archivo pregenerado con:
> ```python
> df = spark.read.parquet("./datos/empleados.parquet")
> ```

---

## ¿Qué es un DataFrame de Spark?

Un **DataFrame** es una colección distribuida de datos organizada en **columnas nombradas y tipadas**, similar a una tabla SQL o un DataFrame de pandas — pero distribuido y optimizado para billones de filas.

```
DataFrame de Spark
├── Columna: nombre  (StringType)
├── Columna: edad    (IntegerType)
├── Columna: salario (DoubleType)
└── ... particionado en N nodos del cluster
```

---

## Reto 1 — Crear un DataFrame desde una lista

1. Crea una lista de tuplas llamada `empleados_data`:
   ```python
   empleados_data = [
       ("Ana",    32, "Ingeniería",  75000.0),
       ("Luis",   28, "Marketing",   55000.0),
       ("Carla",  35, "Ingeniería",  90000.0),
       ("Pedro",  41, "Ventas",      60000.0),
       ("Sofía",  29, "Marketing",   58000.0),
   ]
   ```
2. Define el esquema como una lista de strings: `["nombre", "edad", "departamento", "salario"]`.
3. Crea el DataFrame con `spark.createDataFrame(data, schema)`.
4. Muestra los datos con `.show()`.
5. Muestra el esquema con `.printSchema()`.

---

## Reto 2 — Crear un DataFrame con esquema explícito (StructType)

> Definir el esquema explícitamente es la práctica recomendada en producción porque evita que Spark infiera tipos incorrectamente.

<details>
<summary>✅ Código de referencia (ábrelo solo después de escribir el tuyo)</summary>

```python
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DoubleType

schema = StructType([
    StructField("nombre",       StringType(),  nullable=False),
    StructField("edad",         IntegerType(), nullable=True),
    StructField("departamento", StringType(),  nullable=True),
    StructField("salario",      DoubleType(),  nullable=True),
])
```

</details>

1. Usa el mismo `empleados_data` del Reto 1, pero ahora pasa el `schema` de tipo `StructType`.
2. Verifica que el esquema se aplicó correctamente con `.printSchema()`.
3. Compara la diferencia de esquemas entre ambos métodos (con lista de strings vs `StructType`).

---

## Reto 3 — Crear un DataFrame desde un diccionario (via pandas)

1. Importa `pandas as pd` y crea un DataFrame de pandas:
   ```python
   import pandas as pd

   data_dict = {
       "producto": ["Laptop", "Mouse", "Teclado", "Monitor"],
       "precio":   [1200,     45,      80,         350],
       "stock":    [10,       150,     75,          20],
   }
   df_pandas = pd.DataFrame(data_dict)
   ```
2. Convierte el DataFrame de pandas a Spark con `spark.createDataFrame(df_pandas)`.
3. Usa `.show()` para imprimir la tabla.
4. Usa `.dtypes` para ver los tipos de columnas.

---

## Reto 4 — Inspeccionar un DataFrame

Dado cualquiera de los DataFrames anteriores, practica los siguientes comandos de exploración:

| Comando                 | ¿Qué hace?                                              |
|-------------------------|---------------------------------------------------------|
| `.show(n)`              | Muestra las primeras `n` filas (por defecto 20)         |
| `.show(truncate=False)` | Muestra filas sin recortar el contenido                 |
| `.printSchema()`        | Muestra los tipos y la anidación de columnas            |
| `.columns`              | Lista de nombres de columnas                            |
| `.dtypes`               | Lista de tuplas `(nombre, tipo)`                        |
| `.count()`              | Número total de filas                                   |
| `.describe()`           | Estadísticas básicas (count, mean, std, min, max)       |

Practica cada uno e imprime su resultado.

---

## Conceptos clave

| Concepto          | Descripción                                                              |
|-------------------|--------------------------------------------------------------------------|
| `createDataFrame`  | Crea un DataFrame desde datos locales, pandas o RDDs                    |
| `StructType`       | Define el esquema completo del DataFrame                                |
| `StructField`      | Define una columna: nombre, tipo y si acepta nulos                      |
| `StringType`       | Tipo de dato para texto                                                 |
| `IntegerType`      | Tipo de dato para enteros                                               |
| `DoubleType`       | Tipo de dato para números decimales                                     |
| `nullable`         | Si `True`, la columna puede contener valores `null`                     |

---

## 🧠 Reto Extra — Esquemas Anidados

> Aquí no hay código de ejemplo. Resuélvelo por tu cuenta y usa las pistas solo si te atoras.

Los datos reales casi nunca son planos. Cada empleado ahora tiene una dirección y una lista de habilidades:

```python
empleados_anidados = [
    ("Ana",   32, ("CDMX",   "06600"), ["python", "spark", "sql"]),
    ("Luis",  28, ("Bogotá", "110111"), ["excel"]),
    ("Carla", 35, ("CDMX",   "03100"), []),
]
```

1. Define un esquema con `StructType` donde `direccion` sea un **`StructType` anidado** (`ciudad`, `cp`) y `habilidades` sea un **`ArrayType(StringType())`**.
2. Crea el DataFrame y revisa cómo se ve la anidación en `.printSchema()`.
3. Selecciona `nombre` y **solo** la ciudad de la dirección.
4. Filtra los empleados que viven en `"CDMX"`.
5. **Predice y luego comprueba:** ¿qué pasa si en los datos pones la edad como el string `"treinta"` y el esquema dice `IntegerType`? ¿En qué momento falla: al crear el DataFrame o al hacer `.show()`?

**Preguntas para pensar:**
- `.toPandas()` convierte tu DataFrame de Spark en uno de pandas. ¿Por qué sería un desastre ejecutarlo sobre una tabla de 500 millones de filas?
- ¿Por qué Carla con `[]` (lista vacía) no es lo mismo que Carla con `None` en `habilidades`?

<details>
<summary>💡 Pista</summary>

- Para acceder a un campo anidado usa la notación de punto: `col("direccion.ciudad")`.
- `ArrayType` y `StructType` se importan de `pyspark.sql.types`.
- Por defecto `createDataFrame` **verifica** los tipos contra el esquema (`verifySchema=True`).
- `.toPandas()` trae **todos** los datos a la memoria del driver.

</details>
