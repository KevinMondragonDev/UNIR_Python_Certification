# BORRADOR: tu solución anterior del reto de tuplas, guardada tal cual.
# Usaba bucles y funciones, que el reto de tuplas ya no pide: aquí es donde corresponde,
# como punto de partida del Problema 2 (El Navegador) de esta práctica mezclada.

def calcular_distancia(ruta: tuple, ruta2: tuple):
    resultado = ((ruta2[1] - ruta[1]) ** 2 + (ruta2[2] - ruta[2]) ** 2) ** 0.5
    return f"La distancia entre entre {ruta[0]}-{ruta2[0]} es {resultado}"


# Paso 1 crear una tupla que tenga latitud y longitud
# La lista es un objecto que puede hacer el proceso CRUD y puede crecer, ademas
# de que todos sus datos contiene indice
punto_gps = (19.4326, -99.1332)
ruta = ((19.4326, -99.1332), (20.9674, -89.5926), (25.6866, -100.3161))

print(ruta[1][0])
##Al ver el error dice que no puede tener acceso al atributo, una tupla no esta hecha para cambiar sus valores

##Reto extra
ruta_reto = (
    ("CDMX", 19.4326, -99.1332),
    ("Mérida", 20.9674, -89.5926),
    ("Monterrey", 25.6866, -100.3161),
    ("Oaxaca", 17.0732, -96.7266),
)

print(len(ruta_reto))
for ciudad, lat, lon in ruta_reto:
    print(f"La cidad es: {ciudad}, latitud {lat}, longitud {lon}")

ruta_corregida = (
    ("CDMX", 19.4326, -99.1332),
    ("Mérida", 20.9674, -89.5926),
    ("Monterrey", 25.6866, -100.3161),
    ("Oaxaca", 17.0732, -96.7266),
)


# calcular_distancia = lambda lat1, lon1, lat2, lon2: (((lat2-lat1)**2 + (lon2-lon1)**2) ** 0.5)
print("Inicia el calculo de distancias.")
print(" ")


# print(calcular_distancia(ruta_corregida[0], ruta_corregida[1]))
# print(calcular_distancia(ruta_corregida[1], ruta_corregida[2]))
# print(calcular_distancia(ruta_corregida[2], ruta_corregida[3]))
for posicion in range(3):
    print(calcular_distancia(ruta_corregida[posicion], ruta_corregida[posicion + 1]))

t = (1, [2, 3])
t[1].append(4)
print(t)

# Respuesta de ¿Entonces las tuplas son inmutables o no? ¿Se podría usar t como clave de un diccionario?a
# , porque contiene una lista y no es hasheable.


# ============================================================
# MEJORAS (version corregida despues de la revision)
# ============================================================
print(" ")
print("--- Mejoras ---")

# Paso 4 (desafio): intentar modificar la longitud de la primera coordenada
# Una tupla no soporta asignacion por indice, por eso Python lanza TypeError
try:
    ruta[0][1] = -99.9999
except TypeError as error:
    print(f"TypeError: {error}")

# Reto extra 2: ciudad mas al norte (mayor latitud) sin ordenar la tupla
mas_al_norte = ruta_reto[0]
for parada in ruta_reto:
    if parada[1] > mas_al_norte[1]:
        mas_al_norte = parada
print(f"La ciudad mas al norte es: {mas_al_norte[0]}")
# Alternativa en una linea: max(ruta_reto, key=lambda parada: parada[1])

# Reto extra 3: corregir la longitud de Mérida sin modificar la ruta original
# Se construye una tupla nueva con slicing: lo de antes + la parada nueva + lo de despues
ruta_corregida = ruta_reto[:1] + (("Mérida", 20.9674, -89.6500),) + ruta_reto[2:]
print(f"Original:  {ruta_reto[1]}")
print(f"Corregida: {ruta_corregida[1]}")


# Reto extra 4: distancia total sumando cada par de paradas consecutivas
# La funcion devuelve el numero (no un texto) para poder sumarlo
def distancia(parada1: tuple, parada2: tuple) -> float:
    return ((parada2[1] - parada1[1]) ** 2 + (parada2[2] - parada1[2]) ** 2) ** 0.5


distancia_total = 0
for posicion in range(len(ruta_corregida) - 1):
    origen = ruta_corregida[posicion]
    destino = ruta_corregida[posicion + 1]
    tramo = distancia(origen, destino)
    distancia_total += tramo
    print(f"La distancia entre {origen[0]}-{destino[0]} es {tramo:.4f}")
print(f"Distancia total aproximada: {distancia_total:.4f} grados")

# Pregunta para pensar
# La tupla guarda referencias. La referencia a la lista no cambia (la tupla sigue
# siendo inmutable), pero la lista a la que apunta si puede cambiar, por eso
# append funciona y se imprime (1, [2, 3, 4]).
# No se puede usar t como clave de un diccionario porque contiene una lista,
# y las listas no son hasheables:
try:
    diccionario = {t: "valor"}
except TypeError as error:
    print(f"TypeError: {error}")
