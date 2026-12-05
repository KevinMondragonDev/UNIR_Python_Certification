# ⭐ Modelado dimensional

> **Objetivo:** diseñar un modelo en estrella (hechos y dimensiones), cargarlo sin perder datos y conservar la historia de una dimensión que cambia.
> **Tiempo:** 2 h · **Antes de empezar:** SQL con `JOIN`, `GROUP BY` y funciones de ventana (`05_ingenieria_de_datos/00_sql_y_postgresql`) y SCD tipo 1 y 2 (`05_ingenieria_de_datos/05_patrones_de_diseno`, lección 3)
> **La necesitan:** retos 1, 2 y 3 del capstone

**Cómo usar esta lección:** todo el SQL se ejecuta con `sqlite3`, que viene con Python, para que no dependas de un servidor. Crea un archivo `modelado.py` y ve añadiendo cada paso al final. El SQL es estándar: funciona igual en PostgreSQL. Predice la salida de cada paso antes de ejecutarlo.

**Calentamiento (sin mirar apuntes):**
1. ¿Qué diferencia hay entre `WHERE` y `HAVING`?
2. SCD tipo 1 frente a tipo 2: ¿qué pregunta de negocio solo responde el tipo 2?
3. ¿Qué hace `SUM(x) OVER (PARTITION BY a ORDER BY b)`?

---

## Paso 1 — El punto de partida: una tabla operativa

**Concepto:** los sistemas que registran operaciones guardan todo junto, tal como ocurre. Sirve para registrar, pero cada analista acaba calculando los indicadores a su manera.

```python
import sqlite3

con = sqlite3.connect(":memory:")


def mostrar(sql):
    for fila in con.execute(sql):
        print(fila)


con.executescript("""
CREATE TABLE raw_ventas (venta_id INTEGER, fecha TEXT, cliente TEXT, producto TEXT, categoria TEXT, cantidad INTEGER, precio REAL);
INSERT INTO raw_ventas VALUES
 (1, '2025-03-10', 'ana',  'café',    'bebidas', 2,  95.0),
 (2, '2025-03-10', 'luis', 'pan',     'comida',  1,  40.0),
 (3, '2025-11-02', 'ana',  'té',      'bebidas', 1,  60.0),
 (4, '2026-02-15', 'ana',  'café',    'bebidas', 3,  95.0),
 (5, '2026-02-20', 'luis', 'galleta', 'comida',  4,  25.0);
""")

mostrar("SELECT COUNT(*), SUM(cantidad * precio) FROM raw_ventas")
```

**Salida esperada:**

```
(5, 675.0)
```

Apunta esos dos números: son tus **cifras de control**. El modelo que construyas tiene que dar los mismos.

---

## Paso 2 — Hechos y dimensiones

**Concepto:**

- Una **tabla de hechos** guarda lo que **ocurrió** y se puede sumar: ventas, movimientos, viajes. Es larga y estrecha.
- Una **dimensión** guarda el **contexto** por el que quieres agrupar o filtrar: producto, fecha, cliente. Es corta y ancha.
- La **granularidad** es qué representa exactamente **una fila** de la tabla de hechos. Se escribe antes de crear nada. Aquí: *una fila = una venta de un producto a un cliente en un día*.
- Cada dimensión tiene una **clave sustituta** (`producto_key`): un número propio del warehouse, que no depende del sistema de origen.

Dibujado, los hechos quedan en el centro y las dimensiones alrededor: por eso se llama **estrella**.

```python
con.executescript("""
CREATE TABLE dim_producto (producto_key INTEGER PRIMARY KEY, producto TEXT, categoria TEXT);
INSERT INTO dim_producto (producto, categoria)
SELECT DISTINCT producto, categoria FROM raw_ventas ORDER BY producto;

CREATE TABLE dim_fecha (fecha_key TEXT PRIMARY KEY, anio INTEGER, mes INTEGER);
INSERT INTO dim_fecha
SELECT DISTINCT fecha, CAST(strftime('%Y', fecha) AS INTEGER), CAST(strftime('%m', fecha) AS INTEGER) FROM raw_ventas;

CREATE TABLE fact_ventas (venta_id INTEGER PRIMARY KEY, fecha_key TEXT, producto_key INTEGER, cliente TEXT, cantidad INTEGER, importe REAL);
INSERT INTO fact_ventas
SELECT v.venta_id, v.fecha, p.producto_key, v.cliente, v.cantidad, v.cantidad * v.precio
FROM raw_ventas v JOIN dim_producto p ON p.producto = v.producto;
""")

mostrar("SELECT * FROM dim_producto")
mostrar("SELECT * FROM fact_ventas")
```

**Salida esperada:**

```
(1, 'café', 'bebidas')
(2, 'galleta', 'comida')
(3, 'pan', 'comida')
(4, 'té', 'bebidas')
(1, '2025-03-10', 1, 'ana', 2, 190.0)
(2, '2025-03-10', 3, 'luis', 1, 40.0)
(3, '2025-11-02', 4, 'ana', 1, 60.0)
(4, '2026-02-15', 1, 'ana', 3, 285.0)
(5, '2026-02-20', 2, 'luis', 4, 100.0)
```

La categoría ya no está en los hechos: vive **una sola vez** en `dim_producto`. Si mañana «café» cambia de categoría, se corrige en un sitio.

👉 **Tu turno 2:** `strftime` es de SQLite. Busca cómo se extrae el año de una fecha en PostgreSQL (`EXTRACT`) y escribe la versión equivalente de `dim_fecha`.

---

## Paso 3 — Consultar la estrella y comprobar que no se perdió nada

