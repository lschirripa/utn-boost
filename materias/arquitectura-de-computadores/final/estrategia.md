# Estrategia Final — Arquitectura de Computadores

> **Examen:** martes 2026-12-22, 19:00 (faltan 12 días; AM2 se rinde el 16).
> **Punto de partida:** materia regularizada en 2020, se arranca prácticamente de cero.
> **Fuentes analizadas:** 24 finales distintos (318 preguntas) sobre 32 archivos más 3 textos pegados, de diciembre de 2021 a febrero de 2026. **0 apuntes** todavía.

---

## 0. Cómo leer este documento

1. Estructura del examen · 2. Frecuencia por tema y familias que se repiten · 3. Contraste con apuntes (hoy no hay) · 4. Plan inicial · 5. Banco de preguntas por tema · 6. Checklist teórico.

**Diagnóstico en una línea:** el final son 16 preguntas cortas, se aprueba con 9, y casi la mitad de las preguntas (150 de 318) pertenecen a familias que se repiten cambiando los números; no hay apuntes, así que todo el estudio se arma como **recetas por familia de pregunta** y no como lectura del libro.

## 1. Estructura del examen

- **16 preguntas cortas** en una hoja, 1 punto cada una (a veces un bloque vale 2 a 4). Sin puntaje parcial: una pregunta está bien o mal.
- **Se aprueba con 9 de 16** (grillas de 2023-03-07, 2024-07-30, 2024-12-03 y 2025-07-29: 9→6, 10→6, 11→6 o 7, 12→7, 13→8). En 2022 hacían falta 10.
- **Variante con apartados** (2024-12-10, 2022-05, sin-fecha, sin-fecha-2): A "responder de manera concisa" (9 preguntas de definición) y B "resolver" (3 bloques); hay que sacar 5 puntos en cada apartado y sumar 10 de 17.
- No hay posiciones fijas: los temas se mezclan en cualquier orden. Lo estable es el **reparto por bloque**:

| Bloque | Preguntas (tag principal) | Parte del examen | En un final de 16 |
|---|---|---|---|
| Memoria: caché, segmentación, paginación, dimensionamiento | 96 | 30 % | 5 |
| CPU y assembler: trazas, rotaciones, registros, pila, dirección física, modos de direccionamiento, código de máquina | 87 | 27 % | 4 a 5 |
| Números: IEEE 754, suma con flags, complemento a 2, bases, endian, tipos de dato | 68 | 21 % | 3 a 4 |
| Interrupciones y excepciones | 35 | 11 % | 2 |
| Lógica digital y reloj | 23 | 7 % | 1 |
| Pipeline, paralelismo, entrada/salida, unidad de control | 9 | 3 % | 0 a 1 |

## 2. Patrón real: frecuencia por tema

Porcentaje = finales en los que aparece el tema, sobre N = 24.

| # | Tema | Aparece en | % | Prioridad |
|---|---|---|---|---|
| 1 | `#Paginacion` | 20 | 83 % | 🟠 ALTA |
| 2 | `#DimMemoria` | 19 | 79 % | 🟠 ALTA |
| 3 | `#Segmentacion` | 17 | 71 % | 🟠 ALTA |
| 4 | `#Cache` | 17 | 71 % | 🟠 ALTA |
| 5 | `#Interrupciones` | 17 | 71 % | 🟠 ALTA |
| 6 | `#ComplementoA2` | 17 | 71 % | 🟠 ALTA |
| 7 | `#IEEE754` | 17 | 71 % | 🟠 ALTA |
| 8 | `#Assembler` | 15 | 63 % | 🟠 ALTA |
| 9 | `#SumaFlags` | 15 | 63 % | 🟠 ALTA |
| 10 | `#Registros` | 12 | 50 % | 🟠 ALTA |
| 11 | `#LogicaDigital` | 12 | 50 % | 🟠 ALTA |
| 12 | `#Excepciones` | 12 | 50 % | 🟠 ALTA |
| 13 | `#ModoDireccionamiento` | 11 | 46 % | 🟡 MEDIA |
| 14 | `#DirFisicaModoReal` | 11 | 46 % | 🟡 MEDIA |
| 15 | `#Rotaciones` | 10 | 42 % | 🟡 MEDIA |
| 16 | `#SaltosIP` | 10 | 42 % | 🟡 MEDIA |
| 17 | `#Pila` | 9 | 38 % | 🟡 MEDIA |
| 18 | `#TiposDeDato` | 9 | 38 % | 🟡 MEDIA |
| 19 | `#Conversiones` | 8 | 33 % | 🟡 MEDIA |
| 20 | `#CodigoMaquina` | 8 | 33 % | 🟡 MEDIA |
| 21 | `#Endian` | 8 | 33 % | 🟡 MEDIA |
| 22 | `#Reloj` | 8 | 33 % | 🟡 MEDIA |
| 23 | `#ModosProcesador` | 8 | 33 % | 🟡 MEDIA |
| 24 | `#Codigos` | 5 | 21 % | ⚪ BAJA |
| 25 | `#Pipeline` | 4 | 17 % | ⚪ BAJA |
| 26 | `#ES` | 3 | 13 % | ⚪ BAJA |
| 27 | `#Paralelismo` | 2 | 8 % | ⚪ BAJA |
| 28 | `#UC` | 2 | 8 % | ⚪ BAJA |
| 29 | `#Unidades` | 1 | 4 % | ⚪ BAJA |

