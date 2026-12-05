# 🚀 DevSandbox — Validador de datos

**Repositorio:** `DevSandbox-validador-de-datos` · **Tipo:** biblioteca + ETL · **Tiempo:** 4–5 h · **Después de:** el gran integrador de este módulo

> Reglas, README y lista de cierre: [`NIGHTBUILDS.md`](../../NIGHTBUILDS.md). **No hay solución: el diseño es tuyo.**

## El caso

En tu DevSandbox anterior diste por hecho que el CSV venía bien. En la vida real no: montos vacíos, fechas imposibles, tipos inventados. Vas a construir una pequeña biblioteca que revisa un archivo y dice **exactamente** qué fila está mal y por qué, sin detenerse en el primer error.

Datos: `05_ingenieria_de_datos/datos/transacciones_sucias.csv` (con `csv.DictReader`, sin pandas).

## Qué practicas

| Tema | Dónde aparece |
|---|---|
| Funciones | Una función pequeña por comprobación |
| Excepciones | Excepciones propias y `try/except` que no se traga errores |
| POO | Una clase por regla y una clase que las coordina |

## Antes de empezar

**Necesitas saber:** todo el módulo 02 y lo que aprendiste de archivos en tu [DevSandbox anterior](../../01_fundamentos/03_devsandbox/challenge.md) (`with open`, `csv.DictReader`).

**Calentamiento** (por escrito y sin mirar apuntes):

1. ¿Cuándo lanzas una excepción y cuándo devuelves un valor?
2. ¿Qué gana una clase hija al llamar a `super().__init__()`?
3. ¿Por qué todo lo que lees de un CSV hay que convertirlo antes de operar?

## Lo nuevo que necesitas

Tres cosas que este proyecto usa y los retos no cubrieron. Predice, ejecuta y compara. **Esto es todo lo nuevo; el resto ya lo sabes.**

### Una clase base cuyas hijas hacen el trabajo

Un uso muy común de la herencia: la clase padre define **qué método existe** y cada hija lo implementa a su manera. Quien las usa las trata a todas igual, sin saber cuál es cuál.

```python
class Figura:
    def area(self):
        raise NotImplementedError("Cada figura calcula su área")

class Cuadrado(Figura):
    def __init__(self, lado):
        self.lado = lado

    def area(self):
        return self.lado ** 2

class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura

figuras = [Cuadrado(3), Rectangulo(2, 5)]

for figura in figuras:
    print(figura.area())
```

```
9
10
```

Añadir un `Triangulo` no obliga a tocar ni el bucle ni las otras clases. `NotImplementedError` es una excepción que ya trae Python para decir "esto lo define la clase hija".

### Escribir un CSV con `csv.DictWriter`

Es el espejo de `DictReader`: recibe diccionarios y escribe filas. `fieldnames` fija las columnas y su orden; `newline=""` evita líneas en blanco de más.

```python
import csv

filas = [{"id": "1", "monto": "50"}, {"id": "2", "monto": "80"}]

with open("salida.csv", "w", encoding="utf-8", newline="") as archivo:
    escritor = csv.DictWriter(archivo, fieldnames=["id", "monto"])
    escritor.writeheader()
    escritor.writerows(filas)

with open("salida.csv", encoding="utf-8") as archivo:
    print(archivo.read())
```

```
id,monto
1,50
2,80
```

### Argumentos de la terminal y archivos que no existen

`sys.argv` es la lista de lo que escribiste en la terminal: `sys.argv[0]` es el nombre del programa y `sys.argv[1]`, el primer argumento. Con `python validar.py datos.csv`, `sys.argv` vale `['validar.py', 'datos.csv']`.

Abrir un archivo que no existe lanza `FileNotFoundError`, que se captura como cualquier otra excepción.

```python
try:
    with open("no_existe.csv", encoding="utf-8") as archivo:
        contenido = archivo.read()
except FileNotFoundError:
    print("No encontré el archivo no_existe.csv")
```

```
No encontré el archivo no_existe.csv
```

## Hitos

**Hito 1 — Una regla como función.** `validar_monto(fila)` que lance `ValueError` con un mensaje claro si el monto está vacío, no es número o no es positivo.
*Comprueba:* pruébala a mano con 5 filas inventadas.

**Hito 2 — Excepciones propias.** `ErrorDeValidacion` (con la fila y el motivo) y subclases para monto, fecha y tipo.
*Comprueba:* puedes capturar todas con un solo `except ErrorDeValidacion`.

**Hito 3 — Reglas como clases.** Una clase base `Regla` con `validar(fila)` y una subclase por comprobación.
*Comprueba:* añadir una regla nueva no modifica las existentes.

**Hito 4 — El coordinador.** `Validador(reglas)` recorre el archivo completo, **no se detiene** en el primer error y devuelve las filas válidas y las rechazadas con su motivo.
*Comprueba:* válidas + rechazadas = filas del archivo.

**Hito 5 — ETL.** `python validar.py entrada.csv` escribe `validas.csv`, `rechazadas.csv` y un resumen por motivo en pantalla.
*Comprueba:* si el archivo no existe, termina con un mensaje claro, no con un traceback.

## Preguntas para defenderlo

- ¿Cuándo lanzas una excepción y cuándo devuelves `False`?
- ¿Qué error NO capturas a propósito y por qué?
- ¿Qué ganaste al convertir las reglas en clases? ¿Y qué complicaste?

## Súbelo de nivel

- Tests con `pytest` para cada regla (`05_ingenieria_de_datos/03_ingenieria_de_software/02_paquetes_y_pruebas/04`).
- Compáralo, cuando llegues, con la validación de Pydantic (`05_ingenieria_de_datos/06_apis_con_fastapi/01_construir/02`).
