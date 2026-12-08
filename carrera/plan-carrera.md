# Plan de carrera — Ingeniería en Sistemas de Información

> Plan K08 (Sistemas) · Generado el **2026-12-07** · Motor `tools/planificador` v2.0.
> Documento REGENERABLE: se rehace con `/carrera` (no editar a mano).

## ⚠️ Datos: cosas a revisar

- 🟠 CdD: figura como aprobada pero falta regularizar Sim; falta aprobar BD (equivalencia, excepción o dato viejo: revisá)
- 🟠 electivas: las horas de electivas mezclan escalas (40.0, 3.0): parecen totales vs. semanales. Unificá el criterio o el acumulado no significa nada

## Hoy

- **Cursando:** AN
- **Con final pendiente (regularizadas):** AM2, AdC, BD, F2, SSOO, SySL
- **Se podría anotar ya (cumple correlativas):** —

## Regularidades e intentos de final

La regularidad **no vence** en este reglamento. Lo que sí corre: cada final desaprobado suma un intento y al 4º hay que **recursar**; y cuanto más vieja la cursada, más olvidado el contenido.

| Materia | Cursada en | Hace | Intentos de final | Situación |
|---|---|---|---|---|
| AdC | 2020 | ~6 años | 0 de 4 | 🟠 contenido de hace 6 años: refrescar antes de rendir |
| AM2 | 2026 | ~0 años | 1 de 4 | 🟢 |
| SySL | 2021 | ~5 años | 0 de 4 | 🟠 contenido de hace 5 años: refrescar antes de rendir |
| F2 | 2025 | ~1 años | 0 de 4 | 🟢 |
| SSOO | 2022 | ~4 años | 0 de 4 | 🟠 contenido de hace 4 años: refrescar antes de rendir |
| BD | 2023 | ~3 años | 0 de 4 | 🟢 |

## Plan de finales

| Ventana | Fecha | Materia | Prepará desde | Carga | Score | Origen |
|---|---|---|---|---|---|---|
| dic-16 2026 | **2026-12-16** | AM2 — Análisis Matemático II | 2026-11-29 | 40 h (~17 días) | 68.6 | declarado |
| dic-22 2026 | **2026-12-22** | AN — Análisis Numérico | 2026-12-08 | 35 h (~14 días) | 68.1 | declarado |

- Sin ventana asignada todavía: AdC, BD, F2, SSOO, SySL (cargá más ventanas en `calendario.json` o entran en la proyección).

### Conflictos detectados

- 🟠 **finales-pegados** (AM2 + AN): AM2 (2026-12-16) y AN (2026-12-22) quedan a 6 días: menos que el mínimo de 7.
  - Sugerencia: mové AN a otro llamado o a la ventana siguiente.
- 🟠 **preparacion-solapada** (AM2 + AN): la preparación de AM2 y la de AN se pisan 9 días: necesitarías ~6 h/día en ese tramo.
  - Sugerencia: empezá AM2 antes o corré AN de ventana.
- 🔴 **choque-con-parcial** (AM2 + AN): preparar AM2 (desde 2026-11-29) cae encima del AN P1 del 2026-12-15: 7 días compartidos.
  - Sugerencia: adelantá el arranque de AM2 o rendilo en el llamado siguiente.
- 🔴 **choque-con-parcial** (AN + AN): preparar AN (desde 2026-12-08) cae encima del AN P1 del 2026-12-15: 7 días compartidos.
  - Sugerencia: adelantá el arranque de AN o rendilo en el llamado siguiente.
- 🟠 **arranque-tardio** (AM2): AM2 necesita ~17 días de preparación y quedan 9 hasta el 2026-12-16.
  - Sugerencia: subí a ~4.4 h/día o pasalo de ventana.

## Qué preparar primero (ranking explicado)

