# ⚡ Flujos de eventos y actualizaciones en vivo

> **Objetivo:** procesar eventos que llegan sin parar: un flujo entre quien produce y quien consume, un consumidor que no pierde ni repite eventos al reiniciarse, agregados por ventanas de tiempo y una API que empuja los resultados al navegador.
> **Tiempo:** 2.5 h · **Antes de empezar:** colas y eventos (`05_ingenieria_de_datos/07_nube_con_floci`, lección 3), idempotencia (`05_ingenieria_de_datos/05_patrones_de_diseno`, lección 3), FastAPI (`05_ingenieria_de_datos/06_apis_con_fastapi`) y [D3.js básico](03_d3_basico.md)
> **La necesita:** reto 5 del capstone

**Cómo usar esta lección:** crea un archivo `flujo.py` **fuera de este repositorio** y ve añadiendo cada paso. Usa el entorno general del programa (`redis`, `fastapi` y `uvicorn` están en `requirements.txt`) y levanta Redis:

```bash
docker run -d --name redis_leccion -p 6380:6379 redis:7.4-alpine
```

**Calentamiento (sin mirar apuntes):**
1. Recibir un mensaje de SQS, ¿lo borra? ¿Qué es el visibility timeout?
2. ¿Qué diferencia hay entre SQS y SNS?
3. ¿Cómo evitas contar dos veces un archivo que llega repetido?

---

## Paso 1 — Un flujo: una lista a la que solo se añade

**Concepto:** una cola (SQS) entrega cada mensaje y lo olvida. Un **flujo** (*stream*) es un registro ordenado al que solo se añade por el final: los eventos **se quedan**, y cada consumidor recuerda por dónde va. Por eso se puede volver a leer desde un punto anterior.

Los eventos de ejemplo traen a propósito los tres problemas del reto: un **duplicado** (`e2` dos veces) y uno que **llega tarde** (`e4` ocurrió a las 10:00:55 pero llega después de uno de las 10:01:10).

```python
import json

import redis

r = redis.Redis(host="localhost", port=6380, decode_responses=True)
r.delete("compras")

eventos = [
    {"id": "e1", "cuenta": "A", "monto": 100, "hora": "10:00:05"},
    {"id": "e2", "cuenta": "B", "monto": 50,  "hora": "10:00:40"},
    {"id": "e3", "cuenta": "A", "monto": 900, "hora": "10:01:10"},
    {"id": "e2", "cuenta": "B", "monto": 50,  "hora": "10:00:40"},
    {"id": "e4", "cuenta": "A", "monto": 30,  "hora": "10:00:55"},
]
for evento in eventos:
    r.xadd("compras", {"datos": json.dumps(evento)})

print(r.xlen("compras"))
```

**Salida esperada:**

```
5
```

`xadd` añade al flujo y Redis asigna a cada entrada un identificador creciente. El flujo guarda los 5: quitar el duplicado es trabajo de quien consume.

---

## Paso 2 — Un grupo de consumidores: leer, y confirmar después

**Concepto:** un **grupo de consumidores** es el marcador de «por dónde vamos». Leer un mensaje **no** lo da por procesado: queda **pendiente** hasta que el consumidor lo confirma con `xack`. Si el consumidor se cae antes, el mensaje sigue pendiente y se puede recuperar. Es la misma idea que el visibility timeout de SQS.

```python
r.xgroup_create("compras", "antifraude", id="0")

lote = r.xreadgroup("antifraude", "consumidor-1", {"compras": ">"}, count=2)
for flujo, mensajes in lote:
    for id_mensaje, campos in mensajes:
        print(json.loads(campos["datos"])["id"])

print("pendientes:", r.xpending("compras", "antifraude")["pending"])
```

**Salida esperada:**

```
e1
e2
pendientes: 2
```

`">"` significa «dame mensajes que nadie de mi grupo ha recibido todavía». Se leyeron 2 y **no se confirmaron**: imagina que el consumidor se cae aquí.

Al volver a arrancar, lo primero es pedir lo que quedó a medias. El identificador `"0"` significa «dame **mis** pendientes»:

```python
recuperados = r.xreadgroup("antifraude", "consumidor-1", {"compras": "0"})
print("recuperados:", [json.loads(campos["datos"])["id"] for _, mensajes in recuperados for _, campos in mensajes])
```

**Salida esperada:**

```
recuperados: ['e1', 'e2']
```

No se perdió nada. Ese es el orden correcto de todo consumidor: **primero los pendientes, después los nuevos**.

---

## Paso 3 — Procesar: ventanas, duplicados y eventos tardíos

**Concepto:** tres decisiones que el reto te va a pedir justificar.

- **Ventana de tiempo:** se agrega por tramos (aquí, por minuto). La ventana se elige con la **hora del evento**, no con la hora en que llegó: así `e4`, que llega tarde, se suma a **su** minuto.
- **Duplicados:** se recuerda el identificador de cada evento ya contado.
- **Confirmar al final:** `xack` va **después** de procesar. Si se confirmara antes y el proceso se cayera a mitad, el evento se perdería.

