# 🚀 DevSandbox — Estado de cuenta

**Repositorio:** `DevSandbox-estado-de-cuenta` · **Tipo:** ETL en Python puro · **Tiempo:** 3–4 h · **Después de:** los dos grandes integradores de este módulo

> Reglas, README y lista de cierre: [`NIGHTBUILDS.md`](../../NIGHTBUILDS.md). **No hay solución: el diseño es tuyo.**

## El caso

Un amigo te pasa los movimientos de su tarjeta en un CSV y te pide saber en qué se le va el dinero. Todavía no hay pandas ni funciones: solo listas, tuplas, diccionarios, sets, condicionales y bucles. Es tu primer ETL: **extraer** del archivo, **transformar** a un resumen y **cargar** a un reporte.

Datos: `05_ingenieria_de_datos/datos/movimientos.csv` (léelo con `csv.DictReader`).

## Qué practicas

| Tema | Dónde aparece |
|---|---|
| Listas y tuplas | Los movimientos y los pares (categoría, total) ordenados |
| Diccionarios | Acumular por cuenta y por categoría |
| Sets | Comercios distintos, cuentas sin depósitos |
| Condicionales y bucles | Filtrar, clasificar y recorrer |

## Antes de empezar

**Necesitas saber:** todo el módulo 01, incluida la [práctica mezclada](../02_control_de_flujo/06_practica_mezclada/challenge.md).

**Calentamiento** (por escrito y sin mirar apuntes):

1. Escribe de memoria el patrón para acumular un total por clave en un diccionario.
2. ¿Qué estructura te da los valores distintos de una columna?
3. ¿Cómo encuentras el mayor de una lista sin usar `max()`?

## Lo nuevo que necesitas

Un proyecto real toca cosas que los retos no cubrieron: archivos. Aquí están explicadas, con ejemplos resueltos sobre un archivo pequeño distinto al del proyecto. Predice, ejecuta y compara. **Esto es todo lo nuevo; el resto ya lo sabes.**

### Escribir y leer un archivo

`open()` abre un archivo y `with` se encarga de cerrarlo al terminar el bloque. El modo `"w"` es para escribir (crea el archivo o lo reemplaza); sin modo, es para leer. `\n` es un salto de línea.

`import csv` carga un módulo que viene con Python. `csv.DictReader` convierte cada fila en un diccionario cuyas claves son los encabezados.

```python
import csv

with open("ventas.csv", "w", encoding="utf-8") as archivo:
    archivo.write("producto,monto\n")
    archivo.write("pan,12.50\n")
    archivo.write("leche,28.00\n")
    archivo.write("pan,7.50\n")

with open("ventas.csv", encoding="utf-8") as archivo:
    ventas = list(csv.DictReader(archivo))

print(len(ventas))
print(ventas[0])
```

```
3
{'producto': 'pan', 'monto': '12.50'}
```

### Todo lo que viene de un archivo es texto

Fíjate en las comillas de `'12.50'`: es un texto, no un número. Antes de sumar hay que convertirlo.

```python
ventas = [{"producto": "pan", "monto": "12.50"}, {"producto": "leche", "monto": "28.00"}]

for venta in ventas:
    venta["monto"] = float(venta["monto"])

print(ventas[0]["monto"] + ventas[1]["monto"])
```

```
40.5
```

### Ordenar pares y quedarte con los primeros

`sorted()` compara las tuplas por su **primer** elemento. Si pones el total primero, ordena por total. `reverse=True` ordena de mayor a menor, y el slicing que viste en tuplas te da los primeros.

```python
totales = {"pan": 20.0, "leche": 28.0, "café": 95.5, "fruta": 40.0}

pares = []
for producto, total in totales.items():
    pares.append((total, producto))

ordenados = sorted(pares, reverse=True)

print(ordenados)
print(ordenados[:2])
```

```
[(95.5, 'café'), (40.0, 'fruta'), (28.0, 'leche'), (20.0, 'pan')]
[(95.5, 'café'), (40.0, 'fruta')]
```

### Alinear columnas en un reporte

Dentro de un f-string, `:<10` ocupa 10 espacios alineando a la izquierda y `:>8.2f` ocupa 8 alineando a la derecha, con dos decimales.

```python
ordenados = [(95.5, "café"), (40.0, "fruta"), (28.0, "leche")]

with open("reporte.txt", "w", encoding="utf-8") as archivo:
    for total, producto in ordenados:
        linea = f"{producto:<10}{total:>8.2f}"
        print(linea)
        archivo.write(linea + "\n")
```

```
café         95.50
fruta        40.00
leche        28.00
```

## Hitos

**Hito 1 — Leer.** Carga el CSV en una lista de diccionarios y convierte `monto` a número.
*Comprueba:* 400 movimientos; el primero tiene un `monto` de tipo `float`.

**Hito 2 — Totales.** Total y número de movimientos por `tipo`.
*Comprueba:* la suma de los cuatro conteos es 400.

**Hito 3 — En qué se va el dinero.** Las 3 categorías con más gasto, de mayor a menor (solo compras).
*Comprueba:* compruébalo a mano con una hoja de cálculo.

**Hito 4 — Por cuenta.** Para cada cuenta: movimientos, gasto total, compra más grande y comercios distintos.
*Comprueba:* elige una cuenta y verifica sus cuatro números a mano.

**Hito 5 — Reporte.** Escribe el resultado en `reporte.txt`, alineado y legible.
*Comprueba:* tu amigo lo entendería sin que se lo expliques.

## Preguntas para defenderlo

- ¿Por qué un diccionario y no una lista para acumular por cuenta?
- ¿Dónde usaste un set y qué habrías tenido que escribir sin él?
- ¿Qué pasa en tu programa con la `categoria` de un depósito?

## Súbelo de nivel

- El mes con más gasto y la diferencia contra el mes anterior.
- Cuando termines `02_funciones_y_poo`, vuelve y repártelo en funciones.
