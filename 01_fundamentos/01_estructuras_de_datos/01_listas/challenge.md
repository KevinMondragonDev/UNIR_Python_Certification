# 📋 Reto 1 — Listas: La Lista de Invitados (Dinámica)

> **Objetivo:** Practicar la mutabilidad y las operaciones fundamentales sobre listas.

---

## Antes de empezar

**Necesitas saber** (lo viste en el [Reto 0 — Primeros pasos](../../00_primeros_pasos/challenge.md)): variables, `print()`, f-strings y comparaciones.

**No necesitas** bucles, condicionales ni funciones. Este reto no los usa.

**Calentamiento** (por escrito y sin mirar apuntes):

1. ¿Qué diferencia hay entre `=` y `==`?
2. ¿Qué devuelve `"  Hola ".strip().upper()`?
3. ¿Qué tipo de dato devuelve siempre `input()`?

---

## 1. Explicación

Para cada ejemplo: **predice** qué imprime, ejecútalo y compara.

### 1.1 Crear una lista y acceder por índice

Una lista guarda varios valores en orden, entre corchetes. Las posiciones (**índices**) empiezan en `0`. El índice `-1` es el último elemento.

```python
canciones = ["Hoy", "Luna", "Mar"]

print(canciones)
print(canciones[0])
print(canciones[-1])
print(len(canciones))
```

```
['Hoy', 'Luna', 'Mar']
Hoy
Mar
3
```

### 1.2 Las listas son mutables

**Mutable** significa que puedes cambiar la lista sin crear una nueva.

```python
canciones = ["Hoy", "Luna", "Mar"]
canciones[1] = "Sol"

print(canciones)
```

```
['Hoy', 'Sol', 'Mar']
```

### 1.3 Agregar: `.append()` e `.insert()`

`.append(valor)` agrega al final. `.insert(posición, valor)` agrega en la posición que digas y **recorre** a los demás.

```python
canciones = ["Hoy", "Luna"]

canciones.append("Mar")
print(canciones)

canciones.insert(1, "Sol")
print(canciones)
```

```
['Hoy', 'Luna', 'Mar']
['Hoy', 'Sol', 'Luna', 'Mar']
```

Fíjate: `"Luna"` estaba en el índice `1` y ahora está en el `2`. Cada inserción cambia los índices de lo que viene después.

### 1.4 Quitar: `.pop()` y `.remove()`

`.pop(posición)` quita por posición y **devuelve** el elemento, así que puedes guardarlo. `.remove(valor)` quita por valor.

```python
canciones = ["Hoy", "Sol", "Luna", "Mar"]

quitada = canciones.pop(1)
print("Quité:", quitada)
print(canciones)

canciones.remove("Mar")
print(canciones)
```

```
Quité: Sol
['Hoy', 'Luna', 'Mar']
['Hoy', 'Luna']
```

Si usas `.pop()` sin guardar lo que devuelve, el elemento se pierde.

### 1.5 Preguntar si algo está: `in`

`valor in lista` devuelve `True` o `False`.

```python
canciones = ["Hoy", "Luna"]

print("Luna" in canciones)
print("Mar" in canciones)
print("Mar" not in canciones)
```

```
True
False
True
```

---

## 2. Práctica guiada

Completa los huecos (`___`) y compara con la salida esperada.

```python
compras = ["pan"]

# a) Agrega "leche" al final
compras.___("leche")

# b) Agrega "café" al inicio
compras.___(___, "café")

# c) Cambia "pan" por "tortillas"
compras[___] = "tortillas"

# d) Quita el último y guarda cuál era
ultimo = compras.___(___)

print(compras)
print("Quité:", ultimo)
print(len(compras))
```

```
['café', 'tortillas']
Quité: leche
2
```

<details>
<summary>✅ Respuestas</summary>

