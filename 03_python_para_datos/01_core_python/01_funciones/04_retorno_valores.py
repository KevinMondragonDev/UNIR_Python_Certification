"""
Tema 1 — Funciones | Ejercicio 4: Retorno de valores
======================================================

ANTES DE EMPEZAR: lección 03 de este bloque.

CALENTAMIENTO (por escrito y sin mirar apuntes):
    1. ¿En qué estructura llegan `*args` y en cuál `**kwargs`?
    2. ¿En qué orden se declaran los parámetros normales, `*args` y `**kwargs`?
    3. Escribe de memoria una función que sume cualquier cantidad de números.

CÓMO COMPROBAR: esta lección no trae salida esperada. Antes de ejecutar cada ejercicio,
    escribe en un comentario qué esperas ver; después ejecuta y compara.

TEORÍA:
    Una función puede devolver un valor con `return`.
    Sin `return` (o con `return` vacío), la función devuelve None.

    Una función puede retornar múltiples valores como tupla:

        def min_max(lista):
            return min(lista), max(lista)

        minimo, maximo = min_max([3, 1, 9, 2])

    IMPORTANTE: `return` termina la ejecución de la función inmediatamente.

EJERCICIOS:

1. Define una función `cuadrado(n)` que retorne n al cuadrado.
   Guarda el resultado en una variable e imprímela.

2. Define una función `es_par(n)` que retorne True si n es par, False si no.
   Pruébala con varios números.

3. Define una función `calcular_estadisticas(numeros)` que retorne:
   - El mínimo
   - El máximo
   - El promedio
   Como tres valores separados (desempaquétalos al llamarla).

4. Define una función `dividir(a, b)` que retorne el cociente y el residuo.
   Si b == 0, retorne None, None.
   Pruébala con b=0 y muestra cómo manejar ese caso.

5. ¿Qué retorna una función sin `return`? Compruébalo:

       def sin_return():
           x = 10

       resultado = sin_return()
       print(resultado)  # ¿Qué imprime?
       print(type(resultado))

   Explica el resultado en un comentario.

RETO INTEGRADOR:
6. Crea `validar_y_procesar_lote(lote: list) -> tuple[int, int, float]` que procese una lista de enteros/flotantes descartando nulos/negativos, y retorne `(total_validos, total_descartados, porcentaje_exito)`.
"""

# Ejercicio 1 — Tu código aquí


# Ejercicio 2 — Tu código aquí


# Ejercicio 3 — Tu código aquí


# Ejercicio 4 — Tu código aquí


# Ejercicio 5 — Tu código aquí


# Reto Integrador — Tu código aquí
