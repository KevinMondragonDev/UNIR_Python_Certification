# 🔁 Repaso: que lo aprendido no se borre

Lo que estudias hoy lo olvidas en buena parte en una semana **salvo que lo recuperes de memoria**. Releer apuntes da sensación de saber; lo que fija el aprendizaje es intentar recordar sin mirar, espaciado en el tiempo y mezclando temas. Este archivo organiza eso.

## El sistema (15 minutos, tres veces por semana)

1. **Calentamiento en cada lección.** Las de los módulos 01, 02, 03, 05 y las fases del 06 empiezan con 3 preguntas sobre lo anterior. Respóndelas **por escrito y sin mirar** antes de leer nada. Si fallas una, anótala abajo en «Mis puntos débiles».
2. **Repaso espaciado.** Cuando termines una sección, apunta la fecha en la tabla. Vuelve a su banco de preguntas a los **2 días**, a la **semana** y al **mes**.
3. **Sin mirar, y en voz alta.** Responde como si se lo explicaras a alguien que no sabe. Si no puedes explicarlo con sencillez, todavía no lo entiendes.
4. **Corrige después.** Solo al terminar abres la lección y comparas. Marca ✅ (lo supe), 🟡 (a medias) o ❌ (no).
5. **Lo ❌ vuelve mañana.** Lo ✅ tres veces seguidas sale del repaso.

Las preguntas no traen respuesta a propósito: están en las lecciones y en tu propio código.

## Calendario de repaso

| Sección | Terminada el | +2 días | +1 semana | +1 mes |
|---|---|---|---|---|
| Módulo 01 Fundamentos | | | | |
| Módulo 02 Funciones y POO | | | | |
| Módulo 03 Python para datos | | | | |
| Módulo 04 Retos de Python | | | | |
| 00 SQL y PostgreSQL | | | | |
| 01 Ingesta | | | | |
| 02 Limpieza y eficiencia | | | | |
| 03 Ingeniería de software | | | | |
| 04 Pipelines | | | | |
| 05 Patrones de diseño | | | | |
| 06 APIs con FastAPI | | | | |
| 07 Nube con Floci | | | | |
| 08 Python tipado y arquitectura limpia | | | | |
| Módulo 06 Spark | | | | |
| Módulo 07 Retos de integración | | | | |

## Banco de preguntas

Primero van las secciones del módulo 05 (ingeniería de datos); al final, los bancos de los demás módulos. Úsalos todos igual.

### 00 SQL y PostgreSQL
1. `WHERE` frente a `HAVING`: ¿qué filtra cada uno y cuál se ejecuta antes?
2. ¿Por qué `columna = NULL` no devuelve lo que esperas?
3. `JOIN` frente a `LEFT JOIN`. ¿Qué cambia si un filtro va en el `ON` o en el `WHERE`?
4. `GROUP BY` frente a una función de ventana: ¿qué conserva cada uno?
5. ¿Qué problema resuelve una transacción? Explícalo con una transferencia.
6. ¿Cuándo ayuda un índice, cuánto cuesta y cómo compruebas que se usa?
7. Escribe de memoria: el saldo total por cliente, con su nombre, de mayor a menor.

### 01 Ingesta
1. ¿Por qué Parquet y no CSV en un data lake? Dos razones.
7. ¿Qué es un grupo de filas y qué guarda el pie de un archivo Parquet?
8. ¿Qué es el «predicate pushdown» y por qué depende del orden al escribir?
9. ¿Por qué no se particiona por una columna con miles de valores? ¿Qué se hace en su lugar?
2. ¿Qué es la inyección de SQL y cómo la evitan los parámetros?
3. ¿Qué diferencia hay entre un error 4xx y un 5xx? ¿En cuál reintentas?
4. ¿Qué tres excepciones distintas puede dar `requests` y qué significa cada una?
5. ¿Para qué sirve `record_path` en `json_normalize`?
6. Escribe de memoria: leer una tabla de PostgreSQL a un DataFrame.

