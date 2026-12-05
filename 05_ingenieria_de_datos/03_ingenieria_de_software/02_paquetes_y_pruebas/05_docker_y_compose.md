# 🐳 Docker y Docker Compose

> **Objetivo:** que tu programa y los servicios que necesita (una base de datos, por ejemplo) arranquen igual en cualquier máquina con un solo comando.
> **Tiempo:** 2 h · **Antes de empezar:** lecciones 3 y 4 de esta sección, y `01_ingesta_de_datos/02_bases_de_datos` (conectarte a PostgreSQL con `psycopg` y variables de entorno)

**Cómo usar esta lección:** se hace en la terminal, en una carpeta nueva **fuera de este repositorio**. Necesitas Docker Desktop instalado y abierto. Cada paso da los comandos, lo que debes ver y un «tu turno». Escribe los comandos, no los pegues.

**Calentamiento (sin mirar apuntes):**
1. ¿Qué hace `pip install -e .`?
2. ¿Por qué una contraseña no debe estar escrita en el código? ¿Dónde va?
3. ¿Qué problema resuelve un entorno virtual?

---

## Paso 1 — Imagen y contenedor

**Aprenderás:** a ejecutar un programa sin instalarlo en tu máquina.

**Concepto:** una **imagen** es un paquete cerrado con un sistema, un programa y sus dependencias. Un **contenedor** es una imagen en ejecución. La relación es la misma que entre una clase y una instancia: de una imagen puedes arrancar muchos contenedores. Un entorno virtual aísla las bibliotecas de Python; un contenedor aísla también el sistema operativo y los servicios.

```bash
docker run --rm python:3.12-slim python -c "import sys; print('Hola desde Python', sys.version.split()[0])"
```

**Debes ver** (la primera vez, antes, la descarga de la imagen):

```
Hola desde Python 3.12.15
```

`python:3.12-slim` es la imagen (`nombre:etiqueta`). Lo que va después es el comando que se ejecuta dentro. `--rm` borra el contenedor al terminar. Ese Python no es el de tu máquina: compruébalo con `python --version`.

👉 **Tu turno 1:** ejecuta `docker images` y `docker ps -a`. ¿Qué lista cada uno? ¿Por qué el contenedor que acabas de ejecutar no aparece?

---

## Paso 2 — Un servicio: puertos y variables de entorno

**Aprenderás:** a levantar una base de datos en segundos y a conectarte a ella.

**Concepto:** un servicio se queda encendido, así que se lanza en segundo plano (`-d`). Tres opciones aparecen casi siempre:

| Opción | Para qué |
|---|---|
| `--name pg_leccion` | Darle un nombre para referirte a él |
| `-e CLAVE=valor` | Pasarle una variable de entorno (aquí, la contraseña) |
| `-p 5433:5432` | Publicar un puerto: `puerto_de_tu_máquina:puerto_del_contenedor` |

```bash
docker run -d --name pg_leccion -e POSTGRES_PASSWORD=secreto -p 5433:5432 postgres:17-alpine
docker ps
docker exec pg_leccion psql -U postgres -c "SELECT 1 AS funciona"
```

**Debes ver:**

```
pg_leccion  postgres:17-alpine  0.0.0.0:5433->5432/tcp
 funciona
----------
        1
(1 row)
```

`docker exec` ejecuta un comando **dentro** de un contenedor encendido. Desde tu máquina, la base está en `localhost:5433`.

Al terminar, apágalo y bórralo:

```bash
docker rm -f pg_leccion
```

👉 **Tu turno 2:** vuelve a crearlo, crea una tabla con `docker exec`, bórralo y créalo de nuevo. ¿Sigue la tabla? Anota la respuesta: es el motivo del paso 4.

---

## Paso 3 — Tu propia imagen: el Dockerfile

**Aprenderás:** a empaquetar tu programa con sus dependencias.

**Concepto:** un `Dockerfile` es la receta de una imagen. Cada instrucción crea una **capa** que Docker guarda en caché. Por eso se copian primero las dependencias y después el código: si solo cambias el código, no se reinstala todo.

`app.py`:

```python
import os

import psycopg
from fastapi import FastAPI

app = FastAPI()


@app.get("/salud")
def salud():
    with psycopg.connect(os.environ["DATABASE_URL"]) as conexion:
        version = conexion.execute("SELECT version()").fetchone()[0]
    return {"estado": "ok", "base": version.split(",")[0]}
```

`requirements.txt`:

```
fastapi==0.115.6
uvicorn==0.34.0
psycopg[binary]==3.2.3
```

`Dockerfile`:

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

| Instrucción | Qué hace |
|---|---|
| `FROM` | La imagen de la que partes |
| `WORKDIR` | La carpeta de trabajo dentro de la imagen |
| `COPY origen destino` | Copia archivos de tu máquina a la imagen |
| `RUN` | Ejecuta un comando **al construir** la imagen |
| `CMD` | El comando que se ejecuta **al arrancar** el contenedor |

