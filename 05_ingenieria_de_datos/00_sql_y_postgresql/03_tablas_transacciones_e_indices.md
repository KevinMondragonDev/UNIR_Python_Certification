# 🏗️ PostgreSQL: tablas, restricciones, transacciones e índices

> **Objetivo:** crear tablas que rechazan datos incorrectos, modificar datos sin dejar nada a medias y saber cuándo un índice acelera una consulta.
> **Tiempo:** 2.5 h · **Antes de empezar:** [lecciones 1](01_consultas_basicas.md) y [2](02_joins_subconsultas_y_ventanas.md) de esta sección

**Cómo usar esta lección:** en `psql`, con la base `banco_python`. Escribe cada sentencia, **predice** qué pasará (incluidos los errores) y compara. Esta lección modifica datos: al final hay un paso para dejar la base como estaba.

**Calentamiento (sin mirar apuntes):**
1. ¿Qué es una clave foránea y para qué sirvió en los `JOIN`?
2. `GROUP BY` frente a una función de ventana: ¿qué conserva cada uno?
3. ¿Cuál es la cifra de control (el saldo total) de la tabla `cuentas`?

---

## Paso 1 — Esquemas y `CREATE TABLE` con restricciones

**Concepto:** un **esquema** es una carpeta de tablas dentro de la base (`public` es el de por defecto). Una tabla se crea declarando sus columnas, sus tipos y sus **restricciones**: reglas que la propia base hace cumplir, sin depender de que cada programa se acuerde de validar.

```sql
CREATE SCHEMA practica;

CREATE TABLE practica.movimientos (
    id         INT PRIMARY KEY,
    cuenta_id  INT NOT NULL REFERENCES cuentas(id),
    fecha      DATE NOT NULL,
    monto      NUMERIC(12,2) NOT NULL CHECK (monto <> 0),
    concepto   TEXT
);
```

**Debes ver** `CREATE SCHEMA` y `CREATE TABLE`.

| Restricción | Qué garantiza |
|---|---|
| `PRIMARY KEY` | El valor identifica la fila: es único y no puede faltar |
| `NOT NULL` | La columna siempre tiene valor |
| `REFERENCES cuentas(id)` | Clave foránea: la cuenta tiene que existir |
| `CHECK (condición)` | Una regla propia: aquí, que el monto no sea cero |
| `UNIQUE` | No se repite, sin ser la clave primaria |

Los tipos más usados: `INT`, `NUMERIC(12,2)` (dinero: 12 dígitos, 2 decimales, sin errores de redondeo), `TEXT` o `VARCHAR(n)`, `DATE`, `TIMESTAMP` y `BOOLEAN`.

---

## Paso 2 — `INSERT`, y la base diciendo que no

```sql
INSERT INTO practica.movimientos (id, cuenta_id, fecha, monto, concepto) VALUES
 (1, 1, '2026-07-01', -250.00, 'supermercado'),
 (2, 1, '2026-07-02', 1500.00, 'depósito'),
 (3, 2, '2026-07-02', -80.50, 'café');
```

**Debes ver** `INSERT 0 3`. Ahora tres inserciones incorrectas, una por cada restricción:

```sql
INSERT INTO practica.movimientos VALUES (4, 999, '2026-07-03', -10, 'cuenta inexistente');
INSERT INTO practica.movimientos VALUES (4, 1, '2026-07-03', 0, 'monto cero');
INSERT INTO practica.movimientos VALUES (1, 1, '2026-07-03', -10, 'id repetido');
```

**Debes ver:**

```
ERROR:  insert or update on table "movimientos" violates foreign key constraint "movimientos_cuenta_id_fkey"
DETAIL:  Key (cuenta_id)=(999) is not present in table "cuentas".
ERROR:  new row for relation "movimientos" violates check constraint "movimientos_monto_check"
DETAIL:  Failing row contains (4, 1, 2026-07-03, 0.00, monto cero).
ERROR:  duplicate key value violates unique constraint "movimientos_pkey"
DETAIL:  Key (id)=(1) already exists.
```

Lee los tres mensajes: cada uno nombra la restricción violada y el valor culpable. Ninguna de las tres filas entró. Un dato malo rechazado al entrar es un problema que no hay que limpiar después.

---

## Paso 3 — `UPDATE` y `DELETE`

