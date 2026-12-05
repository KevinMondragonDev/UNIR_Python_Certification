"""Genera los datos del módulo 05 (semilla fija: siempre salen iguales).

⚠️ No leas este archivo antes de hacer el proyecto de limpieza: aquí se ve qué
defectos se inyectan en `transacciones_sucias.csv`, y encontrarlos es parte del reto.

Crea en esta carpeta:
    movimientos.csv            400 movimientos limpios (jul-sep 2026)
    transacciones_sucias.csv   1,560 filas con defectos (ene-sep 2026)
    banco.sql                  script de PostgreSQL con las tablas clientes y cuentas

Uso:  python 05_ingenieria_de_datos/datos/generar_datos.py
"""
import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

SEMILLA = 2026
CUENTAS = range(1, 16)  # las 15 cuentas de banco.sql
COMERCIOS = {
    "supermercado": ["Walmart", "Soriana", "HEB", "Chedraui"],
    "restaurantes": ["Toks", "Vips", "La Mariposa", "Sushi Itto"],
    "servicios": ["CFE", "Telmex", "Izzi", "Telcel"],
    "entretenimiento": ["Cinépolis", "Netflix", "Spotify", "Ticketmaster"],
    "viajes": ["Volaris", "Aeroméxico", "ETN", "Airbnb"],
    "gasolina": ["Pemex", "BP", "Shell"],
}
TIPOS = ["compra"] * 6 + ["deposito"] * 2 + ["retiro", "transferencia"]


def fila_limpia(rng, id_, inicio, dias):
    fecha = inicio + timedelta(days=rng.randrange(dias), minutes=rng.randrange(7 * 60, 23 * 60))
    tipo = rng.choice(TIPOS)
    if tipo == "compra":
        categoria = rng.choice(list(COMERCIOS))
        comercio = rng.choice(COMERCIOS[categoria])
        monto = round(rng.lognormvariate(6, 0.9), 2)
    else:
        categoria = comercio = ""
        monto = round(rng.choice([500, 1000, 2000, 5000, 12000]) * rng.uniform(0.5, 1.5), 2)
    return {
        "id": id_,
        "cuenta_id": rng.choice(CUENTAS),
        "fecha": fecha.strftime("%Y-%m-%d %H:%M"),
        "tipo": tipo,
        "monto": f"{monto:.2f}",
        "comercio": comercio,
        "categoria": categoria,
    }


def escribir(ruta, filas):
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)


def movimientos(rng):
    filas = [fila_limpia(rng, i, datetime(2026, 7, 1), 92) for i in range(1, 401)]
    return sorted(filas, key=lambda r: r["fecha"])


def ensuciar(rng, filas):
    sucias = []
    for r in filas:
        r = dict(r)
        p = rng.random()
        if p < 0.06:  # fecha en formato día/mes/año
            r["fecha"] = datetime.strptime(r["fecha"], "%Y-%m-%d %H:%M").strftime("%d/%m/%Y %H:%M")
        elif p < 0.08:  # fecha imposible (en el futuro)
            r["fecha"] = "2031" + r["fecha"][4:]
        p = rng.random()
        if p < 0.08:  # monto con símbolo y separador de miles
            r["monto"] = f"${float(r['monto']):,.2f}"
        elif p < 0.11:  # monto negativo
            r["monto"] = "-" + r["monto"]
        elif p < 0.14:  # monto vacío
            r["monto"] = ""
        elif p < 0.15:  # monto 100 veces mayor (capturado en centavos)
            r["monto"] = f"{float(r['monto']) * 100:.2f}"
        if r["categoria"]:
            p = rng.random()
            if p < 0.10:
                r["categoria"] = r["categoria"].upper()
            elif p < 0.18:
                r["categoria"] = f" {r['categoria'].capitalize()} "
            elif p < 0.22:
                r["categoria"] = {"supermercado": "super", "restaurantes": "restaurante",
                                  "entretenimiento": "entretenimento"}.get(r["categoria"], r["categoria"])
            elif p < 0.26:  # compra sin categoría
                r["categoria"] = ""
        p = rng.random()
        if p < 0.05:
            r["tipo"] = r["tipo"].upper()
        elif p < 0.08:
            r["tipo"] = {"deposito": "depósito", "compra": "Compra "}.get(r["tipo"], r["tipo"])
        p = rng.random()
        if p < 0.02:  # cuenta que no existe
            r["cuenta_id"] = rng.choice([0, 99, 404])
        elif p < 0.04:
            r["cuenta_id"] = ""
        sucias.append(r)
    sucias += [dict(r) for r in rng.sample(sucias, 45)]  # duplicados exactos
    for r in rng.sample(sucias, 15):  # mismo id, contenido distinto
        otra = dict(r)
        otra["monto"] = f"{rng.uniform(50, 900):.2f}"
        sucias.append(otra)
    rng.shuffle(sucias)
    return sucias


