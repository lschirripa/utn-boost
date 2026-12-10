# Plan de estudio — Final Arquitectura de Computadores

> Examen: **2026-12-22, 19:00** · Hoy: 2026-12-10 · **12 días restantes** (6 útiles para ADC: del 17 al 22).
> Restricciones declaradas: hasta el 16 solo AM2 (se rinde el miércoles 16); 4 h los días de semana, 8 h sábado 19 y domingo 20, 3 h el martes 22 de día. Baja de la mesa posible hasta 24 h antes (lunes 21, 19:00).

Total planificado: **31 h** contra 28 a 34 h necesarias (ver `viabilidad.md`). No sobra nada: si un día se cae, se recorta primero el bloque de lógica digital (lunes) y después el tercer final con reloj (martes).

## Cómo se usa cada guía

Cada bloque tiene una guía en `apuntes/html/`. En cada sesión, en este orden:

1. **Leer** la sección (idea + receta).
2. **Ejemplos guiados tapados:** tapás la resolución, lo hacés vos, comparás.
3. **Tu turno, ruta corta:** las preguntas reales de final marcadas 🔴 y 🟠 al principio de la guía. Las ⚪ solo si sobra tiempo.
4. Al terminar, `/registrar` con lo que salió mal: el plan del día siguiente arranca por ahí.

## Plan día por día

| Día | Horas | Foco | Entregable del día |
|---|---|---|---|
| Jue 2026-12-10 a mar 2026-12-15 | — | Solo AM2 | Nada de ADC. Reserva: si AM2 queda cerrado antes, adelantar la guía 01 |
| Mié 2026-12-16 | — | Rendís AM2 | Nada de ADC |
| Jue 2026-12-17 | 4 | 🟠 Números (guía 01) | Recetas de IEEE 754 (ida, vuelta, cero, infinito, rangos), complemento a 2 y rangos, suma con flags, cambio de base, endian. Ruta corta completa: 2022-09 P1 a P4, 2023-03-07 P1, P6 y P7, 2023-07 P5, P11 y P15, 2023-12-19 P4, P5 y P9, 2024-02-27 P7 y P9, 2026-02-24 P1 y P8 |
| Vie 2026-12-18 | 4 | 🟠 CPU y assembler, parte 1 (guía 02) | Registros y sus nombres, traza de código con tabla, saltos y valor de IP, rotaciones. Ruta corta: 2021-12-09 P16 a P20, 2023-03-07 P16, 2023-07 P1, P3, P6, P7 y P9, 2023-12-19 P6 a P8, 2025-02-10 P9 y P11 |
| Sáb 2026-12-19 (mañana) | 4 | 🟠 CPU y assembler, parte 2 (guía 02) | Pila, dirección física en modo real, modos de direccionamiento, tamaño de instrucción. Ruta corta: 2022-09 P9 y P10, 2023-03-07 P12 y P14, 2023-07 P8 y P12, 2024-12-03 P1 a P9, 2024-12-10 B1 y B3, sin-fecha B3, sin-fecha-2 B2 |
| Sáb 2026-12-19 (tarde) | 4 | 🟠 Memoria I: dimensionamiento y caché (guía 03) | Potencias de 2, rango de direcciones, chips, etiqueta/línea/byte, políticas, tiempo de acceso. Ruta corta: 2022-05 A2, B6 a B9 y C5, 2022-09 P12 y P16, 2023-03-07 P3, P10 y P13, 2023-07 P14, 2025-02-10 P10 y P13 a P15, 2025-02-11 P1, P2, P11 y P12, 2025-02-18 P1, 2026-02-24 P2 y P3, sin-fecha B1, sin-fecha-2 B1 |
| Dom 2026-12-20 (mañana) | 4 | 🟠 Memoria II: segmentación y paginación (guía 04) | Selector, descriptor, dirección lineal, bloque del segmento de 4096 bytes, dirección lineal en 10/10/12, frames, páginas de una imagen virtual. Ruta corta: sin-fecha B2, sin-fecha-2 B3, 2022-09 P5, P8, P11, P13 y P14, 2023-03-07 P2, P4, P5 y P9, 2021-12-09 P3, P4, P8 y P10, 2025-02-18 P5, P11 y P12, 2025-12-16 P3, 2026-02-24 P11, sin-fecha-3 P5 y P9 |
| Dom 2026-12-20 (tarde) | 4 | 🟠 Interrupciones (guía 05) + **punto de control** | 1½ h: tabla de definiciones de la guía 05 escrita de memoria y su ruta corta (2022-09 P7, 2023-03-07 P11 y P15, 2023-12-19 P1, P12 y P13, 2025-02-10 P2, P4 y P16, sin-fecha A8, sin-fecha-2 A8 y A9). 2½ h: **final del 2024-07-23 completo, con reloj (90 minutos), sin apuntes**, corregido y registrado |
| Lun 2026-12-21 | 4 | Decisión + 🟡 lógica y reloj (guía 06) + segundo final | Primero, repasar lo que falló el domingo. 1½ h: guía 06 (cuenta del reloj, tabla de circuitos, flip-flops) con 2023-12-19 P10 y P14, 2024-12-10 A9, 2025-12-16 completo, 2026-02-24 P12. 2 h: **final del 2024-07-30 a ciegas, con reloj**, corregido. **Antes de las 19:00: decidir si te presentás o te das de baja** |
| Mar 2026-12-22 | 3 (de día) | Repaso | **Final del 2025-07-29 a ciegas** (1 h) y su corrección contra la resolución corregida por el docente. Después, solo el "Resumen en una página" de cada guía y los errores del registro. Nada nuevo. **19:00: final** |

## Punto de control (domingo 20 y lunes 21)

| Resultado en el final del 2024-07-23 | Qué se hace |
|---|---|
| 9 o más de 16 | Te presentás. El lunes es para subir el margen |
| 7 u 8 | Depende del lunes: si en el final del 2024-07-30 sacás 9 o más, te presentás; si no, baja antes de las 19:00 |
| 6 o menos | Baja antes del lunes a las 19:00. Lo estudiado queda para febrero |

## Si un día se cae

- Se pierde medio día: sale la guía 06 entera (1 a 2 preguntas por final) y se lee solo su resumen el martes.
- Se pierde un día entero: además sale el final del martes y la parte ⚪ de las rutas cortas de las guías 01 y 02.
- No se toca nunca: memoria (guías 03 y 04) ni los dos finales con reloj del domingo y el lunes.

---

*Generado el 2026-12-10 con: MATERIA.md (fecha del examen), estrategia.md (prioridades, banco y finales reservados: 2024-07-30 y 2025-07-29 a ciegas, 2024-07-23 para el punto de control), registro.md (sin sesiones todavía), que-saltear.md (no hay), input del usuario (arranca el 17, sábado y domingo de 8 h, baja hasta 24 h antes).*
