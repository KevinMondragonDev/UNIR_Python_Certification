# 🌱 Reto 0 — Primeros pasos: La Ficha del Estudiante

> **Objetivo:** Guardar datos en variables, operar con ellos y mostrarlos en pantalla. Es la base que usan todos los retos siguientes.

---

## Antes de empezar

**Necesitas saber:** nada de Python. Solo tener Python instalado y saber ejecutar un archivo (`python archivo.py`).

**Cómo se trabaja:** todos los retos de los módulos 01 y 02 tienen las mismas partes. Están explicadas en [`99_notas/como_se_aprende.md`](../../99_notas/como_se_aprende.md); léelo una vez antes de seguir.

| Parte | Qué haces | ¿Se califica? |
|---|---|---|
| 1. Explicación | Predices, ejecutas y comparas ejemplos resueltos | No |
| 2. Práctica guiada | Completas los huecos de un ejemplo | No |
| 3. Reto | Aplicas lo mismo en un caso nuevo, tú solo | **Sí** |
| 4. Reto extra | Vas un paso más allá | Opcional |

---

## 1. Explicación

Para cada ejemplo: **primero escribe en papel qué crees que imprime**, después ejecútalo y compara.

### 1.1 Variables y `print()`

Una variable es un nombre que apunta a un valor. Se crea con `=`. `print()` muestra valores en pantalla.

```python
nombre = "Ana"
edad = 20

print(nombre)
print(edad)
print("Nombre:", nombre)
```

```
Ana
20
Nombre: Ana
```

Con varias cosas separadas por coma, `print()` las muestra separadas por un espacio.

### 1.2 Tipos de datos

Cada valor tiene un tipo. Los cuatro básicos:

```python
print(type("Ana"))   # texto
print(type(20))      # número entero
print(type(9.5))     # número con decimales
print(type(True))    # verdadero o falso
```

```
<class 'str'>
<class 'int'>
<class 'float'>
<class 'bool'>
```

### 1.3 Operaciones con números

```python
print(7 + 2)
print(7 - 2)
print(7 * 2)
print(7 / 2)    # división: siempre da float
print(7 // 2)   # división entera: descarta los decimales
print(7 % 2)    # módulo: el resto de la división
print(7 ** 2)   # potencia
```

```
9
5
14
3.5
3
1
49
```

Para actualizar una variable a partir de su propio valor hay una forma corta:

```python
puntos = 10
puntos = puntos + 5
puntos += 5      # hace lo mismo que la línea anterior
puntos -= 2
print(puntos)
```

```
18
```

### 1.4 Comparaciones y booleanos

Comparar dos valores da `True` o `False`. Ojo: `=` asigna, `==` compara.

```python
edad = 20

print(edad == 20)
print(edad != 20)
print(edad > 18)
print(edad <= 18)
```

```
True
False
True
False
```

Se combinan con `and` (las dos deben cumplirse), `or` (basta una) y `not` (invierte):

```python
edad = 20
es_estudiante = True

print(edad >= 18 and es_estudiante)
print(edad < 18 or es_estudiante)
print(not es_estudiante)
```

```
True
True
False
```

### 1.5 Texto (strings)

Un texto va entre comillas. Sus **métodos** devuelven un texto nuevo; el original no cambia.

```python
ciudad = "  Mérida "

print(len(ciudad))            # cuántos caracteres tiene, contando espacios
print(ciudad.strip())         # sin espacios al inicio ni al final
print(ciudad.strip().upper()) # se pueden encadenar
print(ciudad.strip().lower())
print("ana" + " " + "ruiz")   # unir textos
```

```
9
Mérida
MÉRIDA
mérida
ana ruiz
```

Dos métodos más que usarás mucho:

```python
linea = "INFO conexión ok"

print(linea.startswith("INFO"))
print(linea.split())
print(linea.replace("ok", "fallida"))
print("1,200".replace(",", ""))
```

```
True
['INFO', 'conexión', 'ok']
INFO conexión fallida
1200
```

`split()` parte el texto por los espacios y devuelve una **lista** (la verás en el siguiente reto). `replace(a, b)` cambia cada aparición de `a` por `b`; con `b` vacío, la borra.

### 1.6 f-strings: texto con variables dentro

Pon una `f` antes de las comillas y escribe las variables entre llaves.

```python
nombre = "Ana"
promedio = 9.456

print(f"{nombre} tiene promedio {promedio}")
print(f"Con dos decimales: {promedio:.2f}")
print(f"El doble es {promedio * 2:.1f}")
```

```
Ana tiene promedio 9.456
Con dos decimales: 9.46
El doble es 18.9
```

`:.2f` significa "muéstralo con 2 decimales".

### 1.7 Convertir tipos e `input()`

