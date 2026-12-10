# Arquitectura de Computadores (ADC)

- **Slug:** `arquitectura-de-computadores`
- **Estado:** final-pendiente
- **Año/cuatrimestre:** regularizada en 2020 · final el 2026-12-22 (ver `final/viabilidad.md`)
- **Carrera/facultad:** Ingeniería en Sistemas de Información · UTN FRBA (nivel 1, anual; en `carrera/` es `AdC`)

## Evaluaciones

| Evaluación | Carpeta | Fecha | Estado |
|---|---|---|---|
| **Final** | `final/` | **2026-12-22**, 19:00 _(si el punto de control del 20/12 da mal, pasa al turno de febrero-marzo de 2027)_ | **próximo** |

Intentos de final usados: 0 de 4. La regularidad no vence. ADC aprobada es correlativa para
cursar Comunicación de Datos (planificada para el 1C de 2027).

## Estructura del examen

- **Final:** escrito presencial, una hoja con **16 preguntas cortas** (respuesta breve, cuenta
  corta, V/F con justificación; algunas con opciones), 1 punto cada una y sin puntaje parcial.
  **Se aprueba con 9 de 16** (grillas de 2023-03-07, 2024-07-30, 2024-12-03 y 2025-07-29:
  9→6, 12→7, 13→8, 15→9, 16→10); en 2022 hacían falta 10. Variante con apartados (2024-12-10 y
  dos finales sin fecha): A "responder de manera concisa" (9 preguntas) y B "resolver"
  (3 bloques), con mínimo de 5 puntos en cada apartado y 10 de 17 en total. En 2021 (virtual)
  fue un cuestionario de 20 preguntas de opción múltiple en 40 minutos. Duración actual:
  _(completar)_. Detalle en `final/examenes/INDICE.md`.

## Temario por evaluación

- **Final:** entra el programa completo (12 unidades, programa analítico Plan 2023):
  U1 evolución del procesamiento de datos · U2 sistemas numéricos · U3 representación de datos
  (ASCII/Unicode, BCD, complemento a 2, punto flotante IEEE 754, paridad) · U4 aritmética
  (suma/resta, banderas, overflow, rangos) · U5 álgebra de Boole y compuertas · U6 lógica digital
  (combinacionales y secuenciales) · U7 modelo de ejecución (ciclo de instrucción,
  microoperaciones) · U8 microprocesadores (registros, modos, interrupciones, pila) ·
  U9 instrucciones y modos de direccionamiento (assembler x86) · U10 memorias (clasificación,
  caché, segmentación, paginación, big/little endian) · U11 entrada/salida · U12 paralelismo.
  Reparto real en 24 finales: memoria 30 %, CPU y assembler 27 %, números 21 %, interrupciones
  y excepciones 11 %, lógica digital y reloj 7 %, resto 3 % (ver `final/estrategia.md`).

## Fuentes

- **Videos:** no hay cursada grabada oficial. En el aula hay videos sueltos en Drive (historia,
  una clase de sistemas numéricos, una clase de 2 h 23 min de la U9, threads) y links de YouTube
  por unidad. Fuera del aula hay finales resueltos en video por un ayudante de la cátedra
  (YouTube, 2021–2022). Nada bajado todavía.
- **Documentos:** aula virtual "Arquitectura de Computadores - General" (curso 27718 del MCP
  `utn`), pensada por la cátedra como soporte para rendir el final: capítulos del libro de
  Quiroga (C1–C7, C9, C12–C14) en PDF, capítulos del libro de Angulo (7, 8, 9, 14, 17) en
  `.doc`, guías de estudio de segmentación y paginación, resumen de instrucciones, ejercicios
  resueltos de MUX/DEMUX y decodificadores, PPT por unidad y "palabras clave" por unidad.
  Nada bajado todavía.
- **Exámenes reales:** 24 finales (diciembre de 2021 a febrero de 2026) en `final/examenes/`,
  indexados el 2026-12-10: 32 archivos aportados por el usuario más 3 textos de chats. El aula
  no tiene finales. Las fuentes públicas de la tabla de abajo quedan como reserva (finales de
  2019 y anteriores): no hizo falta bajarlas.
- **Playlist de YouTube aportada por el usuario** ("Arquitectura de Computadores", lista
  `PLpsiJqOBGtd17rYGwWTmpm7UW84mpj04V`): sin revisar video por video; se usa solo si una guía
  queda floja en algún tema.

### Relevamiento de finales públicos (2026-12-10) — reserva, nada bajado

| Fuente | Qué trae | Formato | Observación |
|---|---|---|---|
| Repo público de GitHub `chelyx/finales-adc` (`finales.json`) | 5 finales: 4 de 2019 y 1 de febrero de 2022 (81 preguntas con respuesta) | Texto (JSON) | Lo más barato de indexar. Respuestas hechas por alumnos, alguna dudosa |
| UTNianos: final del 2025-02-18 | 12 de 16 preguntas reconstruidas de memoria | Texto en el hilo | El más reciente que apareció |
| UTNianos: final de julio de 2023 | 15 de 16 preguntas + respuestas del alumno (se sacó 8) | Texto en el hilo | |
| UTNianos: final del 2022-05-26 | Foto del examen corregido | Imagen | |
| UTNianos: finales de 2021–2022 (junio 2021, agosto 2021, diciembre 2021 ×2, febrero 2022) | Fotos/docx + resolución en video por un ayudante | Imagen, docx, YouTube | Época virtual (multiple choice) |
| UTNianos: "La gloria" de Arquitectura (2014, actualizada a 2017 y a 2021) | ~30 finales 2013–2017 resueltos + planilla 2021 | Drive, xls | Material viejo y sin verificar; el propio foro avisa que 1 de cada 10 respuestas es dudosa |
| UTNianos: finales sueltos 2015–2018 (unos 15 hilos) | Fotos y transcripciones | Imagen/texto | Formato viejo (teórico + práctico) |
| UTNianos: temario del final escrito por un ayudante de la cátedra (2021) | Lista de temas que entran y en qué libro está cada uno | Texto en el hilo | Sirve para cruzar con las frecuencias |

