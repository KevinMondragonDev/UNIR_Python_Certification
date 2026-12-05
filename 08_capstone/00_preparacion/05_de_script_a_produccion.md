# 🚦 De script a producción

> **Objetivo:** las cinco piezas que convierten un pipeline que funciona cuando tú lo ejecutas en uno que otra persona puede operar: infraestructura como código, secretos, orquestación con reintentos, logs que se pueden consultar e integración continua.
> **Tiempo:** 3 h · **Antes de empezar:** Lambda y colas en Floci (`05_ingenieria_de_datos/07_nube_con_floci`, lecciones 3 y 4), `logging` y reintentos (`04_retos_de_python`, retos 06 y 10), pytest y Git (`05_ingenieria_de_datos/03_ingenieria_de_software`)
> **La necesita:** reto 3 del capstone

**Cómo usar esta lección:** arranca Floci (`cd 05_ingenieria_de_datos/07_nube_con_floci && docker compose up -d`). Crea un archivo `produccion.py` **fuera de este repositorio** y ve añadiendo cada paso. Necesita `pip install boto3`. Comprobado con Floci 2.1.

**Calentamiento (sin mirar apuntes):**
1. ¿Qué es un backoff y por qué un reintento lo necesita?
2. ¿Para qué sirve una DLQ?
3. ¿Qué significa que una operación sea idempotente?

---

## Paso 1 — Infraestructura como código: crear y destruir

**Concepto:** un recurso creado a mano en una consola no se puede repetir, revisar ni deshacer. **Infraestructura como código** significa que todo lo que tu pipeline necesita lo crea un programa que está en Git. Dos reglas:

1. **Idempotente:** ejecutarlo dos veces deja lo mismo que ejecutarlo una. Antes de crear, comprueba si ya existe.
2. **Reversible:** hay otra función que lo borra todo.

```python
import io
import json
import logging
import os
import time
import zipfile

import boto3

ENDPOINT = os.environ.get("AWS_ENDPOINT_URL", "http://localhost:4566")


def cliente(servicio):
    return boto3.client(servicio, endpoint_url=ENDPOINT, region_name="us-east-1",
                        aws_access_key_id="test", aws_secret_access_key="test")


secretos, funciones, pasos = cliente("secretsmanager"), cliente("lambda"), cliente("stepfunctions")
ROL = "arn:aws:iam::000000000000:role/rol-de-practica"
```

Los pasos 2 a 4 siguen siempre el mismo patrón: **listar, comprobar, crear**. El paso 6 escribe la función que lo destruye.

> En un equipo esto se hace con una herramienta declarativa (Terraform, CloudFormation o CDK), donde describes el estado final y la herramienta calcula qué crear. La idea es la misma; aquí usas boto3 porque ya lo conoces.

---

## Paso 2 — Secretos fuera del código

**Concepto:** una contraseña en el código acaba en Git, y lo que entra en Git no sale. Un **gestor de secretos** la guarda cifrada; tu programa la pide al arrancar, con su propio permiso.

```python
nombres = [s["Name"] for s in secretos.list_secrets()["SecretList"]]
if "banco/postgres" not in nombres:
    secretos.create_secret(Name="banco/postgres", SecretString=json.dumps({"usuario": "etl", "clave": "s3creta"}))

credenciales = json.loads(secretos.get_secret_value(SecretId="banco/postgres")["SecretString"])
print(credenciales["usuario"], "*" * len(credenciales["clave"]))
```

**Salida esperada:**

```
etl *******
```

La clave se enmascara al imprimir a propósito: **un secreto no se escribe nunca en un log**. En un proyecto real, el valor inicial tampoco estaría en este archivo: se carga una vez, a mano o desde el sistema de despliegue.

---

## Paso 3 — Una tarea que puede fallar

Una función Lambda que simula la carga. Con `{"romper": true}` falla, para poder probar el camino de error:

```python
CODIGO = '''
def manejador(evento, contexto):
    if evento.get("romper"):
        raise ValueError("El archivo de hoy no cumple el formato")
    return {"filas": 400}
'''
paquete = io.BytesIO()
with zipfile.ZipFile(paquete, "w") as archivo:
    archivo.writestr("cargar.py", CODIGO)

existentes = [f["FunctionName"] for f in funciones.list_functions()["Functions"]]
if "cargar" not in existentes:
    funciones.create_function(FunctionName="cargar", Runtime="python3.12", Role=ROL,
                              Handler="cargar.manejador", Code={"ZipFile": paquete.getvalue()})
    funciones.get_waiter("function_active_v2").wait(FunctionName="cargar")
arn_funcion = funciones.get_function(FunctionName="cargar")["Configuration"]["FunctionArn"]
```

