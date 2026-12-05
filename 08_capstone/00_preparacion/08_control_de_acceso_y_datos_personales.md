# 🛡️ Control de acceso y datos personales en PostgreSQL

> **Objetivo:** que la base de datos, y no la buena voluntad de quien consulta, decida quién ve qué: roles, permisos por columna, enmascaramiento, filtrado por filas, detección de datos personales en texto libre y una regla de retención.
> **Tiempo:** 2.5 h · **Antes de empezar:** SQL y PostgreSQL (`05_ingenieria_de_datos/00_sql_y_postgresql`), expresiones regulares (`03_python_para_datos`, bloque 3, lección 01) y Docker ([lección de Docker y Compose](../../05_ingenieria_de_datos/03_ingenieria_de_software/02_paquetes_y_pruebas/05_docker_y_compose.md))
> **La necesitan:** reto 6 del capstone y la parte de seguridad del reto 3

**Cómo usar esta lección:** levanta una base de práctica y abre una sesión como administrador. Escribe cada sentencia y predice el resultado antes de ejecutarla.

```bash
docker run -d --name pg_gob -e POSTGRES_PASSWORD=admin -p 5436:5432 postgres:17-alpine
docker exec -it pg_gob psql -U postgres
```

**Calentamiento (sin mirar apuntes):**
1. ¿Qué significan `\d`, `+` y `^` en una expresión regular?
2. ¿Qué diferencia hay entre una tabla y una vista?
3. ¿Por qué una contraseña de base de datos no va en el código?

---

## Paso 1 — Roles: por defecto, nadie ve nada

**Concepto:** un **rol** es una identidad en la base de datos (una persona, un equipo o un programa). Un rol nuevo **no tiene ningún permiso**: todo acceso se concede de forma explícita. Es el principio de **mínimo privilegio**: cada quien ve solo lo que necesita para su trabajo.

```sql
CREATE TABLE clientes (cliente_id int PRIMARY KEY, nombre text, correo text, ingreso numeric, sucursal text, ultima_actividad date);
INSERT INTO clientes VALUES
 (1, 'Ana Ruiz',   'ana.ruiz@correo.mx', 42000, 'norte', '2026-09-01'),
 (2, 'Luis Paz',   'luis.paz@correo.mx', 18000, 'sur',   '2021-03-15'),
 (3, 'Sofía Lara', 'sofia@correo.mx',    65000, 'norte', '2026-08-20');

CREATE ROLE analista LOGIN PASSWORD 'analista';
CREATE ROLE soporte_norte LOGIN PASSWORD 'soporte';

SET ROLE analista;
SELECT * FROM clientes;
RESET ROLE;
```

**Debes ver:**

```
ERROR:  permission denied for table clientes
```

`SET ROLE` te deja actuar como otro rol sin cerrar la sesión; `RESET ROLE` te devuelve al administrador. Es la forma de **probar** un permiso, que es lo que te pedirán en la defensa.

Son datos sintéticos. Clasifica las columnas antes de seguir: `nombre` y `correo` identifican a la persona; `ingreso` es un dato personal delicado; `sucursal` y `ultima_actividad`, por sí solas, no identifican a nadie.

---

## Paso 2 — Permisos por columna

**Concepto:** `GRANT SELECT` admite una lista de columnas. El analista puede contar clientes por sucursal sin ver quiénes son.

```sql
GRANT SELECT (cliente_id, sucursal, ultima_actividad) ON clientes TO analista;

SET ROLE analista;
SELECT cliente_id, sucursal FROM clientes ORDER BY 1;
SELECT nombre FROM clientes;
RESET ROLE;
```

**Debes ver:**

```
 cliente_id | sucursal
------------+----------
          1 | norte
          2 | sur
          3 | norte
(3 rows)

ERROR:  permission denied for table clientes
```

La primera consulta funciona y la segunda no. Tampoco funciona ya `SELECT *`, porque incluye columnas sin permiso.

---

## Paso 3 — Enmascarar con una vista

**Concepto:** a veces el analista necesita **algo** del dato, no el dato entero: saber el dominio del correo, o en qué rango está el ingreso. Una **vista** expone una versión transformada, y el permiso se da sobre la vista, no sobre la tabla.

```sql
CREATE VIEW clientes_enmascarados AS
SELECT cliente_id,
       left(nombre, 1) || '***' AS nombre,
       regexp_replace(correo, '^[^@]+', '***') AS correo,
       CASE WHEN ingreso < 20000 THEN 'bajo' WHEN ingreso < 50000 THEN 'medio' ELSE 'alto' END AS rango_ingreso,
       sucursal
FROM clientes;

GRANT SELECT ON clientes_enmascarados TO analista;

SET ROLE analista;
SELECT * FROM clientes_enmascarados ORDER BY 1;
RESET ROLE;
```

**Debes ver:**

```
 cliente_id | nombre |    correo     | rango_ingreso | sucursal
------------+--------+---------------+---------------+----------
          1 | A***   | ***@correo.mx | medio         | norte
          2 | L***   | ***@correo.mx | bajo          | sur
          3 | S***   | ***@correo.mx | alto          | norte
(3 rows)
```

Tres técnicas que no son lo mismo:

| Técnica | Qué hace | ¿Se puede volver al dato original? |
|---|---|---|
| **Enmascarar** | Oculta parte del valor al mostrarlo (`A***`) | Sí, el dato sigue en la tabla |
| **Seudonimizar** | Sustituye el identificador por otro (un código) y guarda aparte la correspondencia | Sí, con la tabla de correspondencia |
| **Anonimizar** | Elimina o generaliza hasta que no se pueda identificar a nadie (`rango_ingreso`) | No |

