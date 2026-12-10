# Arquitectura de Computadores (ADC)

- **Slug:** `arquitectura-de-computadores`
- **Estado:** final-pendiente
- **Año/cuatrimestre:** regularizada en 2020 · final en el turno de diciembre de 2026 (a confirmar, ver `final/viabilidad.md`)
- **Carrera/facultad:** Ingeniería en Sistemas de Información · UTN FRBA (nivel 1, anual; en `carrera/` es `AdC`)

## Evaluaciones

| Evaluación | Carpeta | Fecha | Estado |
|---|---|---|---|
| **Final** | `final/` | **2026-12-22** _(candidata: se decide con `final/viabilidad.md`; si no, turno de febrero-marzo de 2027, fecha a definir)_ | **próximo** |

Intentos de final usados: 0 de 4. La regularidad no vence. ADC aprobada es correlativa para
cursar Comunicación de Datos (planificada para el 1C de 2027).

## Estructura del examen

- **Final:** _(completar cuando se indexen los exámenes de `final/examenes/`)_.
  Dato preliminar, **sin verificar con exámenes indexados** (sale de relatos de alumnos en el
  foro UTNianos, mesas de julio de 2023 y febrero de 2025): escrito presencial de unas
  **16 preguntas cortas** (respuesta breve, cuenta corta o justificar V/F; algunas con opciones),
  **se aprueba con 10 bien** (un 6). No dejan sacarle foto al examen, así que los finales
  recientes circulan reconstruidos de memoria. En 2020–2021 (virtual) fue un multiple choice de
  20 preguntas en 40 minutos, con 12 para aprobar. Duración actual: _(completar)_.

## Temario por evaluación

- **Final:** entra el programa completo (12 unidades, programa analítico Plan 2023):
  U1 evolución del procesamiento de datos · U2 sistemas numéricos · U3 representación de datos
  (ASCII/Unicode, BCD, complemento a 2, punto flotante IEEE 754, paridad) · U4 aritmética
  (suma/resta, banderas, overflow, rangos) · U5 álgebra de Boole y compuertas · U6 lógica digital
  (combinacionales y secuenciales) · U7 modelo de ejecución (ciclo de instrucción,
  microoperaciones) · U8 microprocesadores (registros, modos, interrupciones, pila) ·
  U9 instrucciones y modos de direccionamiento (assembler x86) · U10 memorias (clasificación,
  caché, segmentación, paginación, big/little endian) · U11 entrada/salida · U12 paralelismo.
  _(Refinar con las frecuencias reales cuando haya `INDICE.md`.)_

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
- **Exámenes reales:** ninguno en el repo todavía. **El aula no tiene finales.** Relevamiento
  de fuentes públicas en la sección de abajo; falta el visto bueno para bajarlas.

### Relevamiento de finales (2026-12-10) — pendiente de visto bueno, nada bajado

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

_(la completa `/indexar-examenes` al indexar los primeros exámenes)_

## Estado del material

| Evaluación | Apuntes | INDICE | Estrategia | Poda | Plan | Registro | Flashcards | Machete | Simulacros |
|---|---|---|---|---|---|---|---|---|---|
| Final | — | pendiente (faltan los finales) | — | — | — | ✅ vacío | — | — | — |
