# 🛡️ Reto 2 — Excepciones: El Servidor Resiliente

> **Objetivo:** Evitar que tu programa se detenga cuando recibe un dato inválido, y avisar con claridad de qué salió mal.

---

## Antes de empezar

**Necesitas saber:** [funciones](../01_funciones/challenge.md) con `return`, bucles `for` con `break` y conversión de tipos con `int()`.

**Calentamiento** (por escrito y sin mirar apuntes):

1. ¿Qué diferencia hay entre `print` y `return`?
2. ¿Qué devuelve una función que no tiene `return`?
3. ¿Qué diferencia hay entre un parámetro y un argumento?

---

## 1. Explicación

Para cada ejemplo: **predice** qué imprime, ejecútalo y compara.

### 1.1 Qué es una excepción

Cuando Python no puede ejecutar una instrucción, **lanza una excepción** y el programa se detiene. Ya has visto varias: `TypeError` al modificar una tupla, `KeyError` al pedir una clave que no existe, `NameError` al usar una variable que no existe.

```python
edad = int("veinte")
print("Esta línea no se ejecuta")
```

```
ValueError: invalid literal for int() with base 10: 'veinte'
```

El mensaje real ocupa varias líneas (el *traceback*). La **última** es la importante: dice el **tipo** de error y el **motivo**.

### 1.2 `try` / `except`: capturar el error

El código que puede fallar va en `try`. Si lanza una excepción del tipo indicado, se ejecuta el `except` y el programa **continúa**.

```python
try:
    edad = int("veinte")
    print("Conversión correcta")
except ValueError:
    print("Eso no es un número")

print("El programa sigue")
```

```
Eso no es un número
El programa sigue
```

Cuando una línea del `try` falla, el resto del `try` se salta: por eso no se imprime `Conversión correcta`.

### 1.3 Leer el mensaje del error con `as`

```python
try:
    edad = int("veinte")
except ValueError as error:
    print(f"Error: {error}")
```

```
Error: invalid literal for int() with base 10: 'veinte'
```

### 1.4 `raise`: lanzar tú una excepción

Hay datos que Python acepta pero que para tu programa no tienen sentido. `raise` lanza una excepción con el mensaje que tú decidas.

```python
def registrar_edad(edad):
    if edad < 0:
        raise ValueError("La edad no puede ser negativa")
    return edad

try:
    registrar_edad(-5)
except ValueError as error:
    print(f"Error: {error}")
```

```
Error: La edad no puede ser negativa
```

La función **detecta** el problema y lo lanza; quien la llama **decide** qué hacer con él.

### 1.5 Varios `except`: el orden importa

Python revisa los `except` de arriba hacia abajo y entra en el **primero** que coincide. `Exception` coincide con casi cualquier error, así que debe ir **al final**.

```python
def dividir(texto_a, texto_b):
    try:
        resultado = int(texto_a) / int(texto_b)
        print(resultado)
    except ValueError:
        print("Los dos valores deben ser números")
    except Exception as error:
        print(f"Otro error: {error}")

dividir("10", "2")
dividir("diez", "2")
dividir("10", "0")
```

```
5.0
Los dos valores deben ser números
Otro error: division by zero
```

### 1.6 `else` y `finally`

- `else` se ejecuta solo si el `try` **no** lanzó ninguna excepción.
- `finally` se ejecuta **siempre**, haya error o no.

```python
def convertir(texto):
    try:
        numero = int(texto)
    except ValueError:
        print("No es un número")
    else:
        print(f"Número válido: {numero}")
    finally:
        print("Intento terminado")

convertir("42")
convertir("abc")
```

```
Número válido: 42
Intento terminado
No es un número
Intento terminado
```

### 1.7 Lo que no debes hacer

Un `except:` sin tipo captura **todo**, incluidos errores de programación que deberías ver y corregir (un nombre mal escrito, por ejemplo). Captura solo los errores que **esperas** y sabes manejar.

---

## 2. Práctica guiada

Completa los huecos (`___`) y compara con la salida esperada.

```python
def leer_cantidad(texto):
    cantidad = int(texto)
    if cantidad <= 0:
        ___ ValueError("La cantidad debe ser mayor que 0")
    return cantidad

for entrada in ["3", "tres", "-1"]:
    ___:
        cantidad = leer_cantidad(entrada)
    ___ ValueError ___ error:
        print(f"Entrada inválida: {error}")
    ___:
        print(f"Cantidad: {cantidad}")
```

