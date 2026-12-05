# 🔗 SQL intermedio: JOIN, subconsultas, CTE y ventanas

> **Objetivo:** responder preguntas que necesitan más de una tabla o más de un paso: unir tablas, usar el resultado de una consulta dentro de otra y calcular por grupos sin perder el detalle.
> **Tiempo:** 2.5 h · **Antes de empezar:** [lección 1 de esta sección](01_consultas_basicas.md) y `merge` de pandas (`03_python_para_datos/02_analisis_datos/04_pandas_avanzado.py`)

**Cómo usar esta lección:** en `psql`, con la base `banco_python` de la lección 1. Escribe cada consulta, **predice** el resultado y compara.

**Calentamiento (sin mirar apuntes):**
1. ¿Qué diferencia hay entre `WHERE` y `HAVING`?
2. ¿Por qué `ciudad = NULL` no encuentra a los clientes sin ciudad?
3. En pandas, ¿qué diferencia hay entre un `merge` con `how="inner"` y con `how="left"`?

---

## Paso 1 — `JOIN`: unir dos tablas

**Concepto:** `cuentas.cliente_id` guarda el `id` del cliente dueño de cada cuenta. Esa columna es una **clave foránea**: apunta a otra tabla. `JOIN ... ON` empareja cada fila de una tabla con las de la otra que cumplen la condición. Los **alias** (`k`, `c`) evitan repetir el nombre de la tabla y aclaran de dónde sale cada columna.

```sql
SELECT c.nombre, k.tipo, k.saldo
FROM cuentas k
JOIN clientes c ON c.id = k.cliente_id
ORDER BY k.saldo DESC
LIMIT 3;
```

**Debes ver:**

```
    nombre    |  tipo   |   saldo
--------------+---------+-----------
 Héctor Vega  | ahorro  | 139216.34
 Elena Torres | credito | 137026.71
 Bruno Díaz   | debito  | 109001.68
(3 rows)
```

Un `JOIN` se combina con todo lo de la lección 1:

```sql
SELECT c.nombre, COUNT(*) AS cuentas, SUM(k.saldo) AS total
FROM clientes c
JOIN cuentas k ON k.cliente_id = c.id
GROUP BY c.id, c.nombre
ORDER BY total DESC
LIMIT 3;
```

```
    nombre    | cuentas |   total
--------------+---------+-----------
 Bruno Díaz   |       2 | 207060.87
 Héctor Vega  |       1 | 139216.34
 Elena Torres |       1 | 137026.71
(3 rows)
```

Se agrupa por `c.id` además de por el nombre: dos clientes distintos podrían llamarse igual.

👉 **Tu turno 1:** saldo total por ciudad (los clientes sin ciudad, agrupados como `sin ciudad`). La suma de todos los grupos debe ser 838927.50.

---

## Paso 2 — `LEFT JOIN`: conservar lo que no tiene pareja

**Concepto:** el `JOIN` normal (`INNER JOIN`) **descarta** las filas sin pareja. `LEFT JOIN` conserva todas las de la tabla de la izquierda y rellena con `NULL` las columnas de la derecha cuando no hay coincidencia. Es la forma de encontrar **lo que falta**.

¿Qué clientes no tienen cuenta de ahorro?

```sql
SELECT c.nombre, k.id AS cuenta_ahorro
FROM clientes c
LEFT JOIN cuentas k ON k.cliente_id = c.id AND k.tipo = 'ahorro'
ORDER BY c.id
LIMIT 4;
```

```
    nombre    | cuenta_ahorro
--------------+---------------
 Ana López    |            13
 Bruno Díaz   |
 Carla Méndez |
 Diego Ruiz   |             4
(4 rows)
```

Bruno y Carla aparecen con la cuenta vacía: no tienen ninguna de ahorro. Para quedarte solo con ellos, filtra por ese `NULL`:

```sql
SELECT COUNT(*) AS sin_ahorro
FROM clientes c
LEFT JOIN cuentas k ON k.cliente_id = c.id AND k.tipo = 'ahorro'
WHERE k.id IS NULL;
```

```
 sin_ahorro
------------
          7
(1 row)
```

Comprueba: 12 clientes, 5 con cuenta de ahorro, 7 sin ella.

La condición `k.tipo = 'ahorro'` va en el `ON`, no en el `WHERE`. Si la movieras al `WHERE`, eliminaría justo las filas con `NULL` que buscas, y el `LEFT JOIN` se comportaría como un `JOIN` normal.

👉 **Tu turno 2:** muévela al `WHERE` (sin el `IS NULL`) y cuenta las filas. ¿Qué cambió?

---

## Paso 3 — Subconsultas

**Concepto:** una consulta entre paréntesis se puede usar como un valor dentro de otra.

¿Cuántas cuentas tienen un saldo mayor que el promedio?

```sql
SELECT COUNT(*) FROM cuentas WHERE saldo > (SELECT AVG(saldo) FROM cuentas);
```

```
 count
-------
     8
(1 row)
```

