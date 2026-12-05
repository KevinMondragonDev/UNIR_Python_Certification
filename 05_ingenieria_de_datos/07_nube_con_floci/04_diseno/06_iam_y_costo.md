# 🔐 IAM y costo: lo que el emulador no comprueba

> **Objetivo:** escribir los permisos mínimos de cada pieza de una arquitectura y estimar cuánto costaría al mes. Floci acepta cualquier permiso y no cobra: en AWS real, estas dos cosas son las que deciden si tu diseño es seguro y si alguien lo aprueba.
> **Tiempo:** 2 h · **Antes de empezar:** lecciones 1 a 5 de esta sección (conceptos de nube, S3, colas, Lambda y DynamoDB, y el método de diseño)

**Cómo usar esta lección:** arranca Floci (`docker compose up -d` en `05_ingenieria_de_datos/07_nube_con_floci`). Crea un archivo `iam.py` **fuera de este repositorio** y ve añadiendo cada paso. Necesita `pip install boto3`. Comprobado con Floci 2.1.

**Calentamiento (sin mirar apuntes):**
1. ¿Qué significa «responsabilidad compartida» en la nube? ¿Qué parte es tuya?
2. Recibir un mensaje de SQS, ¿lo borra? ¿Qué más tiene que hacer quien lo procesa?
3. Los 6 pasos del método de diseño, en orden.

---

## Paso 1 — Quién, qué y sobre qué

**Concepto:** en AWS **nada puede hacer nada** hasta que una política lo permite. Toda política responde tres preguntas:

| Pregunta | Campo | Ejemplo |
|---|---|---|
| ¿Se permite o se prohíbe? | `Effect` | `Allow` |
| ¿Qué operación? | `Action` | `s3:GetObject` (servicio`:`operación) |
| ¿Sobre qué recurso? | `Resource` | `arn:aws:s3:::banco-raw/*` |

Un **ARN** es el nombre completo y único de un recurso: `arn:aws:servicio:región:cuenta:recurso`. (S3 deja vacías la región y la cuenta porque el nombre de un bucket ya es único en todo el mundo.)

Las piezas de tu arquitectura no usan usuarios con contraseña: usan **roles**. Un rol es una identidad sin credenciales fijas que un servicio **asume** mientras trabaja. Tiene dos políticas:

- la de **confianza**: quién puede asumir el rol;
- la de **permisos**: qué puede hacer quien lo asume.

---

## Paso 2 — El rol de una función que procesa archivos

Una Lambda que lee un CSV del bucket crudo, lo limpia, lo deja en el bucket limpio y borra el mensaje de la cola. Eso, y **nada más**, es lo que su política permite:

```python
import json
import os

import boto3

ENDPOINT = os.environ.get("AWS_ENDPOINT_URL", "http://localhost:4566")
iam = boto3.client("iam", endpoint_url=ENDPOINT, region_name="us-east-1",
                   aws_access_key_id="test", aws_secret_access_key="test")

CONFIANZA = {
    "Version": "2012-10-17",
    "Statement": [{"Effect": "Allow", "Principal": {"Service": "lambda.amazonaws.com"}, "Action": "sts:AssumeRole"}],
}

PERMISOS = {
    "Version": "2012-10-17",
    "Statement": [
        {"Sid": "LeerCrudo", "Effect": "Allow", "Action": ["s3:GetObject"], "Resource": "arn:aws:s3:::banco-raw/*"},
        {"Sid": "EscribirLimpio", "Effect": "Allow", "Action": ["s3:PutObject"], "Resource": "arn:aws:s3:::banco-clean/*"},
        {"Sid": "LeerCola", "Effect": "Allow",
         "Action": ["sqs:ReceiveMessage", "sqs:DeleteMessage", "sqs:GetQueueAttributes"],
         "Resource": "arn:aws:sqs:us-east-1:000000000000:archivos-nuevos"},
    ],
}

roles = [rol["RoleName"] for rol in iam.list_roles()["Roles"]]
if "rol-procesador" not in roles:
    iam.create_role(RoleName="rol-procesador", AssumeRolePolicyDocument=json.dumps(CONFIANZA))
iam.put_role_policy(RoleName="rol-procesador", PolicyName="permisos-minimos", PolicyDocument=json.dumps(PERMISOS))

print(iam.get_role(RoleName="rol-procesador")["Role"]["Arn"])
print(iam.list_role_policies(RoleName="rol-procesador")["PolicyNames"])
```