Varios finales están reconstruidos de memoria y les faltan preguntas, así que los porcentajes reales son algo más altos. Ningún tema llega solo al 85 %, pero los **bloques** sí: memoria aparece en los 24 finales y assembler/CPU en 23.

**Lectura del patrón**

- **Núcleo duro:** memoria (caché + segmentación + paginación + dimensionamiento) y CPU/assembler. Juntos son 9 a 10 de las 16 preguntas: con eso solo ya se llega al 9.
- **Tema rey:** la gestión de memoria del x86 en modo protegido (selector → descriptor → dirección lineal → paginación). Es lo más preguntado y lo que menos se deduce por sentido común.
- **Comodines:** lógica digital (1 pregunta en la mitad de los finales, y 4 en el de 2025-07-29), reloj, pipeline y paralelismo. Rotan; valen una lectura de definiciones, no más.
- **Tendencia 2025–2026:** más preguntas "de situación" (qué formato conviene, qué circuito equivale a…) y más lógica digital que en 2022–2024.

**Familias recicladas (mayor retorno por hora).** El detalle con todas las fechas está en la sección "Problemas reciclados" del `INDICE.md`. Las que más rinden:

| Familia | Finales | Fechas para practicar |
|---|---|---|
| Rango de direcciones en hexa y capacidad de una memoria `m × n` | 10 | 2022-09, 2023-07, 2024-07-23, 2024-07-30, 2025-02-10, 2025-02-11, sin-fecha-2 |
| IEEE 754: campos, rangos de overflow/underflow, cero e infinito | 10 | 2021-12-09, 2023-12-19, 2024-02-27, 2024-07-23, 2024-07-30, 2025-02-10 |
| Caché directa: bits de etiqueta / línea / byte | 7 | 2022-05, 2022-09, 2025-02-18, 2025-07-29, 2025-12-02, 2026-02-24 |
| Excepciones: falta, vector 14, las de memoria virtual | 8 | 2022-05, 2023-03-07, 2023-12-19, 2024-07-30, 2025-12-02 |
| Rotaciones ROR/ROL/SAR sobre un byte | 8 | 2022-05, 2023-07, 2023-12-19, 2024-07-23, 2024-12-03, 2025-02-10, 2025-07-29 |
| Modo de direccionamiento de una instrucción | 7 | 2023-03-07, 2024-07-23, 2024-07-30, sin-fecha, sin-fecha-2 |
| Período de reloj a partir de los GHz | 6 | 2021-12-09, 2024-07-23, 2025-12-16 |
| Selector → tabla (TI), índice y dirección lineal | 5 | 2023-03-07, 2024-07-23, 2024-07-30, sin-fecha-3 |
| Frames = memoria / tamaño de página | 5 | 2022-09, 2024-12-03, 2024-12-10, 2025-02-10, 2026-02-24 |
| `MOV AX,[dir]`: dirección segmentada y física del operando | 5 | 2022-09, 2024-07-30, 2024-12-03, 2025-07-29, sin-fecha-2 |
| Bandera IF, NMI, "bandera de las interrupciones internas" | 5 | 2024-07-23, 2024-07-30, 2025-02-10, 2025-02-18, 2025-07-29 |
| "Política de sustitución en correspondencia directa" (no hay) | 5 | 2023-03-07, 2024-02-27, 2024-07-23, 2025-02-10 |
| Lineal = física, V o F | 4 | 2022-09, 2023-03-07, 2024-07-30 |
| Segmento de código de 4096 bytes (P, G, límite, último byte) | 3 | sin-fecha, sin-fecha-2, 2025-02-18 |
| Flags dados → signo de los operandos o `A > B` | 4 | 2024-07-23, 2024-07-30, 2025-02-10, 2025-07-29 |
| Imagen virtual de 3 segmentos: ¿cuántas páginas? | 3 | 2025-02-18, 2025-12-02, 2025-12-16 |

