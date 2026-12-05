# 🧭 Cómo se aprende en este programa

Este documento es el contrato del curso: cómo está construida cada lección, qué se califica y qué reglas debe cumplir cualquier material nuevo. Si una lección no cumple estas reglas, la lección está mal, no el estudiante.

## La regla principal

> **No se califica nada que no se haya enseñado.**

Todo lo que cuenta para la nota usa solo conceptos explicados en esa misma lección o declarados en su sección «Antes de empezar». Lo que el estudiante aporta es la **lógica**: decidir qué herramienta ya conocida aplica y cómo combinarla en un caso nuevo. La sintaxis y los conceptos se enseñan; la lógica y la transferencia se retan.

El [mapa de conceptos](../MAPA_DE_CONCEPTOS.md) dice dónde se enseña cada concepto y dónde se evalúa por primera vez. Es la herramienta para comprobar esta regla.

## Las partes de una lección

Todos los retos de los módulos 01 y 02 tienen estas partes, en este orden.

| Parte | Qué haces | ¿Se califica? | Por qué existe |
|---|---|---|---|
| **Antes de empezar** | Lees qué necesitas saber y de dónde viene | No | Si te falta un prerrequisito, lo sabes antes de atascarte |
| **Calentamiento** | Respondes 3 preguntas de lecciones anteriores, por escrito y sin mirar | No | Recordar sin mirar fija lo aprendido mucho más que releer |
| **1. Explicación** | Para cada ejemplo resuelto: predices la salida, lo ejecutas y comparas | No | Quien empieza aprende más de ejemplos resueltos que de descubrir solo |
| **2. Práctica guiada** | Completas huecos o modificas un ejemplo que ya funciona | No | Es el paso intermedio entre leer código y escribirlo desde cero |
| **3. Reto** | Resuelves un caso nuevo, tú solo, sin código de ejemplo | **Sí**, con la rúbrica | Aplicar lo mismo en otro contexto es lo que demuestra que lo entendiste |
| **Reto extra** | Vas un paso más allá | Opcional: no resta | Tiene como máximo **un** concepto nuevo, marcado como «investígalo» y con enlace |

### Cómo trabajar cada parte

1. **Calentamiento.** Escribe las respuestas antes de leer nada. Lo que falles, anótalo en «Mis puntos débiles» de [`REPASO.md`](../REPASO.md).
2. **Explicación.** No copies y ejecutes sin más. Escribe primero qué crees que imprime cada ejemplo. Si fallas la predicción, ese es el punto que tienes que entender antes de seguir.
3. **Práctica guiada.** Rellena los huecos sin mirar las respuestas. Están ocultas para comprobar, no para copiar.
4. **Reto.** Escribe tu solución en `solucion.py`, dentro de la carpeta del reto. Compara tu salida con el «Resultado esperado» y revisa la rúbrica antes de pedir revisión.
5. **Reto extra.** Hazlo si te sobra energía. El concepto marcado como «investígalo» no se explicó a propósito: buscar en la documentación también es una habilidad, pero no es justo calificarla aquí.

## Cómo se califica

- Cada reto trae su **rúbrica sobre 10 puntos**, visible desde el principio.
- Solo se califica la parte **3. Reto**.
- El reto extra **no resta**. Puede servir para desempatar o subir medio punto, a criterio de quien revisa.
- La práctica mezclada no lleva rúbrica: te calificas tú comparando con el resultado esperado.
- Los proyectos (DevSandbox y NightBuilds) se evalúan con [`RUBRICA.md`](../RUBRICA.md).
- Si al revisar aparece algo que el material no enseñó, **no cuenta contra el estudiante**: se corrige el material.

## Cómo cambia el formato según el módulo

La guía se retira poco a poco, a medida que sabes más.

