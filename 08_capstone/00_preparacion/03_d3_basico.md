# 📊 D3.js básico: una gráfica que lee de tu API

> **Objetivo:** dibujar una gráfica de barras interactiva en el navegador con D3.js, alimentada por una API de FastAPI, y saber actualizarla cuando cambian los datos.
> **Tiempo:** 3 h · **Antes de empezar:** FastAPI (`05_ingenieria_de_datos/06_apis_con_fastapi`, lección 1), funciones anónimas (`03_python_para_datos`, bloque 1, lección 07) y elegir la gráfica adecuada (`03_python_para_datos/03_visualizacion`)
> **La necesitan:** los seis retos del capstone

**Cómo usar esta lección:** se hace en una carpeta nueva **fuera de este repositorio**, con un editor y un navegador. No hace falta instalar nada de JavaScript: D3 se carga desde internet. Abre siempre las herramientas de desarrollo del navegador (F12, pestaña «Consola»): ahí salen los errores.

**Calentamiento (sin mirar apuntes):**
1. ¿Qué gráfica eliges para comparar categorías? ¿Y para una evolución en el tiempo?
2. Escribe en Python una lambda que reciba un diccionario y devuelva su campo `total`.
3. ¿Qué devuelve un endpoint de FastAPI cuando su función retorna una lista de diccionarios?

---

## Paso 1 — Lo mínimo de JavaScript que necesitas

**Concepto:** D3 es una biblioteca de JavaScript. Vienes de Python, así que solo necesitas la traducción:

| Python | JavaScript |
|---|---|
| `x = 5` | `const x = 5;` (no cambia) o `let x = 5;` (puede cambiar) |
| `lambda d: d["total"]` | `d => d.total` |
| `{"a": 1}` y `d["a"]` | `{ a: 1 }` y `d.a` |
| `[f(d) for d in datos]` | `datos.map(d => f(d))` |
| `f"total: {x}"` | `` `total: ${x}` `` (comillas invertidas) |
| `print(x)` | `console.log(x)` (sale en la consola del navegador) |

`index.html`:

```html
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <title>Mi primera gráfica</title>
</head>
<body>
  <h1>Ventas por categoría</h1>
  <div id="grafica"></div>

  <script src="https://cdn.jsdelivr.net/npm/d3@7"></script>
  <script src="grafica.js"></script>
</body>
</html>
```

`grafica.js`:

```javascript
const datos = [
  { categoria: "bebidas", total: 285 },
  { categoria: "comida", total: 100 },
];

console.log(datos.map(d => d.total));
```

Sirve la carpeta y ábrela en el navegador:

```bash
python -m http.server 8001
```

**Debes ver** en `http://localhost:8001` el título, y en la consola: `[285, 100]`.

---

## Paso 2 — Unir datos con elementos: `data` y `join`

**Concepto:** la idea central de D3 es **un elemento de la página por cada dato**. Seleccionas los elementos (aunque todavía no existan), les asocias los datos y `join` crea los que falten, actualiza los que hay y borra los que sobran.

Sustituye el contenido de `grafica.js`:

```javascript
d3.select("#grafica")
  .append("ul")
  .selectAll("li")
  .data(["a", "b", "c"])
  .join("li")
  .text(d => d.toUpperCase());
```

**Debes ver** una lista con `A`, `B` y `C`.

Cada método devuelve la selección, por eso se encadenan. En `.text(d => ...)`, `d` es **el dato de ese elemento**: esa función se ejecuta una vez por cada `li`.

👉 **Tu turno 2:** cambia el arreglo por tus `datos` del paso 1 y muestra `bebidas: 285` y `comida: 100`.

---

## Paso 3 — Escalas: de datos a píxeles

**Concepto:** un total de 285 no puede ser una barra de 285 píxeles en cualquier pantalla. Una **escala** es una función que convierte un valor del **dominio** (tus datos) en un valor del **rango** (píxeles).

```javascript
const x = d3.scaleLinear().domain([0, 100]).range([0, 400]);
console.log(x(0), x(50), x(100));
```

**Debes ver** en la consola: `0 200 400`.

Para una gráfica de barras hacen falta dos:

| Escala | Para | Dominio | Rango |
|---|---|---|---|
| `scaleBand` | El eje de categorías | La lista de categorías | Del borde izquierdo al derecho |
| `scaleLinear` | El eje de valores | De 0 al máximo | **De abajo a arriba** |

En pantalla, la coordenada `y` crece **hacia abajo**. Por eso el rango de la escala vertical va «al revés»: el valor 0 corresponde al píxel más bajo.

---

## Paso 4 — La gráfica completa

`grafica.js`:

```javascript
function dibujar(contenedor, datos) {
  const ancho = 480, alto = 300;
  const margen = { arriba: 20, derecha: 20, abajo: 40, izquierda: 50 };

  const x = d3.scaleBand()
    .domain(datos.map(d => d.categoria))
    .range([margen.izquierda, ancho - margen.derecha])
    .padding(0.2);

  const y = d3.scaleLinear()
    .domain([0, d3.max(datos, d => d.total)])
    .nice()
    .range([alto - margen.abajo, margen.arriba]);

  const svg = d3.select(contenedor)
    .selectAll("svg")
    .data([null])
    .join("svg")
    .attr("width", ancho)
    .attr("height", alto);

  svg.selectAll("rect")
    .data(datos, d => d.categoria)
    .join("rect")
    .attr("x", d => x(d.categoria))
    .attr("y", d => y(d.total))
    .attr("width", x.bandwidth())
    .attr("height", d => y(0) - y(d.total))
    .attr("fill", "steelblue");

  svg.selectAll("g.eje-x").data([null]).join("g")
    .attr("class", "eje-x")
    .attr("transform", `translate(0,${alto - margen.abajo})`)
    .call(d3.axisBottom(x));

  svg.selectAll("g.eje-y").data([null]).join("g")
    .attr("class", "eje-y")
    .attr("transform", `translate(${margen.izquierda},0)`)
    .call(d3.axisLeft(y));
}

const datos = [
  { categoria: "bebidas", total: 285 },
  { categoria: "comida", total: 100 },
];

dibujar("#grafica", datos);
```

