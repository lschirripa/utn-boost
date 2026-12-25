# Carrera — mejor plan y planes de contingencia

> Simulado con el motor `tools/planificador` sobre `carrera/datos/` al **2026-12-25**.
> Complementa a `plan-carrera.md` (que muestra el plan vigente con lo fijado en el tablero).

---

## Resumen

- **El mejor plan ya está fijado en el tablero y termina el 2028-12-22** (4 materias por
  cuatrimestre). El plan anterior terminaba el 2029-07-27.
- **Versión visual:** `exports/comparador-escenarios.html` muestra cada escenario en una línea de
  tiempo y su plan cuatrimestre por cuatrimestre (se regenera con `cli escenarios`).
- **Ese plan no tiene margen:** casi cualquier final que se corra una mesa lleva la graduación a
  **febrero 2029**.
- **Tres cosas cuestan seis meses o más:** no regularizar AN en febrero, no aprobar SySL antes de
  agosto de 2027, y que Comunicación de Datos resulte anual.
- **Física II no traba nada**, pero le quedan 2 intentos.

Todas las fechas suponen que aprobás la cursada de lo que cursás y cada final en la mesa indicada.

## 1. El mejor plan (4 materias por cuatrimestre, sin promociones)

Graduación: **2028-12-22**.

| Cuatrimestre | Cursás | Finales |
|---|---|---|
| 2C 2026 (cerrando) | AN | AN 10/02/27 · SySL 22/02/27 |
| 1C 2027 | CD, IO, IyCS, **Sim** | BD 19/05 · F2 13/07 · SSOO 27/07 |
| 2C 2027 | RD, TpA, **IA**, **SG** | IyCS 22/09 · RD 01/12 · Sim 11/12 · CD 22/12 · IO 10/02/28 · IA 22/02/28 · SG 06/03/28 |
| 1C 2028 | Proyecto Final, electivas 1, 2 y 3, PPS | TpA 19/05 · electiva 1 13/07 · electiva 2 27/07 |
| 2C 2028 | Proyecto Final, electiva 4, SSI | electiva 3 22/09 · electiva 4 01/12 · SSI 11/12 · **Proyecto Final 22/12/28** |

**Diferencias con el plan anterior (el que estaba fijado hasta el 2026-12-25):**

- **Simulación pasa de 2C 2027 a 1C 2027.** Ya cumplís las correlativas (PyE y AM2 aprobadas).
- **IA y Sistemas de Gestión pasan de 2028 a 2C 2027.** IA pide Simulación cursada y AN aprobada;
  SG pide IO cursada. Con Simulación adelantada, las dos se destraban un cuatrimestre antes.
- **2028 queda libre para las 4 electivas de 5º nivel**, que no se pueden cursar antes (piden
  Redes, Simulación e IyCS cursadas, y BD y Sistemas Operativos aprobadas).

**El costo:** 1C 2027 pasa de 3 a 4 materias con tres finales viejos en el medio (BD, F2, SSOO), y
entre diciembre 2027 y marzo 2028 caen siete finales.

### Variantes del mejor plan

| Variante | Graduación |
|---|---|
| Mejor plan, tal cual | 2028-12-22 |
| + las 4 electivas promocionadas | 2028-12-11 |
| + todo lo promocionable promocionado | 2028-11-30 |
| Plan anterior | 2029-07-27 |
| Plan anterior + electivas promocionadas | 2029-07-13 |
| Plan anterior + electivas promocionadas + 5 materias en cada cuatrimestre de 2028 | 2028-12-11 |

Promocionar las electivas no adelanta mucho la fecha, pero saca cuatro finales del cierre de 2028,
que es donde el mejor plan queda sin margen.

## 2. Contingencias

Cada fila parte del mejor plan y cambia una sola cosa; el motor reacomoda el resto.

### Análisis Numérico (el recuperatorio de febrero)

| Qué pasa | Graduación | Demora |
|---|---|---|
| Regularizás y aprobás el final en feb-mar 2027 | 2028-12-22 | — |
| Regularizás, pero el final sale en mayo o julio 2027 | 2029-02-10 | 1 mesa |
| Regularizás, pero el final sale recién en diciembre 2027 | 2029-02-10 | 1 mesa (IA se corre a 2028) |
| **No regularizás** y la recursás en 1C 2027 | 2029-07-27 | 7 meses |
| **No regularizás** y solo se dicta en 2C | 2029-12-01 | 1 año |

Regularizar AN vale mucho más que aprobar su final enseguida: IO y TpA piden AN cursada, y de IO
cuelga Sistemas de Gestión. El final recién importa para IA.

**Si no regularizás:** averiguar primero si AN se dicta en 1C 2027. La diferencia entre recursarla
en marzo o en agosto son cinco meses de graduación.

