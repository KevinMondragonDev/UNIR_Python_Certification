# 🔧 Reto 1 — Funciones: Calculadora de Costos de Nube

> **Objetivo:** Encapsular lógica en funciones reutilizables que reciben datos y devuelven resultados.

---

## Antes de empezar

**Necesitas saber:** todo el [módulo 01](../../01_fundamentos/README.md), en especial bucles `for` con `enumerate()` y acumuladores.

**Calentamiento** (por escrito y sin mirar apuntes):

1. ¿Qué hace `enumerate(lista, start=1)`?
2. ¿Qué diferencia hay entre `break` y `continue`?
3. Lista, tupla, diccionario y set: ¿cuál es inmutable?, ¿cuál no admite duplicados?

---

## 1. Explicación

Para cada ejemplo: **predice** qué imprime, ejecútalo y compara.

### 1.1 Definir y llamar

Una función es un bloque de código con nombre. `def` la **define** (no ejecuta nada todavía); escribir su nombre con paréntesis la **llama**.

```python
def saludar():
    print("Hola")

saludar()
saludar()
```

```
Hola
Hola
```

### 1.2 Parámetros y argumentos

Un **parámetro** es la variable que la función declara para recibir un dato. Un **argumento** es el valor concreto que le pasas al llamarla.

```python
def saludar(nombre):
    print(f"Hola, {nombre}")

saludar("Ana")
saludar("Luis")
```

```
Hola, Ana
Hola, Luis
```

`nombre` es el parámetro; `"Ana"` y `"Luis"` son argumentos.

### 1.3 `return`: devolver un resultado

`print()` solo **muestra** algo en pantalla. `return` **entrega** el valor a quien llamó la función, para que pueda guardarlo y seguir trabajando con él. Una función que no tiene `return` devuelve `None`, el valor que significa "nada".

```python
def area_con_print(base, altura):
    print(base * altura)

def area_con_return(base, altura):
    return base * altura

resultado_1 = area_con_print(3, 4)
resultado_2 = area_con_return(3, 4)

print(resultado_1)
print(resultado_2)
print(area_con_return(3, 4) * 2)
```

```
12
None
12
24
```

Regla práctica: una función que **calcula** debe usar `return`. Así sirve tanto para imprimir como para sumar, comparar o guardar.

Además, `return` termina la función en ese momento: lo que haya debajo no se ejecuta.

### 1.4 Valores por defecto y argumentos con nombre

Un parámetro puede tener un valor por defecto: si no lo pasas, usa ese. Al llamar, puedes indicar el nombre del parámetro para que quede claro qué es cada cosa.

```python
def precio_final(precio, descuento=0.10):
    return precio - precio * descuento

print(precio_final(100))
print(precio_final(100, 0.25))
print(precio_final(precio=200, descuento=0.5))
```

```
90.0
75.0
100.0
```

Los parámetros con valor por defecto van **después** de los que no lo tienen.

### 1.5 Devolver varios valores

Si separas valores con coma en el `return`, Python los empaqueta en una **tupla**, que puedes desempaquetar al recibirla.

```python
def minimo_y_maximo(numeros):
    menor = numeros[0]
    mayor = numeros[0]
    for numero in numeros:
        if numero < menor:
            menor = numero
        if numero > mayor:
            mayor = numero
    return menor, mayor

resultado = minimo_y_maximo([4, 9, 2, 7])
print(resultado)

menor, mayor = minimo_y_maximo([4, 9, 2, 7])
print(menor, mayor)
```

```
(2, 9)
2 9
```

### 1.6 Una función que llama a otra

Dividir un problema en funciones pequeñas, cada una con **una sola tarea**, y combinarlas.

```python
def aplicar_iva(precio):
    return precio * 1.16

def total_del_carrito(precios):
    total = 0
    for precio in precios:
        total += aplicar_iva(precio)
    return total

print(f"{total_del_carrito([100, 50]):.2f}")
```

```
174.00
```

Si mañana cambia el IVA, solo tocas `aplicar_iva`.

### 1.7 Las variables de una función son locales

Lo que se crea dentro de una función solo existe ahí dentro.

```python
def calcular():
    interno = 5
    return interno * 2

print(calcular())
print(interno)
```

```
10
NameError: name 'interno' is not defined
```

---

## 2. Práctica guiada

Completa los huecos (`___`) y compara con la salida esperada.

```python
# a) Función que devuelve la propina
___ calcular_propina(cuenta, porcentaje=___):
    ___ cuenta * porcentaje

# b) Función que usa a la anterior y devuelve dos valores
def cuenta_final(cuenta):
    propina = ___(cuenta)
    return propina, cuenta + propina

print(calcular_propina(200))
print(calcular_propina(200, 0.15))

propina, total = ___(500)
print(propina, total)
```

```
20.0
30.0
50.0 550.0
```

<details>
<summary>✅ Respuestas</summary>

- a) `def calcular_propina(cuenta, porcentaje=0.10):` y `return cuenta * porcentaje`
- b) `propina = calcular_propina(cuenta)` y `propina, total = cuenta_final(500)`

</details>

---

## 3. Reto — Calculadora de costos de nube

Ahora tú solo, sin código de ejemplo. Escribe tu solución en `solucion.py`.

Vas a calcular cuánto cuesta mantener encendidas varias instancias en la nube.