**Debes ver** dos barras azules, la de `bebidas` casi tres veces más alta, con un eje horizontal de categorías y uno vertical de 0 a 300.

Tres detalles:

- **`<svg>`** es el lienzo; cada barra es un **`<rect>`** con `x`, `y`, `width` y `height`. `y` es el borde **superior** de la barra, y su altura es `y(0) - y(d.total)`.
- **`.data(datos, d => d.categoria)`** indica qué identifica a cada dato, para que al actualizar D3 sepa qué barra es cuál.
- **`.selectAll("svg").data([null]).join("svg")`** crea el `svg` solo si no existe. Gracias a eso puedes llamar a `dibujar` muchas veces sin amontonar gráficas.

Comprueba la estructura en la consola:

```javascript
document.querySelectorAll("rect").length   // 2
```

👉 **Tu turno 4:** en la consola, ejecuta `dibujar("#grafica", [...datos, { categoria: "hogar", total: 150 }])`. ¿Cuántos `rect` hay ahora? ¿Cuántos `svg`? (Debe haber 3 y 1.)

---

## Paso 5 — Leer los datos de tu API

**Concepto:** el tablero no debe llevar los datos escritos: los pide a la API. Como la página (puerto 8001) y la API (puerto 8000) son orígenes distintos, el navegador bloquea la petición salvo que la API lo permita. Eso es **CORS**, y en FastAPI se configura con un *middleware*.

`api.py`:

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:8001"], allow_methods=["GET"])


@app.get("/ventas")
def ventas():
    return [{"categoria": "bebidas", "total": 285}, {"categoria": "comida", "total": 100}]
```

```bash
uvicorn api:app --port 8000
```

En `grafica.js`, sustituye las líneas finales (el arreglo `datos` y la llamada) por:

```javascript
d3.json("http://localhost:8000/ventas")
  .then(datos => dibujar("#grafica", datos))
  .catch(error => console.error("No pude leer la API:", error));
```

**Debes ver** la misma gráfica. `d3.json` no devuelve los datos sino una **promesa**: `.then` se ejecuta cuando la respuesta llega.

👉 **Tu turno 5:** quita el `add_middleware`, reinicia la API y recarga. Lee el error de la consola del navegador. Ese mensaje lo verás muchas veces: aprende a reconocerlo.

---

## Paso 6 — Interacción y actualización

**Concepto:** `.on("evento", función)` reacciona a lo que hace el usuario. `<title>` dentro de un elemento es la forma más simple de mostrar el valor al pasar el ratón.

Dentro de `dibujar`, encadena esto después de `.attr("fill", "steelblue")`:

```javascript
    .on("mouseover", function () { d3.select(this).attr("fill", "orange"); })
    .on("mouseout", function () { d3.select(this).attr("fill", "steelblue"); })
    .selectAll("title")
    .data(d => [d])
    .join("title")
    .text(d => `${d.categoria}: ${d.total}`);
```

Y para que se actualice sola (lo que pide el reto 5), vuelve a pedir los datos cada cierto tiempo:

```javascript
function refrescar() {
  d3.json("http://localhost:8000/ventas").then(datos => dibujar("#grafica", datos));
}

refrescar();
setInterval(refrescar, 5000);
```

**Debes ver** que la barra cambia de color al pasar el ratón, que aparece su valor y que, si cambias un número en `api.py` (y reinicias la API), la gráfica cambia sin recargar la página.

---

## Reto de la lección

Sin mirar los pasos: una gráfica de **líneas** con las ventas por mes. La API devuelve `[{"mes": "2026-01", "total": 120}, ...]` con al menos 6 meses.

Pistas de qué buscar en la [documentación de D3](https://d3js.org): `d3.scalePoint` para el eje de meses y `d3.line()` para generar el atributo `d` de un elemento `<path>`.

**Comprueba:**

- [ ] La línea sube y baja donde lo hacen tus datos (compruébalo con dos meses a mano).
- [ ] Los datos vienen de la API; en `grafica.js` no hay ningún número de ventas.
- [ ] Llamar dos veces a tu función no duplica la línea ni los ejes.
- [ ] Alguien ajeno entiende la gráfica sin que se la expliques: tiene título y unidades.

## Lo que debes poder explicar

- [ ] Qué hace `selectAll(...).data(...).join(...)`.
- [ ] Qué es una escala, y por qué el rango vertical va de abajo a arriba.
- [ ] Por qué el navegador bloquea una petición a otro puerto y cómo se permite.
- [ ] Qué es una promesa y por qué `d3.json` no devuelve los datos directamente.
- [ ] Qué cambia entre una gráfica estática de Matplotlib y una de D3.