### 02 Limpieza y eficiencia
1. ¿Por qué se diagnostica antes de limpiar? ¿Qué cuentas primero?
2. Copia exacta frente a misma clave con distinto contenido: ¿qué haces con cada una?
3. ¿Qué riesgo tiene imputar la mediana?
4. ¿Por qué `x in conjunto` es más rápido que `x in lista`?
5. Ordena de más lenta a más rápida: `apply`, `iterrows`, vectorizado, `itertuples`.
6. ¿Qué hace el modo perezoso de Polars que no hace `read_csv`?
7. Escribe de memoria: convertir a número una columna con `$` y comas.

### 03 Ingeniería de software
1. ¿Qué diferencia hay entre `git restore`, `git restore --staged` y `git revert`?
2. ¿Qué es un conflicto de merge y cómo se resuelve?
3. ¿Qué hace `pip install -e .`?
4. Las tres partes de un test.
5. ¿Para qué sirven `parametrize` y un fixture?
6. ¿Cobertura del 100 % significa código sin errores? Da un contraejemplo.

### 04 Pipelines
1. ETL frente a ELT: ¿dónde se transforma en cada uno y cuándo eliges cuál?
2. Define «idempotente» con un ejemplo. Dos recetas para conseguirlo.
3. ¿Por qué se valida **antes** de cargar?
4. ¿Qué es un DAG? ¿Qué es la fecha lógica de una ejecución?
5. ¿Por qué entre tareas de Airflow viajan rutas y no DataFrames?
6. Escribe de memoria: un UPSERT en PostgreSQL.

### 05 Patrones de diseño
1. ¿Qué es la inyección de dependencias y qué facilita?
2. ¿Qué problema resuelve cada uno: Adapter, Repository, Template Method?
3. ¿Cuándo **no** usarías un patrón?
4. ¿Qué es una marca de agua (watermark) y cuándo se actualiza?
5. Explica write-audit-publish en tres frases.
6. SCD tipo 1 frente a tipo 2: ¿qué pregunta de negocio solo responde el tipo 2?

### 06 APIs con FastAPI
1. ¿Qué hace FastAPI con un type hint en un parámetro de ruta?
2. ¿Por qué el modelo de salida es distinto del de entrada?
3. Las tres capas y qué **no** debe saber cada una.
4. ¿Para qué sirve `dependency_overrides` en los tests?
5. ¿Qué código devuelves cuando: no existe, la regla de negocio lo impide, el JSON es inválido?

### 07 Nube con Floci
1. ¿Qué es lo único que cambia en tu código entre Floci y AWS real?
2. ¿Por qué la clave de un objeto en S3 «es el diseño»?
3. Recibir un mensaje de SQS, ¿lo borra? ¿Qué es el visibility timeout?
4. ¿Para qué sirve una DLQ? ¿Con qué patrón de datos se corresponde?
5. SQS frente a SNS: ¿cuándo cada uno?
6. ¿Cuándo DynamoDB y cuándo PostgreSQL?
7. Los 6 pasos del método de diseño, en orden.
8. Las tres preguntas que responde una política de IAM. ¿Por qué `"Action": "s3:*"` no es mínima?
9. En un data lake, ¿qué parte del costo crece con el tiempo y cuál no?

### 08 Python tipado y arquitectura limpia
1. ¿Comprueba Python los tipos al ejecutar? ¿Qué gana un proyecto con mypy que no le dan los tests?
2. ¿Para qué sirven `X | None`, `Literal`, `NewType` y `Protocol`? Un ejemplo de cada uno.
3. Enuncia la regla de dependencia. ¿Qué va en el dominio, en un caso de uso y en un adaptador?
4. ¿Qué es un puerto y quién lo define?
5. Lista blanca frente a lista negra: ¿por qué una gramática es una lista blanca?
6. ¿Por qué se normaliza un texto antes de analizarlo? Un ataque que la normalización no resuelve.
7. ¿Qué puede garantizar un analizador sintáctico y qué no, frente a una inyección de prompts?

### Módulo 01 — Fundamentos: estructuras de datos y control de flujo
1. Lista, tupla, diccionario y set: una situación en la que elegirías cada uno.
2. ¿Qué significa que una lista sea mutable y una tupla no? Un error típico que causa.
3. ¿Qué hacen `break` y `continue`? ¿En qué se diferencian?
4. ¿Cuándo `for` y cuándo `while`?
5. Escribe de memoria: contar cuántas veces aparece cada palabra de una lista.
6. ¿Qué diferencia hay entre `d["x"]` y `d.get("x", 0)`?
7. ¿Con qué valor inicializas la variable para buscar el máximo de una lista, y por qué?

