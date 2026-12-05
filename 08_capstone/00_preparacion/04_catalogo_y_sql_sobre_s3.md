# 🗂️ Catálogo de datos y SQL sobre S3 (Glue y Athena)

> **Objetivo:** que cualquiera consulte con SQL los Parquet de un data lake sin saber dónde están los archivos: registrar una tabla en un catálogo y consultarla, leyendo solo las particiones necesarias.
> **Tiempo:** 2 h · **Antes de empezar:** Floci y S3 (`05_ingenieria_de_datos/07_nube_con_floci`, lección 2), Parquet particionado (`05_ingenieria_de_datos/01_ingesta_de_datos/04_parquet`, lección 7)
> **La necesitan:** retos 1 y 6 del capstone

**Cómo usar esta lección:** arranca Floci (`cd 05_ingenieria_de_datos/07_nube_con_floci && docker compose up -d`). Crea un archivo `lake.py` **fuera de este repositorio** y ve añadiendo cada paso al final. Necesita `pip install boto3 pandas pyarrow`. Comprobado con Floci 2.1.

**Calentamiento (sin mirar apuntes):**
1. ¿Qué es lo único que cambia en tu código entre Floci y AWS real?
2. ¿Por qué no se particiona por una columna con miles de valores distintos?
3. ¿Qué es el «predicate pushdown»?

---

## Paso 1 — Los archivos: Parquet particionado en S3

**Concepto:** el almacenamiento (S3) solo guarda archivos. La ruta `anio=2025/` es una convención: el valor de la partición va **en el nombre de la carpeta**, no dentro del archivo.

```python
import io
import os
import time

import boto3
import pandas as pd

ENDPOINT = os.environ.get("AWS_ENDPOINT_URL", "http://localhost:4566")


def cliente(servicio):
    return boto3.client(servicio, endpoint_url=ENDPOINT, region_name="us-east-1",
                        aws_access_key_id="test", aws_secret_access_key="test")


s3, glue, athena = cliente("s3"), cliente("glue"), cliente("athena")
BUCKET = "tienda-lake"

existentes = [b["Name"] for b in s3.list_buckets()["Buckets"]]
if BUCKET not in existentes:
    s3.create_bucket(Bucket=BUCKET)

ventas = pd.DataFrame({
    "venta_id": [1, 2, 3, 4, 5],
    "categoria": ["bebidas", "comida", "bebidas", "bebidas", "comida"],
    "importe": [190.0, 40.0, 60.0, 285.0, 100.0],
    "anio": [2025, 2025, 2025, 2026, 2026],
})
for anio, grupo in ventas.groupby("anio"):
    memoria = io.BytesIO()
    grupo.drop(columns="anio").to_parquet(memoria, index=False)
    s3.put_object(Bucket=BUCKET, Key=f"negocio/ventas/anio={anio}/datos.parquet", Body=memoria.getvalue())

for objeto in s3.list_objects_v2(Bucket=BUCKET, Prefix="negocio/")["Contents"]:
    print(objeto["Key"])
```

**Salida esperada:**

```
negocio/ventas/anio=2025/datos.parquet
negocio/ventas/anio=2026/datos.parquet
```

Fíjate en el `if BUCKET not in existentes`: el script se puede ejecutar dos veces sin fallar. Todo lo que crea infraestructura debe escribirse así.

---

## Paso 2 — El catálogo: describir la tabla

**Concepto:** un **catálogo** (Glue) guarda los **metadatos**: qué tablas existen, qué columnas y tipos tienen, dónde están sus archivos y por qué columna se particionan. No guarda ni mueve datos. Es lo que convierte «una carpeta con archivos» en «una tabla que se puede consultar».

```python
bases = [b["Name"] for b in glue.get_databases()["DatabaseList"]]
if "tienda" not in bases:
    glue.create_database(DatabaseInput={"Name": "tienda"})

tablas = [t["Name"] for t in glue.get_tables(DatabaseName="tienda")["TableList"]]
if "ventas" not in tablas:
    glue.create_table(DatabaseName="tienda", TableInput={
        "Name": "ventas",
        "TableType": "EXTERNAL_TABLE",
        "Parameters": {"classification": "parquet"},
        "PartitionKeys": [{"Name": "anio", "Type": "int"}],
        "StorageDescriptor": {
            "Location": f"s3://{BUCKET}/negocio/ventas/",
            "Columns": [
                {"Name": "venta_id", "Type": "bigint", "Comment": "Identificador de la venta"},
                {"Name": "categoria", "Type": "string", "Comment": "Categoría del producto"},
                {"Name": "importe", "Type": "double", "Comment": "Importe en MXN"},
            ],
            "InputFormat": "org.apache.hadoop.hive.ql.io.parquet.MapredParquetInputFormat",
            "OutputFormat": "org.apache.hadoop.hive.ql.io.parquet.MapredParquetOutputFormat",
            "SerdeInfo": {"SerializationLibrary": "org.apache.hadoop.hive.ql.io.parquet.serde.ParquetHiveSerDe"},
        },
    })

tabla = glue.get_table(DatabaseName="tienda", Name="ventas")["Table"]
print(tabla["StorageDescriptor"]["Location"])
for columna in tabla["StorageDescriptor"]["Columns"]:
    print(columna["Name"], columna["Type"], "-", columna["Comment"])
```

