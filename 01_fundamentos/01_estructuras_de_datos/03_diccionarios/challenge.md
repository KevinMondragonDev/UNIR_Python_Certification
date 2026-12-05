# 🗂️ Reto 3 — Diccionarios: El Inventario (Búsqueda por Clave)

> **Objetivo:** Dominar los diccionarios como estructuras clave-valor para buscar y gestionar datos.

---

## Antes de empezar

**Necesitas saber** (retos [1 — Listas](../01_listas/challenge.md) y [2 — Tuplas](../02_tuplas/challenge.md)): acceder por índice, `len()`, `in`, y la diferencia entre mutable e inmutable.

**No necesitas** bucles, condicionales ni funciones. Este reto no los usa.

**Calentamiento** (por escrito y sin mirar apuntes):

1. ¿Por qué `tupla[0] = 5` da error y `lista[0] = 5` no?
2. ¿Cómo se escribe una tupla de un solo elemento?
3. Tienes `ruta = ((1, 2), (3, 4))`. ¿Qué devuelve `ruta[1][0]`?

---

## 1. Explicación

Para cada ejemplo: **predice** qué imprime, ejecútalo y compara.

### 1.1 Crear un diccionario y acceder por clave

Una lista busca por **posición**. Un diccionario busca por **clave**: cada clave tiene un valor asociado. Se escribe entre llaves, con `clave: valor`.

```python
telefonos = {
    "Ana": "555-1010",
    "Luis": "555-2020",
}

print(telefonos["Ana"])
print(len(telefonos))
```

```
555-1010
2
```

### 1.2 Agregar y modificar

La misma sintaxis hace las dos cosas: si la clave no existe, la crea; si existe, cambia su valor.

```python
telefonos = {"Ana": "555-1010", "Luis": "555-2020"}

telefonos["Sofía"] = "555-3030"   # clave nueva: agrega
telefonos["Ana"] = "555-9999"     # clave existente: modifica

print(telefonos)
```

```
{'Ana': '555-9999', 'Luis': '555-2020', 'Sofía': '555-3030'}
```

### 1.3 Eliminar con `del`

```python
telefonos = {"Ana": "555-1010", "Luis": "555-2020"}

del telefonos["Luis"]
print(telefonos)
```

```
{'Ana': '555-1010'}
```

### 1.4 ¿Existe la clave? `in`

En un diccionario, `in` pregunta por las **claves**, no por los valores.

```python
telefonos = {"Ana": "555-1010", "Luis": "555-2020"}

print("Ana" in telefonos)
print("Pedro" in telefonos)
print("555-1010" in telefonos)
```

```
True
False
False
```

### 1.5 Claves que no existen: `KeyError` y `.get()`

Pedir con corchetes una clave que no existe detiene el programa:

```python
telefonos = {"Ana": "555-1010"}
print(telefonos["Pedro"])
```

```
KeyError: 'Pedro'
```

`.get(clave, valor_por_defecto)` hace lo mismo sin error: si la clave no está, devuelve el valor por defecto.

```python
telefonos = {"Ana": "555-1010"}

print(telefonos.get("Ana", "sin registro"))
print(telefonos.get("Pedro", "sin registro"))
```

```
555-1010
sin registro
```

### 1.6 Ver solo las claves o solo los valores

`.keys()` y `.values()` dan las claves y los valores. Con `list()` los conviertes en lista, y `sum()` suma una colección de números.

```python
calificaciones = {"mate": 9, "historia": 7, "física": 8}

print(list(calificaciones.keys()))
print(list(calificaciones.values()))
print(sum(calificaciones.values()))
```

```
['mate', 'historia', 'física']
[9, 7, 8]
24
```

---

## 2. Práctica guiada

Completa los huecos (`___`) y compara con la salida esperada.

```python
stock = {"manzana": 10, "pera": 4}

# a) Llegan 6 plátanos
stock[___] = ___

# b) Se vendieron 3 manzanas: actualiza a 7
stock[___] = ___

# c) Ya no se venden peras
___ stock["pera"]

# d) ¿Hay uvas? Sin que el programa falle, con 0 por defecto
print(stock.___("uva", ___))

# e) Total de piezas en el almacén
print(___(stock.___()))

print(stock)
```

