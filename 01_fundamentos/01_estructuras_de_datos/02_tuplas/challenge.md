# 📍 Reto 2 — Tuplas: Coordenadas GPS (Estáticas)

> **Objetivo:** Comprender la inmutabilidad de las tuplas, el acceso por índice anidado y cómo "cambiar" una tupla creando una nueva.

---

## Antes de empezar

**Necesitas saber** (lo viste en el [Reto 1 — Listas](../01_listas/challenge.md)):

- Acceder a un elemento por índice: `lista[i]`.
- Contar elementos con `len()`.
- Que una lista es **mutable**: `lista[i] = valor` funciona.

**No necesitas** bucles, condicionales ni funciones. Todavía no los hemos visto y este reto no los usa.

**Calentamiento** (por escrito y sin mirar apuntes):

1. ¿Qué índice tiene el primer elemento de una lista? ¿Y el último?
2. ¿Qué devuelve `.pop()` además de quitar el elemento?
3. Si haces `lista.insert(0, "x")`, ¿qué les pasa a los índices de los demás?

---

## 1. Explicación

Para cada ejemplo: **predice** qué imprime, ejecútalo y compara.

### 1.1 Crear una tupla

Una tupla se escribe con **paréntesis** y agrupa valores que van juntos y no deberían cambiar.

```python
rojo = (255, 0, 0)
print(rojo)
print(len(rojo))
```

```
(255, 0, 0)
3
```

> ⚠️ Una tupla de **un solo elemento** necesita una coma: `(255,)`. Sin la coma, `(255)` es solo el número `255` entre paréntesis.

### 1.2 Acceder por índice y anidar

Se accede igual que en una lista. Si una tupla contiene otras tuplas, usas dos índices: el primero elige la tupla interna y el segundo el valor dentro de ella.

```python
paleta = (
    (255, 0, 0),  # rojo
    (0, 255, 0),  # verde
    (0, 0, 255),  # azul
)

print(paleta[1])     # la segunda tupla completa
print(paleta[1][0])  # el primer valor de la segunda tupla
```

```
(0, 255, 0)
0
```

### 1.3 Inmutabilidad

Esta es la diferencia con las listas: una tupla **no se puede modificar** después de crearla.

```python
rojo = (255, 0, 0)
rojo[0] = 200
```

```
TypeError: 'tuple' object does not support item assignment
```

El mensaje dice que una tupla no soporta **asignación por índice**. Con una lista esa misma línea sí funciona. Por eso se usan tuplas para datos que no deben cambiar por accidente.

### 1.4 Desempaquetado

Puedes repartir los valores de una tupla en varias variables en una sola línea. Debe haber tantas variables como valores.

```python
rojo = (255, 0, 0)
r, g, b = rojo

print("Rojo:", r)
print("Verde:", g)
print("Azul:", b)
```

```
Rojo: 255
Verde: 0
Azul: 0
```

### 1.5 "Cambiar" una tupla: crear una nueva

Como no puedes modificarla, construyes una tupla **nueva** a partir de pedazos de la original. Necesitas dos herramientas:

**Slicing** — tomar un pedazo con `[inicio:fin]` (el `fin` no se incluye):

```python
paleta = ((255, 0, 0), (0, 255, 0), (0, 0, 255))

print(paleta[:1])  # desde el inicio hasta antes del índice 1
print(paleta[2:])  # desde el índice 2 hasta el final
```

```
((255, 0, 0),)
((0, 0, 255),)
```

**Concatenación** — unir tuplas con `+`:

```python
print((1, 2) + (3,))
```

```
(1, 2, 3)
```

**Juntando las dos:** reemplazar el verde (índice 1) por un verde más oscuro.

```python
paleta = ((255, 0, 0), (0, 255, 0), (0, 0, 255))

paleta_nueva = paleta[:1] + ((0, 128, 0),) + paleta[2:]

print(paleta)
print(paleta_nueva)
```

```
((255, 0, 0), (0, 255, 0), (0, 0, 255))
((255, 0, 0), (0, 128, 0), (0, 0, 255))
```

Fíjate en `((0, 128, 0),)`: es una tupla de un elemento (por eso la coma) cuyo único elemento es el color. La `paleta` original sigue intacta.

---

## 2. Práctica guiada

Completa los huecos (`___`) y compara con la salida esperada. Todo lo que necesitas está en la explicación.

```python
fecha = (2026, 10, 13)  # año, mes, día

# a) Imprime el mes
print(fecha[___])

# b) Desempaqueta la fecha en tres variables
anio, mes, dia = ___
print("Día:", dia)

feriados = (
    (2026, 1, 1),
    (2026, 9, 16),
    (2026, 12, 25),
)

# c) Imprime el día del tercer feriado
print(feriados[___][___])

# d) El segundo feriado estaba mal: debe ser (2026, 9, 15).
#    Crea feriados_corregidos sin modificar feriados.
feriados_corregidos = feriados[:___] + (___,) + feriados[___:]
print(feriados_corregidos[1])
```