`--host 0.0.0.0` hace que la API escuche fuera del contenedor; con `127.0.0.1` solo se oiría a sí misma.

```bash
docker build -t mi-api .
```

**Debes ver** que termina sin errores y que `docker images` lista `mi-api`.

👉 **Tu turno 3:** cambia una línea de `app.py` y vuelve a construir. ¿Qué pasos dicen `CACHED`? Ahora cambia `requirements.txt` y repite. ¿Qué cambió?

---

## Paso 4 — Varios servicios: Docker Compose

**Aprenderás:** a describir todo tu sistema en un archivo y levantarlo con un comando.

**Concepto:** la API necesita la base. En lugar de recordar dos comandos `docker run` largos, se declaran los servicios en `docker-compose.yml`. Compose crea una red donde cada servicio se alcanza **por su nombre**: desde la API, la base no está en `localhost`, está en `db`.

`docker-compose.yml`:

```yaml
services:
  db:
    image: postgres:17-alpine
    environment:
      POSTGRES_USER: banco
      POSTGRES_PASSWORD: banco
      POSTGRES_DB: banco
    volumes:
      - datos_db:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U banco"]
      interval: 2s
      retries: 15

  api:
    build: .
    environment:
      DATABASE_URL: postgresql://banco:banco@db:5432/banco
    ports:
      - "8010:8000"
    depends_on:
      db:
        condition: service_healthy

volumes:
  datos_db:
```

Tres cosas que no estaban en los pasos anteriores:

- **`volumes`** guarda los datos de la base fuera del contenedor. Sin él, borrar el contenedor borra los datos (lo que viste en el tu turno 2).
- **`healthcheck`** le dice a Docker cómo saber si la base ya acepta conexiones.
- **`depends_on` con `service_healthy`** hace que la API espere a que la base esté lista, no solo arrancada.

```bash
docker compose up -d --build
docker compose ps
curl localhost:8010/salud
```

**Debes ver:**

```
api  running  0.0.0.0:8010->8000/tcp
db   running  5432/tcp
{"estado":"ok","base":"PostgreSQL 17.11 on aarch64-unknown-linux-musl"}
```

(La versión exacta y la arquitectura dependen de tu máquina.)

Para mirar qué pasa y para apagar:

```bash
docker compose logs api      # lo que imprime un servicio
docker compose down          # apaga y borra contenedores; los datos del volumen siguen
docker compose down -v       # además borra los volúmenes: empiezas de cero
```

👉 **Tu turno 4:** quita el bloque `depends_on` y haz `docker compose down -v && docker compose up -d`. Llama a `/salud` de inmediato varias veces. ¿Qué pasa en los primeros segundos? Mira `docker compose logs api`.

---

## Paso 5 — Lo que no va en la imagen ni en Git

**Concepto:** las contraseñas de este ejemplo están escritas en el `docker-compose.yml` porque son de práctica. En un proyecto real van en un archivo `.env`, que Compose lee solo y que **no se sube a Git**:

`.env`:

```
POSTGRES_PASSWORD=banco
```

`docker-compose.yml` (fragmento):

```yaml
    environment:
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
```

Y un `.dockerignore`, que funciona como `.gitignore`, evita copiar a la imagen lo que no hace falta:

```
.git
.venv
__pycache__
.env
data/
```

👉 **Tu turno 5:** mueve las tres credenciales a `.env`, añade `.env` a `.gitignore` y comprueba que todo sigue funcionando.

---

## Reto de la lección

Sin mirar los pasos: en una carpeta nueva, escribe un script `contar.py` que se conecte a PostgreSQL, cree una tabla `visitas` si no existe, inserte una fila con la fecha y hora actual e imprima cuántas filas hay. Empaquétalo con un `Dockerfile` y levántalo junto a su base con `docker compose up`.

**Comprueba:**

- [ ] `docker compose up --build` imprime `Visitas: 1` y, al repetirlo, `Visitas: 2` (los datos persisten).
- [ ] `docker compose down -v` y otra vez `up`: vuelve a `Visitas: 1`.
- [ ] Ninguna credencial está escrita en `contar.py` ni en el `Dockerfile`.
- [ ] El script espera a que la base esté lista sin `time.sleep`.

## Lo que debes poder explicar

- [ ] Imagen frente a contenedor.
- [ ] Qué hacen `-p`, `-e`, `-d` y `--rm`.
- [ ] Por qué en el `Dockerfile` se copian las dependencias antes que el código.
- [ ] Por qué desde un servicio de Compose la base está en `db` y no en `localhost`.
- [ ] Qué se pierde con `docker compose down` y qué con `docker compose down -v`.
