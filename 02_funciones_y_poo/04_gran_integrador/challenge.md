# 🏆 Reto Final — Gran Integrador: Sistema de Análisis de Texto

> **Objetivo:** Combinar funciones, excepciones y POO en un único programa robusto.

---

## Antes de empezar

**Necesitas saber** (retos 1 a 3 de este módulo y el [módulo 01](../../01_fundamentos/README.md)). Este reto **no introduce sintaxis nueva**: lo nuevo es combinarla.

**Calentamiento** (por escrito y sin mirar apuntes):

1. Clase, instancia, atributo y método: define cada uno con un ejemplo.
2. ¿Cómo creas una excepción propia? ¿Para qué sirve frente a usar `Exception`?
3. Escribe de memoria el patrón para contar con un diccionario cuántas veces aparece cada palabra de una lista.

---

## 1. Explicación

### 1.1 Una clase que valida y avisa con excepciones

El reparto de responsabilidades que vas a practicar:

- **La clase detecta** el problema y lanza una excepción con `raise`. No imprime nada.
- **Quien usa la clase decide** qué hacer, con `try / except`.

Predice qué imprime, ejecútalo y compara.

```python
class StockInsuficienteError(Exception):
    pass

class Almacen:
    def __init__(self, existencias):
        self.existencias = existencias

    def consultar(self, producto):
        if producto == "":
            raise ValueError("El nombre del producto está vacío")
        return self.existencias.get(producto, 0)

    def vender(self, producto, cantidad):
        disponible = self.consultar(producto)
        if cantidad > disponible:
            raise StockInsuficienteError(f"Solo hay {disponible} de {producto}")
        self.existencias[producto] = disponible - cantidad

    def mas_abundantes(self, n):
        pares = []
        for producto, cantidad in self.existencias.items():
            pares.append((cantidad, producto))
        return sorted(pares, reverse=True)[:n]

almacen = Almacen({"pan": 5, "leche": 12, "café": 2})

almacen.vender("pan", 3)
print(almacen.consultar("pan"))
print(almacen.mas_abundantes(2))

try:
    almacen.vender("café", 10)
except StockInsuficienteError as error:
    print(f"Venta rechazada: {error}")

try:
    almacen.consultar("")
except ValueError as error:
    print(f"Error controlado: {error}")
```

```
2
[(12, 'leche'), (2, 'pan')]
Venta rechazada: Solo hay 2 de café
Error controlado: El nombre del producto está vacío
```

Fíjate en tres cosas:

- `vender` **reutiliza** `consultar` en lugar de repetir su lógica. Por eso también valida el nombre vacío sin escribirlo dos veces.
- Las tuplas `(cantidad, producto)` llevan la cantidad **primero** para que `sorted()` ordene por ella. Si dos empatan, compara el segundo elemento.
- Cada error tiene su propio tipo, así que se puede capturar uno sin capturar el otro.

---

## 2. Práctica guiada

Aquí no hay huecos: **modifica** el ejemplo del almacén.

1. Haz que `vender` lance `ValueError` con el mensaje `La cantidad debe ser mayor que 0` si la cantidad es menor o igual a `0`.
2. Agrega el método `total()`, que devuelva la suma de todas las existencias.

Pruébalo, con el almacén recién creado, con este código:

```python
print(almacen.total())

try:
    almacen.vender("pan", 0)
except ValueError as error:
    print(f"Error controlado: {error}")
```

Salida esperada:

```
19
Error controlado: La cantidad debe ser mayor que 0
```

---

## 3. Reto — El analista de texto

Ahora tú solo, sin código de ejemplo. Escribe tu solución en `solucion.py`.

1. Crea la excepción propia `TextoVacioError`.
2. Crea la clase `AnalistaDeTexto`. Su constructor recibe un texto y lo guarda en el atributo `texto`. Si el texto está vacío o solo tiene espacios, lanza `TextoVacioError` con el mensaje `El texto está vacío`.
3. Método `palabras()`: devuelve la lista de palabras del texto, en minúsculas y **sin signos de puntuación**. Los signos a quitar son estos:

   ```python
   SIGNOS = [".", ",", ";", ":", "!", "?", "¡", "¿"]
   ```

