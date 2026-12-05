# 🎮 Reto 3 — Clases y POO: Tu Propio Motor de Videojuego

> **Objetivo:** Agrupar datos (atributos) y comportamiento (métodos) en una clase, y reutilizarla mediante herencia.

---

## Antes de empezar

**Necesitas saber:** [funciones](../01_funciones/challenge.md) con parámetros y `return`, y [excepciones](../02_excepciones/challenge.md) con `raise` y `try / except`.

**Calentamiento** (por escrito y sin mirar apuntes):

1. ¿Qué hace `finally`? ¿Y el `else` de un `try`?
2. ¿Por qué `except Exception` debe ir después de `except ValueError`?
3. ¿Por qué una función que calcula debe usar `return` y no `print`?

---

## 1. Explicación

Para cada ejemplo: **predice** qué imprime, ejecútalo y compara.

### 1.1 Clase, instancia y atributos

Una **clase** es una plantilla. Una **instancia** (u objeto) es algo concreto creado con esa plantilla. Los **atributos** son los datos de cada instancia.

`__init__` es el constructor: se ejecuta solo al crear la instancia. `self` es la propia instancia; con `self.algo = valor` le guardas un atributo.

```python
class Cuenta:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

cuenta_ana = Cuenta("Ana", 500)
cuenta_luis = Cuenta("Luis", 80)

print(cuenta_ana.titular, cuenta_ana.saldo)
print(cuenta_luis.titular, cuenta_luis.saldo)
```

```
Ana 500
Luis 80
```

Al llamar `Cuenta("Ana", 500)` no pasas `self`: Python lo pone por ti. Cada instancia tiene sus propios atributos.

### 1.2 Métodos: funciones que pertenecen a la clase

Un **método** es una función definida dentro de la clase. Su primer parámetro siempre es `self`, y a través de él lee y modifica los atributos de la instancia.

```python
class Cuenta:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, monto):
        self.saldo += monto

    def retirar(self, monto):
        if monto > self.saldo:
            print("Fondos insuficientes")
        else:
            self.saldo -= monto

cuenta = Cuenta("Ana", 500)
cuenta.depositar(100)
cuenta.retirar(1000)
cuenta.retirar(200)
print(cuenta.saldo)
```

```
Fondos insuficientes
400
```

### 1.3 `__str__`: cómo se imprime un objeto

Si defines `__str__`, `print(objeto)` muestra lo que ese método **devuelva**.

```python
class Cuenta:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def __str__(self):
        return f"Cuenta de {self.titular}: ${self.saldo}"

print(Cuenta("Ana", 500))
```

```
Cuenta de Ana: $500
```

### 1.4 Herencia: una clase a partir de otra

Una clase **hija** recibe todos los atributos y métodos de la clase **padre** y puede añadir otros o **sobrescribir** los que necesite. `super().__init__(...)` llama al constructor del padre para no repetir su código.

```python
class Cuenta:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, monto):
        self.saldo += monto

    def resumen(self):
        return f"{self.titular}: ${self.saldo}"

class CuentaAhorro(Cuenta):
    def __init__(self, titular, saldo, tasa):
        super().__init__(titular, saldo)
        self.tasa = tasa

    def resumen(self):
        return f"{self.titular}: ${self.saldo} (ahorro al {self.tasa}%)"

ahorro = CuentaAhorro("Luis", 1000, 5)
ahorro.depositar(500)
print(ahorro.resumen())
```

```
Luis: $1500 (ahorro al 5%)
```

`CuentaAhorro` no define `depositar`: lo **hereda**. Sí define `resumen`, así que **sobrescribe** el del padre.

### 1.5 Tu propia excepción

Una excepción propia es una clase que hereda de `Exception`. Con `pass` el cuerpo queda vacío: no necesita nada más. Sirve para capturar **exactamente** tu error y no cualquier otro.

```python
class SaldoInsuficienteError(Exception):
    pass

def retirar(saldo, monto):
    if monto > saldo:
        raise SaldoInsuficienteError(f"Faltan ${monto - saldo}")
    return saldo - monto

try:
    retirar(100, 250)
except SaldoInsuficienteError as error:
    print(f"No se pudo retirar: {error}")
```

```
No se pudo retirar: Faltan $150
```

---

## 2. Práctica guiada

Completa los huecos (`___`) y compara con la salida esperada.

```python
class Mascota:
    def ___(self, nombre, energia):
        ___.nombre = nombre
        self.energia = ___

    def jugar(self):
        self.energia ___ 10

    def __str__(self):
        ___ f"{self.nombre} (energía: {self.energia})"

class Perro(___):
    def ladrar(self):
        print(f"{self.nombre} dice: ¡Guau!")

firulais = Perro("Firulais", 50)
firulais.jugar()
firulais.ladrar()
print(firulais)
```

```
Firulais dice: ¡Guau!
Firulais (energía: 40)
```

<details>
<summary>✅ Respuestas</summary>

`__init__`, `self`, `energia`, `-=`, `return`, `Mascota`.

