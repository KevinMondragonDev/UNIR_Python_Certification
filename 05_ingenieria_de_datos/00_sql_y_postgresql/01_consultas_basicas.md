# 🐘 SQL básico: consultar, filtrar y agrupar

> **Objetivo:** tener PostgreSQL funcionando con la base de práctica y saber preguntarle a una tabla: elegir columnas, filtrar filas, ordenar y resumir por grupos.
> **Tiempo:** 2 h · **Antes de empezar:** módulos 01 a 04. De pandas te servirá recordar `df[df["col"] > x]` y `groupby` (`03_python_para_datos/02_analisis_datos/03_pandas.py`)

**Cómo usar esta lección:** se hace en `psql`, la terminal de PostgreSQL. Escribe cada consulta, **predice** el resultado y compara. Toda sentencia termina en punto y coma.

**Calentamiento (sin mirar apuntes):**
1. En pandas, ¿cómo filtras las filas de un DataFrame por una condición?
2. ¿Qué hace `df.groupby("pais")["salario"].mean()`?
3. ¿Qué diferencia hay entre una lista de diccionarios y una tabla?

---

## Paso 0 — PostgreSQL y la base de práctica

Elige **una** de las dos formas. Las dos dejan una base `banco_python` con las tablas `clientes` y `cuentas`.

**Si ya tienes PostgreSQL instalado** (desde la raíz de este repositorio):

```bash
createdb -U postgres banco_python
psql -U postgres -d banco_python -f 05_ingenieria_de_datos/datos/banco.sql
psql -U postgres -d banco_python
```

**Si no lo tienes, con Docker** (necesitas Docker Desktop abierto; Docker se explica a fondo en la sección 03, aquí basta con copiar los comandos):

```bash
docker run -d --name pg_banco -e POSTGRES_PASSWORD=practica -e POSTGRES_DB=banco_python -p 5432:5432 postgres:17-alpine
docker exec -i pg_banco psql -U postgres -d banco_python < 05_ingenieria_de_datos/datos/banco.sql
docker exec -it pg_banco psql -U postgres -d banco_python
```

Dentro de `psql`:

| Comando | Qué hace |
|---|---|
| `\dt` | Lista las tablas |
| `\d clientes` | Describe las columnas de una tabla |
| `\q` | Sale |

```sql
\dt
```

**Debes ver** las tablas `clientes` y `cuentas`. Si no aparecen, la carga falló: repítela antes de seguir.

---

## Paso 1 — `SELECT`: elegir columnas

**Concepto:** una **tabla** tiene columnas con nombre y tipo, y filas. `SELECT` dice qué columnas quieres; `FROM`, de qué tabla. `LIMIT` corta el resultado y `ORDER BY` lo ordena: sin `ORDER BY`, **el orden de las filas no está garantizado**.

```sql
SELECT nombre, ciudad, segmento
FROM clientes
ORDER BY id
LIMIT 3;
```

**Debes ver:**

```
    nombre    | ciudad | segmento
--------------+--------+----------
 Ana López    |        | basico
 Bruno Díaz   | CDMX   | premium
 Carla Méndez |        | basico
(3 rows)
```

`SELECT *` trae todas las columnas. Sirve para explorar; en un programa se escriben las columnas, para que un cambio en la tabla no rompa tu código en silencio.

```sql
SELECT id, tipo, saldo FROM cuentas ORDER BY saldo DESC LIMIT 3;
```

```
 id |  tipo   |   saldo
----+---------+-----------
  8 | ahorro  | 139216.34
  5 | credito | 137026.71
  2 | debito  | 109001.68
(3 rows)
```

`DESC` ordena de mayor a menor.

---

## Paso 2 — `WHERE`: filtrar filas

**Concepto:** `WHERE` deja pasar solo las filas que cumplen la condición. El texto va entre **comillas simples**. Las condiciones se combinan con `AND` y `OR`.

```sql
SELECT nombre, ciudad FROM clientes WHERE ciudad = 'CDMX' ORDER BY nombre;
```

```
   nombre    | ciudad
-------------+--------
 Bruno Díaz  | CDMX
 Héctor Vega | CDMX
 Luis Peña   | CDMX
(3 rows)
```

```sql
SELECT id, tipo, saldo FROM cuentas WHERE tipo = 'ahorro' AND saldo > 90000 ORDER BY saldo DESC;
```

```
 id |  tipo  |   saldo
----+--------+-----------
  8 | ahorro | 139216.34
  4 | ahorro |  93116.38
 11 | ahorro |  92086.32
(3 rows)
```

👉 **Tu turno 2:** lista las cuentas con saldo negativo, de la más endeudada a la menos. ¿Cuántas son? (Deben ser 4.)

---

## Paso 3 — `NULL`: el valor que falta

**Concepto:** `NULL` significa «no se sabe». No es un cero ni un texto vacío, y **no es igual a nada, ni siquiera a otro `NULL`**. Por eso se pregunta con `IS NULL`, nunca con `=`.

```sql
SELECT COUNT(*) FROM clientes WHERE ciudad = NULL;
SELECT COUNT(*) FROM clientes WHERE ciudad IS NULL;
```

```
 count
-------
     0
(1 row)

 count
-------
     4
(1 row)
```

La primera consulta no da error: devuelve 0 y te deja creer que no hay clientes sin ciudad. Es el fallo más silencioso de SQL.

