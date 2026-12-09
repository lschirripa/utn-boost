# Plan de estudio — Final AM2 · examen **miércoles 2026-12-16**

> Examen: **2026-12-16** · Hoy: 2026-12-07 · **9 días restantes** (7 útiles con horas repartidas + 2 recortados).
> **Restricciones declaradas (2026-12-07):** desde el martes 8 tenés **unas 4 h por día en total**,
> a repartir entre AM2 y Análisis Numérico; el **martes 15/12 rendís el 2º recuperatorio del 1P de
> AN** y al día siguiente este final.
> **Horas de AM2 que usa este plan:** 2½ h de martes 8 a viernes 11; 2 h el sábado 12 y el domingo
> 13; ½ h el lunes 14; hasta 1½ h el martes 15 después de rendir AN. Total ≈ 16 h. El detalle y el
> lado de AN están en «Reparto de horas con AN».
> **Punto de partida:** final del 2026-09-29 rendido y **desaprobado** (sin detalle de qué ítems).
> En septiembre habías hecho 4 flujos, 5 circulaciones y 3 EDO (todos 🟡), ningún teórico escrito
> y nada de varias variables.
> **Fuentes:** [`estrategia.md`](estrategia.md) · [`examenes/INDICE.md`](examenes/INDICE.md) ·
> [`registro.md`](registro.md) · guías en `apuntes/html/` (abrí el `.html`, no el `.md`).

---

## Reparto de horas con AN (tabla compartida entre las dos sesiones)

Esta tabla es **la única fuente** del reparto: el plan de AN
(`materias/analisis-numerico/primer-parcial/plan.md`) tiene que usar las mismas horas y turnos. Si
una de las dos materias necesita mover algo, se cambia acá primero y se avisa a la otra sesión.

| Día | 1er turno | 2º turno | AM2 | AN |
|---|---|---|---|---|
| Lun 2026-12-07 (hoy) | AM2 (45 min, si podés) | — | ¾ h | — |
| Mar 2026-12-08 (feriado) | AM2 | AN | 2½ h | 1½ h |
| Mié 2026-12-09 | AM2 | AN | 2½ h | 1½ h |
| Jue 2026-12-10 | AM2 | AN | 2½ h | 1½ h |
| Vie 2026-12-11 | AM2 | AN | 2½ h | 1½ h |
| Sáb 2026-12-12 | AM2 | AN | 2 h | 2 h |
| Dom 2026-12-13 | AM2 (simulacro, 2 h de corrido) | AN | 2 h | 2 h |
| Lun 2026-12-14 (víspera de AN) | AN | AM2 (cierre) | ½ h | 3½ h |
| Mar 2026-12-15 | **Rendís AN** | AM2, después del examen | hasta 1½ h | examen |
| Mié 2026-12-16 | **Final de AM2** | — | examen | — |
| **Total** | | | **≈ 16 h** | **13½ h** |

- **Turnos:** hasta el domingo AM2 va primero (es material nuevo y el simulacro necesita 2 h sin
  cortes); el lunes se invierte porque al otro día rendís AN. Si a AN le sirve otro orden un día,
  se cambia el orden pero no las horas.
- **Regla de choque (propuesta, falta tu OK):** si un día no llegás a las 4 h, el recorte sale de
  AM2 el domingo 13 y el lunes 14 (AN es el último recuperatorio: si no lo aprobás, recursás la
  materia; el final de AM2 tiene más mesas), y sale de AN de martes 8 a sábado 12 (ahí AM2 está
  viendo por primera vez lo que definió el examen de septiembre).

---

## ⚠️ No entra todo

Son ~16 horas de AM2 y las 7 guías enteras llevan más del doble. Triaje, con el porqué:

