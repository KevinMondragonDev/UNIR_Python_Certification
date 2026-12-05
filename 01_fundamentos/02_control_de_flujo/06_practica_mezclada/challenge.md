# 🔀 Práctica mezclada — Estructuras de datos con bucles

> **Objetivo:** Volver a las cuatro estructuras de datos, ahora que sabes decidir y repetir. Cada problema mezcla temas, y parte del trabajo es decidir qué herramienta aplica.

---

## Antes de empezar

**Necesitas saber:** todo el módulo hasta aquí: [estructuras de datos](../../01_estructuras_de_datos/05_gran_integrador/challenge.md) y [control de flujo](../05_gran_integrador/challenge.md). **No hay sintaxis nueva** y no necesitas funciones.

**Por qué existe esta práctica:** cuando estudiaste listas no conocías los bucles, así que esos retos no los usaban. Volver a un tema días después y mezclado con otros cuesta más que repetirlo el mismo día, y por eso se recuerda mejor.

**Cómo se trabaja:** no hay explicación ni huecos. Lee el problema, anota en un comentario qué entra y qué sale, resuélvelo y compara con el resultado esperado. No se califica con rúbrica: te calificas tú con el resultado.

**Calentamiento** (por escrito y sin mirar apuntes):

1. ¿Qué estructura usarías para: contar apariciones, eliminar duplicados, guardar una coordenada, llevar una fila de espera?
2. ¿Cómo corriges un valor dentro de una tupla que está dentro de otra tupla?
3. ¿Por qué `posicion += 1` debe ir antes de un `continue` en un `while`?

---

## Problema 1 — El Cadenero (listas)

La gente llega a la puerta de una fiesta en este orden; algunos se formaron dos veces:

```python
llegadas = ["Ana", "Luis", "Ana", "Sofía", "Pedro", "Luis", "Carla", "Jorge", "María"]
CAPACIDAD = 5
```

1. Construye `adentro`, una lista **sin duplicados** que **respete el orden de llegada**. No puedes usar `set()`.
2. Si ya no hay lugar (`CAPACIDAD`), la persona va a `lista_espera` y no a `adentro`. Quien ya está adentro o en espera no se vuelve a anotar.
3. `"Luis"` se va de la fiesta. Sácalo de `adentro` y deja pasar **al primero** de `lista_espera`.
4. Imprime ambas listas.

**Resultado esperado:**

```
Adentro: ['Ana', 'Sofía', 'Pedro', 'Carla', 'Jorge']
En espera: ['María']
```

**Pregunta para pensar:** ¿por qué un set no te sirve para el punto 1?

---

## Problema 2 — El Navegador (tuplas)

```python
ruta = (
    ("CDMX",      19.4326,  -99.1332),
    ("Mérida",    20.9674,  -89.5926),
    ("Monterrey", 25.6866, -100.3161),
    ("Oaxaca",    17.0732,  -96.7266),
)
```

1. Recorre la ruta con un `for` **desempaquetando** cada parada e imprímelas.
2. Encuentra la ciudad **más al norte** (la de mayor latitud) sin ordenar la tupla y sin usar `max()`.
3. La longitud de Mérida está mal; la correcta es `-89.6500`. Crea `ruta_corregida` **sin modificar** `ruta`.
4. Calcula la **distancia aproximada** recorrida en `ruta_corregida`, sumando la distancia entre cada par de paradas **consecutivas**. Usa la fórmula `((lat2 - lat1) ** 2 + (lon2 - lon1) ** 2) ** 0.5`.

**Resultado esperado (después de imprimir las paradas):**

```
Más al norte: Monterrey
CDMX → Mérida: 9.6066
Mérida → Monterrey: 11.6635
Monterrey → Oaxaca: 9.3314
Distancia total: 30.6015
```

---

## Problema 3 — El Carrito de Compras (diccionarios)

La clave del carrito es el producto y el valor, la cantidad:

```python
precios_productos = {"Laptop": 1099, "Monitor": 350, "Mouse": 45}
carrito = {"Laptop": 1, "Mouse": 3, "Webcam": 2, "Monitor": 1}
```

