# 🔄 Reto 2 — Bucle `for`: El Boletín de Calificaciones

> **Objetivo:** Recorrer colecciones y calcular resultados acumulando valores en cada vuelta.

---

## Antes de empezar

**Necesitas saber:** [condicionales](../01_condicionales/challenge.md) y las cuatro [estructuras de datos](../../01_estructuras_de_datos/01_listas/challenge.md).

**No necesitas** funciones. Este reto no las usa.

**Calentamiento** (por escrito y sin mirar apuntes):

1. En un `if / elif / else`, ¿cuántos bloques se ejecutan como máximo?
2. ¿Cuándo usas un `if` aparte en vez de un `elif`?
3. ¿Qué devuelve `d.get("x", 0)` si `"x"` no está en `d`?

---

## 1. Explicación

Para cada ejemplo: **predice** qué imprime, ejecútalo y compara.

### 1.1 Recorrer una lista

El `for` repite el bloque indentado **una vez por cada elemento**. En cada vuelta, la variable toma el siguiente valor.

```python
frutas = ["manzana", "pera", "uva"]

for fruta in frutas:
    print(fruta.upper())

print("Fin")
```

```
MANZANA
PERA
UVA
Fin
```

### 1.2 Acumulador y contador

Para calcular algo "sobre todos" se crea una variable **antes** del bucle y se actualiza en cada vuelta. Si suma valores es un acumulador; si suma de uno en uno, un contador.

```python
precios = [10, 25, 5, 40]

total = 0
caros = 0

for precio in precios:
    total += precio
    if precio > 20:
        caros += 1

print(total)
print(caros)
```

```
80
2
```

### 1.3 El mayor hasta ahora

Para encontrar el máximo sin `max()`: guarda un candidato (empieza con el **primer** elemento) y cámbialo cuando encuentres uno mejor.

```python
precios = [10, 25, 5, 40]

mayor = precios[0]

for precio in precios:
    if precio > mayor:
        mayor = precio

print(mayor)
```

```
40
```

Si inicializaras `mayor = 0` y todos los valores fueran negativos, el resultado sería `0`, que ni siquiera está en la lista. Por eso se empieza con el primer elemento.

### 1.4 `range()`: repetir N veces

`range(n)` genera los números de `0` a `n - 1`. `range(a, b)` va de `a` a `b - 1`.

```python
for numero in range(3):
    print(numero)

for numero in range(1, 4):
    print(numero * 10)
```

```
0
1
2
10
20
30
```

### 1.5 `enumerate()`: el elemento y su número

Cuando necesitas la posición además del valor. `start=1` hace que empiece a contar en 1.

```python
frutas = ["manzana", "pera", "uva"]

for numero, fruta in enumerate(frutas, start=1):
    print(f"{numero}. {fruta}")
```

```
1. manzana
2. pera
3. uva
```

### 1.6 Comparar con el elemento anterior

Si necesitas dos elementos a la vez (el actual y el anterior), recorre **los índices**. Empieza en `1` para que el anterior exista.

```python
temperaturas = [20, 24, 19, 30]

for i in range(1, len(temperaturas)):
    diferencia = temperaturas[i] - temperaturas[i - 1]
    print(f"Día {i} → Día {i + 1}: {diferencia}")
```

```
Día 1 → Día 2: 4
Día 2 → Día 3: -5
Día 3 → Día 4: 11
```

### 1.7 Recorrer tuplas y diccionarios

Si cada elemento es una tupla, puedes desempaquetarla en el propio `for`. `.items()` da los pares `(clave, valor)` de un diccionario.

```python
ruta = (("CDMX", 19.4), ("Mérida", 20.9))

for ciudad, latitud in ruta:
    print(ciudad, latitud)

precios = {"pan": 12, "leche": 28}

for producto, precio in precios.items():
    print(f"{producto}: ${precio}")
```

```
CDMX 19.4
Mérida 20.9
pan: $12
leche: $28
```

### 1.8 Contar con un diccionario

Un patrón que usarás constantemente: contar cuántas veces aparece cada cosa. La clave es la cosa; el valor, cuántas veces va.

```python
votos = ["rojo", "azul", "rojo", "verde", "rojo"]

conteo = {}

for voto in votos:
    conteo[voto] = conteo.get(voto, 0) + 1

print(conteo)
```

```
{'rojo': 3, 'azul': 1, 'verde': 1}
```

`conteo.get(voto, 0)` devuelve cuántas veces iba (o `0` si es la primera vez), y a eso se le suma `1`.

---

## 2. Práctica guiada

Completa los huecos (`___`) y compara con la salida esperada.