### Sintaxis y Semántica (final pendiente desde 2021)

| Qué pasa | Graduación | Demora |
|---|---|---|
| Aprobás en feb-mar 2027 | 2028-12-22 | — |
| Aprobás en mayo o julio 2027 | 2029-02-10 | 1 mesa |
| Aprobás recién en diciembre 2027 | 2029-12-01 | 1 año |

IyCS pide SySL aprobada. Si SySL no sale en febrero, IyCS se corre a 2C 2027 y el plan aguanta. Si
tampoco sale en julio, IyCS se va a 2028 y arrastra a Proyecto Final (anual, arranca en 1C) hasta 2029.

**Fecha límite real de SySL: la mesa de julio de 2027.**

### Bases de Datos y Sistemas Operativos (finales pendientes)

| Qué pasa | Graduación | Demora |
|---|---|---|
| Aprobás las dos en 2027, como está planeado | 2028-12-22 | — |
| Alguna se corre a diciembre 2027 o feb-mar 2028 | 2029-02-10 | 1 mesa |
| Alguna se corre a mayo 2028 o después | 2029-07-27 | 7 meses |

Las electivas de 5º nivel piden las dos aprobadas.

**Fecha límite real de BD y SSOO: la mesa de feb-mar de 2028.**

### Física II (2 de 4 intentos usados)

| Qué pasa | Graduación | Demora |
|---|---|---|
| Aprobás en julio 2027 | 2028-12-22 | — |
| Desaprobás en julio (3 de 4) y aprobás en diciembre 2027 | 2028-12-22 | ninguna |
| Agotás los 4 intentos y la recursás en 2C 2027 | 2029-02-10 | 1 mesa, y ocupa un lugar de cursada |

Ninguna materia pide Física II aprobada (TpA la pide solo cursada). Es la que más se puede patear,
pero también la única con intentos en riesgo: conviene rendirla solo cuando esté bien preparada.

### La oferta de la facultad (no verificado)

| Qué pasa | Graduación | Demora |
|---|---|---|
| Todo cuatrimestral y en ambos cuatrimestres (supuesto actual) | 2028-12-22 | — |
| Comunicación de Datos es anual | 2029-12-01 | 1 año |
| CD, IO e IyCS son anuales | 2029-12-01 | 1 año |

El plan nacional las lista como anuales; FRBA puede dictarlas cuatrimestrales, y eso todavía no lo
pude confirmar. Redes pide CD cursada, y Proyecto Final pide Redes cursada: si CD dura un año, todo
lo de 5º nivel se corre un año. **Es el dato que más conviene confirmar antes de marzo.**

### Menos carga

| Qué pasa | Graduación |
|---|---|
| 4 materias por cuatrimestre | 2028-12-22 |
| 3 materias por cuatrimestre | 2029-12-01 |
| 3 materias por cuatrimestre + electivas promocionadas | 2029-09-22 |

### Varias cosas mal a la vez

AN se recursa en 2C 2027 y SySL sale recién en julio de 2027: **2029-12-01**.

## 3. Qué hacer ahora, en orden

1. **Verano 2027: AN y SySL.** Regularizar AN en el recuperatorio de febrero es lo que más pesa en
   todo el plan; SySL en feb-mar es lo segundo.
2. **Antes de la inscripción de marzo:** confirmar en Guaraní si CD, IO e IyCS son cuatrimestrales,
   y si IA y SG se dictan en el segundo cuatrimestre.
3. **1C 2027:** anotarte también en Simulación si la carga te da.
4. **BD en mayo y SSOO en julio de 2027**, con feb-mar 2028 como última fecha útil.
5. **Física II:** sin apuro de calendario; rendirla cuando esté firme.
6. **Consultar al Departamento** si las 11 horas de electivas que faltan pueden cubrirse con
   electivas de 3º/4º nivel: se podrían cursar ya en 2027 y descomprimirían 2028.

## 4. Límites de la simulación

- Supone un final aprobado por llamado y hasta tres finales en diciembre y en feb-mar. No mide si
  ese ritmo de estudio es sostenible.
- No conoce la oferta real por cuatrimestre ni los horarios.
- Las electivas están cargadas como cuatro materias genéricas de 5º nivel, con las correlativas de
  dos programas que leí (Inteligencia de Negocios y Bases de Datos noSQL). Otras pueden pedir cosas
  distintas.
- Las mesas de 2027 en adelante son estimadas, salvo feb-mar 2027.

---

*Generado el 2026-12-25 con `tools/planificador` sobre `carrera/datos/`. Fuentes de los datos:
Ord. 1877/1878, página del plan 2023 de FRBA, SIU Guaraní y calendario académico (Res. 2833/25).*
