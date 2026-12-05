# 🧭 Embeddings y búsqueda vectorial

> **Objetivo:** buscar texto por su **significado** y no por sus palabras: convertir fragmentos en vectores con un modelo local, guardarlos en PostgreSQL con `pgvector`, recuperarlos por similitud y **medir** si la recuperación acierta.
> **Tiempo:** 2.5 h · **Antes de empezar:** NumPy (`03_python_para_datos/02_analisis_datos`, lecciones 1 y 2), SQL (`05_ingenieria_de_datos/00_sql_y_postgresql`) y PostgreSQL con `psycopg` (`05_ingenieria_de_datos/01_ingesta_de_datos/02_bases_de_datos`) y Docker ([lección de Docker y Compose](../../05_ingenieria_de_datos/03_ingenieria_de_software/02_paquetes_y_pruebas/05_docker_y_compose.md))
> **La necesita:** reto 4 del capstone

**Cómo usar esta lección:** usa un **entorno propio** (por qué va aparte: [`99_notas/entornos.md`](../../99_notas/entornos.md)). Desde la raíz de este repositorio:

```bash
python -m venv ~/rag-venv && source ~/rag-venv/bin/activate
pip install -r 08_capstone/00_preparacion/requirements-rag.txt
```

Después crea un archivo `rag.py` **fuera de este repositorio**, ve añadiendo cada paso y levanta la base:

```bash
docker run -d --name pg_vec -e POSTGRES_PASSWORD=vec -p 5435:5432 pgvector/pgvector:pg17
```

La primera ejecución descarga el modelo (unos 200 MB). Todo corre en tu máquina, sin claves ni servicios de pago.

**Calentamiento (sin mirar apuntes):**
1. ¿Qué es una operación vectorizada en NumPy?
2. ¿Qué calcula `np.linalg.norm(v)`?
3. ¿Cómo pasas un valor a una consulta SQL sin exponerte a una inyección?

---

## Paso 1 — Un texto como un punto: similitud del coseno

**Concepto:** un **embedding** es una lista de números que representa el significado de un texto. Textos que significan cosas parecidas quedan **cerca**. La cercanía se mide con la **similitud del coseno**: 1 si apuntan en la misma dirección, 0 si no tienen relación.

Primero con vectores inventados de 3 números, para ver la cuenta:

```python
import numpy as np


def coseno(a, b):
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


gato, felino, coche = np.array([0.9, 0.8, 0.1]), np.array([0.8, 0.9, 0.2]), np.array([0.1, 0.2, 0.9])
print(round(coseno(gato, felino), 3), round(coseno(gato, coche), 3))
```

**Salida esperada:**

```
0.99 0.303
```

«gato» y «felino» casi coinciden; «gato» y «coche», no. Un modelo real hace lo mismo con cientos de dimensiones, y nadie las escribe a mano.

---

## Paso 2 — Embeddings de verdad, en local

```python
from fastembed import TextEmbedding

modelo = TextEmbedding("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")

fragmentos = [
    "Un proceso idempotente deja el mismo resultado si se ejecuta una vez o varias.",
    "SQS es una cola: cada mensaje lo recibe un solo consumidor.",
    "SNS es un tema: cada mensaje se entrega a todos los suscriptores.",
    "Parquet guarda los datos por columnas y comprime mejor que CSV.",
]
vectores = list(modelo.embed(fragmentos))
print(len(vectores), vectores[0].shape)

pregunta = list(modelo.embed(["¿Qué pasa si relanzo el pipeline dos veces?"]))[0]
puntuaciones = [(round(coseno(pregunta, v), 3), f[:40]) for v, f in zip(vectores, fragmentos)]
for puntuacion in sorted(puntuaciones, reverse=True):
    print(puntuacion)
```

**Salida esperada** (los decimales pueden variar un poco según la versión del modelo):

```
4 (384,)
(0.34, 'Un proceso idempotente deja el mismo res')
(0.123, 'SQS es una cola: cada mensaje lo recibe ')
(0.084, 'Parquet guarda los datos por columnas y ')
(-0.031, 'SNS es un tema: cada mensaje se entrega ')
```

Cada fragmento es un vector de **384** números. Lo importante: la pregunta **no contiene la palabra «idempotente»** y aun así ese fragmento sale primero. Una búsqueda por palabras no lo habría encontrado.

Fíjate también en que la mejor puntuación es 0.34, no 0.9. Los valores absolutos dependen del modelo: lo que importa es el **orden**.

👉 **Tu turno 2:** escribe dos preguntas más y predice qué fragmento saldrá primero antes de ejecutar. ¿Hay alguna que falle?

---

## Paso 3 — Guardar y buscar en PostgreSQL con `pgvector`

**Concepto:** comparar la pregunta contra todos los vectores en Python funciona con 4 fragmentos, no con 40,000. `pgvector` añade a PostgreSQL el tipo `vector` y el operador `<=>`, que es la **distancia** del coseno (1 − similitud). Ordenar por él da los más parecidos primero.

