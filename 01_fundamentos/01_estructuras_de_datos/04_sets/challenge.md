# 🔵 Reto 4 — Sets: Usuarios Únicos (Filtrado de Duplicados)

> **Objetivo:** Entender cómo los sets eliminan duplicados y comparar colecciones con operaciones de conjuntos.

---

## Antes de empezar

**Necesitas saber** (retos [1 — Listas](../01_listas/challenge.md) y [3 — Diccionarios](../03_diccionarios/challenge.md)): crear listas, `len()` e `in`.

**No necesitas** bucles, condicionales ni funciones. Este reto no los usa.

**Calentamiento** (por escrito y sin mirar apuntes):

1. En un diccionario, ¿`in` busca en las claves o en los valores?
2. ¿Qué diferencia hay entre `d["x"]` y `d.get("x", 0)` cuando `"x"` no existe?
3. ¿Qué pasa si asignas `d["x"] = 1` y la clave `"x"` ya existía?

---

## 1. Explicación

Para cada ejemplo: **predice** qué imprime, ejecútalo y compara.

### 1.1 Crear un set

Un set (conjunto) es una colección **sin duplicados** y **sin orden**. Se escribe entre llaves, o se crea a partir de una lista con `set()`.

```python
votos = ["rojo", "azul", "rojo", "rojo", "verde"]
colores = set(votos)

print(len(votos))
print(len(colores))
```

```
5
3
```

> ⚠️ `{}` vacío crea un **diccionario**. Un set vacío se crea con `set()`.

### 1.2 Sin orden y sin índices

Como no tiene orden, un set no tiene posiciones y al imprimirlo el orden puede cambiar de una ejecución a otra. Para mostrarlo siempre igual usa `sorted()`, que devuelve una **lista ordenada**.

```python
colores = {"rojo", "azul", "verde"}

print(sorted(colores))
print("azul" in colores)
```

```
['azul', 'rojo', 'verde']
True
```

Intentar `colores[0]` da `TypeError`: no hay "primer" elemento.

### 1.3 Agregar y quitar

`.add()` agrega un elemento; si ya existe, no pasa nada y no hay error. `.discard()` lo quita.

```python
colores = {"rojo", "azul"}

colores.add("verde")
colores.add("rojo")      # ya estaba: se ignora
print(len(colores))

colores.discard("azul")
print(sorted(colores))
```

```
3
['rojo', 'verde']
```

### 1.4 Operaciones entre conjuntos

Aquí está la utilidad real de los sets: comparar dos colecciones en una sola línea.

```python
habla_ana = {"español", "inglés", "francés"}
habla_luis = {"español", "alemán"}

print(sorted(habla_ana | habla_luis))   # unión: todos
print(sorted(habla_ana & habla_luis))   # intersección: los que comparten
print(sorted(habla_ana - habla_luis))   # diferencia: los de Ana que Luis no tiene
print(sorted(habla_ana ^ habla_luis))   # diferencia simétrica: los que tiene solo uno
```

```
['alemán', 'español', 'francés', 'inglés']
['español']
['francés', 'inglés']
['alemán', 'francés', 'inglés']
```

| Operador | Nombre | Devuelve |
|---|---|---|
| `a \| b` | Unión | Lo que está en `a`, en `b` o en ambos |
| `a & b` | Intersección | Lo que está en los dos |
| `a - b` | Diferencia | Lo que está en `a` y no en `b` |
| `a ^ b` | Diferencia simétrica | Lo que está en uno solo de los dos |

---

## 2. Práctica guiada

Completa los huecos (`___`) y compara con la salida esperada.

```python
materias_lunes = ["mate", "física", "mate", "historia"]
materias_martes = ["historia", "química", "química"]

# a) Convierte cada lista en un set
lunes = ___(materias_lunes)
martes = ___(materias_martes)

# b) ¿Cuántas materias distintas hay el lunes?
print(___(lunes))

# c) Materias que se dan los dos días
print(sorted(lunes ___ martes))

# d) Materias que solo se dan el lunes
print(sorted(lunes ___ martes))

# e) Todas las materias de la semana
print(sorted(lunes ___ martes))
```