1. Calcula el **total a pagar**. `"Webcam"` no existe en el catálogo y tu programa **no debe lanzar `KeyError`**.
2. Guarda los productos que no se encontraron en una lista `no_encontrados`.
3. Crea un diccionario **nuevo** `precios_con_iva` con todos los precios aumentados un 16 %, redondeados a dos decimales con `round(valor, 2)`.
4. **Invierte** `precios_productos`: que la clave sea el precio y el valor, el producto.

**Resultado esperado:**

```
Total: 1584
No encontrados: ['Webcam']
{'Laptop': 1274.84, 'Monitor': 406.0, 'Mouse': 52.2}
{1099: 'Laptop', 350: 'Monitor', 45: 'Mouse'}
```

**Pregunta para pensar:** en el punto 4, ¿qué pasaría si dos productos tuvieran **el mismo precio**? ¿Cómo diseñarías el diccionario invertido para no perder información?

> `round(numero, decimales)` redondea un número. Es la única función de esta práctica que no habías usado.

---

## Problema 4 — Campañas con datos sucios (sets)

Los datos reales no llegan limpios:

```python
usuarios_web = ["ana", "luis", "ana", "carla", "pedro", "luis"]
usuarios_app = ["carla", "Sofia", "pedro", "jorge", "sofia", " ANA "]
```

1. Con los datos **tal cual**, calcula cuántos usuarios únicos hay en total.
2. **Normaliza** los nombres de las dos listas (minúsculas y sin espacios sobrantes) construyendo dos sets con un `for`.
3. Con los datos normalizados, repite el conteo y calcula quiénes usaron ambas plataformas, solo la web y solo una de las dos.

**Resultado esperado:**

```
Total únicos (sin normalizar): 8
Total únicos: 6
En ambas: ['ana', 'carla', 'pedro']
Solo web: ['luis']
Solo una plataforma: ['jorge', 'luis', 'sofia']
```

**Pregunta para pensar:** ¿cuántos usuarios "fantasma" creó no normalizar? ¿Qué decisión de negocio equivocada podría salir de ese número?

---

## Problema 5 — El reporte del almacén (las cuatro juntas)

```python
almacen = {
    "P001": ("Laptop", 1200, "Electrónica"),
    "P002": ("Silla", 900, "Muebles"),
    "P003": ("Mouse", 45, "Electrónica"),
    "P004": ("Escritorio", 2500, "Muebles"),
    "P005": ("Mouse", 60, "Electrónica"),
}
```

1. Genera **automáticamente** el set `categorias` recorriendo `almacen`.
2. Construye el diccionario `productos_por_categoria`: la clave es la categoría y el valor, una lista con los nombres de sus productos, **ordenada alfabéticamente**.
3. Para cada categoría, imprime su producto **más caro**.
4. Aplica un **10 % de descuento** a todos los productos de `"Electrónica"`. Las tuplas son inmutables: decide cómo actualizar el precio.
5. Detecta los **nombres duplicados** (mismo nombre con distinto ID) usando un set de nombres ya vistos.

**Resultado esperado:**

```
['Electrónica', 'Muebles']
{'Electrónica': ['Laptop', 'Mouse', 'Mouse'], 'Muebles': ['Escritorio', 'Silla']}
Más caro en Electrónica: Laptop
Más caro en Muebles: Escritorio
P001: 1080.0
P003: 40.5
P005: 54.0
Duplicados: ['Mouse']
```

<details>
<summary>💡 Pistas (ábrelas solo si llevas un rato atascado)</summary>

Ninguna pista usa sintaxis nueva: solo recuerdan qué herramienta ya vista aplica.

- Problema 1: `if nombre not in adentro` te dice si ya entró; `.pop(0)` saca al primero de una lista.
- Problema 2: el patrón "mayor hasta ahora" y `range(len(ruta_corregida) - 1)` para tomar el elemento `i` y el `i + 1`.
- Problema 3: `.get()` con un valor por defecto, o `in` antes de acceder.
- Problema 5, punto 2: `if categoria not in d: d[categoria] = []` y después `.append()`. Punto 4: crea una tupla nueva y reasígnala a la misma clave.

</details>