```
0
13
{'manzana': 7, 'plátano': 6}
```

<details>
<summary>✅ Respuestas</summary>

- a) `stock["plátano"] = 6`
- b) `stock["manzana"] = 7`
- c) `del stock["pera"]`
- d) `stock.get("uva", 0)`
- e) `sum(stock.values())`

</details>

---

## 3. Reto — El inventario

Ahora tú solo, sin código de ejemplo. Escribe tu solución en `solucion.py`.

Catálogo inicial:

| Producto | Precio |
|---|---|
| Laptop | 1200 |
| Teclado | 80 |
| Monitor | 350 |

1. Crea el diccionario `precios_productos` con el catálogo inicial (clave: nombre del producto; valor: precio).
2. **Agrega** el producto `"Mouse"` con precio `45`.
3. **Modifica** el precio de `"Laptop"` a `1099`.
4. **Elimina** `"Teclado"`.
5. Imprime si `"Monitor"` existe en el catálogo, y después si existe `"Teclado"`.
6. Imprime el precio de `"Webcam"`. No está en el catálogo: tu programa **no debe lanzar `KeyError`** y debe imprimir `0`.
7. Imprime cuántos productos hay y la suma de todos los precios.
8. Imprime el diccionario final.

## Resultado esperado

```
True
False
0
3
1494
{'Laptop': 1099, 'Monitor': 350, 'Mouse': 45}
```

## Rúbrica

| Criterio | Puntos |
|---|---|
| Paso 1: diccionario bien construido | 1 |
| Pasos 2 a 4: agregar, modificar y eliminar por clave | 3 |
| Paso 5: verificación con `in` | 2 |
| Paso 6: `.get()` con valor por defecto, sin `KeyError` | 2 |
| Paso 7: `len()` y suma de valores calculados (no escritos a mano) | 2 |
| **Total** | **10** |

## Conceptos clave

| Operación | Sintaxis | Descripción |
|---|---|---|
| Crear | `{clave: valor}` | Define el diccionario con pares iniciales |
| Acceder | `d[clave]` | Valor de esa clave; `KeyError` si no existe |
| Acceder seguro | `d.get(clave, defecto)` | Valor de esa clave, o `defecto` si no existe |
| Agregar / editar | `d[clave] = valor` | Crea o sobrescribe |
| Eliminar | `del d[clave]` | Quita el par clave-valor |
| Verificar | `clave in d` | `True` si la **clave** existe |
| Claves / valores | `d.keys()` / `d.values()` | Todas las claves / todos los valores |
| Sumar | `sum(colección)` | Suma de una colección de números |

---

## 🧠 Reto extra (opcional) — Dos sucursales

> No resta puntos si no lo haces. Incluye **un concepto que no explicamos**: te toca investigarlo.

Dos sucursales tienen catálogos distintos y hay que unirlos en uno solo:

```python
sucursal_norte = {"Laptop": 1099, "Mouse": 45}
sucursal_sur = {"Mouse": 40, "Webcam": 60}
```

1. Investiga el método `.update()` y úsalo para crear un catálogo con los productos de las dos sucursales **sin modificar** `sucursal_norte`.
2. Predice antes de ejecutar: ¿qué precio queda para `"Mouse"`? ¿Por qué?

**Resultado esperado:**

```
{'Laptop': 1099, 'Mouse': 40, 'Webcam': 60}
{'Laptop': 1099, 'Mouse': 45}
```

**Pregunta para pensar:** ¿puede una tupla ser clave de un diccionario? ¿Y una lista? Pruébalo con `{(19.4, -99.1): "CDMX"}` y con `{[19.4, -99.1]: "CDMX"}`.

📚 Dónde investigar: [Diccionarios — tutorial oficial de Python](https://docs.python.org/es/3/tutorial/datastructures.html#dictionaries)

<details>
<summary>💡 Pista</summary>

Para no modificar el original, primero necesitas una copia: `dict(sucursal_norte)` crea un diccionario nuevo con el mismo contenido.

</details>

> ➡️ Cuando conozcas `for` e `if`, vuelve a los diccionarios con «El Carrito de Compras», en la [práctica mezclada](../../02_control_de_flujo/06_practica_mezclada/challenge.md).