</details>

---

## 3. Reto — Motor de videojuego

Ahora tú solo, sin código de ejemplo. Escribe tu solución en `solucion.py`.

### La clase `Personaje`

1. El constructor recibe `nombre`, `salud` y `energia_traje`, y los guarda como atributos. Guarda además la salud inicial en `salud_max`.
2. `recibir_dano(cantidad)`: resta la cantidad a la salud. La salud **nunca queda por debajo de 0**. Si llega a 0, imprime `¡<nombre> ha sido derrotado!`.
3. `usar_habilidad_especial()`: cuesta `20` de `energia_traje`. Si hay suficiente, la resta e imprime `<nombre> lanza un rayo de energía`. Si no, imprime `Energía insuficiente`.
4. `curar(cantidad)`: suma salud, pero **sin superar** `salud_max`.
5. `__str__`: devuelve `<nombre> | ❤️ <salud>/<salud_max> | ⚡ <energia_traje>`.

### La clase `Mago`

6. `Mago` hereda de `Personaje` y recibe además `mana`. Usa `super().__init__(...)` para no repetir el constructor.
7. Sobrescribe `usar_habilidad_especial()`: cuesta `30` de `mana`. Si hay suficiente, lo resta e imprime `<nombre> lanza una bola de fuego`. Si no, imprime `Maná insuficiente`.

### La prueba

Copia esta prueba al final de tu archivo:

```python
heroe = Personaje("Iron Man", 100, 50)
print(heroe)
heroe.usar_habilidad_especial()
heroe.usar_habilidad_especial()
heroe.usar_habilidad_especial()
heroe.recibir_dano(30)
heroe.curar(50)
print(heroe)
heroe.recibir_dano(120)
print(heroe)

mago = Mago("Merlín", 80, 0, 50)
mago.usar_habilidad_especial()
mago.usar_habilidad_especial()
print(mago)
```

## Resultado esperado

```
Iron Man | ❤️ 100/100 | ⚡ 50
Iron Man lanza un rayo de energía
Iron Man lanza un rayo de energía
Energía insuficiente
Iron Man | ❤️ 100/100 | ⚡ 10
¡Iron Man ha sido derrotado!
Iron Man | ❤️ 0/100 | ⚡ 10
Merlín lanza una bola de fuego
Maná insuficiente
Merlín | ❤️ 80/80 | ⚡ 0
```

## Rúbrica

| Criterio | Puntos |
|---|---|
| Constructor con los atributos y `salud_max` | 1.5 |
| `recibir_dano`: salud sin negativos y mensaje de derrota | 1.5 |
| `usar_habilidad_especial` con las dos ramas | 1.5 |
| `curar` con tope en `salud_max` | 1.5 |
| `__str__` devuelve el texto (no lo imprime) | 1 |
| `Mago` hereda y usa `super().__init__()` | 1.5 |
| `Mago` sobrescribe la habilidad y reutiliza el resto | 1 |
| Salida idéntica a la esperada | 0.5 |
| **Total** | **10** |

## Conceptos clave

| Concepto | Descripción |
|---|---|
| `class` | Define una plantilla de objetos |
| Instancia | Un objeto concreto creado a partir de la clase |
| `__init__` | Constructor: se ejecuta al crear la instancia |
| `self` | La instancia sobre la que actúa el método |
| Atributo | Dato de la instancia: `self.nombre` |
| Método | Función definida dentro de la clase |
| `__str__` | Devuelve el texto que muestra `print(objeto)` |
| Herencia | `class Hija(Padre):` recibe atributos y métodos del padre |
| `super().__init__()` | Llama al constructor del padre |
| Sobrescribir | Definir en la hija un método que ya existe en el padre |
| Excepción propia | `class MiError(Exception): pass` |

---

## 🧠 Reto extra (opcional) — La Arena de Combate

> No resta puntos si no lo haces. Incluye **un concepto que no explicamos** (el punto 4): te toca investigarlo.

1. Agrega a `Personaje` el método `esta_vivo()`, que devuelva `True` o `False`.
2. Agrega `atacar(otro, dano)`, que haga que **el otro** personaje reciba daño.
3. Crea un `Personaje` y un `Mago` y simula turnos alternados con un `while` **hasta que uno sea derrotado**. Imprime quién ganó y en cuántos turnos.
4. Nada impide que alguien escriba `heroe.salud = 9999` desde fuera de la clase. Investiga `@property` y la convención del guion bajo (`self._salud`) y protege la salud.

**Preguntas para pensar:**

- ¿Qué diferencia hay entre que `atacar` modifique `otro.salud` directamente y que llame a `otro.recibir_dano()`?
- En el [reto de excepciones](../02_excepciones/challenge.md) usaste `Exception` para el puerto fuera de rango. Crea `PuertoInvalidoError` y úsala ahí. ¿Qué ganaste?

📚 Dónde investigar: [`property` — funciones integradas de Python](https://docs.python.org/es/3/library/functions.html#property). La verás a fondo en el módulo 03.