4. Método `frecuencias()`: devuelve un diccionario `palabra -> veces que aparece`. Debe reutilizar `palabras()`.
5. Método `contar_palabra(palabra_objetivo)`: devuelve cuántas veces aparece esa palabra (`0` si no aparece). Si `palabra_objetivo` es un texto vacío, lanza `ValueError` con el mensaje `No se puede buscar una palabra vacía`. Debe reutilizar `frecuencias()`.
6. Método `top(n)`: devuelve una lista con las `n` palabras más frecuentes, como tuplas `(veces, palabra)` de mayor a menor. Si `n` es menor o igual a `0`, lanza `ValueError` con el mensaje `n debe ser mayor que 0`.

### La prueba

Copia esta prueba al final de tu archivo:

```python
texto = "Spark es rápido. Spark es distribuido, y Spark es open source."
analista = AnalistaDeTexto(texto)

print(analista.contar_palabra("rápido"))
print(analista.contar_palabra("spark"))
print(analista.contar_palabra("python"))
print(analista.top(2))

try:
    analista.contar_palabra("")
except ValueError as error:
    print(f"Error controlado: {error}")

try:
    analista.top(0)
except ValueError as error:
    print(f"Error controlado: {error}")

try:
    AnalistaDeTexto("   ")
except TextoVacioError as error:
    print(f"Error controlado: {error}")
```

## Resultado esperado

```
1
3
0
[(3, 'spark'), (3, 'es')]
Error controlado: No se puede buscar una palabra vacía
Error controlado: n debe ser mayor que 0
Error controlado: El texto está vacío
```

## Rúbrica

| Criterio | Puntos |
|---|---|
| `TextoVacioError` propia, lanzada desde el constructor | 1.5 |
| `palabras()`: minúsculas y sin puntuación (`"rápido."` cuenta como `"rápido"`) | 2 |
| `frecuencias()` con el patrón de conteo en diccionario | 1.5 |
| `contar_palabra()` valida la palabra vacía y reutiliza `frecuencias()` | 1.5 |
| `top(n)` ordena con tuplas y valida `n` | 2 |
| Los métodos devuelven valores y lanzan excepciones; no imprimen | 1 |
| Salida idéntica a la esperada | 0.5 |
| **Total** | **10** |

## Conceptos integrados

| Concepto | Aplicación en este reto |
|---|---|
| `class` | `AnalistaDeTexto` agrupa el texto y lo que se puede hacer con él |
| Métodos que se reutilizan | `contar_palabra` → `frecuencias` → `palabras` |
| Excepción propia | `TextoVacioError` |
| `raise` | La clase avisa de un dato inválido |
| `try / except` | Quien usa la clase decide qué hacer con el error |
| Diccionarios y tuplas | Conteo de frecuencias y ordenamiento |

---

## 🧠 Reto extra (opcional) — Analista de Texto Pro

> No resta puntos si no lo haces. Incluye **un concepto que no explicamos** (el punto 2): te toca investigarlo.

1. **Palabras a ignorar:** agrega a `frecuencias()` y a `top()` un parámetro opcional `ignorar` (un set de palabras) para excluirlas. `analista.top(2, ignorar={"es", "y"})` debe empezar por `(3, 'spark')`.
2. **Desempate a tu elección:** `"spark"` y `"es"` empatan con 3, y el orden actual es el que resulta de comparar tuplas. Investiga el parámetro `key` de `sorted()` y haz que, en caso de empate, las palabras salgan en orden alfabético.

**Pregunta para pensar:** ¿qué criterio de desempate tiene más sentido para un usuario: alfabético u orden de aparición en el texto? ¿Por qué?

📚 Dónde investigar: [Cómo ordenar: funciones clave — documentación oficial de Python](https://docs.python.org/es/3/howto/sorting.html#key-functions)
