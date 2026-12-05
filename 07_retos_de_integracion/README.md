# 07 — Retos de integración

⬅️ Vienes de: [06 Spark](../06_spark) · ➡️ Sigues con: [08 Capstone](../08_capstone)

Seis retos que ya no caben en un solo tema: mezclan Python, la nube y Spark, y el último llega con requisitos ambiguos a propósito. Son el puente entre los módulos y el capstone.

## Qué sabrás hacer

- Combinar almacenamiento en la nube, procesamiento distribuido y buenas prácticas en un mismo pipeline.
- Trabajar con un requisito incompleto: preguntar, suponer con criterio y documentar.

## Antes de empezar

Necesitas [`05_ingenieria_de_datos/07_nube_con_floci`](../05_ingenieria_de_datos/07_nube_con_floci) (S3 en local) y [`06_spark`](../06_spark). Con Floci puedes ejecutar los retos de S3 de verdad, sin cuenta de AWS.

## Paso a paso

| Reto | Tema | Necesita |
|---|---|---|
| 15 | [Procesador de archivos en S3](reto_15_s3_file_processor.py) | S3 (Floci) |
| 16 | [Validador de datos en S3](reto_16_s3_data_validator.py) | S3 (Floci) |
| 17 | [ETL con PySpark](reto_17_etl_pyspark.py) | PySpark |
| 18 | [Optimización de Spark](reto_18_optimizacion_spark.py) | PySpark |
| 19 | [Pipeline completo](reto_19_pipeline_completo.py) | S3 + PySpark |
| 20 | [Código de producción](reto_20_codigo_produccion.py) | S3 + PySpark |

### Cierre · NightBuild

[`NightBuilds-ingesta-s3`](nightbuilds_ingesta_s3.md): el reto 20 convertido en un proyecto real y ejecutable.

## Antes de pasar al siguiente módulo

- [ ] Resolviste cada reto sin mirar una solución.
- [ ] Tu NightBuild pasa la lista de cierre de [`NIGHTBUILDS.md`](../NIGHTBUILDS.md).
- [ ] Respondes sin mirar el banco de este módulo en [`REPASO.md`](../REPASO.md).