1. Crea la función `calcular_costo_instancia(horas_uso, tarifa_por_hora)`, que **devuelva** el costo (`horas_uso * tarifa_por_hora`).
2. Haz que `tarifa_por_hora` tenga un **valor por defecto** de `0.05`.
3. Agrega un **descuento por volumen**: si la instancia usa **más de 500 horas**, su costo baja un **10 %**.
4. Crea la función `reporte_mensual(lista_horas)`. Debe recorrer la lista, calcular el costo de cada instancia **llamando a tu primera función**, imprimir cada costo numerado desde 1 y el total del mes, y **devolver** el total.
5. En el programa principal:
   - imprime el resultado de `calcular_costo_instancia(100, 0.10)`;
   - llama a `reporte_mensual([120, 50, 700])` y guarda lo que devuelve;
   - si el total supera un presupuesto de `35`, imprime por cuánto se excedió.

## Resultado esperado

```
10.0
Instancia 1: $6.00
Instancia 2: $2.50
Instancia 3: $31.50
Total del mes: $40.00
⚠️ Presupuesto excedido por $5.00
```

## Rúbrica

| Criterio | Puntos |
|---|---|
| `calcular_costo_instancia` devuelve el valor con `return` (no lo imprime) | 2 |
| Valor por defecto de la tarifa | 1 |
| Descuento por volumen dentro de `calcular_costo_instancia` | 2 |
| `reporte_mensual` reutiliza la primera función | 2 |
| `reporte_mensual` devuelve el total y el programa principal lo usa | 2 |
| Salida idéntica a la esperada | 1 |
| **Total** | **10** |

## Conceptos clave

| Concepto | Descripción |
|---|---|
| `def` | Define una función; no la ejecuta |
| Parámetro / argumento | La variable que la función declara / el valor que le pasas |
| `return` | Devuelve un valor a quien llamó y termina la función |
| `None` | Lo que devuelve una función sin `return` |
| Valor por defecto | `def f(x, y=1):` permite llamar `f(5)` |
| Argumento con nombre | `f(x=5, y=2)` |
| Varios valores | `return a, b` devuelve una tupla |
| Composición | Llamar una función dentro de otra |
| Variable local | Solo existe dentro de la función |

---

## 🧠 Reto extra (opcional) — El Optimizador de Costos

> No resta puntos si no lo haces. Incluye **un concepto que no explicamos** (el punto 4): te toca investigarlo.

Mejora tus funciones **sin romper** las llamadas que ya funcionaban:

1. Haz que `reporte_mensual` devuelva una tupla `(costo_total, numero_de_la_instancia_mas_cara)`.
2. Agrega a `reporte_mensual` un parámetro opcional `presupuesto` con valor por defecto `None`. Si se pasa y el total lo supera, la propia función imprime la alerta.
3. Haz que `reporte_mensual([])` no falle y devuelva `(0, None)`.
4. Investiga qué es un **docstring** y documenta tus dos funciones. Comprueba el resultado con `help(calcular_costo_instancia)`.

Valor devuelto esperado por `reporte_mensual([120, 50, 700], presupuesto=35)`: `(40.0, 3)`.

**Preguntas para pensar:**

- ¿Por qué es mejor que `calcular_costo_instancia` **devuelva** el valor en lugar de imprimirlo?
- ¿Dónde debe vivir la regla del descuento: en `calcular_costo_instancia` o en `reporte_mensual`? Justifica tu decisión.

📚 Dónde investigar: [Cadenas de documentación — tutorial oficial de Python](https://docs.python.org/es/3/tutorial/controlflow.html#documentation-strings). Los verás a fondo en el módulo 03.

<details>
<summary>💡 Pista</summary>

Para saber si se pasó un presupuesto, compara con `None`: `if presupuesto is not None:`.

</details>

---

## 🧠 Reto extra 2 (opcional) — La Biblioteca Crece

> No resta puntos si no lo haces. Usa solo lo que ya conoces: es la biblioteca del [gran integrador de estructuras](../../01_fundamentos/01_estructuras_de_datos/05_gran_integrador/challenge.md), ahora con funciones y bucles.

```python
biblioteca = {
    "LIB001": ("Cien Años de Soledad", "García Márquez", 1967, "Realismo mágico"),
    "LIB002": ("El Principito", "Antoine de Saint-Exupéry", 1943, "Fantasía"),
    "LIB003": ("1984", "George Orwell", 1949, "Distopía"),
    "LIB004": ("El Hobbit", "J. R. R. Tolkien", 1937, "Fantasía"),
}
libros_prestados = []
historial = {}
```

1. `generos_disponibles()`: devuelve el set de géneros, generado **automáticamente** a partir de `biblioteca`.
2. `prestar_libro(id_libro)`: si ya está prestado, lo avisa; si no existe, también; si no, imprime sus datos, lo agrega a `libros_prestados` y suma 1 en `historial`.
3. `devolver_libro(id_libro)`: lo quita de `libros_prestados`. Si no estaba prestado, lo avisa **sin lanzar error**.
4. Las dos funciones deben aceptar el ID en minúsculas (`"lib001"`).
5. `disponibles_por_genero()`: devuelve un diccionario `género -> [títulos]` con **solo** los libros que no están prestados.

Pruébalo con esta secuencia:

```python
prestar_libro("LIB001")
prestar_libro("LIB001")   # ya está prestado
devolver_libro("LIB001")
prestar_libro("lib001")   # debe funcionar
devolver_libro("LIB003")  # no estaba prestado
print(historial)
print(disponibles_por_genero())
```

Las dos últimas líneas deben imprimir:

```
{'LIB001': 2}
{'Fantasía': ['El Principito', 'El Hobbit'], 'Distopía': ['1984']}
```