**Salida esperada:**

```
arn:aws:iam::000000000000:role/rol-procesador
['permisos-minimos']
```

Ese ARN es el que pasas en `Role=` al crear la función (en las lecciones anteriores usabas uno inventado: Floci no lo comprueba). `"Version": "2012-10-17"` es la versión del lenguaje de políticas, no una fecha que debas cambiar. `Sid` es solo una etiqueta para leerla mejor.

Fíjate en lo que **no** está: no puede borrar objetos, no puede escribir en el bucket crudo, no puede leer otras colas.

---

## Paso 3 — Razonar una política: ¿esto se permite?

**Concepto:** Floci **no aplica** los permisos, así que no puedes probar un «acceso denegado» en local. Lo que sí puedes hacer es razonarlo. La regla de AWS es:

1. Por defecto, **todo está denegado**.
2. Un `Allow` que coincida en acción y recurso lo permite.
3. Un `Deny` explícito gana siempre a cualquier `Allow`.

Esta función aplica las reglas 1 y 2 a tu política, para comprobar tu razonamiento:

```python
def permite(politica, accion, recurso):
    for regla in politica["Statement"]:
        acciones = regla["Action"] if isinstance(regla["Action"], list) else [regla["Action"]]
        patron = regla["Resource"]
        coincide = recurso == patron or (patron.endswith("*") and recurso.startswith(patron[:-1]))
        if regla["Effect"] == "Allow" and accion in acciones and coincide:
            return True
    return False


print(permite(PERMISOS, "s3:GetObject", "arn:aws:s3:::banco-raw/2026/07/01/movimientos.csv"))
print(permite(PERMISOS, "s3:DeleteObject", "arn:aws:s3:::banco-raw/2026/07/01/movimientos.csv"))
print(permite(PERMISOS, "s3:PutObject", "arn:aws:s3:::banco-raw/otro.csv"))
```

**Salida esperada:**

```
True
False
False
```

Predice las tres antes de ejecutar. La segunda falla por la **acción** (nadie le dio `DeleteObject`); la tercera, por el **recurso** (puede escribir, pero no en ese bucket).

Es una simplificación para practicar: la evaluación real de AWS tiene más casos (comodines en mitad del ARN, condiciones, `Deny`). En una cuenta de AWS se comprueba con el *IAM Policy Simulator*.

👉 **Tu turno 3:** añade a `permite` la regla 3: si alguna regla con `Effect: Deny` coincide, devuelve `False` aunque haya un `Allow`. Pruébala añadiendo un `Deny` de `s3:GetObject` sobre `arn:aws:s3:::banco-raw/confidencial/*`.

---

## Paso 4 — Lo que una política mínima no lleva

| Mal | Por qué | Bien |
|---|---|---|
| `"Action": "*"` | Permite todo, incluido borrar el bucket | La lista exacta de operaciones que el código llama |
| `"Action": "s3:*"` | Incluye `DeleteBucket` y cambiar los permisos del bucket | `s3:GetObject`, `s3:PutObject` |
| `"Resource": "*"` | Vale para todos los buckets de la cuenta | El ARN del recurso concreto |
| Un rol para todas las funciones | Si una se ve comprometida, lo están todas | Un rol por pieza |

Cómo se escribe una política mínima: lee tu código, apunta **cada llamada** a boto3 (`get_object`, `put_object`, `receive_message`…) y sobre qué recurso la hace. Eso es la política. Si después el código falla con `AccessDenied`, añades justo esa acción.

Para terminar, borra el rol (la infraestructura creada se puede destruir):

```python
iam.delete_role_policy(RoleName="rol-procesador", PolicyName="permisos-minimos")
iam.delete_role(RoleName="rol-procesador")
```

---

## Paso 5 — Estimar el costo mensual

**Concepto:** en la nube se paga por **uso**, y cada servicio mide el uso en su propia unidad. Estimar es tres pasos: saber qué se cobra, contar cuánto vas a usar y multiplicar.

