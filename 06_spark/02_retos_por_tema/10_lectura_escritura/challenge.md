# 💾 Lectura y Escritura — CSV, JSON y Parquet

> **Objetivo:** Leer y escribir datos en los formatos más comunes del ecosistema de Data Engineering, entendiendo las opciones de configuración de cada uno.
>
> **Antes de empezar:** fases 4 y 9 de la [ruta guiada](../../01_ruta_sparksql/README.md). Este reto no enseña nada nuevo: es práctica de lo visto ahí.
>
> **Cómo trabajar:** escribe tu versión de cada reto a partir del enunciado y predice el resultado. El código de referencia está plegado debajo de cada reto: ábrelo solo después, para comparar.

---

## ¿Por qué importa el formato de archivo?

| Formato   | Legible por humanos | Compresión | Velocidad en Spark | Uso típico                        |
|-----------|---------------------|------------|---------------------|-----------------------------------|
| **CSV**   | ✅ Sí               | ❌ Poca    | 🐢 Lento            | Intercambio simple, exportaciones |
| **JSON**  | ✅ Sí               | ❌ Poca    | 🐢 Lento            | APIs, datos semi-estructurados    |
| **Parquet**| ❌ No              | ✅ Alta    | ⚡ Muy rápido        | Data Lakes, producción            |

> 💡 En producción, **Parquet** es el estándar. CSV y JSON son formatos de entrada/salida.

---

## Setup inicial

```python
from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DoubleType

spark = SparkSession.builder.appName("LecturaEscritura").getOrCreate()

# Datos de prueba
data = [
    ("Ana",   32, "Ingeniería",  75000.0),
    ("Luis",  28, "Marketing",   55000.0),
    ("Carla", 35, "Ingeniería",  90000.0),
    ("Pedro", 41, "Ventas",      60000.0),
]
schema = ["nombre", "edad", "departamento", "salario"]
df = spark.createDataFrame(data, schema)
```

---

## Reto 1 — Escribir y Leer CSV

### Escritura

<details>
<summary>✅ Código de referencia (ábrelo solo después de escribir el tuyo)</summary>

```python
df.write \
    .mode("overwrite") \
    .option("header", "true") \
    .option("sep", ",") \
    .csv("./output/empleados_csv")
```

</details>

### Lectura

<details>
<summary>✅ Código de referencia (ábrelo solo después de escribir el tuyo)</summary>

```python
df_csv = spark.read \
    .option("header", "true") \
    .option("inferSchema", "true") \
    .option("sep", ",") \
    .csv("./output/empleados_csv")

df_csv.printSchema()
df_csv.show()
```

</details>

> ⚠️ Con `inferSchema=True`, Spark lee el archivo dos veces (una para inferir, otra para leer). En producción, siempre define el esquema explícitamente.

### Con esquema explícito

<details>
<summary>✅ Código de referencia (ábrelo solo después de escribir el tuyo)</summary>

```python
schema_csv = StructType([
    StructField("nombre",       StringType(),  True),
    StructField("edad",         IntegerType(), True),
    StructField("departamento", StringType(),  True),
    StructField("salario",      DoubleType(),  True),
])

df_schema = spark.read \
    .schema(schema_csv) \
    .option("header", "true") \
    .csv("./output/empleados_csv")
```

</details>

---

## Reto 2 — Escribir y Leer JSON

### Escritura

<details>
<summary>✅ Código de referencia (ábrelo solo después de escribir el tuyo)</summary>

```python
df.write \
    .mode("overwrite") \
    .json("./output/empleados_json")
```

</details>

### Lectura

<details>
<summary>✅ Código de referencia (ábrelo solo después de escribir el tuyo)</summary>

```python
df_json = spark.read \
    .option("multiLine", "false") \
    .json("./output/empleados_json")

df_json.printSchema()
df_json.show()
```

</details>

> 💡 Por defecto, Spark espera **JSON Lines** (un objeto JSON por línea). Si tu archivo tiene JSON multilínea, usa `.option("multiLine", "true")`.

---

## Reto 3 — Escribir y Leer Parquet

### Escritura

<details>
<summary>✅ Código de referencia (ábrelo solo después de escribir el tuyo)</summary>

```python
df.write \
    .mode("overwrite") \
    .parquet("./output/empleados_parquet")
```

</details>

### Lectura

<details>
<summary>✅ Código de referencia (ábrelo solo después de escribir el tuyo)</summary>

```python
df_parquet = spark.read.parquet("./output/empleados_parquet")
df_parquet.printSchema()
df_parquet.show()
```

</details>

> ✅ Parquet preserva el esquema automáticamente — no necesitas `inferSchema` ni definirlo manualmente.

---

## Reto 4 — Modos de Escritura

Experimenta con los 4 modos al escribir un archivo:

| Modo          | Descripción                                                          |
|---------------|----------------------------------------------------------------------|
| `"overwrite"` | Borra el destino y escribe de nuevo                                  |
| `"append"`    | Añade los datos al destino existente                                 |
| `"ignore"`    | Si el destino existe, no hace nada y no lanza error                  |
| `"error"`     | (Por defecto) Lanza error si el destino ya existe                    |

<details>
<summary>✅ Código de referencia (ábrelo solo después de escribir el tuyo)</summary>

```python
# Prueba cada modo
df.write.mode("overwrite").parquet("./output/test")
df.write.mode("append").parquet("./output/test")
df.write.mode("ignore").parquet("./output/test")
```

</details>

---

## Reto 5 — Particionado al Escribir

Particionar los datos al escribir permite leer solo las particiones necesarias después, lo que acelera enormemente las consultas filtradas.

<details>
<summary>✅ Código de referencia (ábrelo solo después de escribir el tuyo)</summary>

```python
df.write \
    .mode("overwrite") \
    .partitionBy("departamento") \
    .parquet("./output/empleados_particionado")
```

</details>

Tras escribir, observa la estructura de carpetas creada:
```
empleados_particionado/
├── departamento=Ingeniería/
│   └── part-00000-...parquet
├── departamento=Marketing/
│   └── part-00000-...parquet
└── departamento=Ventas/
    └── part-00000-...parquet
```

Lee solo un departamento específico:
<details>
<summary>✅ Código de referencia (ábrelo solo después de escribir el tuyo)</summary>

```python
spark.read.parquet("./output/empleados_particionado/departamento=Ingeniería").show()
```

</details>

---

## Conceptos clave

| Concepto               | Descripción                                                         |
|------------------------|---------------------------------------------------------------------|
| `spark.read`           | API de lectura de datos                                             |
| `df.write`             | API de escritura de datos                                           |
| `.mode("overwrite")`   | Controla qué hace Spark si el destino ya existe                     |
| `inferSchema`          | Spark deduce los tipos; costoso en producción                       |
| `.schema(struct)`      | Especifica el esquema explícitamente para mayor rendimiento         |
| `.partitionBy(col)`    | Divide los archivos de salida en carpetas por columna               |
| `header=true`          | Usa la primera fila del CSV como nombres de columnas                |
| Parquet                | Formato columnar binario, ideal para Data Lakes                     |

---

## 🧠 Reto Extra — El CSV Sucio

> Aquí no hay código de ejemplo. Resuélvelo por tu cuenta y usa las pistas solo si te atoras.

Crea **a mano** (con Python, no con Spark) el archivo `./output/sucio.csv` con este contenido:

```
nombre,edad,departamento,salario
Ana,32,Ingeniería,75000
Luis,veintiocho,Marketing,55000
Carla,35,Ingeniería
Pedro,41,Ventas,60000
```

1. Léelo con el **esquema explícito** del Reto 1 en los tres modos de lectura: `PERMISSIVE`, `DROPMALFORMED` y `FAILFAST`. **Antes de ejecutar, anota tu predicción** de cuántas filas devuelve cada modo y qué valores quedan en `null`. Después compara.
2. En modo `PERMISSIVE`, captura las filas problemáticas en una columna `_corrupt_record` y genera un DataFrame **solo con las filas corruptas**.
3. Escribe el DataFrame limpio particionado por **dos** columnas (`departamento` y una nueva `rango_edad`: `"<30"`, `"30-39"`, `"40+"`) y explora la estructura de carpetas resultante.
4. Lee la carpeta **raíz** (no la subcarpeta) filtrando `departamento = 'Ingeniería'`, ejecuta `.explain()` y busca `PartitionFilters` en el plan. ¿Qué significa?

**Preguntas para pensar:**
- ¿Por qué Spark escribe una **carpeta** con varios archivos `part-*` en lugar de un solo archivo? ¿Qué pasa si haces `.coalesce(1)` antes de escribir 500 GB?
- En el Reto 5 leíste `.../departamento=Ingeniería` directamente. ¿Qué columna **desapareció** del resultado y por qué? ¿Y si lees la raíz con filtro?
- ¿Por qué particionar por una columna como `id_cliente` (con millones de valores únicos) sería un error grave?

<details>
<summary>💡 Pista</summary>

- `.option("mode", "DROPMALFORMED")`, etc. Para `_corrupt_record` tienes que **agregarla al esquema** como `StringType`.
- Spark puede tratar de forma distinta una fila con **tipo inválido** (`"veintiocho"`) y una fila con **columnas faltantes** (Carla). Por eso es importante que verifiques tu predicción.
- Si cacheas el DataFrame antes de filtrar `_corrupt_record`, evitas un error conocido de Spark al consultar solo esa columna.
- Busca "small files problem" y "partition pruning".

</details>