| Decisión | Qué | Por qué |
|---|---|---|
| **Se hace entero (ruta corta de la guía + los ítems citados abajo)** | 01 Flujo · 02 Circulación · 03 EDO · 04 Varias variables · 07 Teóricos | Flujo, circulación y EDO dan los 2 prácticos (25/26, 24/26, 24/26). Varias variables y teóricos son lo que tomaron de teórico en las dos últimas mesas y lo que no tenías en septiembre. |
| **Se reduce a «fórmula + un ejemplo»** | 06 Integrales múltiples: sólo cómo elegir coordenadas y poner límites + `2026-09-29 P2` | La masa/volumen suelta cae 1 de cada 3 mesas y es el práctico que podés dejar en blanco; pero los límites en cilíndricas y esféricas los necesitás igual para cerrar un flujo por Gauss. |
| **Se cae** | 05 Extremos y Taylor; área de superficie (media guía 06) | Extremos no apareció en ninguna de las últimas 3 mesas y Taylor en ninguna de las últimas 8. Si te sobra un rato el sábado, leé sólo el «Resumen en una página» de la 05: te deja un teórico de respaldo («defina extremo local / punto silla»). |
| **Se cae** | Releer los 19 apuntes del 2P; hacer los 4 prácticos de un simulacro | Las guías ya traen lo necesario; el examen se aprueba con 2 de 4. |

**Lo que esto implica:** vas con dos prácticos fuertes (flujo y circulación, con EDO como
herramienta), un tercero posible (EDO suelta o varias variables) y seis teóricos escribibles.
Si el tercer práctico de la mesa es masa o extremos, lo dejás en blanco y está bien.

---

## Plan día por día

**Cómo se trabaja cada guía** (corregido el 2026-12-09): cada día tiene tres bloques, en este orden. **Leé** sólo las secciones indicadas. **Tapados:** son los *ejemplos guiados* de las últimas mesas; la guía los trae resueltos a la vista, así que tapá la resolución, hacelos en papel y recién después compará. **Tu turno:** los 🔴 que elige la ruta corta de la guía, uno por cada camino de resolución. **No hace falta hacer todos los 🔴**: los que quedan repiten moldes ya cubiertos y van sólo si sobra tiempo.
Los ítems de las dos últimas mesas son los que más pesan: la 3ª mesa de un turno suele reusar moldes de la 1ª (`estrategia.md`, Anexo C).