| Servicio | Qué se cobra |
|---|---|
| S3 | GB almacenados por mes, y número de peticiones |
| Lambda | Número de invocaciones, y GB-segundo (memoria asignada × tiempo de ejecución) |
| SQS / SNS | Número de peticiones o mensajes |
| DynamoDB (bajo demanda) | Lecturas y escrituras, y GB almacenados |
| Athena | GB de datos leídos por cada consulta |

Un cálculo con el volumen del NightBuild de esta sección (200 archivos diarios). **Los precios son de ejemplo**: cambian con el tiempo y con la región. Sustitúyelos por los de la [calculadora de precios de AWS](https://calculator.aws/) antes de usarlos en tu README.

```python
# Precios de EJEMPLO en USD. Sustitúyelos por los vigentes de https://calculator.aws/
PRECIO_S3_GB_MES = 0.023
PRECIO_LAMBDA_GB_SEGUNDO = 0.0000166667
PRECIO_LAMBDA_MILLON_INVOCACIONES = 0.20

archivos_al_dia = 200
mb_por_archivo = 5
segundos_por_archivo = 2
memoria_gb = 0.5
dias = 30

invocaciones = archivos_al_dia * dias
gb_segundo = invocaciones * segundos_por_archivo * memoria_gb
costo_lambda = gb_segundo * PRECIO_LAMBDA_GB_SEGUNDO + invocaciones / 1_000_000 * PRECIO_LAMBDA_MILLON_INVOCACIONES

gb_nuevos_al_mes = archivos_al_dia * dias * mb_por_archivo / 1024
costo_s3_primer_mes = gb_nuevos_al_mes * PRECIO_S3_GB_MES
costo_s3_mes_12 = gb_nuevos_al_mes * 12 * PRECIO_S3_GB_MES

print(invocaciones, gb_segundo)
print(f"Lambda: ${costo_lambda:.2f}")
print(f"S3, mes 1: ${costo_s3_primer_mes:.2f} | S3, mes 12: ${costo_s3_mes_12:.2f}")
```

**Salida esperada:**

```
6000 6000.0
Lambda: $0.10
S3, mes 1: $0.67 | S3, mes 12: $8.09
```

Dos cosas que este cálculo enseña y que valen con cualquier precio:

- **El cómputo aquí es casi gratis; el almacenamiento crece.** Lambda cuesta lo mismo cada mes. S3 guarda todo lo anterior, así que el mes 12 cuesta doce veces el primero. La pregunta de diseño es qué se borra o se archiva, y cuándo.
- **Lo que domina el costo no suele ser lo que esperas.** Por eso se estima antes de construir y se escribe con qué supuestos (tamaño de archivo, duración, memoria).

AWS tiene además una capa gratuita mensual para varios servicios: tenla en cuenta, pero no diseñes contando con ella.

👉 **Tu turno 5:** añade a la estimación la cola (dos peticiones por archivo: recibir y borrar) y una tabla de DynamoDB con una escritura por archivo. Busca los dos precios en la calculadora. ¿Cambia cuál es el servicio más caro?

---

## Reto de la lección

Sin mirar los pasos: toma el diagrama que hiciste en la lección 5 (o el del NightBuild de esta sección) y, **para cada pieza que ejecuta código**, escribe su política de permisos y créala como rol en Floci. Después estima el costo mensual del diseño completo.

**Comprueba:**

- [ ] Ninguna política contiene `"*"` en `Action` ni un `Resource` que sea solo `"*"`.
- [ ] Cada acción de cada política corresponde a una llamada concreta de tu código, y puedes señalarla.
- [ ] Hay un rol por pieza, no uno compartido.
- [ ] Tu estimación dice qué servicio es el más caro, con qué supuestos y de dónde salen los precios.
- [ ] Tu script crea los roles y también los borra.

## Lo que debes poder explicar

- [ ] Las tres preguntas que responde una política.
- [ ] Qué diferencia hay entre la política de confianza y la de permisos de un rol.
- [ ] Qué gana un `Deny` explícito frente a un `Allow`.
- [ ] Por qué `"Action": "s3:*"` no es una política mínima.
- [ ] Qué parte del costo de un data lake crece con el tiempo y cuál no.
