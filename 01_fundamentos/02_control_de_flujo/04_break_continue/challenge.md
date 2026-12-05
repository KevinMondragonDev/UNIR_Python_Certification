# ⏭️ Reto 4 — Saltos de Control: El Monitor de Logs

> **Objetivo:** Alterar el recorrido normal de un bucle con `break` y `continue`.

---

## Antes de empezar

**Necesitas saber:** bucles [`for`](../02_bucle_for/challenge.md) y [`while`](../03_bucle_while/challenge.md), y los métodos de texto `.startswith()` y `.split()` del [Reto 0](../../00_primeros_pasos/challenge.md).

**No necesitas** funciones. Este reto no las usa.

**Calentamiento** (por escrito y sin mirar apuntes):

1. ¿Qué provoca un bucle infinito en un `while`?
2. ¿Cuándo eliges `while` en lugar de `for`?
3. ¿Qué devuelve `"ERROR disco lleno".split()`? ¿Y `"ERROR disco lleno".split()[0]`?

---

## 1. Explicación

Para cada ejemplo: **predice** qué imprime, ejecútalo y compara.

### 1.1 `continue`: saltar a la siguiente vuelta

`continue` abandona **la vuelta actual** y pasa al siguiente elemento. El bucle sigue.

```python
numeros = [4, -2, 7, -5, 3]

for numero in numeros:
    if numero < 0:
        continue
    print(numero)
```

```
4
7
3
```

### 1.2 `break`: salir del bucle

`break` termina **el bucle completo** en ese momento. Los elementos que faltaban no se procesan.

```python
numeros = [4, -2, 7, -5, 3]

for numero in numeros:
    if numero < 0:
        break
    print(numero)

print("Fin")
```

```
4
Fin
```

### 1.3 Los dos juntos

El orden de las comprobaciones importa: lo que se revisa primero gana.

```python
palabras = ["manzana", "pera", "ALERTA", "uva"]

for palabra in palabras:
    if palabra == "pera":
        continue
    if palabra == "ALERTA":
        break
    print(palabra)
```

```
manzana
```

`"pera"` se salta con `continue`; `"ALERTA"` detiene el bucle antes de llegar a `"uva"`.

### 1.4 Saber si el bucle terminó completo: una bandera

A veces necesitas saber, **después** del bucle, si salió por un `break` o si llegó al final. Para eso se usa una **bandera**: una variable booleana que empieza en `False` y cambia cuando pasa lo que buscas.

```python
codigos = [200, 200, 500, 200]

hubo_error = False

for codigo in codigos:
    if codigo >= 500:
        hubo_error = True
        break

if hubo_error:
    print("Se encontró un error")
else:
    print("Todo en orden")
```

```
Se encontró un error
```

### 1.5 `break` en un `while`

Funciona igual. Es común usar `while True` (un bucle sin fin a propósito) y salir con `break` cuando se cumple la condición de salida.

```python
intentos = ["abc", "1234", "0000"]
posicion = 0

while True:
    clave = intentos[posicion]
    if clave == "1234":
        print(f"Clave correcta en el intento {posicion + 1}")
        break
    posicion += 1
```

```
Clave correcta en el intento 2
```

---

## 2. Práctica guiada

Completa los huecos (`___`) y compara con la salida esperada.

```python
productos = ["pan", "", "leche", "FIN", "café"]

cantidad = 0

for producto in productos:
    # a) Si el nombre está vacío, sáltalo
    if producto == "":
        ___
    # b) Si llega la marca "FIN", deja de procesar
    if producto == "FIN":
        ___
    cantidad += 1
    print(producto)

print(f"Procesados: {cantidad}")
```

```
pan
leche
Procesados: 2
```

<details>
<summary>✅ Respuestas</summary>

- a) `continue`
- b) `break`

</details>

---

## 3. Reto — El monitor de logs

Ahora tú solo, sin código de ejemplo. Escribe tu solución en `solucion.py`.

Procesa las líneas de un log con estas reglas:

1. Si la línea está **vacía** o empieza con `"#"` (comentario), sáltala.
2. Si la línea empieza con `"FATAL"`, imprime `🛑 Proceso detenido por: <línea>` y **detén** el procesamiento.
3. En cualquier otro caso, **cuenta** cuántas líneas hay de cada nivel. El nivel es la primera palabra de la línea (`INFO`, `WARN`, `ERROR`).
4. **Solo si el log se procesó completo** (sin `FATAL`), imprime `✅ Log procesado sin incidentes críticos`.
5. Al final, imprime los conteos.

Pruébalo con **los dos** logs:

```python
log_1 = ["INFO inicio", "# comentario", "", "WARN disco al 80%",
         "INFO conexión ok", "ERROR timeout", "FATAL sin memoria", "INFO reinicio"]

log_2 = ["INFO inicio", "# comentario", "", "WARN disco al 80%",
         "INFO conexión ok", "ERROR timeout"]
```

## Resultado esperado

Con `log_1`:

```
🛑 Proceso detenido por: FATAL sin memoria
{'INFO': 2, 'WARN': 1, 'ERROR': 1}
```

Con `log_2`:

```
✅ Log procesado sin incidentes críticos
{'INFO': 2, 'WARN': 1, 'ERROR': 1}
```

## Rúbrica

| Criterio | Puntos |
|---|---|
| Regla 1: `continue` para vacías y comentarios, revisada **antes** de leer el nivel | 2 |
| Regla 2: `break` en `FATAL`, con el mensaje | 2 |
| Regla 3: conteo por nivel con un diccionario | 2.5 |
| Regla 4: bandera que distingue si hubo `FATAL` | 2 |
| Salida idéntica a la esperada con los dos logs | 1.5 |
| **Total** | **10** |

## Conceptos clave

| Concepto | Descripción |
|---|---|
| `continue` | Salta a la siguiente vuelta sin ejecutar el resto del bloque |
| `break` | Sale del bucle por completo |
| Orden de las comprobaciones | Lo que se revisa primero decide |
| Bandera | Booleano que recuerda, después del bucle, si algo ocurrió |
| `while True` + `break` | Bucle que se repite hasta que una condición interna lo corta |

---

## 🧠 Reto extra (opcional) — Sin bandera

> No resta puntos si no lo haces. Incluye **un concepto que no explicamos**: te toca investigarlo.

Python permite pegar un `else` a un `for`. Investiga cuándo se ejecuta ese `else` y reescribe el monitor de logs **sin la variable bandera**. La salida debe ser la misma con los dos logs.

**Preguntas para pensar:**

- ¿Qué pasa si haces `"".split()[0]`? ¿Por qué la regla 1 tiene que ir antes que la regla 3?
- ¿Qué versión se entiende mejor a primera vista, la de la bandera o la del `for ... else`?

📚 Dónde investigar: [`break`, `continue` y `else` en bucles — tutorial oficial de Python](https://docs.python.org/es/3/tutorial/controlflow.html#break-and-continue-statements-and-else-clauses-on-loops)