| Día | Foco | Entregable del día |
|---|---|---|
| **Lun 2026-12-07** (hoy, 45 min) | Autopsia del 29/9 | Con el enunciado del `2026-09-29` adelante (está en `INDICE.md`), anotá qué 3 ítems elegiste y qué pasó en cada uno, y pasámelo para `/registrar`. Después leé `estrategia.md` §0–§2. |
| **Mar 2026-12-08** (feriado, 2½ h) | 🔴 **Flujo** — guías 06 y 01 | **Leé:** guía 06: §4.1 a §4.3: cómo elegir coordenadas y poner los límites (20 min) Después guía 01: §0, §3 (regla de decisión), §4.1–§4.3, §5.1–§5.2, §6.1 con la tabla de normales y §7.1 (15 min). **Tapados (45 min):** ejemplo guiado 1 (`2026-12-01 P3`) · ejemplo guiado 3 (`2026-09-29 P3`) · ejemplo guiado 5 (`2026-12-01 T2b`) · ejemplo guiado 2 (`2026-07-28 P1`). **Tu turno (50 min):** 4.A (`2026-07-14 P2`) · 5.A (`2025-09-25 P2`) · 5.D (`2025-02-11 P2`) · 6.A (`2025-12-09 P1`) · 7.A (`2025-02-18 T1`) · 4.B (`2026-05-19 P3`). Si no llegás, se cae: 4.B, 7.A y el ejemplo guiado 2. Si sobra: los otros 🔴 de la guía (5.B, 7.B, 3.A). |
| **Mié 2026-12-09** (2½ h) | 🔴 **Circulación I: conservativo y Green** — guía 02 | **Leé:** guía 02: §2 (árbol de decisión), §3.2–§3.4 (conservativo) y §5.1–§5.3 (Green) (15 min). **Tapados (50 min):** ejemplo guiado 6 (`2026-07-28 P2`) · ejemplo guiado 10 (`2026-07-14 P3`) · ejemplo guiado 4 (`2026-09-29 T2b`) · ejemplo guiado 5 (`2026-07-14 P4`). **Tu turno (35 min):** 5.A (`2026-03-03 T1b`) · 7.A (`2026-02-10 P3`) · 3.A (`2025-12-02 T1b`). Si no llegás, se cae: 3.A y el ejemplo guiado 5. Si sobra: adelantá Stokes del sábado: §8.1–§8.4 y 8.B (`2026-05-19 P1`). |
| **Jue 2026-12-10** (2½ h) | 🔴 **EDO** — guía 03, y los dos Green que la traen adentro | **Leé:** guía 03: §0 a §2, §4 con el ejemplo guiado 2, §5 con los ejemplos guiados 4 y 5, y §7 a §9 con los ejemplos guiados 7 y 8 (30 min). **Tapados (50 min):** ejemplo guiado 3 (`2026-12-01 T2a`) · ejemplo guiado 9 (`2026-07-28 P3`) · ejemplo guiado 10 (`2026-09-29 P4` completo) · ejemplo guiado 11 (`2026-12-01 P4` completo). **Tu turno (40 min):** 5.A (`2026-05-19 T2b`) · 9.A (`2025-07-15 P2`) · 10.A (`2024-05-10 P1`) · 9.B (`2025-07-29 P2`) · 10.B (`2024-12-17 P1`). Si no llegás, se cae: 10.B y 9.B. Si sobra: ejemplo guiado 12 (`2026-07-14 P4`), tapado, si no lo hiciste el miércoles. |
| **Vie 2026-12-11** (2½ h) | 🔴 **Varias variables** — guía 04 | **Leé:** guía 04: §1, §2.1, §3.1 y §3.3, §4.1–§4.2, §5.1, §7.2 y §7.4, §8.1, §8.2 y §8.5 (35 min). **Tapados (65 min):** ejemplo guiado 5 (`2026-12-01 T1`) · ejemplo guiado 11 (`2026-09-29 T1`) · ejemplo guiado 7 (`2026-09-29 P1`) · ejemplo guiado 9 (`2026-12-01 P1`) · ejemplo guiado 4 (`2026-09-29 T2a`) · ejemplo guiado 6 (la implícita más reciclada). **Tu turno (10 min):** 4.A (`2026-07-28 P4`). Si no llegás, se cae: el ejemplo guiado 6 y 4.A. Si sobra: 5.A (`2026-02-10 P4`) · 6.A (`2026-05-19 T2a`) · 3.A (`2025-12-02 P3`). |
| **Sáb 2026-12-12** (2 h) | 🔴 **Teóricos + Stokes** — guía 07 y guía 02 | **Leé:** guía 07 §0 y §1 (10 min). **De memoria, con la guía cerrada (40 min):** derivada direccional y su relación con el gradiente (§2.1–§2.2) · diferenciable (§3.1) · función implícita (§4.1) · Green con la fórmula del área (§5.1) · Gauss (§6.1) · Stokes (§7.1). **Incisos (b) y V/F (30 min):** ejemplos guiados `2026-07-28 T1b` (§3) y `2026-05-19 T1b` (§5), tapados; tu turno A2 (`2026-07-28 T2b`) y C1 (`2026-07-14 T2b`), en §14. **Stokes (30 min), guía 02:** §8.1–§8.4, ejemplo guiado 12 tapado (`2026-12-01 P2`) y tu turno 8.A (`2026-07-14 T1b`). Si sobra: 8.B (`2026-05-19 P1`) · tu turno F1 y D2 (§14) · «Resumen en una página» de la guía 05. |
| **Dom 2026-12-13** (2 h, de corrido) | 🔴 **Simulacro cronometrado** | 2 h exactas, eligiendo **1 T + 2 P en los primeros 10 minutos** y dejando los otros tres en blanco. Pedime `/simulacro` antes (sale uno nuevo con el esqueleto de septiembre/diciembre: T1 de varias variables, T2 doble V/F, Green con EDO). **No se corrige hoy:** guardá las hojas para el lunes. |
| **Lun 2026-12-14** (víspera de AN, ½ h al final del día) | 🟠 Corrección del simulacro | Corregir los 3 ítems del domingo contra la resolución, marcar qué falló y pasármelo para `/registrar`. Nada más: el día es de AN. |
| **Mar 2026-12-15** (rendís AN; después, hasta 1½ h) | 🟡 Huecos + repaso liviano | Rehacer **sólo** lo que falló en el simulacro (hasta 45 min). Los seis enunciados del sábado escritos de memoria, una vez. «Resumen en una página» de las guías 01, 02 y 03. **Nada nuevo.** Dormir. |
| **Mié 2026-12-16** | **Examen** | Ver abajo. |