### Módulo 02 — Funciones, excepciones y POO
1. ¿Qué diferencia hay entre un parámetro y un argumento? ¿Y entre `print` y `return`?
2. ¿Qué devuelve una función sin `return`? ¿Qué es un valor por defecto?
3. ¿Cuándo lanzas una excepción y cuándo devuelves un valor especial?
4. ¿Qué hace `finally`? ¿Por qué un `except:` sin tipo es mala idea?
5. Clase, instancia, atributo y método: define cada uno con un ejemplo.
6. ¿Qué hace `super().__init__()`? ¿Qué significa sobrescribir un método?
7. Escribe de memoria: una excepción propia, lanzada desde un método y capturada fuera.

### Módulo 03 — Python para datos: lenguaje, análisis y visualización
1. ¿Qué es una función anónima y cuándo es mejor una función con nombre?
2. Herencia frente a composición: ¿cuándo cada una?
3. ¿Qué diferencia hay entre una Series y un DataFrame? ¿Qué es el índice?
4. `loc` frente a `iloc`.
5. `merge`, `concat` y `groupby`: qué hace cada uno.
6. ¿Qué gráfica eliges para: una distribución, una relación entre dos variables, una evolución en el tiempo?
7. Escribe de memoria: leer un CSV, filtrar filas y agrupar por una columna.
8. ¿Qué hacen `*args` y `**kwargs`?

### Módulos 04 y 07 — Retos de Python y de integración
1. Las tres etapas de un ETL y qué hace cada una.
2. ¿Qué es el procesamiento incremental y qué hay que guardar para hacerlo?
3. ¿Qué comprueba un marco de calidad de datos? Cuatro tipos de regla.
4. ¿Por qué un reintento necesita espera creciente?
5. Ante un requisito ambiguo, ¿qué haces antes de escribir código?

### Módulo 06 — Spark
1. Driver, executor y cluster manager: qué hace cada uno.
2. ¿Qué es la evaluación perezosa? Transformación frente a acción.
3. ¿Qué provoca un shuffle y por qué es caro?
4. `repartition` frente a `coalesce`.
5. ¿Cuándo conviene un broadcast join?
6. ¿Qué es el *skew* y cómo lo detectas en la Spark UI?
7. ¿Por qué se evitan las UDF de Python?

## Repaso mezclado (interleaving)

Una vez por semana, en lugar del banco de una sola sección, coge **una pregunta de cada sección ya terminada**, en orden aleatorio. Mezclar temas cuesta más y por eso funciona mejor: te obliga a decidir qué idea aplica, igual que en una entrevista.

Además, estos problemas cruzan secciones. Resuélvelos en papel antes que en el teclado:

1. Un pipeline diario descarga de una API, limpia y carga en PostgreSQL. Falla a las 3:00 a mitad de la carga y se reintenta. Recorre cada etapa y di qué la hace segura ante el reintento. *(01, 02, 04, 05)*
2. Te dan un CSV de 40 GB con montos sucios y 8 GB de memoria. Tres formas de procesarlo y cuándo elegirías cada una. *(01, 02)*
3. Tu función de limpieza tiene un `if` por cada formato de archivo. Rediséñala para que añadir un formato no la modifique, y di cómo la probarías. *(03, 05)*
4. El mismo resumen por cuenta lo necesitan una app (milisegundos, por clave) y un analista (consultas libres). ¿Dónde lo guardas para cada uno y cómo lo mantienes sincronizado? *(04, 06, 07)*
5. Diseña la API que sirve el resultado del problema 1: endpoints, códigos de estado y qué pasa si la carga de hoy aún no terminó. *(04, 06)*

## Mis puntos débiles

Anota aquí lo que fallas dos veces. Es tu lista de estudio real.

| Fecha | Pregunta o tema | Por qué fallé | Repasado |
|---|---|---|---|
| | | | |

## Diario de aprendizaje (2 minutos al cerrar cada sesión)

Tres líneas, sin mirar el código:

1. Lo que hoy puedo hacer y ayer no.
2. Lo que todavía no entiendo.
3. Lo primero que haré en la próxima sesión.
