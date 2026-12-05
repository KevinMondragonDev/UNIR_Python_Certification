# 1. Lista con un solo invitado
lista_invitados = ["Kevin"]

# 2. Cuántos invitados hay
print(len(lista_invitados))

# 3. Llega un invitado nuevo al final
lista_invitados.append("Carlos")  # ['Kevin', 'Carlos']

# 4. Invitado VIP en la posición 1
lista_invitados.insert(1, "Ana")  # ['Kevin', 'Ana', 'Carlos']

# 5. El organizador quiere aparecer primero
lista_invitados.insert(0, "Pedro")  # ['Pedro', 'Kevin', 'Ana', 'Carlos']

# 6. Cancela quien está en la posición 2 (.pop() devuelve el eliminado)
print("Canceló: " + lista_invitados.pop(2))  # ['Pedro', 'Kevin', 'Carlos']

# 7. Corregir "Carlos" -> "Carla" accediendo por índice
lista_invitados[2] = "Carla"  # ['Pedro', 'Kevin', 'Carla']

# 8. Lista final y su longitud
print(lista_invitados)
print(len(lista_invitados))


# ==========================================
# 🧠 Reto Extra — El Cadenero
# ==========================================

llegadas = ["Ana", "Luis", "Ana", "Sofía", "Pedro", "Luis", "Carla", "Jorge", "María"]
CAPACIDAD = 5
adentro = []
lista_espera = []

# 1 y 2. Sin duplicados, respetando el orden; si no hay lugar, a la lista de espera.
# Un set() no sirve porque no garantiza el orden de llegada.
for nombre in llegadas:
    if nombre in adentro or nombre in lista_espera:
        continue  # ya se había formado antes
    if len(adentro) < CAPACIDAD:
        adentro.append(nombre)
    else:
        lista_espera.append(nombre)

# 3. Luis se va y pasa el primero de la fila
adentro.remove("Luis")
adentro.append(lista_espera.pop(0))

# 4. Imprimir ambas listas
print("Adentro:", adentro)
print("En espera:", lista_espera)


# ==========================================
# Pregunta para pensar: for + .remove()
# ==========================================

numeros = [1, 2, 2, 3]
for n in numeros:
    if n == 2:
        numeros.remove(n)
print(numeros)  # [1, 2, 3] -> ¡quedó un 2!

# ¿Por qué? El for avanza por índice:
#   índice 1 -> ve el primer 2 y lo elimina -> la lista queda [1, 2, 3]
#   el segundo 2 se recorrió al índice 1, pero el for ya pasa al índice 2 (el 3)
#   así que el segundo 2 nunca se revisa.
# Solución: no modificar la lista mientras se recorre; crear una nueva.
numeros = [1, 2, 2, 3]
sin_doses = [n for n in numeros if n != 2]
print(sin_doses)  # [1, 3]
