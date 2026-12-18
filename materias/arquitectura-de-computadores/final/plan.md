# Plan de estudio — Final Arquitectura de Computadores

> Examen: **2026-12-22, 19:00** · Hoy: 2026-12-18 · **4 días restantes** (5 útiles contando hoy a la noche y el martes de día).
> Restricciones declaradas: todavía no arrancaste; hoy empezás a las 19 o 20 h; sábado 19 y domingo 20 de 8 h; lunes 21 y martes 22 no trabajás (día entero). Baja de la mesa posible hasta 24 h antes (lunes 21, 19:00).

Total planificado: **32 h** contra 28 a 34 h necesarias (ver `viabilidad.md`). El jueves perdido y la hora de hoy se recuperan con el lunes y el martes libres, así que entra todo. Lo que cambia es que ya no queda ningún día de reserva: el contenido nuevo termina el domingo a la noche.

## Cómo se usa cada guía

Cada bloque tiene una guía en `apuntes/html/` con una **ruta corta** al principio. En cada sesión, en este orden:

1. **Leer** las secciones que indica el día (idea + receta), en el orden de la ruta corta.
2. **Ejemplos guiados tapados:** tapás la resolución, lo hacés vos, comparás.
3. **Tu turno de la ruta corta:** los 🔴 que lista el día, sin mirar. Los 🟠 y ⚪ se leen con la respuesta a la vista.
4. Al terminar, contame qué salió mal y lo anoto en el registro: el día siguiente arranca por ahí.

## Plan día por día

| Día | Horas | Foco | Entregable del día |
|---|---|---|---|
| Vie 2026-12-18 (noche) | 3 | 🟠 Números (guía 01), núcleo | **Leer:** §1 (tablas de memoria, 20 min) → §5 IEEE 754 → §4 suma y flags → §3 rangos y complemento a 2. **Tu turno:** 5.A a 5.H, 4.A a 4.H y 3.A a 3.F. Si se hace tarde, cortá en §4 y dejá §3 para mañana |
| Sáb 2026-12-19 | 8 | 🟠 Cierre de números + CPU y assembler (guía 02) + memoria, primera parte (guía 03) | **¾ h, guía 01:** §6 endian y §2 cambios de base (ejemplos tapados), §7 de lectura, y el Checkpoint de la guía (5 preguntas con reloj). **5 h, guía 02:** §2 dirección física → §9 rotaciones → §8 trazar un código → §4 IP y §3 pila → §5 tamaño y código de máquina → §6 modos → §1 registros → §7 CMP y saltos → §10. Tu turno: 2.A a 2.C, 3.A a 3.C, 4.A a 4.C, 5.A a 5.C, 8.A y 8.B, 9.A a 9.D. Para cerrar, la Parte C de la guía 07 (el cuestionario de assembler del aula, 5 preguntas, 10 minutos). **2¼ h, guía 03:** §1 potencias de 2 → §2 y §3 bits, capacidad y rango en hexa → §8 etiqueta / línea / byte. Tu turno: 2.A, 2.B, 3.A, 3.B, 3.C, 3.F, 8.A a 8.D |
| Dom 2026-12-20 | 8 | 🟠 Memoria completa (guías 03 y 04) + interrupciones (guía 05) + **punto de control** | **1 h, guía 03:** §9 caché dibujada, §10 y §11 (las dos preguntas de completar), §5 chips; §4, §6, §7 y §12 de lectura. Tu turno: 10.A, 10.B, 11.B. **3 h, guía 04:** §1 el mapa → §7 partir la dirección lineal → §3 y §4 selector y dirección lineal → §9 frames y páginas → §6 → §5 el bloque del segmento de 4096 bytes → §2 y §8. Tu turno: 3.A, 4.A, 5.A, 5.B, 6.A, 6.B, 7.A, 7.B, 8.B, 8.C, 9.A, 9.E, 9.F, 2.A, 2.B. **1½ h, guía 05:** §0 → §1 → §2 → §5 → §4 → §3. Tu turno: todos los de §2 y §5, más 4.A, 4.B y 3.A; el "Resumen en una página" escrito de memoria. **2½ h: final del 2024-07-23 completo, con reloj (90 minutos), sin apuntes**, corregido y registrado |
| Lun 2026-12-21 | 8 | Segundo final con reloj + **decisión** + 🟡 lógica y reloj (guía 06) + refuerzo | **A la mañana:** 1 h para rehacer tapado lo que falló el domingo; después, **final del 2024-07-30 a ciegas, con reloj (90 minutos)**, corregido (2½ h en total). Con eso al mediodía ya sabés si te presentás. **2 h, guía 06:** §1 reloj → §2 "qué circuito es" → §3 flip-flops y contadores → §4 a §6 de lectura → Resumen y Checkpoint. **1½ h, guía 07 (parciales de 2026):** Parte A, la teoría de paralelismo y entrada/salida que las otras guías no tienen (Flynn, superescalares, predicción de saltos, hilos, MESI, DMA, bus contra punto a punto, PUSHA/POPF); de la Parte B, hacé tapadas las preguntas del recuperatorio del 2026-12-01. **1 h, refuerzo:** los tu turno 🔴 de las familias que fallaste en los dos finales. **Antes de las 19:00: decidir si te presentás o te das de baja** |
| Mar 2026-12-22 (de día) | 5 | Tercer final + repaso | **A la mañana: final del 2025-07-29 a ciegas** (90 minutos) y su corrección contra la resolución corregida por el docente (2 h en total). **Antes del tercer final, si querés otro simulacro corto:** el segundo parcial del 2026-11-26 (guía 07, Parte B) con reloj. **2 h:** el "Resumen en una página" de las siete guías, escribiendo de memoria las tablas (campos de IEEE 754, selector 13 + 1 + 2, lineal 10 + 10 + 12, tipos de interrupción, potencias de 2). **1 h:** los errores del registro. Nada nuevo. **Cortá a las 16:00.** **19:00: final** |

