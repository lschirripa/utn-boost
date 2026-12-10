# ¿Llego a rendir el final de ADC el martes 22/12?

> Veredicto preliminar del 2026-12-10. Sale de 6 finales leídos en fuentes públicas
> (todavía **sin indexar**) y del relevamiento del aula. Cuando des el visto bueno a las
> fuentes se indexan los finales y estos números se reemplazan por los de `estrategia.md`.

---

## Respuesta corta

**Sí, se puede, pero justo.** Hacen falta unas **45 a 50 horas** tuyas y hay entre 20 y 48
según dos decisiones que son tuyas:

1. Si ADC se va mechando antes del 16 con las **~8 h libres** que deja AM2, o arranca recién el 17.
2. Cuántas horas por día podés meter del **jueves 17 al lunes 21**.

**Recomendación: rendir el 22/12** si podés dar por lo menos 8 de las horas libres y 7 h por
día del 17 al 21. Si del 17 al 21 vas a seguir con 4 h por día, no alcanza: pasalo a febrero.

## Qué se toma (evidencia)

- **Formato actual** (relatos de las mesas de julio de 2023 y febrero de 2025): escrito
  presencial, unas **16 preguntas cortas**, **se aprueba con 10 bien**. No dejan fotografiar
  el examen. Falta confirmar la duración.
- **Las preguntas se repiten.** El ejercicio del segmento de código de 4096 bytes (bit P, bit G,
  campo límite, dirección del último byte con base `32 42 70 00`) está en tres finales de 2019
  y volvió casi igual en febrero de 2025. Dos de los cinco finales de 2019–2022 del repositorio
  público son el mismo examen.
- **Reparto por bloque** en los 6 finales leídos (2019 ×3, febrero 2022, julio 2023,
  febrero 2025; unas 93 preguntas contando incisos, conteo a mano y aproximado):

| Bloque | Preguntas | Parte del examen | Unidades |
|---|---|---|---|
| Memoria: dimensionamiento, caché, segmentación, paginación, TLB | ~37 | ~40 % | U10 (y algo de U7) |
| Assembler x86, registros, modos de direccionamiento, pila, dirección en modo real | ~29 | ~31 % | U8, U9 |
| Números y representación: hexadecimal, complemento a 2, IEEE 754, endian, rangos, banderas, unidades | ~17 | ~18 % | U2, U3, U4 |
| Interrupciones | ~7 | ~8 % | U8 |
| Lógica digital (decodificador, demultiplexor) | ~2 | ~2 % | U5, U6 |
| Entrada/salida, paralelismo, introducción | 0 | 0 % | U1, U11, U12 |

Los tres primeros bloques son cerca del 90 % del examen. Con 16 preguntas eso da unas 14;
hacen falta 10.

- **Dificultad real.** En el foro lo llaman "el final imposible". Un llamado virtual de 2020
  aprobaron 7 de 63; según un ayudante, en los otros dos llamados de ese turno aprobó algo
  más de la mitad. Varios relatos recomiendan pedir revisión porque hay errores de corrección.

## Horas necesarias

Arrancando de cero y apuntando a 12 de 16 (dos de margen):

| Bloque | Horas | Qué se hace |
|---|---|---|
| Memoria (caché, segmentación, paginación, dimensionamiento) | 14 | Guía corta por tema + todos los ejercicios de final de ese tipo |
| Assembler x86 y registros | 12 | Resumen de instrucciones de la cátedra + trazas de código de finales |
| Números y representación | 7 | Conversiones, complemento a 2, IEEE 754 ida y vuelta, endian, banderas |
| Interrupciones | 3 | Tipos, vector en modo real, INT/IRET, señales |
| Lógica digital | 3 | Para qué sirve cada circuito, MUX/DEMUX, biestables |
| Finales completos con reloj + corrección | 6 | 4 finales |
| Repaso final y colchón | 3 | Machete y errores del registro |
| **Total** | **48** | |

**Se sacrifica:** U1 (introducción), U11 (entrada/salida), U12 (paralelismo), simplificación
con álgebra de Boole y el detalle de secuenciales. De eso sólo se leen las "palabras clave"
que la cátedra publica por unidad (1 h, dentro del colchón). Es una apuesta: si en la mesa
aparecen 2 o 3 preguntas de ahí, se pierden.

## Horas disponibles

> **Actualización del 2026-12-10 (tarde):** AM2 viene atrasado y su plan recalculado propone
> usar unas 5 de las 13½ h libres. Si lo confirmás, para ADC quedan **unas 8 h antes del 16**
> (1 h por día del jueves 10 al domingo 13, 1 h 15 el lunes 14 y hasta 3 h el martes 15), siempre
> después del turno de AM2. Los escenarios de 13½ h ya no existen.