### Fuentes del aula por tema

**Propuesta del 2026-12-10, pendiente del visto bueno. Nada bajado.** El criterio: para cada
tema, el material más corto que alcance para contestar preguntas de final; los libros
completos quedan de consulta.

| Tema | Carpeta en `fuentes/` | Material de clase | Teórico / libro | Práctica resuelta | Videos → transcript |
|---|---|---|---|---|---|
| Sistemas numéricos (U2) | `clases/u02-sistemas-numericos/` | PPT "SNNP" clases 1 y 2 | Quiroga C2 (consulta) | — | _(descartado: clase grabada 2021)_ |
| Representación y aritmética (U3–U4) | `clases/u03-u04-representacion/` | "Tipos de datos fundamentales", "Little endian vs Big endian" | Quiroga C3 y C4 (consulta) | Script U3-U4 | Ejercicio de punto flotante resuelto (Drive, si baja) |
| Boole y lógica digital (U5–U6) | `clases/u05-u06-logica/` | PPT combinacionales y secuenciales | Quiroga C5 y C6 (consulta) | "Preguntas de circuitos lógicos", MUX/DEMUX y decodificadores resueltos, "Desplazamiento y rotación de bits" | _(descartado)_ |
| Modelo de ejecución y memorias (U7, U10 parte 1) | `clases/u07-modelo-ejecucion/` | PPT "Memoria" | Quiroga C7 modificado | "Memoria y clasificación de memorias" | _(descartado)_ |
| Microprocesadores e interrupciones (U8) | `clases/u08-microprocesadores/` | — | Angulo cap. 7 y cap. 14 | — | — |
| Assembler x86 (U9) | `clases/u09-instrucciones/` | "Resumen de las instrucciones que debo conocer" | Angulo cap. 17 (consulta) | Guía cap. 7 y 17 | Clase U9 de 2 h 23 min (Drive, si baja) |
| Caché, segmentación y paginación (U10) | `clases/u10-memorias/` | — | Quiroga C9 (caché); Angulo cap. 8 y 9 | Guías de estudio de segmentación y de paginación | — |
| Entrada/salida (U11) | `clases/u11-entrada-salida/` | PPT E/S 2024 | Quiroga C12–C13 (consulta) | TP U11 | — |
| Paralelismo (U12) | `clases/u12-paralelismo/` | PPT U12.1 a U12.4 (2026) | Quiroga C14 (consulta) | Autoevaluación C14 | _(descartado: video threads)_ |
| Introducción (U1) | — | _(descartado salvo que aparezca en los finales)_ | Quiroga C1 | TP0 | — |

No accesibles sin sesión: el **programa analítico** (OneDrive) y el **reglamento de
evaluaciones** (Google Docs) del aula piden login. El programa se leyó de la versión pública
de la facultad (Plan 2023); el reglamento hay que abrirlo desde el navegador con la cuenta
institucional.

## Leyenda de tags (para `examenes/INDICE.md`)

`#Conversiones` `#ComplementoA2` `#SumaFlags` `#IEEE754` `#Endian` `#Codigos` `#TiposDeDato` `#Unidades` `#Reloj` `#LogicaDigital` `#Registros` `#Assembler` `#Rotaciones` `#SaltosIP` `#Pila` `#ModoDireccionamiento` `#DirFisicaModoReal` `#CodigoMaquina` `#Interrupciones` `#Excepciones` `#DimMemoria` `#Cache` `#Segmentacion` `#Paginacion` `#ModosProcesador` `#Pipeline` `#Paralelismo` `#UC` `#ES`

- Números: `#Conversiones` (cambios de base), `#ComplementoA2` (enteros signados y rangos), `#SumaFlags` (suma/resta y banderas), `#IEEE754`, `#Endian`, `#Codigos` (ASCII, Unicode, BCD), `#TiposDeDato` (byte, word… y qué formato conviene), `#Unidades`.
- CPU y assembler: `#Registros`, `#Assembler` (trazas e instrucciones), `#Rotaciones` (ROL, ROR, RCL, RCR, SHL, SHR, SAR), `#SaltosIP` (saltos y valor de IP), `#Pila`, `#ModoDireccionamiento`, `#DirFisicaModoReal` (segmento × 10h + desplazamiento), `#CodigoMaquina` (tamaño y bytes de una instrucción), `#UC`.
- Memoria: `#DimMemoria` (capacidad, rango de direcciones, chips), `#Cache`, `#Segmentacion` (selector, descriptor, GDT/LDT), `#Paginacion` (frames, dirección lineal, TLB), `#ModosProcesador` (real y protegido).
- Resto: `#Interrupciones`, `#Excepciones`, `#LogicaDigital`, `#Reloj`, `#Pipeline`, `#Paralelismo`, `#ES`.

## Estado del material

| Evaluación | Apuntes | INDICE | Estrategia | Poda | Plan | Registro | Flashcards | Machete | Simulacros |
|---|---|---|---|---|---|---|---|---|---|
| Final | — (se arman guías G1–G6 con el visto bueno a las fuentes) | ✅ 24 finales, 318 ítems | ✅ 2026-12-10 | — | pendiente (falta decidir si arranca antes o después del 16) | ✅ vacío | — | — | — |
