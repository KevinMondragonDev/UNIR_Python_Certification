"""Genera los datos de práctica de los NightBuilds y retos (semilla fija: siempre salen iguales).

Todos son SINTÉTICOS: nombres, CURP, RFC, correos y teléfonos son inventados y no
corresponden a ninguna persona. Solo usa la biblioteca estándar, salvo los movimientos
históricos, que se escriben en Parquet si pyarrow está instalado.

⚠️ Si vas a hacer alguno de estos proyectos, no leas este archivo: aquí se ve qué
problemas se esconden en los datos, y encontrarlos es parte del reto.

Uso:  python 08_capstone/datos/generar_datos_proyectos.py
Crea, junto a este archivo: clientes_diarios/, sucursales/, banco_historico/, gobierno/ y logs_web/
"""

import csv
import random
from datetime import date, datetime, timedelta
from pathlib import Path

AQUI = Path(__file__).parent
NOMBRES = ["Ana", "Bruno", "Carla", "Diego", "Elena", "Fernando", "Gabriela", "Héctor", "Irene", "Javier", "Karla",
           "Luis", "María", "Noé", "Olga", "Pablo", "Rosa", "Sergio", "Teresa", "Ulises", "Valeria", "Ximena"]
APELLIDOS = ["López", "Díaz", "Méndez", "Ruiz", "Torres", "Gil", "Soto", "Vega", "Campos", "Ortiz", "Núñez", "Peña",
             "Ramírez", "Flores", "Castillo", "Herrera", "Molina", "Rojas", "Salazar", "Aguilar"]
CIUDADES = ["Querétaro", "CDMX", "Monterrey", "Guadalajara", "Puebla", "León", "Mérida", "Tijuana"]
SEGMENTOS = ["basico", "plus", "premium"]
COMERCIOS = {
    "supermercado": ["Walmart", "Soriana", "HEB", "Chedraui"], "restaurantes": ["Toks", "Vips", "La Mariposa", "Sushi Itto"],
    "servicios": ["CFE", "Telmex", "Izzi", "Telcel"], "entretenimiento": ["Cinépolis", "Netflix", "Spotify", "Ticketmaster"],
    "viajes": ["Volaris", "Aeroméxico", "ETN", "Airbnb"], "gasolina": ["Pemex", "BP", "Shell"],
}
LETRAS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def escribir(ruta: Path, filas: list[dict], columnas: list[str] | None = None) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=columnas or list(filas[0]))
        w.writeheader()
        w.writerows(filas)


def persona(rng: random.Random) -> tuple[str, str]:
    nombre = f"{rng.choice(NOMBRES)} {rng.choice(APELLIDOS)} {rng.choice(APELLIDOS)}"
    usuario = nombre.lower().replace(" ", ".").translate(str.maketrans("áéíóúñ", "aeioun"))
    return nombre, f"{usuario}{rng.randrange(1, 99)}@{rng.choice(['correo.mx', 'ejemplo.com', 'mail.test'])}"


def movimiento(rng: random.Random, id_: int, momento: datetime, cuentas: int) -> dict:
    tipo = rng.choice(["compra"] * 6 + ["deposito"] * 2 + ["retiro", "transferencia"])
    categoria = rng.choice(list(COMERCIOS)) if tipo == "compra" else ""
    monto = rng.lognormvariate(6, 0.9) if tipo == "compra" else rng.choice([500, 1000, 2000, 5000, 12000]) * rng.uniform(0.5, 1.5)
    return {"id": id_, "cuenta_id": rng.randrange(1, cuentas + 1), "fecha": momento.strftime("%Y-%m-%d %H:%M:%S"),
            "tipo": tipo, "monto": f"{monto:.2f}", "comercio": rng.choice(COMERCIOS[categoria]) if categoria else "",
            "categoria": categoria}