- a) `compras.append("leche")`
- b) `compras.insert(0, "café")`
- c) `compras[1] = "tortillas"` (al insertar `"café"` al inicio, `"pan"` pasó al índice 1)
- d) `compras.pop(-1)`

</details>

---

## 3. Reto — La lista de invitados

Ahora tú solo, sin código de ejemplo. Escribe tu solución en `solucion.py`.

Estás organizando una fiesta y la lista de invitados cambia todo el tiempo: llega gente, alguien cancela, otro se registró con el nombre mal escrito.

1. Crea una lista `lista_invitados` con **un solo invitado**: `"Kevin"`.
2. Imprime cuántos invitados hay.
3. Llega un invitado nuevo: agrega a `"Carlos"` **al final**.
4. Llega una invitada VIP: inserta a `"Ana"` en la **posición 1**.
5. El organizador quiere aparecer **primero**: inserta a `"Pedro"` en la **posición 0**.
6. Alguien cancela: elimina al invitado de la **posición 2** e imprime **quién** canceló.
7. Hubo un error de registro: reemplaza `"Carlos"` por `"Carla"` **accediendo por índice**.
8. Imprime la lista final y su longitud.

> 💡 Antes de ejecutar, dibuja en papel cómo queda la lista después de cada paso. Los índices se recorren cada vez que insertas o eliminas, y ahí es donde suelen aparecer los errores.

## Resultado esperado

```
1
Canceló: Ana
['Pedro', 'Kevin', 'Carla']
3
```

## Rúbrica

| Criterio | Puntos |
|---|---|
| Pasos 1 y 2: lista creada y `len()` | 1 |
| Pasos 3 a 5: `.append()` e `.insert()` en la posición correcta | 3 |
| Paso 6: usa lo que devuelve `.pop()` para imprimir quién canceló | 2 |
| Paso 7: reemplazo por índice (no borrar y volver a agregar) | 2 |
| Paso 8: salida idéntica a la esperada | 2 |
| **Total** | **10** |

## Conceptos clave

| Operación | Sintaxis | Descripción |
|---|---|---|
| Acceder | `lista[i]` / `lista[-1]` | Elemento en la posición `i` / el último |
| Longitud | `len(lista)` | Cuántos elementos hay |
| Modificar | `lista[i] = valor` | Reemplaza el elemento en esa posición |
| Agregar al final | `.append(valor)` | Añade un elemento al final |
| Insertar | `.insert(i, valor)` | Inserta en el índice indicado y recorre el resto |
| Quitar por posición | `.pop(i)` | Quita y **devuelve** el elemento |
| Quitar por valor | `.remove(valor)` | Quita la primera aparición |
| Pertenencia | `valor in lista` | `True` si está |

---

## 🧠 Reto extra (opcional) — La fila del banco

> No resta puntos si no lo haces. Incluye **un concepto que no explicamos** (el punto 6): te toca investigarlo.

```python
fila = ["Ana", "Luis", "Sofía"]
```

1. Llega `"Pedro"` y se forma al final.
2. Atienden al **primero** de la fila: quítalo e imprime a quién atendieron.
3. `"Carla"` es clienta preferente y pasa **al frente**.
4. `"Luis"` se cansa de esperar y se va.
5. Imprime si `"Luis"` sigue en la fila (`True` o `False`).
6. Imprime la fila **ordenada alfabéticamente sin modificar** la fila original. Investiga la diferencia entre `sorted(lista)` y `lista.sort()`.

**Resultado esperado:**

```
Atendieron a: Ana
False
['Carla', 'Pedro', 'Sofía']
['Carla', 'Sofía', 'Pedro']
```

📚 Dónde investigar: [Cómo ordenar — documentación oficial de Python](https://docs.python.org/es/3/howto/sorting.html)

> ➡️ Cuando conozcas `for` e `if`, vuelve a las listas con «El Cadenero», en la [práctica mezclada](../../02_control_de_flujo/06_practica_mezclada/challenge.md).
