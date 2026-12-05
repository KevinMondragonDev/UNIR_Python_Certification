# 🧪 Entornos virtuales del programa

Un **entorno virtual** es una carpeta con su propio Python y sus propias bibliotecas. Lo que instalas en uno no afecta a los demás.

## La regla

> **Un entorno general para todo el programa, y un entorno propio solo donde hace falta.**

Hace falta un entorno propio cuando una herramienta **fija versiones** de bibliotecas que chocarían con las del resto, o cuando **pesa tanto** que no tiene sentido cargar con ella todo el curso. En los demás casos, separar entornos solo añade pasos y errores de «no encuentra el módulo».

## Qué entorno usa cada parte

| Parte del programa | Entorno | Por qué |
|---|---|---|
| Módulos 01, 02, 03 y 04 | General | Python puro, pandas y gráficas: no chocan con nada |
| Módulo 05, todas las secciones menos Airflow | General | Las dependencias están en `requirements.txt` |
| Módulo 05 · `04_pipelines`, lección 3 (Airflow) y `NightBuilds-pipeline-banco` | **Propio:** `~/airflow-venv` | Airflow fija cientos de versiones y rompe otras bibliotecas |
| Módulo 06 (Spark) y módulo 07 | General | PySpark está en `requirements.txt`; además necesita Java 17 |
| Capstone · lección 02 (dbt) y reto 2 | **Propio:** `~/dbt-venv` | dbt fija las versiones de muchas bibliotecas |
| Capstone · lección 06 (embeddings) y reto 4 | **Propio:** `~/rag-venv` | El motor de modelos es pesado y solo lo usa este reto |
| Capstone · resto de lecciones y retos | General | `redis`, `boto3`, `fastapi` y `psycopg` están en `requirements.txt` |
| Cada DevSandbox y NightBuild | **Propio:** `.venv` dentro de su repositorio | Es un proyecto aparte: debe poder instalarse desde cero con su propio `requirements.txt` o `pyproject.toml` |

Los servicios (PostgreSQL, Redis, Floci) no van en ningún entorno de Python: corren en Docker. Ver la [lección de Docker y Compose](../05_ingenieria_de_datos/03_ingenieria_de_software/02_paquetes_y_pruebas/05_docker_y_compose.md).

## El entorno general

Una sola vez, desde la raíz de este repositorio. Elige una de las dos formas.

Con Conda (incluye Java para Spark):

```bash
conda env create -f environment.yml
conda activate desarrollo
```

Con `venv`:

```bash
python -m venv .venv
source .venv/bin/activate          # en Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Los entornos propios

Se crean cuando llegas a esa parte, no antes. Los tres viven en tu carpeta de usuario, fuera del repositorio.

```bash
# Airflow (módulo 05, sección 04, lección 3)
python -m venv ~/airflow-venv && source ~/airflow-venv/bin/activate
pip install apache-airflow        # la lección explica cómo fijar versiones

# dbt (capstone, lección 02 y reto 2)
python -m venv ~/dbt-venv && source ~/dbt-venv/bin/activate
pip install -r 08_capstone/00_preparacion/requirements-dbt.txt

# Embeddings (capstone, lección 06 y reto 4)
python -m venv ~/rag-venv && source ~/rag-venv/bin/activate
pip install -r 08_capstone/00_preparacion/requirements-rag.txt
```

## Cambiar de entorno

```bash
deactivate                              # sale del entorno actual
source ~/dbt-venv/bin/activate          # entra en otro
which python                            # comprueba cuál está activo
```

El nombre del entorno activo aparece entre paréntesis al principio de la línea de la terminal. Si un `import` falla con «No module named…», lo primero que debes mirar es eso: casi siempre estás en el entorno equivocado.

## En tus propios proyectos

Cada DevSandbox y NightBuild lleva su entorno dentro de su carpeta, y esa carpeta **no se sube a Git** (va en `.gitignore`). Lo que sí se sube es la lista de dependencias, para que otra persona pueda recrearlo:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

Es el primer criterio de [`RUBRICA.md`](../RUBRICA.md): «clonar, instalar y ejecutar funciona con solo el README».
