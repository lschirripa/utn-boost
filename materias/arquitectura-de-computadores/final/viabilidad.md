# ¿Llego a rendir el final de ADC el martes 22/12?

> Versión del 2026-12-10 (noche), recalculada con los **24 finales indexados** (318 preguntas,
> diciembre de 2021 a febrero de 2026). Reemplaza al veredicto preliminar de la tarde, que
> salía de 6 finales viejos. Los números salen de `estrategia.md` y de `examenes/INDICE.md`.

---

## Respuesta corta

**Sí, y con menos horas de las que dije: entre 28 y 34, no 48.** Con 4 h los días de semana y
8 h el sábado 19 y el domingo 20 juntás 31 h arrancando recién el 17, sin mechar con AM2.
Con 4 h todos los días (20 h más la tarde del 22) es una moneda al aire.

**Recomendación: rendir el 22/12 a las 19:00**, arrancando el 17, con punto de control el
domingo 20.

## Por qué bajó la cuenta

La primera estimación (48 h) era prudente porque tenía pocos datos. Con los finales recientes
cambiaron tres cosas:

| Dato | Antes (6 finales, 2019–2025) | Ahora (24 finales, 2021–2026) |
|---|---|---|
| Preguntas para aprobar | 10 de 16 | **9 de 16** desde marzo de 2023 (cuatro grillas fotografiadas) |
| Preguntas que se repiten | "algunas" | **150 de 318 (47 %)** son de familias que vuelven cambiando los números |
| Tipo de pregunta | Supuse ejercicios | Preguntas de una línea o una cuenta corta; ninguna pide desarrollo largo |

Eso permite estudiar por **recetas** (una por familia de pregunta) en vez de por unidad del
programa. Las guías las preparo yo; tus horas son leer la receta, hacer los ejemplos y
practicar con preguntas reales.

## Cómo calculé las horas

Por cada bloque: cantidad de recetas × tiempo de aprender una (leer + un ejemplo guiado, unos
20 minutos si es una cuenta y 5 si es una definición) + práctica con preguntas reales (unos
4 minutos por pregunta, con corrección).

| Bloque | Parte del examen | Recetas | Preguntas reales para practicar | Horas |
|---|---|---|---|---|
| Memoria: dimensionamiento, caché, segmentación, paginación | 30 % (5 de 16) | 14 | ~50 | 10 |
| CPU y assembler: trazas, rotaciones, registros, pila, dirección física, modos de direccionamiento | 27 % (4 a 5) | 12 | ~45 | 8 |
| Números: IEEE 754, suma con flags, complemento a 2, bases, endian | 21 % (3 a 4) | 8 | ~35 | 6 |
| Interrupciones y excepciones | 11 % (2) | 1 tabla de definiciones | ~25 | 2½ |
| Lógica digital, reloj y definiciones sueltas | 10 % (1 a 2) | 1 tabla + cuenta del reloj | ~20 | 2½ |
| 3 finales completos con reloj y corrección | | | 48 | 5 |
| **Total** | | | | **34** |

**Mínimo viable: 28 h.** Sale de recortar lógica digital a 1 h, hacer 2 finales con reloj en
vez de 3 y practicar 30 preguntas menos. Deja menos margen sobre el 9.

Lo que no puedo medir es tu velocidad real. Si ya manejás binario, hexadecimal y complemento
a 2, el bloque de números baja a 3 o 4 h. El jueves 17 a la noche se ve: si las recetas de
números te llevaron 4 h como dice el plan, la cuenta cierra.

## Qué se domina y qué se sacrifica

- **Se domina:** memoria y CPU/assembler (9 a 10 preguntas de 16) y números (3 a 4).
- **Se memoriza como tabla:** interrupciones y excepciones (2 preguntas, casi todas de definición).
- **Se lee una vez:** lógica digital, reloj, pipeline (1 a 2 preguntas).
- **Se sacrifica:** simplificación con Boole y Karnaugh, diseño de secuenciales, entrada/salida,
  paralelismo más allá de 4 definiciones. Son 9 preguntas en 24 finales.

## Horas disponibles