# ── NightBuilds-ingesta-s3 ───────────────────────────────────────────────────
def clientes_diarios(rng: random.Random) -> None:
    carpeta, siguiente = AQUI / "clientes_diarios", 1
    lotes = {}
    for dia in range(1, 6):
        filas = []
        for _ in range(200):
            nombre, correo = persona(rng)
            filas.append({"id": siguiente, "nombre": nombre, "email": correo, "ciudad": rng.choice(CIUDADES),
                          "fecha_alta": f"2026-07-{dia:02d}", "segmento": rng.choice(SEGMENTOS)})
            siguiente += 1
        lotes[dia] = filas
    for fila in rng.sample(lotes[4], 25):  # día 4: calidad
        defecto = rng.choice(["email", "fecha", "nombre", "segmento"])
        if defecto == "email":
            fila["email"] = fila["email"].replace("@", " at ")
        elif defecto == "fecha":
            fila["fecha_alta"] = "04/07/2026"
        elif defecto == "nombre":
            fila["nombre"] = f"  {fila['nombre'].upper()} "
        else:
            fila["segmento"] = "PLUS "
    lotes[4] += [dict(f) for f in rng.sample(lotes[4], 10)]  # y duplicados dentro del archivo
    for dia, filas in lotes.items():
        columnas = list(filas[0])
        if dia == 3:  # día 3: archivo roto (sin la columna email y con otro separador)
            columnas.remove("email")
            carpeta.mkdir(parents=True, exist_ok=True)
            with open(carpeta / "clientes_2026-07-03.csv", "w", encoding="utf-8") as f:
                f.write(";".join(columnas) + "\n")
                f.writelines(";".join(str(fila[c]) for c in columnas) + "\n" for fila in filas)
            continue
        escribir(carpeta / f"clientes_2026-07-{dia:02d}.csv", filas, columnas)
    escribir(carpeta / "clientes_2026-07-02_reenvio.csv", lotes[2])  # el mismo día, enviado dos veces


# ── NightBuilds-data-lake-eventos ────────────────────────────────────────────
def sucursales(rng: random.Random) -> None:
    carpeta, id_ = AQUI / "sucursales", 1
    for dia in range(1, 4):
        for sucursal in ["centro", "juriquilla", "norte"]:
            filas = []
            for _ in range(rng.randrange(80, 140)):
                momento = datetime(2026, 7, dia) + timedelta(minutes=rng.randrange(8 * 60, 21 * 60))
                filas.append({**movimiento(rng, id_, momento, 40), "sucursal": sucursal})
                id_ += 1
            escribir(carpeta / f"sucursal_{sucursal}_2026-07-{dia:02d}.csv", sorted(filas, key=lambda f: f["fecha"]))
            if (dia, sucursal) == (2, "norte"):
                escribir(carpeta / "sucursal_norte_2026-07-02_copia.csv", sorted(filas, key=lambda f: f["fecha"]))
    with open(carpeta / "sucursal_centro_2026-07-04.csv", "w", encoding="utf-8") as f:  # archivo roto
        f.write("id,cuenta_id,fecha,tipo,monto\n1,7,2026-07-04 10:00:00,compra,doscientos\n2,,2026-07-04,compra\n")


# ── NightBuilds-data-warehouse ───────────────────────────────────────────────
def banco_historico(rng: random.Random) -> None:
    carpeta = AQUI / "banco_historico"
    clientes, cambios = [], []
    for i in range(1, 501):
        nombre, correo = persona(rng)
        alta = date(2019, 1, 1) + timedelta(days=rng.randrange(0, 1800))
        segmento = rng.choices(SEGMENTOS, weights=[6, 3, 1])[0]
        clientes.append({"id": i, "nombre": nombre, "email": correo, "ciudad": rng.choice(CIUDADES),
                         "fecha_alta": alta.isoformat(), "segmento": segmento})
    for cliente in rng.sample(clientes, 140):  # cambios de segmento a lo largo de 2024-2026
        actual = cliente["segmento"]
        fechas = sorted(date(2024, 1, 1) + timedelta(days=rng.randrange(0, 1000)) for _ in range(rng.choice([1, 1, 2])))
        for fecha in fechas:
            nuevo = rng.choice([s for s in SEGMENTOS if s != actual])
            cambios.append({"cliente_id": cliente["id"], "fecha": fecha.isoformat(),
                            "segmento_anterior": actual, "segmento_nuevo": nuevo})
            actual = nuevo
        cliente["segmento"] = actual  # clientes.csv guarda el segmento VIGENTE
    cuentas = [{"id": i, "cliente_id": rng.randrange(1, 501), "tipo": rng.choice(["debito", "credito", "ahorro"]),
                "fecha_apertura": (date(2019, 6, 1) + timedelta(days=rng.randrange(0, 1600))).isoformat()}
               for i in range(1, 801)]
    inicio, dias = datetime(2024, 1, 1), (date(2026, 9, 30) - date(2024, 1, 1)).days + 1
    movimientos = [movimiento(rng, i, inicio + timedelta(days=rng.randrange(dias), minutes=rng.randrange(7 * 60, 23 * 60)), 800)
                   for i in range(1, 60_001)]
    escribir(carpeta / "clientes.csv", clientes)
    escribir(carpeta / "cuentas.csv", cuentas)
    escribir(carpeta / "cambios_segmento.csv", sorted(cambios, key=lambda c: c["fecha"]))
    movimientos.sort(key=lambda m: m["fecha"])
    try:  # el volumen va en Parquet, el formato del big data; sin pyarrow, queda en CSV
        import pyarrow as pa
        import pyarrow.parquet as pq
    except ImportError:
        escribir(carpeta / "movimientos.csv", movimientos)
        print("pyarrow no está instalado: banco_historico/movimientos queda en CSV")
        return
    tabla = pa.table({
        "id": pa.array([m["id"] for m in movimientos], pa.int64()),
        "cuenta_id": pa.array([m["cuenta_id"] for m in movimientos], pa.int32()),
        "fecha": pa.array([datetime.strptime(m["fecha"], "%Y-%m-%d %H:%M:%S") for m in movimientos], pa.timestamp("s")),
        "tipo": pa.array([m["tipo"] for m in movimientos], pa.string()),
        "monto": pa.array([float(m["monto"]) for m in movimientos], pa.float64()),
        "comercio": pa.array([m["comercio"] or None for m in movimientos], pa.string()),
        "categoria": pa.array([m["categoria"] or None for m in movimientos], pa.string()),
    })
    (carpeta / "movimientos.csv").unlink(missing_ok=True)
    pq.write_table(tabla, carpeta / "movimientos.parquet", compression="zstd", row_group_size=20_000)