## Punto de control (domingo 20 y lunes 21)

| Resultado en el final del 2024-07-23 | Qué se hace |
|---|---|
| 9 o más de 16 | Te presentás. El lunes es para subir el margen |
| 7 u 8 | Depende del lunes a la mañana: si en el final del 2024-07-30 sacás 9 o más, te presentás; si no, baja antes de las 19:00 |
| 6 o menos | Hacé igual el final del lunes a la mañana, porque llega con el refuerzo de lo que falló. Si tampoco llega a 9, baja antes de las 19:00 y lo estudiado queda para febrero |

## Si un día se cae

- **Hoy no llegás a las 3 h:** lo que falte de la guía 01 pasa al sábado y sale la primera parte de la guía 03, que pasa entera al domingo. Ahí la guía 05 baja a 1 h (solo el Resumen y los tu turno de §2 y §5).
- **Se pierde medio día del fin de semana:** sale la guía 06 entera (1 a 2 preguntas por final) y el lunes a la tarde se usa para lo que quedó; de la guía 06 se lee solo el Resumen el martes.
- **Se pierde un día entero del fin de semana:** además sale el final del martes, y el punto de control pasa a ser solo el del lunes a la mañana, con el final del 2024-07-23.
- **No se toca nunca:** memoria (guías 03 y 04) ni un final completo con reloj antes del lunes a las 19:00.

## Qué cambió respecto del plan anterior

- **Arranca el viernes 18 a la noche, no el jueves 17** — no se estudió el jueves (se perdieron 4 h) y hoy entran 3 h en vez de 4.
- **El lunes pasa de 4 a 8 h y el martes de 3 a 5 h** — no trabajás esos dos días. Total: 32 h contra las 31 de antes.
- **CPU y assembler se hace en un solo bloque el sábado**, en vez de partido entre viernes y sábado.
- **El segundo final con reloj pasa al lunes a la mañana** — así la decisión de presentarte o darte de baja se toma al mediodía, con dos finales hechos, y no contra el límite de las 19:00.
- **El lunes a la tarde tiene un bloque de refuerzo nuevo** (2½ h), que antes no entraba.
- **Guía 07 nueva el lunes a la tarde (1½ h, sale del refuerzo)** — aparecieron el segundo parcial y el recuperatorio de 2026 de una comisión, con unas 9 preguntas de paralelismo y entrada/salida que los finales viejos casi no tomaban, y un alumno contó que el final de diciembre se pareció a ese parcial.
- **Los entregables citan las secciones y los "Tu turno" de cada guía**, en lugar de la lista de preguntas por fecha: las guías ya traen esas preguntas ordenadas por prioridad.

---

*Generado el 2026-12-18 con: MATERIA.md (fecha del examen), estrategia.md (prioridades, banco y finales reservados: 2024-07-30 y 2025-07-29 a ciegas, 2024-07-23 para el punto de control), las rutas cortas de las guías 01 a 07, los parciales de 2026 del índice, registro.md (sin sesiones todavía), que-saltear.md (no hay), input del usuario (no arrancó; hoy desde las 19 o 20 h; lunes 21 y martes 22 libres).*