**Concepto:** los dos llevan `WHERE`. **Sin `WHERE` afectan a toda la tabla.** `RETURNING` devuelve las filas afectadas, para ver lo que acabas de hacer.

```sql
UPDATE practica.movimientos SET concepto = 'cafetería' WHERE id = 3 RETURNING id, concepto;
DELETE FROM practica.movimientos WHERE id = 2 RETURNING id, monto;
```

```
 id | concepto
----+-----------
  3 | cafetería
(1 row)

UPDATE 1
 id |  monto
----+---------
  2 | 1500.00
(1 row)

DELETE 1
```

Costumbre que evita desastres: escribe primero un `SELECT` con ese `WHERE`, mira qué filas devuelve y solo entonces cámbialo por `UPDATE` o `DELETE`.

---

## Paso 4 — Transacciones: todo o nada

**Concepto:** una transferencia son dos cambios: restar de una cuenta y sumar a otra. Si el programa se cae entre los dos, el dinero desaparece. Una **transacción** agrupa varias sentencias: o se aplican **todas** (`COMMIT`) o **ninguna** (`ROLLBACK`).

```sql
SELECT id, saldo FROM cuentas WHERE id IN (1, 2) ORDER BY id;

BEGIN;
UPDATE cuentas SET saldo = saldo - 1000 WHERE id = 1;
UPDATE cuentas SET saldo = saldo + 1000 WHERE id = 2;
SELECT id, saldo FROM cuentas WHERE id IN (1, 2) ORDER BY id;
ROLLBACK;

SELECT id, saldo FROM cuentas WHERE id IN (1, 2) ORDER BY id;
```

**Debes ver** tres veces la tabla: antes, dentro de la transacción y después del `ROLLBACK`.

```
 id |   saldo
----+-----------
  1 |  67144.46
  2 | 109001.68

 id |   saldo
----+-----------
  1 |  66144.46
  2 | 110001.68

 id |   saldo
----+-----------
  1 |  67144.46
  2 | 109001.68
```

Dentro de la transacción los saldos cambiaron; tras el `ROLLBACK` volvieron a su valor. Ahora de verdad:

```sql
BEGIN;
UPDATE cuentas SET saldo = saldo - 1000 WHERE id = 1;
UPDATE cuentas SET saldo = saldo + 1000 WHERE id = 2;
COMMIT;

SELECT SUM(saldo) FROM cuentas;
```

```
    sum
-----------
 838927.50
```

La cifra de control no cambió: el dinero se movió, no se creó ni se perdió. Mientras una transacción está abierta, las demás conexiones siguen viendo los datos de antes.

👉 **Tu turno 4:** abre una transacción, ejecuta el primer `UPDATE` y después una sentencia con un error (por ejemplo, una tabla que no existe). Intenta seguir con otra sentencia. ¿Qué responde PostgreSQL y qué debes hacer?

---

## Paso 5 — UPSERT: insertar o actualizar

**Concepto:** al recargar datos, una fila puede existir ya. `ON CONFLICT` dice qué hacer en ese caso. `EXCLUDED` es la fila que intentabas insertar. Es la base de una carga **idempotente**: ejecutarla dos veces deja lo mismo que una.

```sql
INSERT INTO practica.movimientos VALUES (3, 2, '2026-07-02', -95.00, 'café corregido')
ON CONFLICT (id) DO UPDATE SET monto = EXCLUDED.monto, concepto = EXCLUDED.concepto;

INSERT INTO practica.movimientos VALUES (3, 2, '2026-07-02', -95.00, 'café corregido')
ON CONFLICT (id) DO UPDATE SET monto = EXCLUDED.monto, concepto = EXCLUDED.concepto;

SELECT id, monto, concepto FROM practica.movimientos ORDER BY id;
```

```
 id |  monto  |    concepto
----+---------+----------------
  1 | -250.00 | supermercado
  3 |  -95.00 | café corregido
(2 rows)
```

La sentencia se ejecutó dos veces y sigue habiendo una sola fila con `id` 3, ya corregida.

---

## Paso 6 — Índices y `EXPLAIN`

**Concepto:** para encontrar una fila sin índice, PostgreSQL lee **toda** la tabla (`Seq Scan`). Un **índice** es una estructura ordenada aparte, como el índice de un libro, que lleva directo a la fila (`Index Scan`). `EXPLAIN` muestra el plan que la base va a seguir, sin ejecutar la consulta.

