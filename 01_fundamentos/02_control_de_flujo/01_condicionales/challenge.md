# 🚦 Reto 1 — Condicionales: La Taquilla del Cine

> **Objetivo:** Hacer que tu programa tome decisiones según el caso con `if`, `elif` y `else`.

---

## Antes de empezar

**Necesitas saber** ([Reto 0 — Primeros pasos](../../00_primeros_pasos/challenge.md)): comparaciones (`==`, `<`, `>=`…), `and`, `or`, `not`, métodos de texto y f-strings.

**No necesitas** bucles ni funciones. Este reto no los usa.

**Calentamiento** (por escrito y sin mirar apuntes):

1. ¿Qué devuelve `5 >= 5 and 3 > 4`? ¿Y `5 >= 5 or 3 > 4`?
2. ¿Qué operador de sets da los elementos que están en uno solo de los dos conjuntos?
3. ¿Qué imprime `print(7 // 2, 7 % 2)`?

---

## 1. Explicación

Para cada ejemplo: **predice** qué imprime, ejecútalo y compara.

### 1.1 `if`: ejecutar solo si se cumple

Después de la condición van dos puntos, y el bloque que depende de ella va **indentado** (4 espacios). Lo que no está indentado se ejecuta siempre.

```python
temperatura = 32

if temperatura > 30:
    print("Hace calor")
    print("Toma agua")

print("Fin")
```

```
Hace calor
Toma agua
Fin
```

Cambia `temperatura` a `20` y vuelve a ejecutar: solo se imprime `Fin`.

### 1.2 `else`: qué hacer si no se cumple

```python
temperatura = 20

if temperatura > 30:
    print("Hace calor")
else:
    print("No hace calor")
```

```
No hace calor
```

### 1.3 `elif`: más de dos casos

Python revisa las condiciones **de arriba hacia abajo** y ejecuta **solo la primera** que se cumple. Las demás ni se evalúan.

```python
temperatura = 35

if temperatura > 30:
    print("Calor")
elif temperatura > 15:
    print("Templado")
else:
    print("Frío")
```

```
Calor
```

`35` también es mayor que `15`, pero ya entró en el primer caso. Por eso **el orden importa**: predice qué pasa si inviertes las dos primeras condiciones, y pruébalo.

### 1.4 Condiciones combinadas

```python
edad = 20
tiene_boleto = True

if edad >= 18 and tiene_boleto:
    print("Puede entrar")

if 13 <= edad <= 17:
    print("Es adolescente")
else:
    print("No es adolescente")
```

```
Puede entrar
No es adolescente
```

`13 <= edad <= 17` es una comparación encadenada: equivale a `edad >= 13 and edad <= 17`.

### 1.5 `if` anidado e `if` independiente

Un `if` dentro de otro solo se evalúa si el de afuera se cumplió. Dos `if` al mismo nivel son independientes: se evalúan los dos.

```python
edad = 70
dia = "martes"

if edad >= 18:
    print("Adulto")
    if edad >= 65:
        print("Adulto mayor")

descuento = 0
if dia == "martes":
    descuento = 10
print(f"Descuento: {descuento}%")
```

```
Adulto
Adulto mayor
Descuento: 10%
```

Regla práctica: usa `elif` cuando los casos se **excluyen** entre sí, y un `if` aparte cuando una regla se aplica **además** de las otras.

---

## 2. Práctica guiada

Completa los huecos (`___`). Después cambia `edad` a `8`, `15` y `70` y comprueba que cada caso da lo esperado.

```python
edad = 20

___ edad < 13:
    print("Eres un niño")
___ edad <= 17:
    print("Eres adolescente")
___:
    print("Eres adulto")
    ___ edad >= 65:
        print("Eres un adulto mayor")
```

| `edad` | Debe imprimir |
|---|---|
| 8 | `Eres un niño` |
| 15 | `Eres adolescente` |
| 20 | `Eres adulto` |
| 70 | `Eres adulto` y `Eres un adulto mayor` |

<details>
<summary>✅ Respuestas</summary>

`if`, `elif`, `else` y, dentro del `else`, otro `if`.

</details>

---

## 3. Reto — La taquilla del cine

Ahora tú solo, sin código de ejemplo. Escribe tu solución en `solucion.py`.

Calcula el precio de un boleto a partir de tres variables: `edad` (entero), `es_estudiante` (booleano) y `dia` (texto).

**Reglas de negocio:**

1. Si la edad es **negativa o mayor a 120**, imprime `Edad inválida` y **no** calcules precio.
2. Menores de 13 años: `$50`.
3. De 65 años en adelante: `$60`.
4. Cualquier otra edad: `$100`; pero si **es estudiante y tiene 25 años o menos**, `$80`.
5. Si `dia` es `"miércoles"`, el precio final se reduce **a la mitad**. Aplica a todos. Usa división entera (`//`) para que el precio siga siendo un entero.

Como todavía no usamos bucles, prueba cada caso cambiando el valor de las tres variables y volviendo a ejecutar.

## Resultado esperado

Tu programa debe dar exactamente esto en cada caso:

| `edad` | `es_estudiante` | `dia` | Imprime |
|---|---|---|---|
| 8 | `False` | `"lunes"` | `$50` |
| 70 | `False` | `"miércoles"` | `$30` |
| 20 | `True` | `"lunes"` | `$80` |
| 30 | `True` | `"miércoles"` | `$50` |
| 40 | `False` | `"lunes"` | `$100` |
| -3 | `False` | `"lunes"` | `Edad inválida` |

## Rúbrica

| Criterio | Puntos |
|---|---|
| Los seis casos de prueba dan el resultado esperado (1 punto cada uno) | 6 |
| La validación de edad va primero y evita calcular el precio | 1 |
| Usa `elif` para los casos que se excluyen | 1 |
| El descuento del miércoles es un `if` aparte, aplicado sobre el precio ya calculado | 2 |
| **Total** | **10** |

## Conceptos clave

| Concepto | Descripción |
|---|---|
| `if` | Ejecuta el bloque indentado si la condición es `True` |
| `elif` | Otra condición, que solo se revisa si las anteriores fueron `False` |
| `else` | Bloque por defecto si ninguna condición se cumplió |
| Orden | Se ejecuta solo la **primera** condición verdadera |
| `and` / `or` | Combinan condiciones |
| `a <= x <= b` | Comparación encadenada |
| `if` anidado | Un `if` dentro de otro |

---

## 🧠 Reto extra (opcional) — Taquilla a prueba de todo

> No resta puntos si no lo haces. Incluye **un concepto que no explicamos** (el punto 3): te toca investigarlo.

1. Haz que `"Miércoles"`, `"MIÉRCOLES"` y `" miércoles "` también cuenten para el descuento.
2. Responde en un comentario: si evalúas `edad >= 13` **antes** que `edad >= 65`, ¿qué precio paga alguien de 70 años? ¿Por qué?
3. Investiga la **expresión condicional** de Python (`valor_a if condición else valor_b`) y úsala para guardar en una variable el texto `"con descuento"` o `"precio normal"` según el día.

📚 Dónde investigar: [Expresiones condicionales — referencia de Python](https://docs.python.org/es/3/reference/expressions.html#conditional-expressions)
