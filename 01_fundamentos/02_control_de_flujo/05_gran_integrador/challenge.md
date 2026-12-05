# 🏆 Reto Final — Gran Integrador: Sistema Bancario Básico

> **Objetivo:** Combinar condicionales, `while`, `for`, `break`/`continue` y estructuras de datos en un mismo programa.

---

## Antes de empezar

**Necesitas saber** (retos 1 a 4 de esta sección y las [estructuras de datos](../../01_estructuras_de_datos/05_gran_integrador/challenge.md)). Este reto **no introduce sintaxis nueva**: lo nuevo es combinarla.

**No necesitas** funciones. Este reto no las usa.

**Calentamiento** (por escrito y sin mirar apuntes):

1. ¿Qué diferencia hay entre `break` y `continue`?
2. ¿Para qué sirve una variable bandera?
3. Tienes `pares = [("a", 1), ("b", 2)]`. Escribe un `for` que imprima cada letra con su número, desempaquetando la tupla.

---

## 1. Explicación

### 1.1 Un programa que procesa acciones

Muchos programas son un bucle que recibe una acción, decide qué hacer y actualiza un **estado** (aquí, el crédito). Para probarlo sin escribir en el teclado cada vez, las acciones van en una lista de tuplas `(acción, valor)` y se recorren con un índice.

Predice qué imprime, ejecútalo y compara.

```python
credito = 0
acciones = [("moneda", 10), ("moneda", 5), ("comprar", 12),
            ("comprar", 12), ("salir", 0), ("moneda", 10)]

posicion = 0
activa = True

while activa and posicion < len(acciones):
    accion, valor = acciones[posicion]
    posicion += 1

    if accion == "moneda":
        credito += valor
        print(f"Crédito: ${credito}")
    elif accion == "comprar":
        if valor > credito:
            print("Crédito insuficiente")
            continue
        credito -= valor
        print(f"Compra de ${valor}. Crédito: ${credito}")
    elif accion == "salir":
        print(f"Cambio: ${credito}")
        activa = False
    else:
        print("Acción no reconocida")
```

```
Crédito: $10
Crédito: $15
Compra de $12. Crédito: $3
Crédito insuficiente
Cambio: $3
```

Tres cosas en las que fijarte:

- **La condición del `while` tiene dos partes.** `activa` permite salir cuando el usuario lo pide; `posicion < len(acciones)` evita un error si las acciones se acaban sin un `"salir"`.
- **`posicion += 1` va al principio** del bloque. Si estuviera al final, el `continue` se lo saltaría y el bucle sería infinito.
- **La última acción no se ejecuta**: después de `"salir"`, `activa` es `False`.

---

## 2. Práctica guiada

Aquí no hay huecos: **modifica** el ejemplo de la máquina expendedora.

1. Rechaza las monedas con valor menor o igual a `0` imprimiendo `Moneda inválida`, sin cambiar el crédito.
2. Agrega la acción `"reembolso"`: imprime `Reembolso: $X` con el crédito actual y lo deja en `0`.

Pruébalo con estas acciones:

```python
acciones = [("moneda", 10), ("moneda", -5), ("reembolso", 0),
            ("comprar", 12), ("salir", 0)]
```

Salida esperada:

```
Crédito: $10
Moneda inválida
Reembolso: $10
Crédito insuficiente
Cambio: $0
```

---

## 3. Reto — El cajero automático

Ahora tú solo, sin código de ejemplo. Escribe tu solución en `solucion.py`.

Simula un cajero que procesa una lista de acciones. Cada acción es una tupla `(opción, monto)`; las opciones que no usan monto llevan `0`.

```python
saldo = 5000
acciones = [("1", 0), ("2", 2000), ("2", 9000), ("3", -100), ("3", 800),
            ("7", 0), ("5", 0), ("4", 0), ("1", 0)]
```