| # | Materia | Score | Urgencia | Impacto | Proximidad | Esfuerzo |
|---|---|---|---|---|---|---|
| 1 | **AM2** | **68.6** | 8.3 | 30.9 | 24.4 | 5 |
| 2 | **AN** | **62** | 5 | 26.8 | 24 | 6.2 |
| 3 | **SySL** | **60.8** | 20.8 | 35 | 0 | 5 |
| 4 | **AdC** | **55.6** | 25 | 26.8 | 0 | 3.8 |
| 5 | **SSOO** | **34.1** | 16.7 | 12.4 | 0 | 5 |
| 6 | **BD** | **29** | 12.5 | 10.3 | 0 | 6.2 |
| 7 | **F2** | **15.4** | 4.2 | 6.2 | 0 | 5 |

<details><summary>Desglose completo de cada score</summary>

**AM2** → 68.6/100

- urgencia (peso 0.25): sin intentos usados (4 disponibles) → aporta 8.3
- impacto (peso 0.35): 1 inmediatas, 3 directas, 6 aguas abajo → Sim → aporta 30.9
- proximidad (peso 0.25): final el 2026-12-16 (en 9 días) → aporta 24.4
- esfuerzo (peso 0.15): 40 h estimadas (default por nivel 2 (config.json)) → aporta 5

**AN** → 62/100

- urgencia (peso 0.25): cursando: sin apuro propio todavía → aporta 5
- impacto (peso 0.35): 1 inmediatas, 3 directas, 4 aguas abajo → IO → aporta 26.8
- proximidad (peso 0.25): final el 2026-12-22 (en 15 días) → aporta 24
- esfuerzo (peso 0.15): 35 h estimadas (default por nivel 3 (config.json)) → aporta 6.2

**SySL** → 60.8/100

- urgencia (peso 0.25): regularizada hace ~5 años (2021): contenido a refrescar → aporta 20.8
- impacto (peso 0.35): 2 inmediatas, 3 directas, 5 aguas abajo → IyCS, SI → aporta 35
- proximidad (peso 0.25): sin ventana asignada → aporta 0
- esfuerzo (peso 0.15): 40 h estimadas (default por nivel 2 (config.json)) → aporta 5

**AdC** → 55.6/100

- urgencia (peso 0.25): regularizada hace ~6 años (2020): contenido a refrescar → aporta 25
- impacto (peso 0.35): 1 inmediatas, 2 directas, 6 aguas abajo → CD → aporta 26.8
- proximidad (peso 0.25): sin ventana asignada → aporta 0
- esfuerzo (peso 0.15): 45 h estimadas (default por nivel 1 (config.json)) → aporta 3.8

**SSOO** → 34.1/100

- urgencia (peso 0.25): regularizada hace ~4 años (2022): contenido a refrescar → aporta 16.7
- impacto (peso 0.35): 0 inmediatas, 1 directas, 4 aguas abajo → aporta 12.4
- proximidad (peso 0.25): sin ventana asignada → aporta 0
- esfuerzo (peso 0.15): 40 h estimadas (default por nivel 2 (config.json)) → aporta 5

**BD** → 29/100

- urgencia (peso 0.25): regularizada hace ~3 años (2023): contenido a refrescar → aporta 12.5
- impacto (peso 0.35): 0 inmediatas, 1 directas, 3 aguas abajo → aporta 10.3
- proximidad (peso 0.25): sin ventana asignada → aporta 0
- esfuerzo (peso 0.15): 35 h estimadas (default por nivel 3 (config.json)) → aporta 6.2

**F2** → 15.4/100

- urgencia (peso 0.25): regularizada hace ~1 años (2025): contenido a refrescar → aporta 4.2
- impacto (peso 0.35): 0 inmediatas, 1 directas, 1 aguas abajo → aporta 6.2
- proximidad (peso 0.25): sin ventana asignada → aporta 0
- esfuerzo (peso 0.15): 40 h estimadas (default por nivel 2 (config.json)) → aporta 5

</details>

## Proyección de cursada (cuatrimestre por cuatrimestre)

**Fecha estimada de graduación: 2028-12-22** (5 cuatrimestres, máx. 4 materias c/u).

Piso teórico por correlativas: **3 cuatrimestres** (cadena crítica: CD → RD → PFinal).

