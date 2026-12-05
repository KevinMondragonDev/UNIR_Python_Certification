# 🏆 Reto Final — Gran Integrador: Sistema de Gestión de Biblioteca

> **Objetivo:** Combinar listas, tuplas, diccionarios y sets en un mismo programa, eligiendo cada una por lo que sabe hacer.

---

## Antes de empezar

**Necesitas saber** (retos 1 a 4 de esta sección): las operaciones básicas de las cuatro estructuras. Este reto **no introduce sintaxis nueva**: lo nuevo es combinarlas.

**No necesitas** bucles, condicionales ni funciones. Este reto no los usa.

**Calentamiento** (por escrito y sin mirar apuntes):

1. Lista, tupla, diccionario y set: di una situación en la que elegirías cada uno.
2. ¿Cómo "cambias" un valor dentro de una tupla si las tuplas son inmutables?
3. ¿Qué operador de sets te da los elementos que están en los dos conjuntos?

---

## 1. Explicación

### 1.1 Qué estructura para qué

| Necesito… | Uso | Porque |
|---|---|---|
| Buscar algo por su identificador | **Diccionario** | Va directo a la clave, sin recorrer |
| Agrupar datos que van juntos y no cambian | **Tupla** | Es inmutable: nadie los altera por accidente |
| Una colección que crece, se reduce y tiene orden | **Lista** | Es mutable y conserva el orden |
| Saber qué valores distintos hay | **Set** | Elimina duplicados solo |

### 1.2 Ejemplo resuelto: una tienda de discos

Predice qué imprime cada `print`, ejecútalo y compara. Fíjate en que cada estructura contiene o apunta a otra.

```python
# Diccionario: código -> tupla (título, artista, precio)
discos = {
    "D01": ("Abbey Road", "The Beatles", 450),
    "D02": ("Thriller", "Michael Jackson", 380),
}

# Lista: códigos apartados por clientes, en orden de llegada
apartados = ["D02"]

# Set: formatos distintos que maneja la tienda
formatos = set(["vinil", "cd", "vinil"])

# Buscar por código y desempaquetar la tupla
titulo, artista, precio = discos["D01"]
print(f"{titulo} - {artista}: ${precio}")

# ¿Está apartado?
print("D01" in apartados)

# Apartarlo
apartados.append("D01")
print(apartados)

# Llega un disco nuevo
discos["D03"] = ("Nevermind", "Nirvana", 400)
formatos.add("cassette")
print(len(discos), sorted(formatos))

# Cambiar un precio: la tupla es inmutable, así que se crea una nueva
discos["D02"] = discos["D02"][:2] + (350,)
print(discos["D02"])

# Buscar un código que no existe, sin error
print(discos.get("D99", "No existe"))
```

```
Abbey Road - The Beatles: $450
False
['D02', 'D01']
3 ['cassette', 'cd', 'vinil']
('Thriller', 'Michael Jackson', 350)
No existe
```

La lista `apartados` no guarda los discos: guarda **códigos**, que sirven de clave para buscar en `discos`. Esa relación entre estructuras es lo que vas a practicar.

---

## 2. Práctica guiada

Completa los huecos (`___`) y compara con la salida esperada.

```python
alumnos = {
    "A1": ("Ana", 9),
    "A2": ("Luis", 6),
}
presentes = ["A1"]

# a) Desempaqueta los datos de A2 e imprime su nombre
nombre, calificacion = alumnos[___]
print(nombre)

# b) Llega A2 a clase
presentes.___("A2")
print(presentes)

# c) Corrige la calificación de Luis a 7 creando una tupla nueva
alumnos["A2"] = alumnos["A2"][:___] + (___,)
print(alumnos["A2"])

# d) Calificaciones distintas que hay en el grupo
distintas = ___([9, 7, 9, 7])
print(sorted(distintas))
```

```
Luis
['A1', 'A2']
('Luis', 7)
[7, 9]
```

<details>
<summary>✅ Respuestas</summary>

- a) `alumnos["A2"]`
- b) `presentes.append("A2")`
- c) `alumnos["A2"][:1] + (7,)`
- d) `set([9, 7, 9, 7])`

</details>