`input()` pide un dato por teclado y **siempre devuelve texto**. Para operar con él hay que convertirlo.

```python
texto = "25"

print(texto + "1")        # une textos
print(int(texto) + 1)     # suma números
print(float("3.5") * 2)
print(str(10) + " puntos")
```

```
251
26
7.0
10 puntos
```

```python
edad = int(input("¿Cuántos años tienes? "))
print(f"El próximo año tendrás {edad + 1}")
```

### 1.8 Comentarios

Lo que va después de `#` no se ejecuta. Úsalo para explicar **por qué** haces algo.

```python
# El IVA en México es 16 %
iva = 0.16
print(100 * iva)
```

```
16.0
```

---

## 2. Práctica guiada

Completa los huecos (`___`) y compara con la salida esperada.

```python
producto = "  laptop "
precio = 1200
cantidad = 3

# a) Calcula el total
total = precio ___ cantidad

# b) Limpia el nombre y ponlo en mayúsculas
nombre_limpio = producto.___().___()

# c) Imprime con f-string y dos decimales
print(f"{nombre_limpio}: ${total:___}")

# d) ¿El total supera 3000?
print(total ___ 3000)
```

```
LAPTOP: $3600.00
True
```

<details>
<summary>✅ Respuestas</summary>

- a) `precio * cantidad`
- b) `producto.strip().upper()`
- c) `{total:.2f}`
- d) `total > 3000`

</details>

---

## 3. Reto — La ficha del estudiante

Ahora tú solo. Escribe tu solución en `solucion.py`, en esta carpeta.

Datos de partida (cópialos tal cual):

```python
nombre = "  sofía hernández "
edad = 24
calificacion_1 = 8.5
calificacion_2 = 9.0
calificacion_3 = 7.25
```

1. Limpia `nombre` (sin espacios sobrantes) y guárdalo en mayúsculas en `nombre_limpio`.
2. Calcula el `promedio` de las tres calificaciones.
3. Guarda en `aprobado` si el promedio es mayor o igual a `8` (debe ser un booleano).
4. Guarda en `es_mayor_y_aprobado` si tiene 18 años o más **y** además aprobó.
5. Calcula cuántos años le faltan para cumplir 30.
6. Imprime la ficha exactamente como en el resultado esperado, usando f-strings. El promedio va con dos decimales.

## Resultado esperado

```
Estudiante: SOFÍA HERNÁNDEZ
Edad: 24
Promedio: 8.25
Aprobado: True
Mayor de edad y aprobado: True
Le faltan 6 años para cumplir 30
```

## Rúbrica

| Criterio | Puntos |
|---|---|
| Paso 1: nombre limpio con métodos de texto (no reescrito a mano) | 2 |
| Paso 2: promedio calculado con las variables | 2 |
| Pasos 3 y 4: booleanos obtenidos con comparaciones y `and` | 3 |
| Paso 5: resta con la variable `edad` | 1 |
| Paso 6: salida idéntica a la esperada, con f-strings | 2 |
| **Total** | **10** |

## Conceptos clave

| Concepto | Sintaxis | Descripción |
|---|---|---|
| Variable | `x = 5` | Nombre que apunta a un valor |
| Tipos | `str`, `int`, `float`, `bool` | Texto, entero, decimal, verdadero/falso |
| Aritmética | `+ - * / // % **` | `//` división entera, `%` resto, `**` potencia |
| Actualizar | `x += 1` | Lo mismo que `x = x + 1` |
| Comparar | `== != > < >= <=` | Devuelven `True` o `False` |
| Lógicos | `and`, `or`, `not` | Combinan booleanos |
| Texto | `.strip()`, `.upper()`, `.lower()`, `.split()`, `.startswith()`, `.replace()` | Devuelven un valor nuevo |
| f-string | `f"{x:.2f}"` | Texto con variables y formato |
| Conversión | `int()`, `float()`, `str()` | Cambian el tipo |
| Entrada | `input()` | Pide un dato; siempre devuelve texto |

---

## 🧠 Reto extra (opcional) — El ticket

> No resta puntos si no lo haces. Usa solo lo de esta lección.

Una tienda vende un artículo de `$349.90` y el cliente lleva `3`. Hay un descuento del `10 %` sobre el subtotal y después se suma el `16 %` de IVA.

Imprime el ticket así:

```
Subtotal:  $1049.70
Descuento: $104.97
IVA:       $151.16
Total:     $1095.89
```

**Pregunta para pensar:** ejecuta `print(0.1 + 0.2)`. ¿Sale lo que esperabas? Investiga por qué y por eso el dinero se muestra siempre redondeado.

📚 Dónde investigar: [Aritmética de punto flotante — tutorial oficial de Python](https://docs.python.org/es/3/tutorial/floatingpoint.html)