## 3. Contraste con tus apuntes

### 3.1 Brechas críticas 🔴

`final/apuntes/md/` está vacía: **todos** los temas 🟠 son brecha. No conviene cerrarla con apuntes del libro (no hay tiempo): se cierra con **una guía corta por bloque**, hecha de recetas por familia de pregunta y resuelta contra el material de cátedra de la tabla "Fuentes del aula por tema" de `MATERIA.md`.

| Guía | Cubre | Fuente de cátedra | Preguntas por final |
|---|---|---|---|
| G1 Memoria I: dimensionamiento y caché | `#DimMemoria` `#Cache` | Quiroga C9, guía de caché | 3 |
| G2 Memoria II: segmentación y paginación | `#Segmentacion` `#Paginacion` `#ModosProcesador` | Quiroga C9, Angulo 8 y 9, guías de segmentación y paginación | 2 a 3 |
| G3 CPU y assembler | `#Assembler` `#Rotaciones` `#Registros` `#Pila` `#SaltosIP` `#DirFisicaModoReal` `#ModoDireccionamiento` `#CodigoMaquina` | Resumen de instrucciones de la cátedra, Angulo 7 y 17 | 4 a 5 |
| G4 Números | `#IEEE754` `#SumaFlags` `#ComplementoA2` `#Conversiones` `#Endian` `#TiposDeDato` `#Codigos` | PPT de sistemas numéricos, Quiroga C2 a C4 | 3 a 4 |
| G5 Interrupciones y excepciones | `#Interrupciones` `#Excepciones` | Angulo 14, Quiroga | 2 |
| G6 Lógica digital, reloj y sueltos | `#LogicaDigital` `#Reloj` `#Pipeline` `#Paralelismo` `#ES` `#UC` | Quiroga C5 y C6, "palabras clave" de U11 y U12 | 1 a 2 |

### 3.2 Sobrecarga innecesaria 🟡

No hay apuntes, así que no hay sobrecarga. Lo que **no** hay que estudiar del programa: simplificación con álgebra de Boole y mapas de Karnaugh, diseño de circuitos secuenciales, y las unidades 1, 11 y 12 más allá de las definiciones (9 preguntas en 24 finales).

### 3.3 Mapa tema → apunte → frecuencia → qué hacer

| Tema | Apunte | Frecuencia | Qué hacer |
|---|---|---|---|
| Caché, dimensionamiento | (sin apunte) → G1 | 71–79 % | Dominar: son cuentas con potencias de 2 |
| Segmentación, paginación | (sin apunte) → G2 | 71–83 % | Dominar: esquema de traducción y las 6 familias |
| Assembler, registros, rotaciones, pila, dirección física | (sin apunte) → G3 | 42–63 % | Dominar: trazar a mano 10 códigos de finales |
| IEEE 754, flags, complemento a 2 | (sin apunte) → G4 | 63–71 % | Dominar |
| Bases, endian, tipos de dato | (sin apunte) → G4 | 33–38 % | Saber la receta y un ejemplo |
| Interrupciones, excepciones | (sin apunte) → G5 | 50–71 % | Memorizar la tabla de definiciones |
| Lógica digital, reloj | (sin apunte) → G6 | 33–50 % | Saber definiciones y la cuenta del reloj |
| Pipeline, paralelismo, E/S, UC | (sin apunte) → G6 | 8–17 % | Mínimo: una página de definiciones |

## 4. Plan de días (inicial)

