# 🧱 RDDs — Resilient Distributed Datasets

> **Objetivo:** Comprender la estructura de datos fundamental de Spark: el RDD. Aprender a crearlo, transformarlo y ejecutar acciones sobre él.
>
> **Antes de empezar:** fases 2 y 3 de la [ruta guiada](../../01_ruta_sparksql/README.md). Este reto no enseña nada nuevo: es práctica de lo visto ahí.
>
> **Cómo trabajar:** escribe tu versión de cada reto a partir del enunciado y predice el resultado. El código de referencia está plegado debajo de cada reto: ábrelo solo después, para comparar.

---

## ¿Qué es un RDD?

Un **RDD (Resilient Distributed Dataset)** es la abstracción de datos más básica de Spark:

- **Resiliente:** Se recupera automáticamente ante fallos de nodos.
- **Distribuido:** Los datos se dividen en particiones repartidas entre los workers.
- **Dataset:** Es una colección de datos de solo lectura.

```
Lista Python  →  sc.parallelize()  →  RDD (particionado)
Archivo       →  sc.textFile()     →  RDD (cada línea = un elemento)
```

> ⚠️ En la práctica moderna se usan **DataFrames**, pero entender RDDs es esencial para comprender cómo funciona Spark internamente.

---

## Reto 1 — Crear RDDs

1. Crea un `SparkContext` accediendo a él desde tu `SparkSession` (`spark.sparkContext`).
2. Crea un RDD llamado `numeros_rdd` desde la lista: `[10, 20, 30, 40, 50, 60]`.
3. Crea un segundo RDD llamado `texto_rdd` desde la lista: `["spark", "es", "muy", "rapido"]`.
4. Imprime el número de particiones de `numeros_rdd` con `.getNumPartitions()`.
5. Imprime todos los elementos de `texto_rdd` con `.collect()`.

---

## Reto 2 — Transformaciones (Lazy)

> Las transformaciones en Spark son **perezosas (lazy)**: no se ejecutan hasta que se llama una acción.

Dado el RDD: `numeros_rdd = sc.parallelize([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])`

Aplica las siguientes transformaciones **en cadena**:

1. **`.map()`** — Eleva cada número al cuadrado (`x ** 2`). Guárdalo en `cuadrados_rdd`.
2. **`.filter()`** — Filtra solo los cuadrados mayores a 25. Guárdalo en `grandes_rdd`.
3. **`.map()`** — Convierte cada número a string con el prefijo `"Valor: "`. Guárdalo en `texto_rdd`.
4. Ejecuta `.collect()` en `texto_rdd` para ver los resultados finales.

<details>
<summary>✅ Código de referencia (ábrelo solo después de escribir el tuyo)</summary>

```python
numeros_rdd = sc.parallelize([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

cuadrados_rdd = numeros_rdd.map(lambda x: x ** 2)
grandes_rdd   = cuadrados_rdd.filter(lambda x: x > 25)
texto_rdd     = grandes_rdd.map(lambda x: f"Valor: {x}")

print(texto_rdd.collect())
```

</details>

**Resultado esperado:**
```
['Valor: 36', 'Valor: 49', 'Valor: 64', 'Valor: 81', 'Valor: 100']
```

---

## Reto 3 — Acciones

Las acciones disparan la ejecución del plan y devuelven resultados al driver.

Dado: `datos_rdd = sc.parallelize([3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5])`

Aplica estas acciones:

| Acción                   | Qué retorna                          |
|--------------------------|--------------------------------------|
| `.count()`               | Número total de elementos            |
| `.sum()`                 | Suma de todos los elementos          |
| `.max()` / `.min()`      | Valor máximo y mínimo                |
| `.first()`               | Primer elemento del RDD              |
| `.take(3)`               | Lista con los primeros 3 elementos   |
| `.distinct().collect()`  | Lista sin valores repetidos          |

---

## Reto 4 — Word Count (El Clásico de Spark)

El **Word Count** es el "Hola Mundo" de Spark. Cuenta cuántas veces aparece cada palabra en un texto.

```python
texto = ["apache spark es rapido", "spark es facil de usar", "apache es open source"]
texto_rdd = sc.parallelize(texto)
```

1. Usa `.flatMap(lambda line: line.split(" "))` para separar cada línea en palabras individuales.
2. Usa `.map(lambda word: (word, 1))` para convertir cada palabra en un par `(palabra, 1)`.
3. Usa `.reduceByKey(lambda a, b: a + b)` para sumar los conteos por palabra.
4. Ordena el resultado por conteo descendente con `.sortBy(lambda x: x[1], ascending=False)`.
5. Imprime el resultado con `.collect()`.

**Resultado esperado:**
```
[('es', 3), ('apache', 2), ('spark', 2), ('rapido', 1), ('facil', 1), ...]
```

---

## Conceptos clave

| Concepto             | Tipo          | Descripción                                               |
|----------------------|---------------|-----------------------------------------------------------|
| `parallelize()`      | Creación      | Crea un RDD desde una colección local                     |
| `.map(func)`         | Transformación| Aplica una función a cada elemento                        |
| `.filter(func)`      | Transformación| Conserva solo los elementos que cumplen la condición      |
| `.flatMap(func)`     | Transformación| Como `map` pero aplana los resultados                     |
| `.reduceByKey(func)` | Transformación| Agrupa por clave y reduce los valores                     |
| `.collect()`         | Acción        | Trae todos los datos del cluster al driver                |
| `.count()`           | Acción        | Devuelve el número de elementos                           |
| `.take(n)`           | Acción        | Devuelve los primeros `n` elementos                       |

---

## 🧠 Reto Extra — Promedios sin `groupByKey`

> Aquí no hay código de ejemplo. Resuélvelo por tu cuenta y usa las pistas solo si te atoras.

```python
ventas = [("norte", 100), ("sur", 200), ("norte", 300),
          ("este", 50), ("sur", 100), ("norte", 200)]
ventas_rdd = sc.parallelize(ventas)
```

1. Calcula el **promedio de ventas por región** usando **solo** `map`, `reduceByKey` y `mapValues`. **No** puedes usar `groupByKey`.
2. Obtén la región con **mayor venta total** usando una **acción**, sin hacer `collect()` de todo el RDD.
3. Mejora el Word Count del Reto 4 para que:
   - Ignore mayúsculas/minúsculas (`"Spark"` y `"spark"` son la misma palabra).
   - Ignore signos de puntuación.
   - Devuelva solo el **Top 3** con `takeOrdered`.

**Resultado esperado (punto 1):**

```
[('norte', 200.0), ('sur', 150.0), ('este', 50.0)]
```

*(El orden puede variar.)*

**Preguntas para pensar:**
- ¿Por qué `groupByKey` es peligroso con millones de registros y `reduceByKey` no? Piensa en qué viaja por la red durante el *shuffle*.
- Pon un `print()` dentro de la función de un `.map()` y **no** llames ninguna acción. ¿Se imprime algo? Ahora llama a `.count()` dos veces seguidas. ¿Cuántas veces se imprime? ¿Cómo lo evitarías? (investiga `.cache()`).

<details>
<summary>💡 Pista</summary>

- Transforma cada venta en `(region, (monto, 1))`, suma las tuplas con `reduceByKey` y divide al final con `mapValues`.
- Para el punto 2: `takeOrdered(1, key=lambda x: -x[1])` o `.max(key=...)`.
- `reduceByKey` combina valores **dentro de cada partición** antes de enviarlos por la red.

</details>
