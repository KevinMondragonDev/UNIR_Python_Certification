"""
Tema 1 — Funciones | Ejercicio 2: Parámetros y argumentos
==============================================

ANTES DE EMPEZAR: lección 01 de este bloque.

CALENTAMIENTO (por escrito y sin mirar apuntes):
    1. ¿Qué error da llamar a una función antes de definirla, y por qué?
    2. ¿Qué diferencia hay entre un parámetro y un argumento?
    3. ¿Dónde deben ir los parámetros con valor por defecto?

CÓMO COMPROBAR: esta lección no trae salida esperada. Antes de ejecutar cada ejercicio,
    escribe en un comentario qué esperas ver; después ejecuta y compara.

ORDEN: el reto integrador (6) usa `**headers`, que se explica en la lección 03.
    Haz ahora los ejercicios 1 a 5 y el reto al terminar la lección 03.

TEORÍA:
    Las funciones pueden recibir datos a través de parámetros.
    Los parámetros van entre los paréntesis en la definición.
    Los argumentos son los valores que pasas al llamar la función.

    Tipos de parámetros:
    - Posicionales:   def suma(a, b)
    - Con valor por defecto: def saludar(nombre, idioma="es")
    - Keyword arguments: suma(a=3, b=5)

EJERCICIOS:

1. Define una función `saludar(nombre)` que imprima "¡Hola, [nombre]!".
   Llámala con tu nombre y el de un compañero.

2. Define una función `sumar(a, b)` que retorne la suma de dos números.
   Imprima el resultado de sumar 15 + 27.

3. Define una función `presentar(nombre, edad, pais="México")` con un parámetro
   por defecto. Llámala:
   a) Solo con nombre y edad
   b) Con nombre, edad y un país diferente

4. Llama a esta función usando keyword arguments:

       def describir_mascota(tipo_animal, nombre_mascota):
           print(f"Tengo un {tipo_animal} llamado {nombre_mascota}.")

   Llámala de 3 formas distintas (posicional, keyword, mixto).

5. Define una función `calcular_precio(precio, descuento=0, impuesto=0.16)`
   que retorne el precio final aplicando descuento e impuesto.
   Pruébala con distintas combinaciones de argumentos.

RETO INTEGRADOR:
6. Crea `configurar_extraccion(endpoint: str, timeout: int = 30, retry: bool = True, **headers)` que valide que endpoint empiece con "http" y retorne un diccionario formateado con toda la configuración.
"""

# Ejercicio 1 — Tu código aquí


# Ejercicio 2 — Tu código aquí


# Ejercicio 3 — Tu código aquí


# Ejercicio 4 — Tu código aquí


# Ejercicio 5 — Tu código aquí


# Reto Integrador — Tu código aquí
