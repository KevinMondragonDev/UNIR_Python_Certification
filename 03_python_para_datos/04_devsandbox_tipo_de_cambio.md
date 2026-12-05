# 🚀 DevSandbox — Radar del tipo de cambio

**Repositorio:** `DevSandbox-tipo-de-cambio` · **Tipo:** ETL + análisis + dashboard · **Tiempo:** 6–8 h · **Después de:** las tres carpetas de este módulo

> Reglas, README y lista de cierre: [`NIGHTBUILDS.md`](../NIGHTBUILDS.md). **No hay solución: el diseño es tuyo.**

## El caso

Una tienda en línea compra en dólares y vende en pesos. Quiere entender cómo se ha movido el tipo de cambio en los últimos dos años para decidir cuándo comprar. Tú preparas los datos, los analizas y entregas un tablero interactivo.

Datos: API pública y sin clave. Desde pandas: `pd.read_json("https://api.frankfurter.dev/v1/2024-10-01..2026-09-30?base=USD&symbols=MXN,EUR")`.

## Qué practicas

| Carpeta | Dónde aparece |
|---|---|
| `01_core_python` | Funciones documentadas, una clase para el pipeline, excepciones |
| `02_analisis_datos` | pandas, limpieza, series de tiempo (medias móviles, remuestreo) |
| `03_visualizacion` | Matplotlib para el análisis, Plotly para el tablero |

## Antes de empezar

**Necesitas:** los cinco bloques de este módulo, en especial `02_analisis_datos/07_series_de_tiempo.py` y `03_visualizacion/04_plotly.py`.

**Calentamiento** (por escrito y sin mirar apuntes):

1. ¿Qué hace `resample("M")` y qué necesita el índice para que funcione?
2. ¿Qué diferencia hay entre una media móvil de 7 días y una de 30 al mirarlas en una gráfica?
3. ¿Qué gráfica eliges para mostrar una evolución en el tiempo y cuál para comparar meses?

Si un hito te pide algo que no aparece en esas lecciones ni en este documento, es un fallo del material: anótalo y avisa. No cuenta en tu contra.

## Lo nuevo que necesitas

Lo que este proyecto usa y ninguna lección anterior explica. Predice, ejecuta y compara.

### Leer JSON de una URL con pandas

`pd.read_json()` acepta una URL (necesita internet) o un texto. La respuesta de esta API trae las fechas como claves y, dentro de cada una, un diccionario con las monedas. Hay que abrir esa columna para tener una columna por moneda. El ejemplo usa un texto con la misma forma, para que puedas ejecutarlo sin red:

```python
import io

import pandas as pd

texto = '{"base": "USD", "rates": {"2026-09-28": {"MXN": 17.51, "EUR": 0.85}, "2026-09-29": {"MXN": 17.48, "EUR": 0.86}}}'

crudo = pd.read_json(io.StringIO(texto))
print(crudo)

tabla = pd.DataFrame(list(crudo["rates"]), index=crudo.index)
print(tabla)
```

```
           base                        rates
2026-09-28  USD  {'MXN': 17.51, 'EUR': 0.85}
2026-09-29  USD  {'MXN': 17.48, 'EUR': 0.86}
              MXN   EUR
2026-09-28  17.51  0.85
2026-09-29  17.48  0.86
```

## Hitos

**Hito 1 — Extraer y guardar.** Descarga los datos y guárdalos crudos en `data/raw/`.
*Comprueba:* si ya existe el archivo de hoy, no se descarga otra vez.

**Hito 2 — Transformar.** Una tabla con una fila por día: fecha, MXN, EUR. Decide qué hacer con sábados, domingos y festivos.
*Comprueba:* no hay fechas repetidas ni huecos sin explicar.

**Hito 3 — Analizar.** Variación diaria en %, media móvil de 7 y 30 días, el mejor y el peor mes, y la volatilidad por trimestre.
*Comprueba:* verifica a mano la variación de tres días.

**Hito 4 — Visualizar.** Tres gráficas de análisis (Matplotlib o Seaborn) y un tablero en Plotly exportado a HTML.
*Comprueba:* alguien ajeno entiende la conclusión mirando solo el tablero.

**Hito 5 — Concluir.** En el README, tres hallazgos con su gráfica y una recomendación para la tienda.
*Comprueba:* cada hallazgo se apoya en un número.

## Preguntas para defenderlo

- ¿Rellenaste los fines de semana o los dejaste vacíos? ¿Cómo cambia eso la media móvil?
- ¿Qué gráfica descartaste y por qué?
- ¿Tu recomendación se sostendría con otros dos años de datos?

## Súbelo de nivel

- Que se actualice solo con los días nuevos (carga incremental).
- Añade una tercera moneda sin tocar las funciones de análisis.