Una tabla grande para notarlo:

```sql
CREATE TABLE practica.muchos AS
SELECT n AS id, (n % 15) + 1 AS cuenta_id, (n % 1000)::numeric AS monto
FROM generate_series(1, 200000) AS n;

ANALYZE practica.muchos;

EXPLAIN (COSTS OFF) SELECT * FROM practica.muchos WHERE id = 150000;
```

```
       QUERY PLAN
-------------------------
 Seq Scan on muchos
   Filter: (id = 150000)
```

(En algunas máquinas aparecerá `Parallel Seq Scan`: es la misma lectura completa, repartida entre varios procesos.)

```sql
CREATE INDEX idx_muchos_id ON practica.muchos (id);

EXPLAIN (COSTS OFF) SELECT * FROM practica.muchos WHERE id = 150000;
```

```
                QUERY PLAN
------------------------------------------
 Index Scan using idx_muchos_id on muchos
   Index Cond: (id = 150000)
```

El índice solo sirve a las consultas que filtran por **su** columna:

```sql
EXPLAIN (COSTS OFF) SELECT * FROM practica.muchos WHERE cuenta_id = 3;
```

```
        QUERY PLAN
---------------------------
 Seq Scan on muchos
   Filter: (cuenta_id = 3)
```

| Un índice… | |
|---|---|
| Acelera | Búsquedas, `JOIN` y ordenaciones por esa columna |
| Cuesta | Espacio en disco, y cada `INSERT` o `UPDATE` tiene que actualizarlo |
| Conviene | En columnas por las que filtras o unes a menudo y que tienen muchos valores distintos |
| No conviene | En tablas pequeñas, o en columnas con pocos valores distintos |

`PRIMARY KEY` y `UNIQUE` crean su índice automáticamente. `ANALYZE` actualiza las estadísticas con las que PostgreSQL elige el plan; `EXPLAIN ANALYZE` además ejecuta la consulta y muestra los tiempos reales.

👉 **Tu turno 6:** ejecuta `EXPLAIN ANALYZE` de la búsqueda por `id` con y sin índice (`DROP INDEX practica.idx_muchos_id;` lo borra) y compara el tiempo de ejecución.

---

## Paso 7 — Dejar la base como estaba

Las lecciones siguientes esperan los datos originales. Borra lo creado y recarga:

```sql
DROP SCHEMA practica CASCADE;
\q
```

```bash
psql -U postgres -d banco_python -f 05_ingenieria_de_datos/datos/banco.sql
```

(Con Docker: `docker exec -i pg_banco psql -U postgres -d banco_python < 05_ingenieria_de_datos/datos/banco.sql`.)

---

## Reto de la lección

Sin mirar los pasos: en un esquema `reto`, crea una tabla `transferencias` (`id`, `cuenta_origen`, `cuenta_destino`, `monto`, `fecha`) con estas reglas: las dos cuentas deben existir, el monto debe ser positivo y el origen debe ser distinto del destino. Después, en **una sola transacción**, registra una transferencia de 500 de la cuenta 4 a la 5 y actualiza los dos saldos.

**Comprueba:**

- [ ] Una transferencia con monto negativo, con una cuenta inexistente o de una cuenta a sí misma es rechazada, y sabes qué restricción la rechaza.
- [ ] Tras la transacción, `SUM(saldo)` de `cuentas` sigue siendo 838927.50.
- [ ] Si repites la transacción con un `ROLLBACK` al final, no queda ni la fila ni el cambio de saldos.
- [ ] Dejas la base como estaba (paso 7).

## Lo que debes poder explicar

- [ ] Qué garantiza cada restricción: `PRIMARY KEY`, `NOT NULL`, `REFERENCES`, `CHECK`.
- [ ] Por qué el dinero se guarda en `NUMERIC` y no en un tipo con decimales aproximados.
- [ ] Qué problema resuelve una transacción, con el ejemplo de la transferencia.
- [ ] Qué hace `ON CONFLICT ... DO UPDATE` y por qué hace idempotente una carga.
- [ ] Cuándo un índice ayuda, cuánto cuesta y cómo compruebas que se está usando.