Este es el plan inicial; el plan vivo lo calcula `/plan` en `plan.md` cuando se decida si ADC arranca antes o después del 16. Supuesto: arranca el jueves 17, 4 h los días de semana y 8 h sábado y domingo.

| Día | Horas | Foco | Entregable del día |
|---|---|---|---|
| Jue 2026-12-17 | 4 | G4 Números | Recetas de IEEE 754, complemento a 2 y suma con flags; preguntas de números de 2022-09, 2023-03-07 y 2023-07 |
| Vie 2026-12-18 | 4 | G3 CPU y assembler (1) | Registros, MOV/ADD/SUB/CMP, saltos y rotaciones; trazas de 2021-12-09 P19, 2023-03-07 P16, 2023-07 completo |
| Sáb 2026-12-19 | 8 | G3 (2) + G1 Memoria I | Pila, dirección física, modos de direccionamiento (2022-09 P9–P10, sin-fecha-2 B2, 2024-12-03 P1–P9); dimensionamiento y caché (2022-05, 2022-09 P12 y P16, 2025-02-18 P1, 2026-02-24 P2–P3) |
| Dom 2026-12-20 | 8 | G2 Memoria II + G5 + **primer final con reloj** | Segmentación y paginación (sin-fecha, sin-fecha-2, 2023-03-07 P2 y P9, 2024-07-23 P5); tabla de interrupciones; final 2024-07-23 completo con reloj. **Punto de control: 9 o más** |
| Lun 2026-12-21 | 4 | G6 + segundo final con reloj | Definiciones de lógica digital y reloj; final 2024-07-30 a ciegas |
| Mar 2026-12-22 | 3 (de día) | Repaso | Final 2025-07-29 a ciegas con su corrección, machete, errores del registro. A las 19:00, el final |

## 5. Banco de "problemas tipo"

- **Caché:** 2022-05 B7–B9, 2022-09 P12, 2023-03-07 P10 y P13, 2024-02-27 P3, 2025-02-11 P1–P3, 2025-02-18 P1, 2025-12-02 P6–P8, 2026-02-24 P2–P3.
- **Dimensionamiento:** 2022-05 A2 y C5, 2022-09 P16, 2023-03-07 P3, 2023-07 P14, 2025-02-10 P10 y P13, 2025-02-11 P11–P12, sin-fecha B1, sin-fecha-2 B1, sin-fecha-3 P7.
- **Segmentación:** sin-fecha B2, sin-fecha-2 B3, 2022-09 P8, 2023-03-07 P2, 2025-02-18 P5 y P12, sin-fecha-3 P5, 2024-12-10 A7.
- **Paginación:** 2021-12-09 P4, P8 y P10, 2022-09 P14, 2023-03-07 P9, 2023-12-19 P2, 2024-12-10 A6 y A8, 2025-02-18 P11, 2025-12-16 P3, 2026-02-24 P11, sin-fecha-3 P9.
- **Assembler y flags:** 2021-12-09 P16–P20, 2022-05 B1–B3, 2023-03-07 P16, 2023-07 P1, P7 y P9, 2023-12-19 P3 y P8, 2024-12-03 P2–P8, 2024-12-10 A5 y B1, 2025-02-11 P7, 2026-02-24 P13–P15.
- **Rotaciones:** 2021-12-09 P17, 2022-05 C3, 2023-07 P3, 2023-12-19 P6, 2024-12-03 P1, 2025-02-10 P9.
- **Dirección física, pila, IP:** 2022-09 P9–P10, 2023-03-07 P14, 2023-07 P6, P8 y P12, 2024-12-10 B3, sin-fecha B3, sin-fecha-2 B2, sin-fecha-3 P4 y P15.
- **IEEE 754:** 2021-12-09 P9, 2022-09 P2, 2023-03-07 P6, 2023-07 P5 y P13, 2023-12-19 P4, 2024-02-27 P7, 2024-12-10 B2, 2025-02-18 P3, 2026-02-24 P6 y P8.
- **Suma, flags y complemento a 2:** 2022-09 P1, P3 y P4, 2023-03-07 P1 y P7, 2023-07 P11 y P15, 2023-12-19 P5 y P9, 2024-02-27 P9, 2025-02-10 P1, 2025-12-16 P2, 2026-02-24 P1.
- **Bases y endian:** 2021-12-09 P5, 2022-05 A4 y B4, 2024-12-03 P12 y P16, 2024-12-10 A2, 2025-02-11 P8, 2025-02-18 P6, 2026-02-24 P9–P10.
- **Interrupciones y excepciones:** 2021-12-09 P2 y P13, 2022-09 P7, 2023-03-07 P11 y P15, 2023-12-19 P1, P12 y P13, 2025-02-10 P2, P4 y P16, 2025-02-11 P6 y P9, 2025-02-18 P7 y P10, sin-fecha A8, sin-fecha-2 A8–A9, sin-fecha-3 P10.
- **Lógica digital y reloj:** 2022-09 P15, 2023-12-19 P10 y P14, 2024-12-03 P14, 2024-12-10 A9, 2025-02-18 P4, 2025-12-16 completo, 2026-02-24 P12, sin-fecha-3 P1 y P13.