---

## Paso 4 — Orquestación: reintentos y un camino para el fallo

**Concepto:** Step Functions ejecuta una **máquina de estados** descrita en JSON. Lo que en el reto 10 escribiste a mano (reintentar con espera creciente) aquí se **declara**:

- **`Retry`**: cuántas veces reintentar, con qué espera y cuánto crece.
- **`Catch`**: a qué estado ir cuando los reintentos se agotan. Sin él, el fallo se queda sin dueño.

```python
DEFINICION = {
    "StartAt": "Cargar",
    "States": {
        "Cargar": {
            "Type": "Task",
            "Resource": arn_funcion,
            "Retry": [{"ErrorEquals": ["States.ALL"], "IntervalSeconds": 1, "MaxAttempts": 2, "BackoffRate": 2.0}],
            "Catch": [{"ErrorEquals": ["States.ALL"], "ResultPath": "$.error", "Next": "Avisar"}],
            "Next": "Listo",
        },
        "Avisar": {"Type": "Pass", "Result": "Alerta enviada a guardia", "ResultPath": "$.aviso", "Next": "Fallido"},
        "Fallido": {"Type": "Fail", "Error": "CargaFallida", "Cause": "La carga falló tras los reintentos"},
        "Listo": {"Type": "Succeed"},
    },
}
maquinas = {m["name"]: m["stateMachineArn"] for m in pasos.list_state_machines()["stateMachines"]}
if "pipeline-banco" not in maquinas:
    maquinas["pipeline-banco"] = pasos.create_state_machine(
        name="pipeline-banco", definition=json.dumps(DEFINICION), roleArn=ROL)["stateMachineArn"]


def ejecutar(entrada):
    arn = pasos.start_execution(stateMachineArn=maquinas["pipeline-banco"], input=json.dumps(entrada))["executionArn"]
    while True:
        resultado = pasos.describe_execution(executionArn=arn)
        if resultado["status"] != "RUNNING":
            break
        time.sleep(0.5)
    eventos = pasos.get_execution_history(executionArn=arn)["events"]
    intentos = sum(1 for evento in eventos if evento["type"] == "LambdaFunctionScheduled")
    return resultado["status"], resultado.get("output"), intentos


print(ejecutar({"romper": False}))
print(ejecutar({"romper": True}))
```

**Salida esperada** (la segunda tarda unos segundos por las esperas):

```
('SUCCEEDED', '{"filas":400}', 1)
('FAILED', None, 3)
```

En la ejecución que falla hay **3 intentos**: el original y los 2 reintentos. Después el `Catch` lleva a `Avisar` y la ejecución termina como `FAILED`, que es lo correcto: un fallo no debe acabar en verde. El estado `Avisar` es un `Pass` de práctica; en tu reto publicará en un tema de SNS.

👉 **Tu turno 4:** cambia `MaxAttempts` a `0` y borra el `Catch`. Vuelve a crear la máquina con otro nombre y ejecútala rota. ¿Qué diferencia ves en el historial (`get_execution_history`)? ¿Quién se entera del fallo?

---

## Paso 5 — Logs que se pueden consultar y métricas

**Concepto:** un log escrito para leerlo una persona («Carga terminada con 400 filas en 3 s») no se puede filtrar ni sumar. Un **log estructurado** es una línea de JSON: cada dato es un campo. De esos campos salen las **métricas** (filas procesadas, duración) sin escribir nada más.

```python
class FormatoJson(logging.Formatter):
    def format(self, registro):
        datos = {"nivel": registro.levelname, "mensaje": registro.getMessage()}
        datos.update(getattr(registro, "datos", {}))
        return json.dumps(datos, ensure_ascii=False)


manejador = logging.StreamHandler()
manejador.setFormatter(FormatoJson())
logger = logging.getLogger("pipeline")
logger.addHandler(manejador)
logger.setLevel(logging.INFO)
logger.propagate = False

logger.info("Carga terminada", extra={"datos": {"etapa": "cargar", "filas": 400, "segundos": 3.2}})
logger.error("Carga rechazada", extra={"datos": {"etapa": "validar", "motivo": "montos negativos", "filas_malas": 12}})
```

**Salida esperada:**

```
{"nivel": "INFO", "mensaje": "Carga terminada", "etapa": "cargar", "filas": 400, "segundos": 3.2}
{"nivel": "ERROR", "mensaje": "Carga rechazada", "etapa": "validar", "motivo": "montos negativos", "filas_malas": 12}
```