```python
vistos = set()
ventanas = {}


def procesar(mensajes):
    for id_mensaje, campos in mensajes:
        evento = json.loads(campos["datos"])
        if evento["id"] not in vistos:
            vistos.add(evento["id"])
            clave = (evento["cuenta"], evento["hora"][:5])
            ventanas[clave] = ventanas.get(clave, 0) + evento["monto"]
        r.xack("compras", "antifraude", id_mensaje)


for _, mensajes in recuperados:
    procesar(mensajes)

while True:
    lote = r.xreadgroup("antifraude", "consumidor-1", {"compras": ">"}, count=2)
    if not lote:
        break
    for _, mensajes in lote:
        procesar(mensajes)

for clave in sorted(ventanas):
    print(clave, ventanas[clave])
print("pendientes:", r.xpending("compras", "antifraude")["pending"])
```

**Salida esperada:**

```
('A', '10:00') 130
('A', '10:01') 900
('B', '10:00') 50
pendientes: 0
```

Comprueba los tres casos:

- La cuenta B suma 50, no 100: el duplicado `e2` no se contó dos veces.
- La cuenta A en `10:00` suma 130 (100 + 30): el evento tardío `e4` fue a su ventana, aunque llegó después de `e3`.
- Los 900 de A en `10:01` son la clase de salto que tu regla de anomalías debe marcar.

En un consumidor real el `while` no termina: `xreadgroup(..., block=5000)` espera hasta 5 segundos a que lleguen eventos nuevos.

👉 **Tu turno 3:** `vistos` y `ventanas` viven en la memoria del proceso: si se reinicia, se pierden. Guarda los identificadores vistos en un conjunto de Redis (`r.sadd("vistos", id)` devuelve 1 si era nuevo y 0 si ya estaba) y los totales en un hash (`r.hincrby`). Ejecuta el consumidor dos veces y comprueba que los totales no cambian.

---

## Paso 4 — Empujar resultados al navegador: eventos enviados por el servidor

**Concepto:** en la lección de D3 la página **preguntaba** cada 5 segundos. Para que un dato aparezca en cuanto ocurre, el servidor mantiene la respuesta abierta y va **enviando** líneas. Se llama *Server-Sent Events* (SSE). El formato es texto: cada mensaje es `data: ...` seguido de una línea en blanco.

`api.py`:

```python
import asyncio
import json

from fastapi import FastAPI
from fastapi.responses import StreamingResponse

app = FastAPI()


async def generar():
    for numero in range(3):
        yield f"data: {json.dumps({'cuenta': 'A', 'total': 100 * (numero + 1)})}\n\n"
        await asyncio.sleep(0.2)


@app.get("/en-vivo")
def en_vivo():
    return StreamingResponse(generar(), media_type="text/event-stream")
```

```bash
uvicorn api:app --port 8000
curl -N localhost:8000/en-vivo
```

**Debes ver**, apareciendo de una en una:

```
data: {"cuenta": "A", "total": 100}

data: {"cuenta": "A", "total": 200}

data: {"cuenta": "A", "total": 300}
```

Dos cosas nuevas de Python:

- **`yield`** convierte la función en un **generador**: entrega un valor, se pausa y continúa donde se quedó cuando le piden el siguiente. Es lo que permite enviar la respuesta por partes.
- **`async` / `await`** permiten que, mientras esta respuesta «duerme», el servidor atienda a otros clientes.

En el navegador, `EventSource` recibe cada mensaje y llama a tu función de dibujo:

```javascript
const fuente = new EventSource("http://localhost:8000/en-vivo");
fuente.onmessage = evento => {
  const dato = JSON.parse(evento.data);
  console.log(dato.cuenta, dato.total);   // aquí llamarías a dibujar(...)
};
```

Recuerda el CORS de la lección de D3: la API tiene que permitir el origen de tu página. En tu reto, el generador no cuenta hasta 3: lee los totales de Redis en un bucle y envía los que cambian.

👉 **Tu turno 4:** haz que `generar` no termine nunca y envíe la hora actual cada segundo. Ábrelo con `curl -N` y corta con Ctrl + C.

Al terminar: `docker rm -f redis_leccion`.

---

## Reto de la lección

Sin mirar los pasos: escribe `productor.py`, que añada al flujo un evento por segundo con un monto aleatorio, y `consumidor.py`, que mantenga en Redis el total por cuenta y por minuto. Mata el consumidor con Ctrl + C mientras el productor sigue, espera diez segundos y vuelve a arrancarlo.

**Comprueba:**

- [ ] La suma de todos los totales es igual a la suma de los montos que emitió el productor.
- [ ] Tras el reinicio, `xpending` vuelve a 0 y ningún evento se contó dos veces.
- [ ] Un evento con una hora de hace dos minutos se suma a su ventana, no a la actual.
- [ ] Mides cuántos segundos pasan entre que el productor emite y el consumidor actualiza el total.

## Lo que debes poder explicar

- [ ] Qué diferencia hay entre una cola y un flujo.
- [ ] Qué significan `">"` y `"0"` al leer con un grupo de consumidores.
- [ ] Por qué se confirma después de procesar y no antes.
- [ ] Hora del evento frente a hora de llegada: cuál usas para las ventanas y por qué.
- [ ] Qué gana el navegador con SSE frente a preguntar cada cinco segundos.
