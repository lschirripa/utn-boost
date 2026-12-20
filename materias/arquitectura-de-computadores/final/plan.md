# Plan de estudio — Final Arquitectura de Computadores

> Examen: **2026-12-22, 19:00** · Hoy: 2026-12-20, 17:00 · **2 días restantes** (hoy a la noche, lunes entero, martes de día).
> Restricciones declaradas: al domingo 20 a las 17:00 está hecha solo la guía 01; lunes 21 y martes 22 sin trabajo. Baja de la mesa posible hasta el lunes 21 a las 19:00. En el final se puede usar calculadora (con modo Base-N).

## ⚠️ No entra todo

Quedan unas **18 h** (5 hoy, 8 el lunes, 5 el martes) y lo que faltaba según el plan anterior eran unas 24 h. Así que se recorta, con este criterio: preguntas que suma cada hora de estudio.

| Bloque | Preguntas de 16 | Qué se hace |
|---|---|---|
| Números (guía 01) | 3 a 4 | ✅ Hecho |
| Memoria y caché (guía 03) | 2 a 4 | Núcleo completo, hoy |
| Segmentación y paginación (guía 04) | 2 a 3 | Núcleo completo, hoy y lunes |
| CPU y assembler (guía 02) | 4 a 5 | **Reducida a 3 h:** dirección física, rotaciones, traza, IP y pila. El resto se lee del resumen |
| Interrupciones (guía 05) | 2 | **Reducida a 1 h:** el resumen de memoria y los tu turno de §2 y §5 |
| Teoría nueva de 2026 (guía 07, Parte A) | 1 a 3 (estimado con dos parciales) | 1 h de lectura, martes |
| Lógica y reloj (guía 06) | 1 a 2 | **Cae casi entera:** solo §1 (la cuenta del reloj) y el resumen, 30 min el martes |
| Finales con reloj | — | **De tres pasan a dos.** El del 2025-07-29 queda sin hacer |

Con memoria, números, la mitad de assembler e interrupciones bien hechos hay entre 10 y 12 preguntas a tiro; se aprueba con 9. El margen es chico: por eso el final con reloj del lunes decide si te presentás.

## Regla para no volver a atrasarte

- Solo los **tu turno 🔴** que lista cada día. Los 🟠 y ⚪ no se hacen: se lee la respuesta.
- Cada bloque tiene tope de tiempo. Si se cumple, pasás al siguiente aunque no hayas terminado y anotás qué quedó.
- Usá la calculadora desde ahora, como en el examen.

## Plan día por día

| Día | Horas | Foco | Entregable |
|---|---|---|---|
| Dom 2026-12-20 (17:00 a 23:00) | 5 | 🔴 Memoria: guía 03 y arranque de la 04 | **3 h, guía 03:** §1 potencias de 2 → §2 y §3 → §8 etiqueta / línea / byte → §9 caché dibujada → §10 y §11 → §7.2 (las tres partes de la caché: se tomó en 2026). Tu turno: 2.A, 2.B, 3.A, 3.B, 3.C, 3.F, 8.A a 8.D, 10.A, 10.B, 11.B. **2 h, guía 04:** §1 → §7 partir la dirección lineal → §3 y §4 selector y dirección lineal → §9 frames y páginas. Tu turno: 7.A, 7.B, 3.A, 4.A, 9.A, 9.E, 9.F |
| Lun 2026-12-21 (mañana) | 4 | 🔴 Cierre de la 04 + assembler reducido | **1 h, guía 04:** §6 → §5 el bloque del segmento de 4096 bytes → §2 y §8. Tu turno: 6.A, 6.B, 5.A, 5.B, 2.A, 2.B, 8.B, 8.C. **3 h, guía 02:** §2 dirección física → §9 rotaciones → §8 trazar un código → §4 IP y §3 pila. Tu turno: 2.A a 2.C, 9.A a 9.D, 8.A y 8.B, 4.A a 4.C, 3.A a 3.C. Después, la Parte C de la guía 07 (10 minutos) y el "Resumen en una página" de la 02 para §5, §6, §1 y §7 |
| Lun 2026-12-21 (tarde, hasta las 18:30) | 3½ | Interrupciones + **final con reloj + decisión** | **1 h, guía 05:** "Resumen en una página" escrito de memoria; tu turno de §2 y §5. **A las 15:30 como tarde: final del 2024-07-23 completo, 90 minutos, con calculadora y sin apuntes.** Corrección y conteo (1 h). **Antes de las 19:00: presentarte o darte de baja** (tabla de abajo) |
| Lun 2026-12-21 (noche) | ½ a 1 | Solo si te presentás | Rehacer tapado lo que falló en el final |
| Mar 2026-12-22 (de día) | 5 | Segundo final + teoría nueva + repaso | **2 h: final del 2024-07-30 a ciegas**, 90 minutos, y corrección. **1 h, guía 07:** Parte A (Flynn, superescalares, predicción de saltos, hilos, MESI, DMA, bus contra punto a punto, PUSHA/POPF). **30 min, guía 06:** §1 reloj y el resumen. **1½ h:** los "Resumen en una página" de las guías 01 a 05 y los errores de los dos finales. **Cortá a las 16:00.** **19:00: final** |

## Decisión del lunes (antes de las 19:00)

| Resultado en el final del 2024-07-23 | Qué se hace |
|---|---|
| 9 o más de 16 | Te presentás |
| 7 u 8 | Mirá dónde fallaste. Si son cuentas de bloques ya estudiados (errores de distracción) o preguntas de lo que queda para el martes (guías 06 y 07), te presentás. Si son recetas que no salieron de memoria o assembler, baja |
| 6 o menos | Baja. Lo estudiado queda para febrero, con todas las guías ya armadas |

## Si se cae algo más

- **Hoy no llegás a la guía 04:** pasa entera al lunes a la mañana y la guía 02 baja a 2 h (dirección física, rotaciones y traza).
- **El lunes no llegás al final con reloj antes de las 15:30:** hacé igual un final, aunque sea más tarde. Sin un final hecho no hay forma de decidir; en ese caso la guía 05 pasa a la noche.
- **No se toca nunca:** las guías 03 y 04 ni el final con reloj del lunes.

## Qué cambió respecto del plan anterior

- **Triaje** — al domingo a las 17:00 estaba hecha solo la guía 01; quedan unas 18 h contra 24 que faltaban.
- **Guía 02 de 5 h a 3 h, guía 05 de 1½ h a 1 h, guía 06 casi afuera** — son los recortes que menos preguntas cuestan por hora.
- **Memoria pasa adelante de assembler** — más preguntas por hora y recetas más cortas.
- **Un solo final con reloj antes de la decisión (el lunes a la tarde) y otro el martes** — antes eran dos antes de decidir y un tercero el martes.
- **Guía 07 pasa al martes y solo la Parte A.**
- **Calculadora permitida** — las cuentas en hexa se verifican con el modo Base-N.

---

*Generado el 2026-12-20 con: MATERIA.md (fecha del examen, calculadora permitida), estrategia.md (pesos por bloque, finales reservados: 2024-07-23 para la decisión, 2024-07-30 a ciegas; el 2025-07-29 queda sin usar), las rutas cortas de las guías 01 a 07, registro.md (sin sesiones registradas), que-saltear.md (no hay), input del usuario (domingo 17:00, solo la guía 01 hecha).*