| Módulo | Formato | Cuánta guía |
|---|---|---|
| 01 y 02 | `challenge.md` con las seis partes | Máxima: ejemplos resueltos, huecos y rúbrica |
| 03 | Archivo `.py` con prerrequisitos, calentamiento, teoría, ejercicios y reto integrador | Alta: teoría antes de cada ejercicio |
| 04 | Archivo `.py` con prerrequisitos y solo el enunciado | Baja: práctica mezclada sin plantilla. Lo que no se enseñó antes va en «LO NUEVO» |
| 05 | Lección `.py` por pasos: predice, ejecuta, compara, tu turno | Alta, con salida esperada en cada paso |
| 06 | Fase con README de teoría, ejemplos, ejercicios, reto y validador | Alta, con validador automático |
| 07 | Retos abiertos con prerrequisitos declarados | Mínima: el diseño es tuyo |
| 08 | Lecciones de preparación por pasos y un reto abierto | Alta en la preparación; mínima en el reto |
| Proyectos | DevSandbox y NightBuilds: prerrequisitos, calentamiento, «lo nuevo que necesitas» e hitos con «comprueba» | Baja: dan el caso y cómo comprobarlo, no la solución |

## Reglas para escribir o cambiar una lección

Cualquier material nuevo debe pasar esta lista antes de entrar al repositorio.

- [ ] **Prerrequisitos declarados.** «Antes de empezar» nombra los conceptos necesarios y la lección donde se enseñan.
- [ ] **Sin dependencias hacia adelante.** Nada de lo calificado usa un concepto de una lección posterior. Compruébalo contra el [mapa de conceptos](../MAPA_DE_CONCEPTOS.md).
- [ ] **Calentamiento.** Tres preguntas sobre lecciones anteriores, para responder sin mirar.
- [ ] **Ejemplos resueltos y ejecutados.** Cada concepto nuevo tiene un ejemplo con su salida, y la salida se obtuvo ejecutándolo, no escribiéndola a mano.
- [ ] **Otro contexto.** Los ejemplos usan un caso distinto al del reto, para que el reto no sea copiar.
- [ ] **El reto no trae la solución.** El enunciado describe qué hacer, no el código.
- [ ] **Resultado esperado y rúbrica.** El reto dice exactamente qué debe salir y cómo se reparten los 10 puntos.
- [ ] **Las pistas no enseñan sintaxis.** Una pista recuerda qué herramienta ya vista aplica. Si hace falta sintaxis nueva para aprobar, va en la explicación.
- [ ] **El extra es opcional.** Como máximo un concepto nuevo, marcado como «investígalo», con enlace a la documentación.
- [ ] **Mapa actualizado.** Cada concepto nuevo se añade al mapa con su lección.

## En qué se basa

| Principio | Qué dice | Cómo se aplica aquí |
|---|---|---|
| Alineación constructiva (Biggs) | Objetivos, actividades y evaluación deben apuntar a lo mismo | La regla principal y el mapa de conceptos |
| Carga cognitiva y ejemplos resueltos (Sweller; Kirschner, Sweller y Clark) | Quien empieza aprende mejor con guía explícita que con mínima guía; la ventaja se reduce con la experiencia | Explicación con ejemplos en 01 y 02; menos guía en los módulos avanzados |
| Retirada gradual de la ayuda | Ejemplo resuelto, después completar, después escribir desde cero | Explicación → práctica guiada → reto |
| Leer antes de escribir (Lister; PRIMM de Sentance y Waite) | Trazar y explicar código va de la mano con saber escribirlo | «Predice, ejecuta, compara» y «modifica» antes de «crea» |
| Práctica de recuperación y espaciada (Dunlosky y otros) | Recordar sin mirar y repartir el estudio en el tiempo son las técnicas más eficaces | Calentamiento en cada lección y [`REPASO.md`](../REPASO.md) |
| Práctica intercalada | Mezclar temas cuesta más y se retiene mejor | Práctica mezclada, grandes integradores y módulo 04 |
| Fracaso productivo (Kapur) | Intentar un problema antes de la explicación ayuda solo si se tiene la base y después llega la explicación | El «investígalo» va en el extra opcional, nunca en lo calificado |

La evidencia es más sólida en matemáticas y ciencias que en programación, donde algunos resultados son mixtos. Por eso estas reglas se revisan con lo que pase en el curso: si un reto resulta injusto o un ejemplo no ayuda, se cambia el material.