---

## 3. Reto — La biblioteca

Ahora tú solo, sin código de ejemplo. Escribe tu solución en `solucion.py`.

Vas a construir la lógica de una biblioteca digital.

| ID | Título | Autor | Año |
|---|---|---|---|
| LIB001 | Cien Años de Soledad | García Márquez | 1967 |
| LIB002 | El Principito | Antoine de Saint-Exupéry | 1934 |
| LIB003 | 1984 | George Orwell | 1949 |

1. Crea el diccionario `biblioteca`: la clave es el ID y el valor una **tupla** `(título, autor, año)`.
2. Crea la lista `libros_prestados` con un solo ID: `"LIB002"`.
3. Crea el set `generos_disponibles` a partir de esta lista de géneros registrados: `["Realismo mágico", "Fantasía", "Distopía", "Fantasía"]`.
4. **Préstamo de `LIB001`:** imprime si ya está prestado. Después desempaqueta su tupla, imprime sus datos y agrégalo a `libros_prestados`.
5. **Libro nuevo:** agrega `LIB004`, `("El Hobbit", "J. R. R. Tolkien", 1937)`, y agrega su género `"Fantasía"` al set. Imprime cuántos géneros hay.
6. **Devolución:** devuelven `LIB002`. Quítalo de `libros_prestados`.
7. **Corrección:** el año de El Principito está mal; el correcto es `1943`. Corrígelo **a partir de la tupla que ya existe**.
8. **Resumen:** imprime el total de libros, la lista de prestados, los géneros ordenados, los datos de `LIB002` y el resultado de buscar `LIB999` (que no existe) sin que el programa falle.

## Resultado esperado

```
¿LIB001 prestado? False
Libro: Cien Años de Soledad | Autor: García Márquez | Año: 1967
Géneros: 3
Total de libros: 4
Prestados: ['LIB001']
Géneros: ['Distopía', 'Fantasía', 'Realismo mágico']
LIB002: ('El Principito', 'Antoine de Saint-Exupéry', 1943)
LIB999: No existe
```

## Rúbrica

| Criterio | Puntos |
|---|---|
| Pasos 1 a 3: las tres estructuras bien construidas | 2 |
| Paso 4: `in`, desempaquetado y `.append()` | 2 |
| Paso 5: agregar al diccionario y al set; el set no duplica | 1.5 |
| Paso 6: quitar de la lista por valor | 1 |
| Paso 7: tupla nueva creada a partir de la anterior (slicing y concatenación) | 2 |
| Paso 8: `len()`, `sorted()` y `.get()` con valor por defecto | 1.5 |
| **Total** | **10** |

## ¿Por qué cada estructura?

| Estructura | Rol en este sistema |
|---|---|
| **Diccionario** | Búsqueda rápida de libros por ID |
| **Tupla** | Los datos del libro no deben cambiar por accidente |
| **Lista** | Control dinámico de préstamos: se añaden y se quitan IDs |
| **Set** | Géneros únicos, sin importar cuántos libros haya de cada uno |

---

## 🧠 Reto extra (opcional) — Decisiones de diseño

> No resta puntos si no lo haces. No hay código nuevo: son preguntas para responder por escrito, en comentarios.

1. `libros_prestados` es una lista. ¿Qué ganarías y qué perderías si fuera un set?
2. `generos_disponibles` se escribió a mano y no tiene relación con `biblioteca`. ¿Qué problema puede causar eso cuando haya 500 libros? ¿Qué cambiarías en la tupla de cada libro para evitarlo?
3. ¿En qué caso preferirías que el valor del diccionario fuera una **lista** en vez de una tupla?
4. Si `libros_prestados` creciera a un millón de IDs, ¿seguiría siendo buena idea preguntar `id in libros_prestados` con una lista? Investiga por qué buscar en un set es más rápido.

📚 Dónde investigar: [Complejidad de las operaciones — wiki de Python](https://wiki.python.org/moin/TimeComplexity)

> ➡️ Cuando conozcas `for`, `if` y funciones, la biblioteca vuelve en «La Biblioteca Crece», en el [reto de funciones](../../../02_funciones_y_poo/01_funciones/challenge.md).