Primero se calcula el promedio (55928.50) y después se compara cada fila con él. No se puede escribir `WHERE saldo > AVG(saldo)`: `WHERE` trabaja fila a fila y no ve agregaciones.

---

## Paso 4 — CTE: ponerle nombre a un paso

**Concepto:** una **CTE** (`WITH nombre AS (...)`) es una subconsulta con nombre, escrita antes de la consulta principal. No hace nada que una subconsulta no pueda, pero deja la consulta en pasos que se leen de arriba abajo.

¿Cuál es el saldo medio **por cliente** en cada segmento? Son dos pasos: primero el total de cada cliente, después la media por segmento.

```sql
WITH saldo_por_cliente AS (
    SELECT c.id, c.segmento, SUM(k.saldo) AS total
    FROM clientes c
    JOIN cuentas k ON k.cliente_id = c.id
    GROUP BY c.id, c.segmento
)
SELECT segmento, COUNT(*) AS clientes, ROUND(AVG(total), 2) AS saldo_medio
FROM saldo_por_cliente
GROUP BY segmento
ORDER BY segmento;
```

```
 segmento | clientes | saldo_medio
----------+----------+-------------
 basico   |        8 |    64483.88
 plus     |        3 |    38665.19
 premium  |        1 |   207060.87
(3 rows)
```

Sin el primer paso, `AVG(saldo)` daría la media por **cuenta**, que es otra pregunta. Decidir la granularidad de cada paso es la mitad del trabajo.

---

## Paso 5 — Funciones de ventana: calcular sin agrupar

**Concepto:** `GROUP BY` reduce cada grupo a **una fila**. Una **función de ventana** calcula sobre un grupo pero **conserva todas las filas**. `OVER (...)` define la ventana: `PARTITION BY` es el grupo y `ORDER BY`, el orden dentro de él.

```sql
SELECT tipo, id, saldo,
       ROW_NUMBER() OVER (PARTITION BY tipo ORDER BY saldo DESC) AS puesto
FROM cuentas
ORDER BY tipo, puesto
LIMIT 5;
```

```
  tipo  | id |   saldo   | puesto
--------+----+-----------+--------
 ahorro |  8 | 139216.34 |      1
 ahorro |  4 |  93116.38 |      2
 ahorro | 11 |  92086.32 |      3
 ahorro | 13 |  17293.98 |      4
 ahorro | 12 |  -4089.87 |      5
(5 rows)
```

La numeración vuelve a empezar en cada tipo. Con una CTE encima, sale «la cuenta con más saldo de cada tipo», una pregunta que `GROUP BY` solo no puede responder porque pierde el `id`:

```sql
WITH ordenadas AS (
    SELECT tipo, id, saldo,
           ROW_NUMBER() OVER (PARTITION BY tipo ORDER BY saldo DESC) AS puesto
    FROM cuentas
)
SELECT tipo, id, saldo FROM ordenadas WHERE puesto = 1 ORDER BY tipo;
```

```
  tipo   | id |   saldo
---------+----+-----------
 ahorro  |  8 | 139216.34
 credito |  5 | 137026.71
 debito  |  2 | 109001.68
(3 rows)
```

Con `SUM` y un `ORDER BY` en la ventana se obtiene un **acumulado**:

```sql
SELECT id, saldo, SUM(saldo) OVER (ORDER BY id) AS acumulado
FROM cuentas
ORDER BY id
LIMIT 3;
```

```
 id |   saldo   | acumulado
----+-----------+-----------
  1 |  67144.46 |  67144.46
  2 | 109001.68 | 176146.14
  3 |  -8085.75 | 168060.39
(3 rows)
```

👉 **Tu turno 5:** añade a cada cuenta una columna con el saldo promedio de su tipo (`AVG(saldo) OVER (PARTITION BY tipo)`) y otra con la diferencia respecto a ese promedio.

---

## Reto de la lección

Sin mirar los pasos:

1. Para cada cliente, su nombre, cuántas cuentas tiene y su saldo total, de mayor a menor saldo.
2. Los clientes cuyo saldo total supera el saldo total medio por cliente. Usa una CTE.
3. Dentro de cada segmento, el cliente con mayor saldo total.
4. Los clientes que **no** tienen ninguna cuenta de crédito.

**Comprueba:**

- [ ] En la 1 salen 12 filas y la columna de saldo suma 838927.50.
- [ ] En la 3 salen tres filas, una por segmento, y la de `premium` es Bruno Díaz.
- [ ] En la 4 la condición del tipo está en el `ON`, y explicas por qué.
- [ ] Cada consulta de más de un paso usa CTE con nombres que dicen qué contiene.

## Lo que debes poder explicar

- [ ] `JOIN` frente a `LEFT JOIN`, y cuándo necesitas el segundo.
- [ ] Qué cambia si un filtro va en el `ON` o en el `WHERE` de un `LEFT JOIN`.
- [ ] Por qué no puedes escribir `WHERE saldo > AVG(saldo)`.
- [ ] Qué gana una consulta con CTE frente a subconsultas anidadas.
- [ ] `GROUP BY` frente a una función de ventana.
