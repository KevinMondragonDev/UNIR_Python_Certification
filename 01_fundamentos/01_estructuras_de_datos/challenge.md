> ℹ️ **Este reto ya no forma parte del paso a paso.** Pide bucles y funciones antes de que se enseñen. Su contenido se integró, corregido, en el Problema 5 de la [práctica mezclada](../02_control_de_flujo/06_practica_mezclada/challenge.md). Se conserva como referencia de lo que ya resolviste.

### El Desafío: Sistema de Gestión de Almacén

Imagina que eres el desarrollador de un sistema para un almacén automatizado. Debes gestionar productos que entran y salen, manteniendo la integridad de la información.

**Instrucciones:**

1. **Define tu Base de Datos (Diccionario):**
* Crea un diccionario llamado `almacen`.
* Cada clave será el `ID_producto` (un string) y el valor será una **tupla** que contenga `(Nombre, Precio, Categoría)`.
* *Ejemplo:* `{"P001": ("Laptop", 1200, "Electrónica")}`. Crea al menos 3 productos.


2. **Gestión de Stock (Lista):**
* Crea una lista llamada `inventario_actual` que contenga solo los `ID_producto` que tienen existencia.
* Añade un ID nuevo usando `.append()`.
* Elimina un ID usando `.remove()` cuando el producto se agote.


3. **Categorías Únicas (Set):**
* Extrae todas las categorías de los productos en tu diccionario.
* Almacénalas en un **set** llamado `categorias_disponibles`.
* Como el set elimina duplicados automáticamente, esto te dará una lista limpia de qué tipos de productos vendes, sin importar cuántos artículos haya de cada uno.


4. **Operación Compleja:**
* Crea una función (o un bloque de código) que reciba un ID de producto.
* **Primero:** Verifica con `if ID in inventario_actual` si el producto existe.
* **Segundo:** Si existe, accede al diccionario para imprimir los detalles del producto.
* **Tercero:** Intenta modificar el precio de ese producto en el diccionario. *Nota: ¿Qué pasa si intentas modificar el valor dentro de la tupla?* (Reflexiona sobre la mutabilidad aquí).



---

### ¿Por qué este ejercicio es complejo?

* **Anidación:** Estás poniendo tuplas *dentro* de valores de diccionarios.
* **Interdependencia:** La lista `inventario_actual` actúa como un índice para acceder al `almacen`.
* **Restricciones:** Estás forzado a usar las propiedades de cada estructura:
* El **diccionario** para la búsqueda rápida por ID.
* La **tupla** porque la descripción del producto (nombre y categoría) no debería cambiar una vez definida.
* El **set** para limpiar la redundancia de categorías.
* La **lista** para controlar el flujo dinámico de entrada/salida de stock.


---

## 🧠 Reto Extra — El Reporte del Gerente

> Aquí no hay código de ejemplo. Resuélvelo por tu cuenta y usa las pistas solo si te atoras.

El gerente quiere un reporte y además pide aplicar un descuento. Usando tu `almacen`:

1. Construye un diccionario `productos_por_categoria` donde la clave sea la categoría y el valor una **lista ordenada alfabéticamente** con los nombres de los productos de esa categoría. Genéralo **automáticamente** recorriendo `almacen`; no lo escribas a mano.
2. Para cada categoría, imprime el producto **más caro**.
3. Aplica un **10% de descuento** a todos los productos de `"Electrónica"`. Como las tuplas son inmutables, ¿cómo actualizas el precio sin romper la estructura?
4. Agrega a propósito dos productos con el **mismo nombre** y distinto ID. Detecta los nombres duplicados usando un `set`.

**Preguntas para pensar:**
- Si `inventario_actual` crece a 1 millón de IDs, ¿sigue siendo buena idea hacer `if ID in inventario_actual` con una lista? ¿Qué estructura usarías y por qué?
- ¿En qué caso **sí** preferirías que el valor del diccionario fuera una lista en vez de una tupla?

<details>
<summary>💡 Pista</summary>

- Para el punto 1: `if categoria not in d: d[categoria] = []` y luego `.append()`. También puedes usar `dict.setdefault()`.
- Para el punto 3: crea una **tupla nueva** y reasígnala a la misma clave: `almacen[id] = (nombre, nuevo_precio, categoria)`.
- Para el punto 4: recorre los nombres y guarda los que ya viste en un set `vistos`. Si un nombre ya está ahí, es un duplicado.

</details>