👉 **Tu turno 3:** con solo tres clientes, `rango_ingreso` + `sucursal` identifican a Luis sin decir su nombre. ¿Por qué? Ese es el riesgo de **combinar** columnas que por separado parecen inocuas.

---

## Paso 4 — Seguridad por filas

**Concepto:** los permisos anteriores deciden **qué columnas**. Una **política de seguridad por filas** decide **qué filas** ve cada rol. La regla vive en la tabla: se aplica aunque la consulta no lleve `WHERE`.

```sql
GRANT SELECT ON clientes TO soporte_norte;
ALTER TABLE clientes ENABLE ROW LEVEL SECURITY;
CREATE POLICY solo_su_sucursal ON clientes FOR SELECT TO soporte_norte USING (sucursal = 'norte');

SET ROLE soporte_norte;
SELECT cliente_id, nombre, sucursal FROM clientes ORDER BY 1;
RESET ROLE;
```

**Debes ver:**

```
 cliente_id |   nombre   | sucursal
------------+------------+----------
          1 | Ana Ruiz   | norte
          3 | Sofía Lara | norte
(2 rows)
```

El equipo de soporte del norte necesita los nombres para atender, así que los ve; pero solo los de su sucursal. Luis, de la sucursal sur, no aparece.

> Al activar la seguridad por filas, un rol sin ninguna política que le aplique no ve **ninguna** fila. El dueño de la tabla y los superusuarios se la saltan: por eso las pruebas se hacen con `SET ROLE`.

---

## Paso 5 — Retención: no guardar para siempre

**Concepto:** un dato personal se conserva mientras hace falta para la finalidad con la que se recogió. La regla de retención se escribe como una consulta que encuentra lo que ya debería haberse borrado o anonimizado.

```sql
SELECT cliente_id, ultima_actividad
FROM clientes
WHERE ultima_actividad < DATE '2026-10-13' - INTERVAL '5 years';
```

**Debes ver:**

```
 cliente_id | ultima_actividad
------------+------------------
          2 | 2021-03-15
(1 row)
```

En tu reto usarás `CURRENT_DATE` en lugar de una fecha fija, y el plazo saldrá de la finalidad de cada dato, no de un número elegido al azar. Esta consulta es además una **comprobación automática**: si devuelve filas, hay un incumplimiento.

---

## Paso 6 — Demostrar quién puede qué

**Concepto:** en una auditoría no basta con decir «el analista no ve los nombres». Se demuestra con una consulta al propio catálogo de la base.

```sql
SELECT grantee, privilege_type, column_name
FROM information_schema.column_privileges
WHERE table_name = 'clientes' AND grantee = 'analista'
ORDER BY column_name;
```

**Debes ver:**

```
 grantee  | privilege_type |   column_name
----------+----------------+------------------
 analista | SELECT         | cliente_id
 analista | SELECT         | sucursal
 analista | SELECT         | ultima_actividad
(3 rows)
```

---

## Paso 7 — Datos personales escondidos en texto libre

**Concepto:** los controles anteriores protegen columnas conocidas. Pero un agente de soporte puede escribir un correo o un teléfono dentro de una nota, y ahí ningún permiso lo detecta. Se buscan con expresiones regulares. Este paso es Python: sal de `psql` con `\q`.

```python
import re

CORREO = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
TELEFONO = re.compile(r"\b\d{10}\b")

notas = [
    "El cliente pide factura.",
    "Escribir a ana.ruiz@correo.mx o llamar al 5512345678.",
    "Reclamo por cargo doble.",
]

for numero, nota in enumerate(notas, start=1):
    hallazgos = CORREO.findall(nota) + TELEFONO.findall(nota)
    limpia = TELEFONO.sub("[TELÉFONO]", CORREO.sub("[CORREO]", nota))
    print(numero, len(hallazgos), limpia)
```

**Salida esperada:**

```
1 0 El cliente pide factura.
2 2 Escribir a [CORREO] o llamar al [TELÉFONO].
3 0 Reclamo por cargo doble.
```

Fíjate en que el programa imprime **cuántos** hallazgos hay y la nota ya limpia, nunca el dato encontrado: un detector de datos personales que los escribe en su propio log crea el problema que busca.

Una expresión regular detecta **formatos** (un correo, diez dígitos seguidos). No detecta un nombre propio ni una dirección escrita con palabras: ese es su límite, y debes documentarlo.

Al terminar: `docker rm -f pg_gob`.

---

## Reto de la lección

Sin mirar los pasos: añade un rol `marketing` que solo pueda ver a los clientes que dieron su consentimiento. Añade a la tabla una columna `acepta_marketing boolean`, pon valores distintos a cada cliente y decide con qué mecanismo (columnas, vista o política por filas) lo resuelves.

**Comprueba:**

- [ ] Con `SET ROLE marketing`, un `SELECT` sin `WHERE` devuelve solo a quienes aceptaron.
- [ ] `marketing` no puede leer `ingreso` de ninguna forma.
- [ ] Lo demuestras con una consulta al catálogo, no con una afirmación.
- [ ] Explicas en una frase por qué elegiste ese mecanismo y no otro.

## Lo que debes poder explicar

- [ ] Qué es el mínimo privilegio y cómo se ve en un rol recién creado.
- [ ] Cuándo usas permisos por columna, cuándo una vista y cuándo una política por filas.
- [ ] La diferencia entre enmascarar, seudonimizar y anonimizar.
- [ ] Por qué dos columnas inocuas pueden identificar a una persona al combinarse.
- [ ] Qué no puede detectar una expresión regular.