| Cuatrimestre | Cursa | Cierra cursada | Finales |
|---|---|---|---|
| **2C 2026 *(en curso)*** | AN | AN | AM2 (2026-12-16)<br>AN (2026-12-22)<br>📌 AdC (2027-02-10, est.)<br>📌 SySL (2027-02-22, est.) |
| **1C 2027** | 📌 CD, 📌 IO, 📌 IyCS | CD, IO, IyCS | 📌 BD (2027-05-19, est.)<br>📌 F2 (2027-07-13, est.)<br>📌 SSOO (2027-07-27, est.) |
| **2C 2027** | 📌 RD, 📌 SI, 📌 Sim, 📌 TpA | RD, SI, Sim, TpA | — |
| **1C 2028** | 📌 IA, 📌 PFinal, 📌 SSI | IA, SSI | — |
| **2C 2028** | PFinal, 📌 PPS, 📌 SG | PFinal, PPS, SG | — |

La columna **Finales** lista solo los que adeudás hoy (materias ya cursadas o en curso). Hay **12 finales de materias todavía sin cursar** que no se muestran: el plan los sigue contando para la fecha de graduación (para verlos, `vista.finales_de_materias_sin_cursar: true` en `config.json`).

Supuestos de la simulación: máximo 4 materias por cuatrimestre; se aprueba la cursada de todo lo que se cursa; se aprueba cada final en el primer intento; no hay inscripción a materias nuevas en un cuatrimestre ya empezado; las anuales arrancan en 1C; se respetan 12 cursada(s) y 5 final(es) fijados en el tablero.

### Escenarios (¿y si curso más/menos por cuatrimestre?)

| Materias/cuatrimestre | Graduación | Cuatrimestres |
|---|---|---|
| 3 | 2028-12-22 | 5 |
| 4 | 2028-12-22 | 5 |
| 5 | 2028-12-22 | 5 |

## Objetivos declarados

- ❌ **am2-septiembre** (inalcanzable): la ventana 'sep 2026' ya pasó o es hoy.
- ❌ **f2-octubre** (inalcanzable): la ventana 'oct 2026 (esp.)' ya pasó o es hoy.
- ❌ **adc-diciembre** (inalcanzable): la ventana 'dic' no está en calendario.json.
  - → cargala en finalExamWindows con sus fechas reales.
- 🟡 **recibirme-2028** (ajustado): la proyección con 4 materias/cuatrimestre termina el 2028-12-22 (9 días antes del límite).
  - → no hay margen para recursar ni desaprobar finales.
- ✅ **cursar-ia-1c2028** (alcanzable): la proyección ya la ubica en 1C 2028 (pedido: 1C 2028).

## Electivas

Acumuladas: **46 h** aprobadas — ELEC_QA, ELEC_UX, ELEC_TH.

| Nivel | Requeridas | Acumuladas | Falta |
|---|---|---|---|
| 3 | 6 h | 46 h | ✅ |
| 4 | 12 h | 46 h | ✅ |
| 5 | 24 h | 46 h | ✅ |

⚠️ las horas cargadas mezclan escalas (ELEC_QA=40, ELEC_UX=3, ELEC_TH=3): parecen horas totales vs. horas semanales. Unificá el criterio en estado.json antes de confiar en el acumulado.

## Siguiente paso en el sistema de estudio

- **AM2** vive en `materias/analisis-matematico-2/`: usá `/estrategia` y `/plan` ahí para bajar este objetivo (final el 2026-12-16, arrancar el 2026-11-29) a un plan de días concreto.
- Sin carpeta de materia todavía: AN → `/nueva-materia` cuando arranque la preparación.

## Ajustar el plan a mano

Abrí **`carrera/exports/tablero.html`**: arrastrás cursadas a cuatrimestres y finales a mesas, marcás promociones ✨ y anotás intentos, con validación en vivo. Al exportar te da `plan-manual.json`; guardalo en `carrera/datos/` y volvé a correr `/carrera` para que este plan respete lo que fijaste.

---

*Generado el 2026-12-07 desde `carrera/datos/` (estado.json, correlativas.json, calendario.json, config.json, objetivos.json, plan-manual.json (pins del tablero)). Regenerar con `/carrera`.*
