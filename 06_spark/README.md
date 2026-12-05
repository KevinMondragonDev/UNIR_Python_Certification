# 06 — Spark

⬅️ Vienes de: [05 Ingeniería de datos](../05_ingenieria_de_datos) · ➡️ Sigues con: [07 Retos de integración](../07_retos_de_integracion)

Lo que aprendiste a hacer bien en una máquina, ahora sobre datos que no caben en una. Si lo necesitas antes para tu trabajo o tu maestría, puedes adelantarlo al módulo 05: solo requiere los módulos 01 a 04.

## Paso a paso

| Paso | Carpeta | Qué haces |
|---|---|---|
| 1 | [`01_ruta_sparksql/`](01_ruta_sparksql) | La ruta guiada: diez fases, de RDDs a despliegue en clúster, con ejemplos ejecutables, `ejercicios.py`, `reto.py` y `validar.py` en cada una |
| 2 | [`02_retos_por_tema/`](02_retos_por_tema) | Once retos cortos, uno por API, para resolver desde cero lo que viste en la ruta |
| 3 | [`03_nightbuilds/`](03_nightbuilds/challenge.md) | **NightBuild:** `NightBuilds-lakehouse-spark` |

Empieza por la ruta guiada (su README explica cada fase) y usa los retos por tema como práctica al terminar cada bloque de fases.

Para regenerar los datos de los retos por tema:

```bash
python 02_retos_por_tema/generar_todos_los_datasets.py
python 02_retos_por_tema/10_lectura_escritura/generar_datos.py
```