| Opción | Qué hace |
|---|---|
| `"1"` | Imprime el saldo: `Saldo: $X` |
| `"2"` | Retiro. Si el monto es `<= 0`: `Monto inválido`. Si supera el saldo: `Fondos insuficientes`. Si no, lo resta e imprime `Retiro de $M. Saldo: $X` |
| `"3"` | Depósito. Si el monto es `<= 0`: `Monto inválido`. Si no, lo suma e imprime `Depósito de $M. Saldo: $X` |
| `"4"` | Imprime `Gracias por usar el cajero` y termina el programa |
| `"5"` | Imprime el historial: una línea `- tipo: $M` por cada movimiento realizado |
| otra | Imprime `Opción no reconocida` |

Requisitos:

1. Usa un `while` que procese las acciones una por una y `if / elif / else` para decidir.
2. Guarda cada retiro o depósito **realizado** en una lista `historial`, como tupla `(tipo, monto)`. Los rechazados no se guardan.
3. Después de la opción `"4"` no debe procesarse ninguna acción más.
4. Si la lista de acciones se termina sin una opción `"4"`, el programa debe acabar sin error ni bucle infinito. Compruébalo quitando las dos últimas acciones.

## Resultado esperado

```
Saldo: $5000
Retiro de $2000. Saldo: $3000
Fondos insuficientes
Monto inválido
Depósito de $800. Saldo: $3800
Opción no reconocida
- retiro: $2000
- depósito: $800
Gracias por usar el cajero
```

## Rúbrica

| Criterio | Puntos |
|---|---|
| Bucle `while` con las dos condiciones de salida (opción `"4"` y fin de las acciones) | 2.5 |
| `if / elif / else` cubre las cinco opciones y la no reconocida | 2 |
| Validaciones de monto y de fondos, en el orden indicado | 2 |
| Historial como lista de tuplas, recorrido con `for` y desempaquetado | 2 |
| Salida idéntica a la esperada | 1.5 |
| **Total** | **10** |

## Conceptos integrados

| Concepto | Aplicación |
|---|---|
| `while` | Mantiene el cajero activo hasta que el usuario sale o se acaban las acciones |
| `if / elif / else` | Decide qué hacer con cada opción |
| `if` anidado | Valida el monto antes de permitir el movimiento |
| Estado | `saldo`, `historial` y la bandera de actividad |
| Lista de tuplas | Las acciones de prueba y el historial |
| `for` | Recorre el historial |

---

## 🧠 Reto extra (opcional) — Cajero seguro

> No resta puntos si no lo haces. Usa solo lo que ya conoces.

El banco pide dos mejoras:

1. **PIN de acceso:** antes de procesar acciones, comprueba el PIN (el correcto es `"1234"`). Hay **3 intentos**. Si se agotan, imprime `Tarjeta bloqueada` y no proceses ninguna acción.
2. **Límite diario:** no se pueden retirar más de **$3,000 acumulados** en la sesión, aunque haya saldo. Si un retiro lo superaría, imprime `Límite diario excedido`.

```python
saldo = 5000
pins_intentados = ["0000", "1234"]
acciones = [("2", 2000), ("2", 1500), ("3", 800), ("4", 0)]
```

**Resultado esperado:**

```
Acceso concedido en el intento 2
Retiro de $2000. Saldo: $3000
Límite diario excedido
Depósito de $800. Saldo: $3800
Gracias por usar el cajero
```

Prueba también con `pins_intentados = ["0000", "1111", "2222"]`: debe imprimir solo `Tarjeta bloqueada`.

<details>
<summary>💡 Pista</summary>

- Para el PIN: un `for` sobre los intentos, con `break` al acertar y una bandera que recuerde si hubo acceso.
- Para el límite: una variable `retirado_hoy` que acumule los retiros realizados.

</details>

> ➡️ Sigue con la [práctica mezclada](../06_practica_mezclada/challenge.md): vuelves a cada estructura de datos, ahora con bucles.