| Escenario | Del 10 al 15 | Del 17 al 21 | Total | Contra 48 h |
|---|---|---|---|---|
| A. 8 h libres + 8 h por día | 8 | 40 | 48 | Alcanza justo |
| B. 8 h libres + 7 h por día | 8 | 35 | 43 | Alcanza recortando lógica digital y un final de práctica |
| C. Nada antes del 16 + 8 h por día | 0 | 40 | 40 | Alcanza sólo para los 3 bloques grandes, con poco margen |
| D. Nada antes del 16 + 7 h por día | 0 | 35 | 35 | Riesgoso: los 3 bloques grandes, sin margen |
| E. Nada antes del 16 + 4 h por día | 0 | 20 | 20 | No alcanza |

La mañana del 22 no se cuenta. Las guías las preparo yo; no salen de tus horas.

## Por qué diciembre y no febrero

- Tenés 0 de 4 intentos usados. Rendir mal el 22 cuesta un intento y deja febrero disponible.
- En febrero ya van el recuperatorio de AN, quizá el final de AN y el de Sintaxis. Sacar ADC
  ahora descomprime ese turno.
- ADC aprobada es correlativa para cursar Comunicación de Datos, que está planificada para el
  primer cuatrimestre de 2027. Diciembre da dos oportunidades antes de esa inscripción;
  febrero sola da una o dos.
- En contra: llegás al 17 recién salido de AM2, sin descanso, y el 22 es el último llamado
  del turno.

## Punto de control

**Domingo 20/12:** un final completo con reloj. Con 9 o más de 16, te presentás. Con 7 u 8,
se decide según en qué bloque fallaste. Con 6 o menos, no te presentás y todo lo estudiado
queda para febrero. Antes hay que confirmar si un ausente con inscripción cuenta como intento.

## Calendario tentativo (escenario B)

| Día | Horas | ADC |
|---|---|---|
| Jue 10 y vie 11 | 1 + 1 | Números: conversiones, complemento a 2, rangos |
| Sáb 12 y dom 13 | 1 + 1 | IEEE 754, endian, banderas y overflow |
| Lun 14 | 1¼ | Registros del 8086, MOV/ADD/SUB/CMP |
| Mar 15 | hasta 3 | Sólo si AM2 está cerrado: saltos, pila, PUSH/POP, CALL/RET |
| Mié 16 | — | Rendís AM2. Nada de ADC |
| Jue 17 | 7 | Assembler: trazas de finales, dirección física en modo real, interrupciones |
| Vie 18 | 7 | Memoria: dimensionamiento y caché |
| Sáb 19 | 7 | Segmentación y paginación |
| Dom 20 | 7 | Final completo con reloj (punto de control) + lógica digital |
| Lun 21 | 7 | Dos finales más, errores del registro, machete |
| **Mar 22** | | **Rendís ADC** |

El plan definitivo sale con `/plan` después de indexar los finales.

## Qué necesito de vos

| Decisión o dato | Para qué |
|---|---|
| ¿Rendís el 22/12? | Si es sí, armo índice, estrategia, plan y guías |
| ¿ADC se mecha antes del 16 (~8 h, después de AM2 cada día) o arranca el 17? | Elegir escenario; si se mecha, sumo los turnos a la agenda |
| Cuántas horas por día del 17 al 21 | Elegir escenario |
| Visto bueno a las fuentes de `MATERIA.md` (aula + finales públicos de GitHub y UTNianos) | Bajar e indexar |
| Finales o parciales de ADC que tengas (fotos, apuntes de tu cursada de 2020) | Sumar evidencia, sobre todo de 2024 a 2026 |
| Confirmar en el SIU que la mesa del 22/12 existe, el horario y hasta cuándo te podés inscribir | Sin inscripción no hay final |
| Reglamento de evaluaciones del aula (pide sesión de Google) | Confirmar duración y criterio de aprobación |

---

_Generado el 2026-12-10. Fuentes: aula virtual "Arquitectura de Computadores - General";
programa analítico Plan 2023 (sitio de la facultad); repositorio público `chelyx/finales-adc`;
hilos del foro UTNianos sobre los finales de diciembre de 2020, julio de 2023 y febrero de
2025 y el temario publicado por un ayudante de la cátedra; `agenda.md` (horas libres) y
`carrera/datos/` (intentos y correlativas)._
