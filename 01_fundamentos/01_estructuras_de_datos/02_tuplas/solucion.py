# Reto 2 — Tuplas: Coordenadas GPS
# Usa solo lo explicado en el challenge.md: crear, indexar, desempaquetar,
# slicing y concatenación. Sin bucles, condicionales ni funciones.

# Paso 1: una tupla con la latitud y la longitud de CDMX
punto_gps = (19.4326, -99.1332)

# Paso 2: desempaquetar la tupla en dos variables
latitud, longitud = punto_gps
print("Latitud:", latitud)
print("Longitud:", longitud)

# Paso 3: una tupla con tres coordenadas (tres tuplas dentro de ella)
ruta = ((19.4326, -99.1332), (20.9674, -89.5926), (25.6866, -100.3161))

# Paso 4: latitud (primer elemento) de la segunda coordenada
print(ruta[1][0])

# Paso 5: cuántas paradas tiene la ruta
print(len(ruta))

# Paso 6: intentar cambiar la longitud de la primera coordenada
# ruta[0][1] = -99.9999
# El error es: TypeError: 'tuple' object does not support item assignment
# Una tupla no está hecha para cambiar sus valores: no permite asignar por índice.
# Con una lista esa misma línea sí funcionaría, porque la lista es mutable.

# Paso 7: corregir la longitud de Mérida sin modificar ruta
# Se arma una tupla nueva: lo de antes + la parada corregida + lo de después
ruta_corregida = ruta[:1] + ((20.9674, -89.6500),) + ruta[2:]
print(ruta)
print(ruta_corregida)

# Paso 8: agregar Oaxaca al final, a partir de ruta_corregida
ruta_extendida = ruta_corregida + ((17.0732, -96.7266),)
print(len(ruta_extendida))


# Reto extra (opcional): ¿de verdad inmutable?
# Predicción: se imprime (1, [2, 3, 4]). La tupla deja agregar el 4 a la lista.
# t = (1, [2, 3])
# t[1].append(4)
# print(t)
# Por qué: la tupla no guarda la lista "adentro", guarda una referencia a ella.
# Esa referencia no cambió (la tupla sigue apuntando a la misma lista), así que
# la tupla sigue siendo inmutable. Lo que cambió fue la lista, que sí es mutable.