Tres métricas dicen casi todo sobre un pipeline: **cuántas filas** procesó, **cuánto tardó** y **qué antigüedad tiene el último dato cargado**. La tercera es la que detecta el fallo más difícil: que el pipeline **no se haya ejecutado**. Si nadie lo lanzó, no hay ningún log de error; solo un dato que envejece.

👉 **Tu turno 5:** escribe una función `antiguedad_en_horas(fecha_ultimo_dato)` y la regla de alerta: si supera 26 horas en un pipeline diario, se avisa. ¿Por qué 26 y no 24?

---

## Paso 6 — Destruir

```python
def destruir():
    for maquina in pasos.list_state_machines()["stateMachines"]:
        if maquina["name"] == "pipeline-banco":
            pasos.delete_state_machine(stateMachineArn=maquina["stateMachineArn"])
    if "cargar" in [f["FunctionName"] for f in funciones.list_functions()["Functions"]]:
        funciones.delete_function(FunctionName="cargar")
    if "banco/postgres" in [s["Name"] for s in secretos.list_secrets()["SecretList"]]:
        secretos.delete_secret(SecretId="banco/postgres", ForceDeleteWithoutRecovery=True)


destruir()
destruir()
print(len(pasos.list_state_machines()["stateMachines"]))
```

**Salida esperada:**

```
0
```

Se llama dos veces a propósito: destruir también debe ser idempotente.

---

## Paso 7 — Integración continua

**Concepto:** nadie debe poder llevar a la rama principal un cambio que rompe las pruebas. Un flujo de **integración continua** las ejecuta solo en cada *pull request*. En GitHub se define con un archivo YAML en `.github/workflows/`.

`.github/workflows/ci.yml`:

```yaml
name: CI

on:
  pull_request:
  push:
    branches: [main]

jobs:
  calidad:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install -e ".[dev]"
      - run: ruff check .
      - run: pytest
```

| Clave | Qué dice |
|---|---|
| `on` | Cuándo se ejecuta: en cada pull request y en cada push a `main` |
| `jobs` → `runs-on` | En qué máquina (una nueva y limpia cada vez) |
| `steps` → `uses` | Una acción ya hecha: descargar el código, instalar Python |
| `steps` → `run` | Un comando. Si devuelve error, el flujo falla y el pull request queda en rojo |

Este repositorio tiene uno real: mira [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml). Para que el rojo **impida** fusionar, en GitHub se activa la protección de la rama `main` (Settings → Branches → exigir que pasen las comprobaciones).

> Este paso no se puede ejecutar en tu máquina: se comprueba subiendo el archivo a un repositorio de GitHub y abriendo un pull request.

👉 **Tu turno 7:** en uno de tus NightBuilds, añade el flujo, abre un pull request con un test roto y comprueba que sale en rojo.

---

## La guía de operación (*runbook*)

No es código, pero es lo que decide si alguien que no eres tú puede arreglarlo a las tres de la mañana. Una entrada por cada fallo probable, siempre con las mismas cuatro partes:

| Parte | Ejemplo |
|---|---|
| **Síntoma** | Llega la alerta «antigüedad del dato > 26 h» |
| **Cómo confirmarlo** | El comando exacto para ver la última ejecución y su estado |
| **Qué hacer** | Pasos numerados, con los comandos, para relanzar el día afectado |
| **Cuándo escalar** | Si relanzar falla dos veces, a quién se avisa y con qué datos |

## Reto de la lección

Sin mirar los pasos: añade a la máquina de estados una segunda tarea `Validar` que se ejecute **antes** de `Cargar`. Si la validación falla **no** debe reintentarse (un dato malo no mejora por esperar): va directa a `Avisar`.

**Comprueba:**

- [ ] Con datos válidos: `SUCCEEDED`, y las dos tareas se ejecutan una vez.
- [ ] Con validación rota: `FAILED`, con **un** solo intento de `Validar` y ninguno de `Cargar`.
- [ ] Tu script crea todo desde cero, y `destruir()` dos veces no falla.
- [ ] Ningún secreto aparece en la salida ni en los logs.

## Lo que debes poder explicar

- [ ] Qué gana un equipo con infraestructura como código frente a crear recursos a mano.
- [ ] Por qué un secreto no va en el código ni en un log.
- [ ] Qué diferencia hay entre `Retry` y `Catch`, y qué fallos **no** se reintentan.
- [ ] Cómo te enteras de que un pipeline no se ejecutó.
- [ ] Qué impide que un cambio que rompe las pruebas llegue a `main`.