```
10
Día: 13
25
(2026, 9, 15)
```

<details>
<summary>✅ Respuestas</summary>

- a) `fecha[1]`
- b) `anio, mes, dia = fecha`
- c) `feriados[2][2]`
- d) `feriados[:1] + ((2026, 9, 15),) + feriados[2:]`

</details>

---

## 3. Reto — Coordenadas GPS

Ahora tú solo, sin código de ejemplo. Son los mismos conceptos en un caso distinto. Escribe tu solución en `solucion.py`.

Datos que vas a usar:

| Ciudad | Latitud | Longitud |
|---|---|---|
| CDMX | 19.4326 | -99.1332 |
| Mérida | 20.9674 | -89.5926 |
| Monterrey | 25.6866 | -100.3161 |
| Oaxaca | 17.0732 | -96.7266 |

1. Crea una tupla `punto_gps` con la latitud y la longitud de CDMX.
2. **Desempaqueta** `punto_gps` en dos variables e imprime cada una con su etiqueta.
3. Crea una tupla `ruta` con las coordenadas de CDMX, Mérida y Monterrey, en ese orden (tres tuplas dentro de ella).
4. Imprime la **latitud** de la **segunda** coordenada de la ruta.
5. Imprime cuántas paradas tiene la ruta.
6. Intenta cambiar la longitud de la primera coordenada de `ruta` a `-99.9999`. Ejecuta, lee el error y escribe en un comentario, **con tus palabras**, por qué ocurre. Después comenta esa línea para que el programa pueda continuar.
7. Te avisan que la longitud de Mérida está mal; la correcta es `-89.6500`. Crea `ruta_corregida` **sin modificar** `ruta`. Imprime `ruta` y `ruta_corregida`.
8. Agrega Oaxaca **al final** creando `ruta_extendida` a partir de `ruta_corregida`. Imprime cuántas paradas tiene.

## Resultado esperado

```
Latitud: 19.4326
Longitud: -99.1332
20.9674
3
((19.4326, -99.1332), (20.9674, -89.5926), (25.6866, -100.3161))
((19.4326, -99.1332), (20.9674, -89.65), (25.6866, -100.3161))
4
```

> Python imprime `-89.6500` como `-89.65`; es el mismo número.

## Rúbrica

| Criterio | Puntos |
|---|---|
| Pasos 1 y 3: `punto_gps` y `ruta` bien construidas | 2 |
| Paso 2: desempaquetado | 1 |
| Pasos 4 y 5: índice anidado y `len()` | 2 |
| Paso 6: explicación del error con tus palabras | 2 |
| Paso 7: `ruta_corregida` creada a partir de `ruta`, y `ruta` sigue igual | 2 |
| Paso 8: `ruta_extendida` con cuatro paradas | 1 |
| **Total** | **10** |

En los pasos 7 y 8 se califica que construyas la tupla nueva **a partir de la anterior** (slicing y concatenación). Reescribirla completa a mano no cuenta.

## Conceptos clave

| Concepto | Sintaxis | Descripción |
|---|---|---|
| Crear | `(a, b)` / `(a,)` | Agrupa valores; con un solo elemento lleva coma |
| Indexación | `tupla[i]` | Accede al elemento en la posición `i` |
| Anidación | `tupla[i][j]` | Accede a un elemento dentro de una tupla interna |
| Inmutabilidad | `tupla[i] = x` → `TypeError` | Una tupla no puede modificarse tras ser creada |
| Desempaquetado | `a, b = tupla` | Reparte los valores en variables |
| Slicing | `tupla[inicio:fin]` | Devuelve un pedazo como tupla nueva |
| Concatenación | `tupla1 + tupla2` | Une dos tuplas en una nueva |

---

## 🧠 Reto extra (opcional) — ¿De verdad inmutable?

> No resta puntos si no lo haces. Incluye **un concepto que no explicamos**: te toca investigarlo.

Antes de ejecutar, escribe en un comentario qué crees que va a pasar:

```python
t = (1, [2, 3])
t[1].append(4)
print(t)
```

1. Ejecútalo. ¿Acertaste?
2. Investiga qué significa que una variable guarde una **referencia** a un objeto.
3. Explica con tus palabras: si las tuplas son inmutables, ¿por qué se pudo agregar el `4`?

📚 Dónde investigar: [Tuplas y secuencias — tutorial oficial de Python](https://docs.python.org/es/3/tutorial/datastructures.html#tuples-and-sequences)

<details>
<summary>💡 Pista</summary>

La tupla no guarda la lista "adentro", guarda una **referencia** a ella. Lo que no puede cambiar es a qué objeto apunta cada posición de la tupla. ¿Cambió eso al hacer `append`?

</details>

> ➡️ Cuando conozcas `for` e `if`, vuelve a las tuplas con «El Navegador», en la [práctica mezclada](../../02_control_de_flujo/06_practica_mezclada/challenge.md).
