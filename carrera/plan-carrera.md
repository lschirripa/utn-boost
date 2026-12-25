# Plan de carrera — Ingeniería en Sistemas de Información

> Plan K23 (Sistemas, Plan 2023) · Generado el **2026-12-25** · Motor `tools/planificador` v2.0.
> Documento REGENERABLE: se rehace con `/carrera` (no editar a mano).

## Hoy

- **Cursando:** AN
- **Con final pendiente (regularizadas):** BD, F2, SSOO, SySL
- **Se podría anotar ya (cumple correlativas):** CD, Sim

## Regularidades e intentos de final

La regularidad **no vence** en este reglamento. Lo que sí corre: cada final desaprobado suma un intento y al 4º hay que **recursar**; y cuanto más vieja la cursada, más olvidado el contenido.

| Materia | Cursada en | Hace | Intentos de final | Situación |
|---|---|---|---|---|
| SySL | 2021 | ~5 años | 0 de 4 | 🟠 contenido de hace 5 años: refrescar antes de rendir |
| F2 | 2025 | ~1 años | 2 de 4 | 🟠 2 de 4 intentos usados: quedan 2 |
| SSOO | 2022 | ~4 años | 0 de 4 | 🟠 contenido de hace 4 años: refrescar antes de rendir |
| BD | 2023 | ~3 años | 0 de 4 | 🟢 |

✨ **Promociones asumidas (sin final):** PPS — si alguna promoción se cae, sacale la marca y recalculá.

## Plan de finales

| Ventana | Fecha | Materia | Prepará desde | Carga | Score | Origen |
|---|---|---|---|---|---|---|
| feb-mar 2027 | **2027-02-10** | AN — Análisis Numérico | 2027-01-27 | 35 h (~14 días) | 55.4 | 📌 fijado |
| feb-mar 2027 | **2027-02-22** | SySL — Sintaxis y Semántica de Lenguajes | 2027-02-05 | 40 h (~17 días) | 76.2 | 📌 fijado |

- Sin ventana asignada todavía: BD, F2, SSOO (cargá más ventanas en `calendario.json` o entran en la proyección).

### Conflictos detectados

- 🟠 **preparacion-solapada** (AN + SySL): la preparación de AN y la de SySL se pisan 6 días: necesitarías ~6 h/día en ese tramo.
  - Sugerencia: empezá AN antes o corré SySL de ventana.

### ⚠️ Decisiones del tablero que rompen reglas

El plan las respeta igual (mandás vos), pero quedan señaladas:

- 🔴 **CD, IO, IyCS, Sim** en `1C-2027` (dias-excedidos): lo fijado suma 6 días de cursada por semana (disponibles 5).
- 🔴 **IA, RD, SG, TpA** en `2C-2027` (dias-excedidos): lo fijado suma 6 días de cursada por semana (disponibles 5).

*Para resolverlas: movelas en el tablero (`exports/tablero.html`) y re-exportá `plan-manual.json`.*

## Qué preparar primero (ranking explicado)

| # | Materia | Score | Urgencia | Impacto | Proximidad | Esfuerzo |
|---|---|---|---|---|---|---|
| 1 | **SySL** | **76.2** | 20.8 | 29.4 | 21 | 5 |
| 2 | **AN** | **55.4** | 5 | 22.4 | 21.8 | 6.2 |
| 3 | **SSOO** | **46.9** | 16.7 | 25.2 | 0 | 5 |
| 4 | **BD** | **42.5** | 12.5 | 23.8 | 0 | 6.2 |
| 5 | **F2** | **25.9** | 16.7 | 4.2 | 0 | 5 |

<details><summary>Desglose completo de cada score</summary>

**SySL** → 76.2/100

- urgencia (peso 0.25): regularizada hace ~5 años (2021): contenido a refrescar → aporta 20.8
- impacto (peso 0.35): 2 inmediatas, 3 directas, 9 aguas abajo → IyCS, SI → aporta 29.4
- proximidad (peso 0.25): final el 2027-02-22 (en 59 días) → aporta 21
- esfuerzo (peso 0.15): 40 h estimadas (default por nivel 2 (config.json)) → aporta 5

**AN** → 55.4/100

- urgencia (peso 0.25): cursando: sin apuro propio todavía → aporta 5
- impacto (peso 0.35): 2 inmediatas, 3 directas, 4 aguas abajo → IO, TpA → aporta 22.4
- proximidad (peso 0.25): final el 2027-02-10 (en 47 días) → aporta 21.8
- esfuerzo (peso 0.15): 35 h estimadas (default por nivel 3 (config.json)) → aporta 6.2

**SSOO** → 46.9/100

- urgencia (peso 0.25): regularizada hace ~4 años (2022): contenido a refrescar → aporta 16.7
- impacto (peso 0.35): 0 inmediatas, 5 directas, 8 aguas abajo → aporta 25.2
- proximidad (peso 0.25): sin ventana asignada → aporta 0
- esfuerzo (peso 0.15): 40 h estimadas (default por nivel 2 (config.json)) → aporta 5