```
3
['historia']
['física', 'mate']
['física', 'historia', 'mate', 'química']
```

<details>
<summary>✅ Respuestas</summary>

- a) `set(materias_lunes)` y `set(materias_martes)`
- b) `len(lunes)`
- c) `lunes & martes`
- d) `lunes - martes`
- e) `lunes | martes`

</details>

---

## 3. Reto — Usuarios únicos

Ahora tú solo, sin código de ejemplo. Escribe tu solución en `solucion.py`.

### Parte A — Duplicados

1. Crea la lista `numeros_lista = [1, 2, 2, 3, 4, 4, 4, 5]` y conviértela en un set llamado `numeros_unicos`.
2. Imprime cuántos elementos tiene el set.
3. Agrega el número `6`. Después agrega el número `1` de nuevo.
4. Imprime otra vez cuántos elementos tiene y el set ordenado.

### Parte B — Campañas de marketing

Estos son los usuarios que interactuaron con una campaña en dos plataformas:

```python
usuarios_web = ["ana", "luis", "ana", "carla", "pedro", "luis"]
usuarios_app = ["carla", "sofia", "pedro", "jorge", "sofia", "ana"]
```

Calcula **con operaciones de conjuntos** e imprime con el formato del resultado esperado (usa `sorted()` para que el orden sea siempre el mismo):

5. ¿Cuántos usuarios **únicos** hay en total?
6. ¿Qué usuarios usaron **ambas** plataformas?
7. ¿Qué usuarios usaron **solo la web**?
8. ¿Qué usuarios usaron **solo una** de las dos (cualquiera)?

## Resultado esperado

```
5
6
[1, 2, 3, 4, 5, 6]
Total únicos: 6
En ambas: ['ana', 'carla', 'pedro']
Solo web: ['luis']
Solo una plataforma: ['jorge', 'luis', 'sofia']
```

## Rúbrica

| Criterio | Puntos |
|---|---|
| Pasos 1 y 2: conversión a set y `len()` | 2 |
| Pasos 3 y 4: `.add()`, y el tamaño no cambia al repetir el `1` | 2 |
| Paso 5: unión | 1.5 |
| Paso 6: intersección | 1.5 |
| Paso 7: diferencia | 1.5 |
| Paso 8: diferencia simétrica | 1.5 |
| **Total** | **10** |

En la parte B se califica que uses los **operadores de conjuntos**. Comparar a mano o escribir el resultado directamente no cuenta.

## Conceptos clave

| Concepto | Sintaxis | Descripción |
|---|---|---|
| Crear | `{a, b}` / `set(lista)` | Colección sin duplicados; `set()` para uno vacío |
| Agregar | `.add(valor)` | Si ya existe, no hace nada |
| Quitar | `.discard(valor)` | Si no existe, no hace nada |
| Sin orden | — | No hay índices ni orden de impresión fijo |
| Ordenar para mostrar | `sorted(conjunto)` | Devuelve una lista ordenada |
| Operaciones | `\|`, `&`, `-`, `^` | Unión, intersección, diferencia, diferencia simétrica |

---

## 🧠 Reto extra (opcional) — ¿Qué puede ir dentro de un set?

> No resta puntos si no lo haces. Incluye **un concepto que no explicamos**: te toca investigarlo.

1. Ejecuta `{[1, 2], [3, 4]}` y lee el error.
2. Investiga qué significa que un objeto sea **hashable**.
3. Guarda los pares `(1, 2)` y `(3, 4)` dentro de un set usando una estructura que ya conoces. ¿Por qué esa sí funciona?

📚 Dónde investigar: [Glosario de Python — «hashable»](https://docs.python.org/es/3/glossary.html#term-hashable)

<details>
<summary>💡 Pista</summary>

Los elementos de un set deben ser inmutables. ¿Qué estructura inmutable viste en el Reto 2?

</details>

> ➡️ Cuando conozcas `for` e `if`, vuelve a los sets con «Campañas con datos sucios», en la [práctica mezclada](../../02_control_de_flujo/06_practica_mezclada/challenge.md).