# ── NightBuilds-gobierno-de-datos ────────────────────────────────────────────
def gobierno(rng: random.Random) -> None:
    carpeta, hoy = AQUI / "gobierno", date(2026, 10, 1)
    clientes = []
    for i in range(1, 1001):
        nombre, correo = persona(rng)
        nacimiento = date(1950, 1, 1) + timedelta(days=rng.randrange(0, 365 * 70))
        if rng.random() < 0.02:
            nacimiento = date(2012, 1, 1) + timedelta(days=rng.randrange(0, 1500))  # menores de edad
        iniciales = "".join(p[0] for p in nombre.split()[1:] + nombre.split()[:1]).upper().translate(str.maketrans("ÁÉÍÓÚÑ", "AEIOUN"))
        clave = f"{iniciales}X{nacimiento:%y%m%d}"
        consentimiento = rng.random() < 0.6
        ultima = hoy - timedelta(days=rng.randrange(1, 900) if rng.random() < 0.9 else rng.randrange(3700, 5200))
        clientes.append({
            "id": i, "nombre": nombre,
            "curp": f"{clave}{rng.choice('HM')}{''.join(rng.choices(LETRAS, k=5))}{rng.randrange(10, 99)}",
            "rfc": f"{clave}{''.join(rng.choices(LETRAS + '0123456789', k=3))}",
            "email": correo, "telefono": f"442{rng.randrange(1000000, 9999999)}",
            "domicilio": f"Calle {rng.choice(APELLIDOS)} {rng.randrange(1, 900)}, {rng.choice(CIUDADES)}",
            "fecha_nacimiento": nacimiento.isoformat(), "ingreso_mensual": rng.randrange(8, 120) * 1000,
            "consentimiento_marketing": "si" if consentimiento else "no",
            "fecha_consentimiento": (hoy - timedelta(days=rng.randrange(30, 1500))).isoformat() if consentimiento and rng.random() < 0.9 else "",
            "ultima_actividad": ultima.isoformat(),
            "en_campana_marketing": "si" if (consentimiento or rng.random() < 0.08) else "no",  # algunos sin consentimiento
        })
    roles = {"ana.soporte": "soporte", "bruno.analista": "analista", "carla.marketing": "marketing",
             "diego.dba": "dba", "elena.becaria": "becario", "svc_reportes": "servicio"}
    accesos = []
    for i in range(1, 5001):
        usuario = rng.choice(list(roles))
        completo = rng.random() < (0.35 if usuario in ("elena.becaria", "carla.marketing") else 0.05)
        columnas = "*" if completo else rng.choice(["id,segmento", "id,ciudad", "id,ingreso_mensual", "id,email", "id,nombre,telefono"])
        momento = datetime(2026, 7, 1) + timedelta(minutes=rng.randrange(0, 60 * 24 * 90))
        if usuario == "elena.becaria" and rng.random() < 0.2:
            momento = momento.replace(hour=rng.choice([1, 2, 3]))  # de madrugada
        accesos.append({"id": i, "fecha": momento.strftime("%Y-%m-%d %H:%M:%S"), "usuario": usuario, "rol": roles[usuario],
                        "tabla": "clientes", "columnas": columnas,
                        "filas_devueltas": rng.choice([1, 1, 1, 5, 20]) if not completo else rng.choice([1000, 1000, 250]),
                        "motivo": "" if rng.random() < 0.3 else rng.choice(["ticket", "reporte mensual", "campaña", "auditoría"])})
    arco = []
    for i in range(1, 61):
        solicitud = hoy - timedelta(days=rng.randrange(5, 200))
        tarda = rng.choice([5, 10, 15, 18, 35, 60, None])
        respuesta = solicitud + timedelta(days=tarda) if tarda and solicitud + timedelta(days=tarda) <= hoy else None
        arco.append({"id": i, "cliente_id": rng.randrange(1, 1001),
                     "tipo": rng.choice(["acceso", "rectificacion", "cancelacion", "oposicion"]),
                     "fecha_solicitud": solicitud.isoformat(), "fecha_respuesta": respuesta.isoformat() if respuesta else "",
                     "estado": "atendida" if respuesta else "pendiente"})
    plantillas = [
        "El cliente pide actualizar su correo a {email}.", "Llamó desde el {tel} para aclarar un cargo.",
        "No reconoce la compra con tarjeta 4152 3138 {n4} {m4}.", "Solicita su estado de cuenta de julio.",
        "Su CURP es {curp}, validar identidad.", "Pregunta por los requisitos de la tarjeta de crédito.",
        "Queja por el tiempo de espera en sucursal.", "Vive en {dom}, pide cambio de domicilio.",
    ]
    tickets = []
    for i in range(1, 801):
        c = rng.choice(clientes)
        tickets.append({"id": i, "cliente_id": c["id"], "fecha": (hoy - timedelta(days=rng.randrange(1, 300))).isoformat(),
                        "canal": rng.choice(["telefono", "chat", "sucursal"]),
                        "notas": rng.choice(plantillas).format(email=c["email"], tel=c["telefono"], curp=c["curp"], dom=c["domicilio"],
                                                              n4=rng.randrange(1000, 9999), m4=rng.randrange(1000, 9999))})
    escribir(carpeta / "clientes_pii.csv", clientes)
    escribir(carpeta / "accesos.csv", sorted(accesos, key=lambda a: a["fecha"]))
    escribir(carpeta / "solicitudes_arco.csv", arco)
    escribir(carpeta / "tickets_soporte.csv", tickets)