---

## Si tenés menos horas

- **Un día AM2 queda en 2 h (martes a viernes):** se cae el último ítem de la lista de ese día
  y no se recupera. El simulacro del domingo y los teóricos del sábado **no se tocan**.
- **Perdés un día entero:** se funden miércoles y jueves (Green + EDO en un solo día: `2026-07-28 P2`,
  `2026-09-29 P4` completo, `2026-12-01 T2a`) y lo demás corre un día.
- **Perdés dos días:** corré `/plan`. El mínimo para presentarte con chances: flujo (martes),
  `2026-09-29 P4` completo, los seis enunciados escritos dos veces y un simulacro corregido.
- **Nunca se saltean:** el viernes (varias variables) y el sábado (teóricos). En septiembre el
  examen se definió ahí.

## El día del examen

1. Leer los 6 enunciados. 10 minutos. Marcar 1 T + 2 P.
2. **Teórico:** si T1 pide definir/enunciar algo de tu lista de seis, ese. Si T2 son dos V/F y
   uno es de un tema que no manejás, andá a T1 aunque el inciso (b) sea más largo.
3. **Prácticos:** el flujo y la circulación. Si la circulación es Green con una EDO adentro,
   resolvé primero la EDO y **verificá la solución derivando** antes de armar la región.
4. Antes de cada práctico, escribir en una línea el camino elegido, las hipótesis del teorema y
   la orientación. «Todas las respuestas deben ser justificadas» es consigna del examen.
5. No tocar los otros 3 hasta tener los 3 elegidos pasados en limpio.

## Qué cambió respecto del plan anterior (2026-12-07, a la mañana)

- **Horas:** de «2–3 h por día para AM2» a **4 h totales por día compartidas con AN** desde el
  martes 8 (dato tuyo). AM2 queda en ≈ 16 h (antes ≈ 17 h): casi lo mismo, pero ahora con el
  lado de AN escrito.
- **Sábado 12:** baja de 2½ h a 2 h para que AN tenga 2 h; `2026-07-14 T1b` (Stokes) pasa a «si
  sobra».
- **Simulacro del domingo 13:** se mantiene entero (2 h), pero la corrección pasa al lunes 14.
- **Lunes 14:** de 1 h de huecos a ½ h de corrección; el resto del día es de AN.
- **Martes 15:** los huecos del simulacro se rehacen después de rendir AN (antes eran sólo 45 min
  de enunciados).
- **Entregables corregidos el 2026-12-09:** los ítems de las últimas mesas que figuraban como «en papel y sin mirar» son en realidad los *ejemplos guiados* de las guías (resueltos a la vista). Ahora cada día dice qué leer, qué ejemplos guiados hacer tapados y qué «tu turno» 🔴 de la ruta corta hacer; los demás 🔴 son opcionales. El sábado suma «diferenciable» como sexto texto (lo trae la ruta corta de la guía 07).
- **Sección nueva:** «Reparto de horas con AN», que es la tabla que comparten las dos sesiones.
- Los temas, las guías y los ítems de cada día **no cambian**.

---

*Generado el 2026-12-07 con: MATERIA.md (examen 2026-12-16), estrategia.md (actualizada
2026-12-07, 26 finales; ya no quedan finales a ciegas, el simulacro se genera), registro.md (final
del 2026-09-29 desaprobado, sin detalle; sesiones de septiembre en 🟡), que-saltear.md (no existe),
input del usuario (unas 4 h por día en total desde el martes 8, compartidas con AN; rinde el 2º
recuperatorio de AN el 2026-12-15; la preparación de AN se ve en su propia sesión; el final lo
arma el jefe de cátedra).*
