# 00 — SQL y PostgreSQL

⬅️ Vienes de: [Retos de Python](../../04_retos_de_python) · ➡️ Sigues con: [Ingesta de datos](../01_ingesta_de_datos)

El lenguaje con el que se pregunta a una base de datos. El resto del módulo lo da por sabido: la ingesta lee de PostgreSQL, los pipelines cargan en él, la API lo consulta y Spark SQL usa la misma sintaxis.

## Paso a paso

Hazlo en este orden. Las tres lecciones usan la base de práctica `banco_python`; la lección 1 explica cómo crearla.

| Lección | Tema | Tiempo |
|---|---|---|
| 01 | [SQL básico: consultar, filtrar y agrupar](01_consultas_basicas.md) | 2 h |
| 02 | [SQL intermedio: JOIN, subconsultas, CTE y ventanas](02_joins_subconsultas_y_ventanas.md) | 2.5 h |
| 03 | [PostgreSQL: tablas, restricciones, transacciones e índices](03_tablas_transacciones_e_indices.md) | 2.5 h |

## Cómo se trabaja

Cada lección se hace en `psql`: escribes la consulta, **predices** el resultado y lo comparas con el «Debes ver». Cada una cierra con un reto de varias preguntas y una lista de comprobación.

Una cifra para toda la sección: el saldo total de la tabla `cuentas` es **838927.50**. Si una consulta tuya no cuadra con ella, un `JOIN` está duplicando o perdiendo filas.

## Cierre de la sección

Esta sección no tiene proyecto propio: lo que aprendes aquí se pone a prueba en [`DevSandbox-ingesta-multifuente`](../01_ingesta_de_datos/05_devsandbox_ingesta_multifuente.md), que extrae de PostgreSQL, y en todos los NightBuilds del módulo.

## Antes de pasar a la siguiente

- [ ] Hiciste el «tu turno» y el reto de cada lección, no solo ejecutaste los ejemplos.
- [ ] Dejaste la base como estaba (lección 3, paso 7).
- [ ] Anotaste la fecha en el calendario de [`REPASO.md`](../../REPASO.md) para repasar esta sección.