| Escenario | 17 y 18 | 19 y 20 | 21 | 22 (de día) | Antes del 16 | Total | Contra 28–34 h |
|---|---|---|---|---|---|---|---|
| **A. Arranca el 17, fin de semana doble** | 4 + 4 | 8 + 8 | 4 | 3 | 0 | **31** | Alcanza |
| B. Arranca el 17, un solo día doble | 4 + 4 | 8 + 4 | 4 | 3 | 0 | 27 | En el mínimo, sin margen |
| C. Arranca el 17, 4 h todos los días | 4 + 4 | 4 + 4 | 4 | 3 | 0 | 23 | No alcanza para ir tranquilo |
| D. Escenario C + las 8 h libres antes del 16 | 4 + 4 | 4 + 4 | 4 | 3 | 8 | 31 | Alcanza, pero mechando con AM2 |

El final es a las 19:00, así que el martes 22 de día se puede repasar (conté 3 h).

Como te cuesta mechar, el escenario A es el que mejor te queda: AM2 sin interferencia hasta
el 16 y ADC sola después. Las 8 h libres previas quedan como reserva, no como plan.

## Riesgos

- **Venís de rendir AM2 el 16** y arrancás al día siguiente, sin descanso.
- **Las respuestas de los finales reconstruidos son de alumnos**, no de la cátedra. Las recetas
  se resuelven contra el material del aula, pero alguna respuesta puede quedar discutible.
- **Corrección sin puntaje parcial:** una cuenta bien planteada con un error al final vale 0.
- **El final cambia de tono según el llamado:** el de 2025-07-29 trajo 4 preguntas de lógica
  digital; el de 2025-02-11, 4 de código de máquina.
- **Costo de fallar:** 1 de 4 intentos. Febrero sigue disponible.

## Punto de control

**Domingo 20/12:** el final del 2024-07-23 completo, con reloj. Con 9 o más bien, te
presentás. Con 7 u 8, se mira en qué bloque fallaste y se decide el lunes con el segundo
final. Con 6 o menos, no te presentás y lo estudiado queda para febrero. Antes hay que
confirmar si un ausente con inscripción cuenta como intento.

## Calendario (escenario A)

| Día | Horas | ADC |
|---|---|---|
| Hasta el mar 15 | — | Solo AM2 |
| Mié 16 | — | Rendís AM2 |
| Jue 17 | 4 | Números: IEEE 754, complemento a 2, suma con flags, bases, endian |
| Vie 18 | 4 | CPU y assembler (1): registros, trazas, saltos, rotaciones |
| Sáb 19 | 8 | CPU y assembler (2): pila, dirección física, modos de direccionamiento. Memoria (1): dimensionamiento y caché |
| Dom 20 | 8 | Memoria (2): segmentación y paginación. Interrupciones. **Final 2024-07-23 con reloj (punto de control)** |
| Lun 21 | 4 | Lógica digital y reloj. Final 2024-07-30 con reloj |
| **Mar 22** | 3 de día | Final 2025-07-29 con su corrección, machete. **19:00: rendís ADC** |

El plan día por día con las preguntas exactas sale con `/plan` cuando confirmes el escenario.

## Qué necesito de vos

| Decisión o dato | Para qué |
|---|---|
| ¿Escenario A (arranca el 17, sábado y domingo de 8 h)? | Armar `plan.md` y sumar ADC a la agenda |
| Visto bueno para bajar del aula las fuentes de la tabla de `MATERIA.md` | Resolver las recetas contra material de cátedra y armar las guías G1 a G6 antes del 17 |
| Confirmar en el SIU la inscripción a la mesa del 22/12 y hasta cuándo se puede dar de baja | Sin inscripción no hay final; la baja define el punto de control |

No hace falta buscar más finales: 24 alcanzan. Tampoco hace falta la playlist para decidir;
queda anotada como refuerzo si alguna guía queda floja.

---

_Generado el 2026-12-10. Fuentes: `examenes/INDICE.md` (24 finales, 318 ítems), `estrategia.md`,
aula virtual "Arquitectura de Computadores - General", `agenda.md` y `carrera/datos/`
(intentos y correlativas)._