**BD** → 42.5/100

- urgencia (peso 0.25): regularizada hace ~3 años (2023): contenido a refrescar → aporta 12.5
- impacto (peso 0.35): 0 inmediatas, 5 directas, 7 aguas abajo → aporta 23.8
- proximidad (peso 0.25): sin ventana asignada → aporta 0
- esfuerzo (peso 0.15): 35 h estimadas (default por nivel 3 (config.json)) → aporta 6.2

**F2** → 25.9/100

- urgencia (peso 0.25): 2 de 4 intentos usados: quedan 2 → aporta 16.7
- impacto (peso 0.35): 0 inmediatas, 1 directas, 1 aguas abajo → aporta 4.2
- proximidad (peso 0.25): sin ventana asignada → aporta 0
- esfuerzo (peso 0.15): 40 h estimadas (default por nivel 2 (config.json)) → aporta 5

</details>

## Proyección de cursada (cuatrimestre por cuatrimestre)

**Fecha estimada de graduación: 2028-12-22** (5 cuatrimestres, máx. 4 materias c/u).

Piso teórico por correlativas: **3 cuatrimestres** (cadena crítica: CD → RD → ELEC5_1).

| Cuatrimestre | Cursa | Cierra cursada | Finales |
|---|---|---|---|
| **2C 2026 *(en curso)*** | AN | AN | 📌 AN (2027-02-10)<br>📌 SySL (2027-02-22) |
| **1C 2027** | 📌 CD, 📌 IO, 📌 IyCS, 📌 Sim | CD, IO, IyCS, Sim | 📌 BD (2027-05-19, est.)<br>📌 F2 (2027-07-13, est.)<br>📌 SSOO (2027-07-27, est.) |
| **2C 2027** | 📌 IA, 📌 RD, 📌 SG, 📌 TpA | IA, RD, SG, TpA | — |
| **1C 2028** | 📌 ELEC5_1, 📌 ELEC5_2, 📌 ELEC5_3, 📌 PFinal, 📌 PPS | ELEC5_1, ELEC5_2, ELEC5_3, ✨PPS | — |
| **2C 2028** | 📌 ELEC5_4, PFinal, 📌 SSI | ELEC5_4, PFinal, SSI | — |

La columna **Finales** lista solo los que adeudás hoy (materias ya cursadas o en curso). Hay **14 finales de materias todavía sin cursar** que no se muestran: el plan los sigue contando para la fecha de graduación (para verlos, `vista.finales_de_materias_sin_cursar: true` en `config.json`).

Supuestos de la simulación: máximo 4 materias por cuatrimestre; se aprueba la cursada de todo lo que se cursa; se aprueba cada final en el primer intento; no hay inscripción a materias nuevas en un cuatrimestre ya empezado; las anuales arrancan en 1C; no cuentan para recibirse (opcionales, solo entran si las fijás): SI; se acreditan sin ocupar cupo ni rendir final: PPS; Proyecto Final se rinde con todo el resto del plan aprobado; se respetan 15 cursada(s) y 5 final(es) fijados en el tablero.

### Escenarios (¿y si curso más/menos por cuatrimestre?)

| Materias/cuatrimestre | Graduación | Cuatrimestres |
|---|---|---|
| 3 | 2028-12-22 | 5 |
| 4 | 2028-12-22 | 5 |
| 5 | 2028-12-22 | 5 |

## Objetivos declarados

- 🟡 **recibirme-2028** (ajustado): la proyección con 4 materias/cuatrimestre termina el 2028-12-22 (9 días antes del límite).
  - → no hay margen para recursar ni desaprobar finales.
- ✅ **cursar-ia-1c2028** (alcanzable): la proyección ya la ubica en 2C 2027 (pedido: 1C 2028).

## Electivas

Acumuladas: **9 h** aprobadas — ELEC_QA, ELEC_UX, ELEC_TH.

| Nivel | Requeridas | Acumuladas | Falta |
|---|---|---|---|
| 3 | 3 h | 9 h | ✅ |
| 4 | 9 h | 9 h | ✅ |
| 5 | 20 h | 9 h | faltan 11 h |

## Ajustar el plan a mano

Abrí **`carrera/exports/tablero.html`**: arrastrás cursadas a cuatrimestres y finales a mesas, marcás promociones ✨ y anotás intentos, con validación en vivo. Al exportar te da `plan-manual.json`; guardalo en `carrera/datos/` y volvé a correr `/carrera` para que este plan respete lo que fijaste.

---

*Generado el 2026-12-25 desde `carrera/datos/` (estado.json, correlativas.json, calendario.json, config.json, objetivos.json, plan-manual.json (pins del tablero)). Regenerar con `/carrera`.*
