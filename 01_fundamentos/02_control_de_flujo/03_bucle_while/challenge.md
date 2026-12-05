# ⏳ Reto 3 — Bucle `while`: ¿Cuántas vueltas?

> **Objetivo:** Repetir una acción mientras se cumpla una condición, cuando no sabes de antemano cuántas vueltas serán.

---

## Antes de empezar

**Necesitas saber:** [condicionales](../01_condicionales/challenge.md) y el [bucle `for`](../02_bucle_for/challenge.md) con acumuladores.

**No necesitas** funciones. Este reto no las usa.

**Calentamiento** (por escrito y sin mirar apuntes):

1. ¿Qué números genera `range(1, 4)`?
2. Para encontrar el máximo de una lista con un `for`, ¿con qué valor inicializas la variable y por qué?
3. Escribe de memoria el patrón para contar con un diccionario cuántas veces aparece cada elemento de una lista.

---

## 1. Explicación

Para cada ejemplo: **predice** qué imprime, ejecútalo y compara.

### 1.1 `while`: repetir mientras la condición sea verdadera

El `while` revisa la condición **antes de cada vuelta**. Si es `True`, ejecuta el bloque y vuelve a revisar. Si es `False`, sigue con lo que hay después.

```python
energia = 3

while energia > 0:
    print(f"Energía: {energia}")
    energia -= 1

print("Sin energía")
```

```
Energía: 3
Energía: 2
Energía: 1
Sin energía
```

### 1.2 El bucle infinito

Algo dentro del bucle **tiene que cambiar** lo que la condición revisa. Si quitas `energia -= 1` del ejemplo anterior, la condición nunca deja de cumplirse y el programa no termina.

> ⚠️ Si tu programa se queda trabado, detenlo con `Ctrl + C` en la terminal.

### 1.3 `for` o `while`

| Usa `for` cuando… | Usa `while` cuando… |
|---|---|
| Sabes sobre qué vas a iterar: una lista, un `range` | No sabes cuántas vueltas serán |
| "Para cada elemento, haz esto" | "Repite hasta que pase esto" |

Este ejemplo no se puede escribir de forma natural con `for`, porque el número de vueltas depende del resultado:

```python
bacterias = 1
horas = 0

while bacterias < 100:
    bacterias *= 2
    horas += 1

print(f"{bacterias} bacterias en {horas} horas")
```

```
128 bacterias en 7 horas
```

Hay dos variables que cambian: `bacterias` controla **cuándo parar** y `horas` **cuenta las vueltas**.

### 1.4 `while` con un `if` dentro

```python
numero = 10
pasos = 0

while numero != 1:
    if numero % 2 == 0:
        numero = numero // 2
    else:
        numero = numero - 1
    pasos += 1

print(pasos)
```

```
4
```

Sigue a mano el valor de `numero` en cada vuelta: `10 → 5 → 4 → 2 → 1`.

---

## 2. Práctica guiada

Completa los huecos (`___`) y compara con la salida esperada.

```python
contador = 5

___ contador > 0:
    print(contador)
    contador ___ 1

print("¡Despegue!")
```

```
5
4
3
2
1
¡Despegue!
```

<details>
<summary>✅ Respuestas</summary>

`while contador > 0:` y `contador -= 1`.

</details>

---

## 3. Reto — ¿Cuántas vueltas?

Ahora tú solo, sin código de ejemplo. Escribe tu solución en `solucion.py`.

### Parte A — La meta de ahorro

Quieres juntar **$10,000**. Empiezas con `$0`. Cada mes, **primero** tu saldo gana un **2 % de interés** y **después** depositas **$1,500**.

1. Calcula en cuántos meses alcanzas la meta y con cuánto dinero terminas. Imprime el saldo con dos decimales.

### Parte B — La conjetura de Collatz

Empieza con un número `n`:

- Si es par, divídelo entre 2 (con división entera).
- Si es impar, multiplícalo por 3 y súmale 1.
- Repite **hasta llegar a 1**.

2. Cuenta cuántos pasos toma y cuál fue el **valor más alto** que alcanzó en el camino (incluye el valor inicial). Pruébalo con `n = 6` y con `n = 27`.
3. Con `n = 0` tu programa se queda en un bucle infinito. Agrega una validación **antes** del `while`: si `n` es menor que 1, imprime `n debe ser mayor que 0` y no entres al bucle.

## Resultado esperado

Parte A:

```
Meta alcanzada en 7 meses con $11151.43
```

Parte B, según el valor de `n`:

| `n` | Imprime |
|---|---|
| 6 | `n = 6 → 8 pasos, máximo 16` |
| 27 | `n = 27 → 111 pasos, máximo 9232` |
| 0 | `n debe ser mayor que 0` |

## Rúbrica

| Criterio | Puntos |
|---|---|
| Parte A: la condición del `while` depende del saldo, no de un número fijo de meses | 2 |
| Parte A: interés antes del depósito y resultado correcto | 2 |
| Parte B: pasos correctos para 6 y 27 | 2 |
| Parte B: máximo correcto, con el patrón "mayor hasta ahora" | 2 |
| Parte B: validación de `n` antes del bucle | 2 |
| **Total** | **10** |

## Conceptos clave

| Concepto | Descripción |
|---|---|
| `while condición:` | Repite el bloque mientras la condición sea `True` |
| Actualizar el estado | Algo dentro del bucle debe acercarte a que la condición sea `False` |
| Bucle infinito | La condición nunca deja de cumplirse; se detiene con `Ctrl + C` |
| Contador de vueltas | Variable aparte que suma 1 en cada vuelta |
| `for` vs `while` | `for` si sabes sobre qué iteras; `while` si repites hasta que algo pase |

---

## 🧠 Reto extra (opcional) — El cambio exacto

> No resta puntos si no lo haces. Incluye **un concepto que no explicamos** (el punto 2): te toca investigarlo.

Un cajero debe entregar `$1870` usando la menor cantidad de billetes y monedas:

```python
monto = 1870
denominaciones = [500, 200, 100, 50, 20, 10]
```

1. Para cada denominación, usa un `while` que la entregue mientras quepa en lo que falta. Imprime solo las que se usaron.
2. Investiga la función `divmod()` y resuélvelo otra vez **sin** `while`. ¿Cuál de las dos versiones se lee mejor?

**Resultado esperado:**

```
3 de $500
1 de $200
1 de $100
1 de $50
1 de $20
```

**Pregunta para pensar:** ¿por qué la meta de ahorro y Collatz no se resuelven de forma natural con un `for`, y el cambio exacto sí admite una solución sin `while`?

📚 Dónde investigar: [`divmod()` — funciones integradas de Python](https://docs.python.org/es/3/library/functions.html#divmod)