**Salida esperada:**

```
s3://tienda-lake/negocio/ventas/
venta_id bigint - Identificador de la venta
categoria string - Categoría del producto
importe double - Importe en MXN
```

| Campo | Qué dice |
|---|---|
| `Location` | La carpeta de S3 donde están los archivos |
| `Columns` | Columnas que están **dentro** de los archivos |
| `PartitionKeys` | Columnas que están **en la ruta** (`anio=...`). No se repiten en `Columns` |
| `InputFormat`, `OutputFormat`, `SerdeInfo` | Le dicen al motor que el formato es Parquet. Son siempre estas tres líneas |
| `Comment` | La descripción de cada columna: aquí vive la documentación (y, en el reto 6, la clasificación de datos personales) |

👉 **Tu turno 2:** `Parameters` admite cualquier par clave-valor. Añade a la tabla `"responsable": "finanzas"` y recupéralo con `get_table`.

---

## Paso 3 — Consultar con SQL

**Concepto:** Athena es un motor de consultas **sin servidor**: lee la definición del catálogo, va a S3, lee los Parquet y devuelve el resultado. Es **asíncrono**: lanzas la consulta, esperas a que termine y después pides el resultado.

```python
def consultar(sql):
    ejecucion = athena.start_query_execution(
        QueryString=sql,
        QueryExecutionContext={"Database": "tienda"},
        ResultConfiguration={"OutputLocation": f"s3://{BUCKET}/athena/"},
    )["QueryExecutionId"]
    while True:
        estado = athena.get_query_execution(QueryExecutionId=ejecucion)["QueryExecution"]["Status"]
        if estado["State"] in ("SUCCEEDED", "FAILED", "CANCELLED"):
            break
        time.sleep(0.5)
    if estado["State"] != "SUCCEEDED":
        raise RuntimeError(estado.get("StateChangeReason", estado["State"]))
    filas = athena.get_query_results(QueryExecutionId=ejecucion)["ResultSet"]["Rows"]
    return [[celda.get("VarCharValue") for celda in fila["Data"]] for fila in filas]


for fila in consultar("SELECT categoria, SUM(importe) AS total FROM ventas GROUP BY categoria ORDER BY categoria"):
    print(fila)

for fila in consultar("SELECT anio, COUNT(*) AS ventas FROM ventas WHERE anio = 2026 GROUP BY anio"):
    print(fila)
```

**Salida esperada:**

```
['categoria', 'total']
['bebidas', '535.0']
['comida', '140.0']
['anio', 'ventas']
['2026', '2']
```

Tres cosas a notar:

- **La primera fila son los encabezados** y todos los valores llegan como texto: conviértelos antes de operar.
- **`anio` se consulta como una columna más**, aunque no está dentro de los archivos.
- **La segunda consulta solo necesita leer `anio=2026/`.** Filtrar por la columna de partición es lo que evita leer todo el lake. En AWS real, Athena cobra por los datos leídos: esa es la diferencia entre una consulta barata y una cara.

👉 **Tu turno 3:** comprueba la cifra de control: el total de las dos categorías debe ser 675, igual que `ventas["importe"].sum()` en pandas.

---

## Límites del emulador que debes conocer

| En AWS real | En Floci |
|---|---|
| Una partición nueva hay que registrarla (`MSCK REPAIR TABLE` o `ALTER TABLE ADD PARTITION`) | Las particiones se detectan solas; `MSCK REPAIR` no existe |
| `CREATE TABLE ... AS SELECT` escribe una tabla nueva | No funciona: las capas las escribe tu código (pandas, Polars o Spark) y después las registras |
| Athena cobra por datos leídos y muestra cuántos fueron | No hay facturación: demuestra la poda de particiones con el razonamiento y con el número de archivos leídos por tu código |

## Reto de la lección

Sin mirar los pasos: añade una segunda tabla `productos` (sin particiones) con `categoria` y `responsable`, regístrala en el catálogo y escribe una consulta con `JOIN` que dé el total de ventas por responsable.

**Comprueba:**

- [ ] Ejecutar tu script dos veces seguidas no falla.
- [ ] El total por responsable suma 675.
- [ ] Cada columna de las dos tablas tiene su `Comment`.
- [ ] `grep localhost lake.py` solo encuentra la línea del valor por defecto de `ENDPOINT`.

## Lo que debes poder explicar

- [ ] Qué guarda el catálogo y qué no.
- [ ] Qué diferencia hay entre una columna de `Columns` y una de `PartitionKeys`.
- [ ] Por qué una consulta de Athena se lanza y después se espera.
- [ ] Cómo sabes que una consulta leyó una sola partición.
- [ ] Qué diferencia hay entre un data lake con catálogo y una carpeta con archivos.