```
Cantidad: 3
Entrada inválida: invalid literal for int() with base 10: 'tres'
Entrada inválida: La cantidad debe ser mayor que 0
```

<details>
<summary>✅ Respuestas</summary>

`raise`, `try`, `except ValueError as error`, `else`.

</details>

---

## 3. Reto — El servidor resiliente

Ahora tú solo, sin código de ejemplo. Escribe tu solución en `solucion.py`.

Vas a simular intentos de conexión a un servidor por un puerto numérico. Para no escribir en el teclado cada vez, las entradas del usuario van en una lista:

```python
entradas = ["ocho", "70000", "443"]
```

1. Crea la función `validar_puerto(texto)`. Debe convertir el texto a entero con `int()` (si no es un número, `int()` lanzará `ValueError` por sí solo) y **devolver** el puerto.
2. Un puerto es válido solo si está entre **1 y 65535**. Si no lo está, la función debe lanzar una `Exception` con el mensaje `Puerto X fuera de rango (1-65535)`, donde `X` es el puerto recibido.
3. Recorre `entradas`. Para cada una, llama a `validar_puerto` dentro de un `try`:
   - si lanza `ValueError`, imprime `Error: El puerto debe ser un número entero.`;
   - si lanza otra excepción, imprime `Error: ` seguido de su mensaje;
   - si no hubo error, imprime `✅ Conectado al puerto X` y **deja de pedir puertos**;
   - pase lo que pase, imprime `Intento de conexión finalizado.`
4. Si se agotan las entradas sin conectar, imprime `Demasiados intentos. Abortando.` Compruébalo con `entradas = ["a", "0", "99999"]`.

## Resultado esperado

Con `entradas = ["ocho", "70000", "443"]`:

```
Error: El puerto debe ser un número entero.
Intento de conexión finalizado.
Error: Puerto 70000 fuera de rango (1-65535)
Intento de conexión finalizado.
✅ Conectado al puerto 443
Intento de conexión finalizado.
```

Con `entradas = ["a", "0", "99999"]`:

```
Error: El puerto debe ser un número entero.
Intento de conexión finalizado.
Error: Puerto 0 fuera de rango (1-65535)
Intento de conexión finalizado.
Error: Puerto 99999 fuera de rango (1-65535)
Intento de conexión finalizado.
Demasiados intentos. Abortando.
```

## Rúbrica

| Criterio | Puntos |
|---|---|
| `validar_puerto` devuelve el entero y lanza la excepción de rango con `raise` | 2.5 |
| `except ValueError` antes de `except Exception as ...` | 2 |
| `else` para el caso sin error | 1.5 |
| `finally` que se ejecuta en todos los casos | 1.5 |
| Deja de intentar al conectar y avisa si se agotaron los intentos | 1.5 |
| Salida idéntica a la esperada con las dos listas | 1 |
| **Total** | **10** |

## Conceptos clave

| Concepto | Descripción |
|---|---|
| Excepción | Error en tiempo de ejecución que detiene el programa si nadie lo captura |
| `try / except Tipo` | Captura un tipo concreto de error y permite continuar |
| `except Tipo as e` | Da acceso al mensaje del error |
| `raise Tipo("mensaje")` | Lanza una excepción |
| Orden de los `except` | Del más específico al más general |
| `else` | Se ejecuta solo si no hubo error |
| `finally` | Se ejecuta siempre |

---

## 🧠 Reto extra (opcional) — El catálogo de errores

> No resta puntos si no lo haces. Incluye **un concepto que no explicamos** (el punto 2): te toca investigarlo.

1. Escribe cuatro fragmentos de código que provoquen, cada uno, una excepción distinta: `ValueError`, `KeyError`, `IndexError` y `ZeroDivisionError`. Captura cada una e imprime su tipo y su mensaje.
2. Investiga cómo capturar **dos tipos de excepción en un solo `except`** y úsalo para tratar igual `KeyError` e `IndexError`.

**Preguntas para pensar:**

- ¿Qué pasa si pones `except Exception` **antes** de `except ValueError`? ¿Se ejecuta alguna vez el segundo?
- ¿Qué diferencia hay entre escribir código en el `else` y escribirlo al final del `try`?
- En el reto, las dos situaciones de error se distinguen usando `ValueError` y `Exception`. ¿Qué problema tiene usar `Exception`, que es tan general? Lo resolverás en el [reto de POO](../03_poo/challenge.md) creando tu propia excepción.

📚 Dónde investigar: [Errores y excepciones — tutorial oficial de Python](https://docs.python.org/es/3/tutorial/errors.html)