`COALESCE(valor, alternativa)` sustituye el `NULL` al mostrarlo:

```sql
SELECT nombre, COALESCE(ciudad, 'sin ciudad') AS ciudad FROM clientes ORDER BY id LIMIT 3;
```

```
    nombre    |   ciudad
--------------+------------
 Ana López    | sin ciudad
 Bruno Díaz   | CDMX
 Carla Méndez | sin ciudad
(3 rows)
```

`AS` le pone nombre a una columna del resultado.

---

## Paso 4 — Funciones de agregación

**Concepto:** una función de agregación convierte muchas filas en **un solo valor**.

```sql
SELECT COUNT(*) AS filas, COUNT(ciudad) AS con_ciudad, COUNT(DISTINCT ciudad) AS ciudades FROM clientes;
```

```
 filas | con_ciudad | ciudades
-------+------------+----------
    12 |          8 |        4
(1 row)
```

Tres formas de contar que dan tres números distintos: `COUNT(*)` cuenta filas; `COUNT(columna)` cuenta las que **no** son `NULL`; `COUNT(DISTINCT columna)` cuenta valores diferentes.

```sql
SELECT SUM(saldo) AS total, ROUND(AVG(saldo), 2) AS promedio, MIN(saldo) AS minimo, MAX(saldo) AS maximo FROM cuentas;
```

```
   total   | promedio |  minimo   |  maximo
-----------+----------+-----------+-----------
 838927.50 | 55928.50 | -19130.90 | 139216.34
(1 row)
```

Apunta el total, `838927.50`: es la **cifra de control** de las tres lecciones de esta sección.

---

## Paso 5 — `GROUP BY`: un resumen por grupo

**Concepto:** `GROUP BY` forma un grupo por cada valor distinto de una columna y aplica la agregación **a cada grupo**. Es el `groupby` de pandas. Regla: toda columna del `SELECT` que no esté dentro de una agregación debe estar en el `GROUP BY`.

```sql
SELECT tipo, COUNT(*) AS cuentas, SUM(saldo) AS total
FROM cuentas
GROUP BY tipo
ORDER BY tipo;
```

```
  tipo   | cuentas |   total
---------+---------+-----------
 ahorro  |       5 | 337623.15
 credito |       3 | 207440.86
 debito  |       7 | 293863.49
(3 rows)
```

Comprueba: 5 + 3 + 7 = 15 cuentas, y los tres totales suman 838927.50.

👉 **Tu turno 5:** cuenta los clientes por segmento. (Deben salir 8, 3 y 1.)

---

## Paso 6 — `HAVING`: filtrar grupos

**Concepto:** `WHERE` filtra **filas**, antes de agrupar. `HAVING` filtra **grupos**, después de agrupar. Por eso `HAVING` puede usar agregaciones y `WHERE` no.

```sql
SELECT tipo, SUM(saldo) AS total
FROM cuentas
GROUP BY tipo
HAVING SUM(saldo) > 250000
ORDER BY total DESC;
```

```
  tipo  |   total
--------+-----------
 ahorro | 337623.15
 debito | 293863.49
(2 rows)
```

Los dos juntos:

```sql
SELECT tipo, COUNT(*) AS cuentas
FROM cuentas
WHERE saldo > 0
GROUP BY tipo
HAVING COUNT(*) >= 3
ORDER BY tipo;
```

```
  tipo   | cuentas
---------+---------
 ahorro  |       4
 credito |       3
 debito  |       4
(3 rows)
```

Primero se descartan las cuentas con saldo negativo, después se agrupa, después se descartan los grupos pequeños.

### El orden en que se escribe y el orden en que se ejecuta

| Se escribe | Se ejecuta |
|---|---|
| `SELECT` | 5.º |
| `FROM` | 1.º |
| `WHERE` | 2.º |
| `GROUP BY` | 3.º |
| `HAVING` | 4.º |
| `ORDER BY` | 6.º |
| `LIMIT` | 7.º |

Esto explica por qué un alias definido en el `SELECT` no se puede usar en el `WHERE` (todavía no existe) y sí en el `ORDER BY`.

---

## Reto de la lección

Sin mirar los pasos, responde con una consulta cada pregunta:

1. ¿Cuántos clientes hay en cada ciudad, contando aparte a los que no tienen ciudad? De más a menos.
2. ¿Cuál es el saldo promedio de las cuentas de débito con saldo positivo?
3. ¿Qué clientes se dieron de alta en 2022? Nombre y fecha, del más antiguo al más reciente.
4. ¿Qué tipos de cuenta tienen un saldo mínimo negativo?

**Comprueba:**

- [ ] En la 1, la suma de los grupos es 12 y el grupo sin ciudad tiene 4.
- [ ] En la 2 usas `WHERE` y no `HAVING`, y sabes explicar por qué.
- [ ] En la 4 salen exactamente dos tipos: `ahorro` y `debito`.
- [ ] Ninguna consulta usa `SELECT *`.

## Lo que debes poder explicar

- [ ] Por qué `ciudad = NULL` no devuelve lo que esperas.
- [ ] La diferencia entre `COUNT(*)`, `COUNT(columna)` y `COUNT(DISTINCT columna)`.
- [ ] `WHERE` frente a `HAVING`.
- [ ] Por qué sin `ORDER BY` no puedes fiarte del orden.
- [ ] A qué equivale `GROUP BY` en pandas.