```python
import psycopg


def a_texto(vector):
    return "[" + ",".join(f"{x:.6f}" for x in vector) + "]"


con = psycopg.connect("postgresql://postgres:vec@localhost:5435/postgres", autocommit=True)
con.execute("CREATE EXTENSION IF NOT EXISTS vector")
con.execute("DROP TABLE IF EXISTS fragmentos")
con.execute("CREATE TABLE fragmentos (id serial PRIMARY KEY, archivo text, texto text, embedding vector(384))")

for numero, (fragmento, vector) in enumerate(zip(fragmentos, vectores), start=1):
    con.execute(
        "INSERT INTO fragmentos (archivo, texto, embedding) VALUES (%s, %s, %s::vector)",
        (f"leccion_{numero}.md", fragmento, a_texto(vector)),
    )

filas = con.execute(
    "SELECT archivo, 1 - (embedding <=> %s::vector) AS similitud, left(texto, 40) "
    "FROM fragmentos ORDER BY embedding <=> %s::vector LIMIT 2",
    (a_texto(pregunta), a_texto(pregunta)),
).fetchall()
for archivo, similitud, texto in filas:
    print(archivo, f"{similitud:.3f}", texto)
```

**Salida esperada:**

```
leccion_1.md 0.340 Un proceso idempotente deja el mismo res
leccion_2.md 0.123 SQS es una cola: cada mensaje lo recibe 
```

El resultado coincide con el del paso 2, pero ahora lo calcula la base de datos. Dos detalles:

- **`vector(384)`** fija la dimensión. Si cambias de modelo y da otra dimensión, **hay que recalcular todos los embeddings**: vectores de modelos distintos no se pueden comparar.
- **La columna `archivo`** es lo que permite responder **citando la fuente**. Guarda siempre de dónde salió cada fragmento.

---

## Paso 4 — Trocear los documentos

**Concepto:** un documento entero es demasiado largo para un solo vector: mezcla muchos temas y la búsqueda pierde precisión. Se parte en **fragmentos**. El **solape** repite el final de un fragmento al principio del siguiente, para que una idea que cae justo en el corte no se pierda.

```python
def trocear(texto, tamano=200, solape=50):
    trozos = []
    inicio = 0
    while inicio < len(texto):
        trozos.append(texto[inicio:inicio + tamano])
        inicio += tamano - solape
    return trozos


print(trocear("abcdefghij", tamano=4, solape=1))
```

**Salida esperada:**

```
['abcd', 'defg', 'ghij', 'j']
```

Cortar por número de caracteres es la estrategia más simple, y parte frases por la mitad. Las alternativas (por párrafos, por secciones del documento) son las que vas a comparar en el reto.

---

## Paso 5 — Medir la recuperación

**Concepto:** «parece que funciona» no es una medida. Se prepara un conjunto de preguntas de las que **sabes** cuál es la fuente correcta, y se cuenta cuántas veces esa fuente aparece en los primeros resultados.

```python
evaluacion = [
    ("¿Qué pasa si relanzo el pipeline dos veces?", "leccion_1.md"),
    ("¿Cuál reparte el mensaje a todos los suscriptores?", "leccion_3.md"),
    ("¿Por qué no usar CSV en el data lake?", "leccion_4.md"),
    ("¿Qué servicio uso si solo un consumidor debe leer el mensaje?", "leccion_2.md"),
]

aciertos = 0
for texto, esperado in evaluacion:
    vector = a_texto(list(modelo.embed([texto]))[0])
    primero = con.execute("SELECT archivo FROM fragmentos ORDER BY embedding <=> %s::vector LIMIT 1", (vector,)).fetchone()[0]
    aciertos += primero == esperado

print(f"Acierto en el primer resultado: {aciertos}/{len(evaluacion)}")
```

**Salida esperada:**

```
Acierto en el primer resultado: 4/4
```

Con 4 fragmentos muy distintos acierta todo. Con cientos de fragmentos parecidos no lo hará, y este número es el que te dirá si un cambio (otro tamaño de fragmento, otro modelo) mejora o empeora.

Esto es la **recuperación**, la «R» de RAG. La generación consiste en pasarle a un modelo de lenguaje la pregunta junto con los fragmentos recuperados; si el fragmento correcto no llegó hasta ahí, ningún modelo lo arregla. Por eso se mide primero.

👉 **Tu turno 5:** cambia el `LIMIT 1` por `LIMIT 2` y cuenta como acierto que la fuente esté entre los dos primeros. ¿Por qué esa métrica es más útil cuando al modelo le vas a pasar varios fragmentos?

Al terminar: `docker rm -f pg_vec`.

---

## Reto de la lección

Sin mirar los pasos: indexa **tres lecciones reales** de este repositorio (elige tres archivos `.md`), troceadas con `trocear`. Escribe 6 preguntas cuya respuesta sepas en qué archivo está y mide el acierto con dos tamaños de fragmento distintos.

**Comprueba:**

- [ ] Cada fragmento guarda su archivo de origen y su posición.
- [ ] Tienes un número de acierto para cada tamaño, y dices cuál elegirías y por qué.
- [ ] Volver a ejecutar el script no duplica fragmentos.
- [ ] Una pregunta sin respuesta en esos tres archivos devuelve puntuaciones claramente más bajas: anota cuánto.

## Lo que debes poder explicar

- [ ] Qué es un embedding y qué significa que dos estén cerca.
- [ ] Por qué la búsqueda vectorial encuentra un texto que no comparte palabras con la pregunta.
- [ ] Qué hay que recalcular si cambias de modelo de embeddings.
- [ ] Para qué sirve el solape entre fragmentos.
- [ ] Cómo distingues un fallo de recuperación de uno de generación.