```python
mostrar("""
SELECT f.anio, p.categoria, SUM(h.importe) AS total
FROM fact_ventas h
JOIN dim_fecha f ON f.fecha_key = h.fecha_key
JOIN dim_producto p ON p.producto_key = h.producto_key
GROUP BY f.anio, p.categoria
ORDER BY f.anio, p.categoria
""")

mostrar("SELECT (SELECT SUM(importe) FROM fact_ventas) = (SELECT SUM(cantidad * precio) FROM raw_ventas)")
```

**Salida esperada:**

```
(2025, 'bebidas', 250.0)
(2025, 'comida', 40.0)
(2026, 'bebidas', 285.0)
(2026, 'comida', 100.0)
(1,)
```

El `(1,)` final es la cifra de control: el total del modelo coincide con el del origen. Toda consulta analítica tiene la misma forma: hechos en el centro, un `JOIN` por cada dimensión que necesites y un `GROUP BY`.

👉 **Tu turno 3:** si un `JOIN` duplicara filas, el total crecería sin avisar. Añade a `dim_producto` una segunda fila para «café» y repite la comprobación. ¿Qué número cambia? Bórrala después.

---

## Paso 4 — Una dimensión que cambia: SCD tipo 2

**Concepto:** Ana era cliente «básico» en 2025 y pasó a «premium» el 1 de enero de 2026. Si sobrescribes su nivel (tipo 1), sus compras de 2025 pasan a contarse como premium y los informes del año pasado **cambian solos**. El tipo 2 guarda **una fila por cada versión**, con el periodo en que estuvo vigente.

```python
con.executescript("""
CREATE TABLE dim_cliente (cliente_key INTEGER PRIMARY KEY, cliente TEXT, nivel TEXT, vigente_desde TEXT, vigente_hasta TEXT, es_actual INTEGER);
INSERT INTO dim_cliente (cliente, nivel, vigente_desde, vigente_hasta, es_actual) VALUES
 ('ana',  'básico',  '2025-01-01', '2025-12-31', 0),
 ('ana',  'premium', '2026-01-01', '9999-12-31', 1),
 ('luis', 'básico',  '2025-01-01', '9999-12-31', 1);
""")

print("Con el nivel de hoy:")
mostrar("""
SELECT c.nivel, SUM(h.importe)
FROM fact_ventas h
JOIN dim_cliente c ON c.cliente = h.cliente AND c.es_actual = 1
GROUP BY c.nivel ORDER BY c.nivel
""")

print("Con el nivel que tenía en la fecha de la venta:")
mostrar("""
SELECT c.nivel, SUM(h.importe)
FROM fact_ventas h
JOIN dim_cliente c ON c.cliente = h.cliente
                  AND h.fecha_key BETWEEN c.vigente_desde AND c.vigente_hasta
GROUP BY c.nivel ORDER BY c.nivel
""")
```

**Salida esperada:**

```
Con el nivel de hoy:
('básico', 140.0)
('premium', 535.0)
Con el nivel que tenía en la fecha de la venta:
('básico', 390.0)
('premium', 285.0)
```

Las dos consultas suman 675, pero reparten distinto. La segunda es la correcta para «ventas por nivel»: los 250 que Ana gastó en 2025 se suman a «básico», que es lo que era.

En un warehouse real el `JOIN` por fechas se hace **una vez**, al cargar los hechos: se guarda en la fila del hecho el `cliente_key` de la versión vigente ese día, y las consultas vuelven a ser un `JOIN` simple por clave.

👉 **Tu turno 4:** Luis pasa a «premium» el 2026-03-01. Escribe las dos sentencias que hacen falta (cerrar la versión actual y abrir la nueva) y comprueba que el total por nivel no cambia.

---

## Paso 5 — Un indicador con función de ventana

```python
mostrar("""
SELECT cliente, fecha_key, importe,
       SUM(importe) OVER (PARTITION BY cliente ORDER BY fecha_key) AS acumulado
FROM fact_ventas
ORDER BY cliente, fecha_key
""")
```

**Salida esperada:**

```
('ana', '2025-03-10', 190.0, 190.0)
('ana', '2025-11-02', 60.0, 250.0)
('ana', '2026-02-15', 285.0, 535.0)
('luis', '2025-03-10', 40.0, 40.0)
('luis', '2026-02-20', 100.0, 140.0)
```

---

## Estrella o copo de nieve

| | Estrella | Copo de nieve |
|---|---|---|
| Dimensiones | Una tabla por dimensión, con todo dentro | Dimensiones partidas en subtablas (`producto` → `categoria`) |
| Consultas | Menos `JOIN`, más simples | Más `JOIN` |
| Cuándo | Por defecto | Cuando una subdimensión es grande o la comparten varias dimensiones |

## Reto de la lección

Sin mirar los pasos: añade al modelo una tabla `raw_devoluciones (venta_id, fecha, cantidad)` con dos devoluciones inventadas por ti. Decide si las devoluciones van en la misma tabla de hechos o en otra, **escribe la granularidad** de tu decisión en un comentario y calcula las ventas netas por categoría y año.

**Comprueba:**

- [ ] Ventas brutas − devoluciones = ventas netas, y lo demuestras con una consulta.
- [ ] La granularidad está escrita en una frase.
- [ ] Ningún `JOIN` duplica filas: el total bruto sigue siendo 675.

## Lo que debes poder explicar

- [ ] Hecho frente a dimensión, con un ejemplo de cada uno.
- [ ] Qué es la granularidad y por qué se decide primero.
- [ ] Para qué sirve una clave sustituta.
- [ ] Qué se rompe si una dimensión que cambia se sobrescribe.
- [ ] Qué son las cifras de control y dónde las pusiste.