**Finales reservados "a ciegas" (dejalos sin mirar; `/simulacro` no debe quemarlos):**

- **2024-07-30** — foto completa de 16 preguntas, mezcla todos los bloques.
- **2025-07-29** — el más reciente con foto completa y con una resolución corregida por el docente.
- Para el punto de control del domingo 20: **2024-07-23** (foto completa).

## 6. Checklist teórico

No hay demostraciones. Lo "teórico" son definiciones de una línea que hay que poder **escribir**, no solo reconocer (todas sin apunte todavía; van en G1 a G6):

- [ ] Los tres modos de caché (directa o asociativa de una vía, asociativa por conjuntos, totalmente asociativa) y qué identifica la etiqueta en cada uno.
- [ ] Políticas de escritura (inmediata o *write through*, diferida) y por qué la directa no tiene política de sustitución.
- [ ] Principio de localidad. Qué es la TLB y qué guarda.
- [ ] Qué contienen los registros de segmento en modo real y en modo protegido; campos del selector (índice, TI, RPL).
- [ ] Campos del descriptor de segmento: base (32), límite (20), atributos; bits P y G.
- [ ] Cuándo la dirección lineal coincide con la física. Qué componen la MMU.
- [ ] Directorio de páginas, tabla de páginas, desplazamiento (10/10/12); bit P de la página; registro CR3.
- [ ] Tamaño máximo de un segmento en modo real (64 KB) y por qué.
- [ ] Registros de propósito general y sus nombres parciales (ECX, CX, CH, CL), IP/EIP, SP/BP/SS, SI/DI, FS/GS, registros de control.
- [ ] Modos de direccionamiento: inmediato, de registro, directo, indirecto, base + índice × escala.
- [ ] Qué flags modifica cada instrucción: CMP contra SUB, instrucciones que consultan y que modifican banderas.
- [ ] Carry para overflow sin signo, V para overflow con signo.
- [ ] Interrupción externa enmascarable (INTR, IF, INTA, PIC/APIC), NMI, interrupción de software (`INT n`), excepción.
- [ ] Tipos de excepción: falta (se corrige y se reintenta la instrucción), trampa, aborto. Vectores 0, 2 y 14. Cantidad de vectores (256).
- [ ] Qué se guarda en la pila al atender una interrupción y qué hace IRET.
- [ ] Campos de IEEE 754 simple (1/8/23) y doble (1/11/52); cero, infinito, rangos de overflow y underflow.
- [ ] Rangos de complemento a 1 y a 2 con n bits; doble representación del cero en complemento a 1.
- [ ] Tipos de dato de Intel: byte, word, doubleword, quadword.
- [ ] Multiplexor, demultiplexor, decodificador, half adder y full adder, flip-flop D, JK y T.
- [ ] Pipeline y sus obstáculos (dependencias de datos, saltos, recursos); SIMD; ejecución especulativa.

## Anexo A — Equivalencias entre exámenes

- `2024-12-03_Final.jpg` y `2024-12-03_Final.png` son el mismo final (cuenta una vez).
- `sin-fecha` y `sin-fecha-2` son temas distintos del mismo formato (cuentan como dos).
- `2024-07-16` es un relato de una sola línea con los temas del final: cuenta para frecuencias, no tiene preguntas practicables.
- N = 24.

---

*Generado el 2026-12-10. Fuentes: `examenes/INDICE.md` (24 finales, 318 ítems); `apuntes/md/` vacía.*