# ── DevSandbox-monitor-de-logs ──────────────────────────────────────────────
def logs_web(rng: random.Random) -> None:
    carpeta = AQUI / "logs_web"
    carpeta.mkdir(parents=True, exist_ok=True)
    rutas = ["/api/cuentas/{n}", "/api/cuentas/{n}/movimientos", "/api/transferencias", "/api/clientes/{n}", "/salud", "/api/reportes/mensual"]
    usuarios = ["ana", "bruno", "carla", "diego", "elena", "app_movil", "svc_reportes"]
    contenido = {}
    for dia in range(1, 6):
        lineas = []
        for _ in range(2000):
            momento = datetime(2026, 7, dia) + timedelta(seconds=rng.randrange(0, 86400))
            ruta = rng.choice(rutas).format(n=rng.randrange(1, 300))
            metodo = "POST" if ruta == "/api/transferencias" else "GET"
            estado = rng.choices([200, 404, 401, 500], weights=[90, 5, 3, 2])[0]
            ms = int(rng.lognormvariate(3.5, 0.6))
            if ruta == "/api/reportes/mensual":
                ms *= 25  # un endpoint lento siempre
            if dia == 3 and ruta == "/api/transferencias" and 14 <= momento.hour < 16:
                estado, ms = 500, ms * 8  # una caída de dos horas
            lineas.append((momento, f"{momento:%Y-%m-%dT%H:%M:%SZ} {metodo} {ruta} {estado} {ms}ms usuario={rng.choice(usuarios)}"))
        textos = [linea for _, linea in sorted(lineas)]
        for posicion in rng.sample(range(len(textos)), 15):  # líneas malformadas
            textos[posicion] = rng.choice(["", "--- reinicio del servicio ---", textos[posicion][:25], textos[posicion].replace("ms", "")])
        contenido[dia] = "\n".join(textos) + "\n"
        (carpeta / f"acceso_2026-07-{dia:02d}.log").write_text(contenido[dia], encoding="utf-8")
    (carpeta / "acceso_2026-07-02.reenvio.log").write_text(contenido[2], encoding="utf-8")  # el mismo día, dos veces


def main() -> None:
    logs_web(random.Random(5))
    clientes_diarios(random.Random(1))
    sucursales(random.Random(2))
    banco_historico(random.Random(3))
    gobierno(random.Random(4))


if __name__ == "__main__":
    main()