```python
numeros = [12, 5, 8, 21, 30, 7]

# a) Suma solo los pares (un número es par si el resto de dividirlo entre 2 es 0)
suma_pares = ___

for numero in ___:
    if numero ___ 2 == 0:
        suma_pares ___ numero

print(f"Suma de pares: {suma_pares}")

# b) Encuentra el menor sin usar min()
menor = numeros[___]

for numero in numeros:
    if numero ___ menor:
        menor = ___

print(f"Menor: {menor}")
```

```
Suma de pares: 50
Menor: 5
```

<details>
<summary>✅ Respuestas</summary>

- a) `suma_pares = 0`, `for numero in numeros:`, `numero % 2 == 0`, `suma_pares += numero`
- b) `numeros[0]`, `numero < menor`, `menor = numero`

</details>

---

## 3. Reto — El boletín de calificaciones

Ahora tú solo, sin código de ejemplo. Escribe tu solución en `solucion.py`.

```python
calificaciones = [85, 92, 58, 74, 100, 63, 49, 88]
```

**Restricción:** no puedes usar `sum()`, `max()` ni `min()`. Todo se calcula con bucles `for` y acumuladores.

1. Imprime cada calificación numerada desde 1, con ✅ si aprobó (`>= 60`) o ❌ si no.
2. Calcula e imprime el **promedio**.
3. Calcula e imprime la calificación **más alta** y la **más baja**.
4. Cuenta e imprime cuántos alumnos **aprobaron**.
5. Detecta las **caídas bruscas**: cuando un alumno sacó **más de 20 puntos menos** que el alumno anterior.

## Resultado esperado

```
Alumno 1: 85 ✅
Alumno 2: 92 ✅
Alumno 3: 58 ❌
Alumno 4: 74 ✅
Alumno 5: 100 ✅
Alumno 6: 63 ✅
Alumno 7: 49 ❌
Alumno 8: 88 ✅
Promedio: 76.125
Máxima: 100 | Mínima: 49
Aprobados: 6
Caída brusca: Alumno 2 → Alumno 3 (-34)
Caída brusca: Alumno 5 → Alumno 6 (-37)
```

## Rúbrica

| Criterio | Puntos |
|---|---|
| Paso 1: listado numerado con `enumerate()` y el símbolo correcto | 2 |
| Paso 2: promedio con acumulador (sin `sum()`) | 2 |
| Paso 3: máxima y mínima inicializadas con el primer elemento | 2 |
| Paso 4: contador de aprobados | 1.5 |
| Paso 5: caídas bruscas comparando con el elemento anterior | 2.5 |
| **Total** | **10** |

## Conceptos clave

| Concepto | Sintaxis | Descripción |
|---|---|---|
| Recorrer | `for x in coleccion:` | Una vuelta por cada elemento |
| Acumulador | `total += x` | Variable que guarda un resultado parcial |
| Mejor hasta ahora | `if x > mayor: mayor = x` | Máximo o mínimo sin funciones integradas |
| Repetir N veces | `range(n)` / `range(a, b)` | Números de `0` a `n-1` / de `a` a `b-1` |
| Posición y valor | `enumerate(lista, start=1)` | Da el número y el elemento |
| Por índices | `range(1, len(lista))` | Para comparar con `lista[i - 1]` |
| Diccionarios | `for k, v in d.items():` | Recorre pares clave-valor |
| Contar | `d[x] = d.get(x, 0) + 1` | Cuántas veces aparece cada cosa |

---

## 🧠 Reto extra (opcional) — Votación

> No resta puntos si no lo haces. Incluye **un concepto que no explicamos** (el punto 3): te toca investigarlo.

```python
votos = ["ana", "luis", "ana", "carla", "luis", "ana", "carla", "ana"]
```

1. Cuenta los votos de cada candidato con un diccionario.
2. Encuentra al ganador recorriendo el diccionario (sin `max()`).
3. Investiga qué es una **comprensión de listas** y úsala para crear, en una línea, la lista de calificaciones aprobadas del reto principal.

**Resultado esperado:**

```
{'ana': 4, 'luis': 2, 'carla': 2}
Ganador: ana con 4 votos
[85, 92, 74, 100, 63, 88]
```

**Pregunta para pensar:** recorre `[1, 2, 2, 3]` con un `for` y, dentro del bucle, quita los `2` con `.remove()`. ¿Qué queda? ¿Por qué no es buena idea modificar una lista mientras la recorres?

📚 Dónde investigar: [Comprensión de listas — tutorial oficial de Python](https://docs.python.org/es/3/tutorial/datastructures.html#list-comprehensions). La verás a fondo en el módulo 03.