def sql(valor):
    """Devuelve el valor como literal de SQL."""
    if valor is None:
        return "NULL"
    if isinstance(valor, str):
        return "'" + valor.replace("'", "''") + "'"
    return str(valor)


def banco(rng, ruta):
    nombres = ["Ana López", "Bruno Díaz", "Carla Méndez", "Diego Ruiz", "Elena Torres", "Fernando Gil",
               "Gabriela Soto", "Héctor Vega", "Irene Campos", "Javier Ortiz", "Karla Núñez", "Luis Peña"]
    ciudades = ["Querétaro", "CDMX", "Monterrey", "Guadalajara", None]
    clientes = [(i, n, rng.choice(ciudades), f"202{rng.randrange(0, 5)}-{rng.randrange(1, 13):02d}-15",
                 rng.choice(["basico", "plus", "premium"])) for i, n in enumerate(nombres, 1)]
    cuentas = [(i, (i - 1) % 12 + 1, rng.choice(["debito", "credito", "ahorro"]),
                round(rng.uniform(-20000, 150000), 2)) for i in CUENTAS]

    def valores(filas):
        return ",\n".join("  (" + ", ".join(sql(v) for v in f) + ")" for f in filas) + ";\n"

    ruta.write_text(
        "-- Base de práctica del módulo 05 (PostgreSQL). Generado por generar_datos.py\n"
        "--   createdb -U postgres banco_python\n"
        "--   psql -U postgres -d banco_python -f 05_ingenieria_de_datos/datos/banco.sql\n\n"
        "DROP TABLE IF EXISTS cuentas;\n"
        "DROP TABLE IF EXISTS clientes;\n\n"
        "CREATE TABLE clientes (\n"
        "    id          INT PRIMARY KEY,\n"
        "    nombre      VARCHAR(80) NOT NULL,\n"
        "    ciudad      VARCHAR(50),\n"
        "    fecha_alta  DATE NOT NULL,\n"
        "    segmento    VARCHAR(10) NOT NULL CHECK (segmento IN ('basico', 'plus', 'premium'))\n"
        ");\n\n"
        "CREATE TABLE cuentas (\n"
        "    id          INT PRIMARY KEY,\n"
        "    cliente_id  INT NOT NULL REFERENCES clientes(id),\n"
        "    tipo        VARCHAR(10) NOT NULL CHECK (tipo IN ('debito', 'credito', 'ahorro')),\n"
        "    saldo       NUMERIC(12,2) NOT NULL\n"
        ");\n\n"
        "INSERT INTO clientes (id, nombre, ciudad, fecha_alta, segmento) VALUES\n" + valores(clientes) +
        "\nINSERT INTO cuentas (id, cliente_id, tipo, saldo) VALUES\n" + valores(cuentas),
        encoding="utf-8",
    )


def main():
    destino = Path(__file__).parent
    rng = random.Random(SEMILLA)
    escribir(destino / "movimientos.csv", movimientos(rng))
    base = [fila_limpia(rng, i, datetime(2026, 1, 1), 273) for i in range(1001, 2501)]
    escribir(destino / "transacciones_sucias.csv", ensuciar(rng, base))
    banco(rng, destino / "banco.sql")


if __name__ == "__main__":
    main()
