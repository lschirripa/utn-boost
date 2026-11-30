# Plan de estudio — 1er recuperatorio del primer parcial · Análisis Numérico

> Examen: **martes 2026-12-01, salís a las 17:00** · Hoy: lunes 2026-11-30, 21:00 ·
> **20 horas hasta salir**, de las cuales ≈ **11 h de estudio real**: esta noche 21:00–03:00
> (≈ 5 h 30) y el martes 09:00–14:30 (≈ 5 h).
> Restricciones declaradas: Fourier ya está visto; te quedás hasta las 03:00 y arrancás de nuevo
> a las 09:00.
> Material: [`06` El parcial 2026 resuelto](../apuntes/html/06-parcial-2026-resuelto.html) ·
> [`01` Fourier](../apuntes/html/01-fourier-desde-cero.html) ·
> [`02` Laplace](../apuntes/html/02-laplace-desde-cero.html) ·
> [`03` Sistemas estables](../apuntes/html/03-sistemas-estables-desde-cero.html) ·
> [`04` Transformada Z](../apuntes/html/04-transformada-z-desde-cero.html) ·
> [machete](machete.html).
> Se lleva al examen: el ayudamemoria oficial (págs. 1–3) y la tabla de integrales.

---

## ⚠️ No entra todo: se estudia para llegar a 6

Quedan 11 horas para 7 ítems. Entran **6 seguros y 1 si sobra tiempo**. El examen son 10 ítems de
1 punto y se aprueba con 6: con Fourier (3) ya visto, esta noche se suman 5 más y mañana 1.

| # | Ítem | Costo | Cuándo |
|---|---|---|---|
| 1–3 | Fourier: completar y desarrollar, pase a $C_n$, sumar una serie | hecho | ✅ visto el lunes |
| 4 | Laplace: integral impropia (multiplicación o división por $t$) | ≈ 1 h 30 | esta noche |
| 5 | Laplace: transformada con álgebra antes de la tabla | ≈ 45 min | esta noche |
| 6 | Z: ecuación en diferencias de 1er orden con verificación | ≈ 1 h 30 | esta noche |
| 7 | Z: suma de una serie evaluando $X(z)$ | ≈ 40 min | esta noche |
| 8 | Sistemas: hallar $k$ | ≈ 1 h | esta noche, último |
| 9 | Sistemas: respuesta temporal al escalón | ≈ 2 h 30 | martes a la mañana, con la cabeza fresca |
| 10 | Sistemas: corte por el eje real o módulo gráfico | ≈ 1 h | ⚠️ solo si el martes a las 13:15 está todo lo demás |

**Por qué este orden:** Laplace sigue de Fourier y son integrales, que es lo que tenés caliente. Z
va esta noche y no mañana porque son los dos puntos más baratos del examen y en octubre se quedaron
sin tiempo. La respuesta temporal es el ítem más largo y con más cuentas (fracciones simples), así
que no va a las 2 de la mañana: va mañana a las 9.

**Lo que se cae:** el simulacro completo (se reemplaza por ejercicios sueltos del parcial 2026 como
control), la sucesión por paridad de Z, y todo lo que ya estaba afuera: media onda, espectro,
convolución, ecuaciones integrales, $G(s)$ desde la ecuación diferencial, tipo de respuesta,
ecuación en diferencias de 2º orden, complejos y la práctica `05`.

**Regla de trabajo:** de cada sección, **solo la receta y un ejemplo guiado**, y a hacer el "tu
turno" en papel. Si sale bien, no hagas otro del mismo tipo. Si a la hora indicada no terminaste un
bloque, cortalo igual y seguí.

## Plan hora por hora

### Lunes 2026-11-30 (21:00 → 03:00) — Laplace, Z y hallar $k$

| Hora | Qué | Entregable |
|---|---|---|
| 21:00–22:30 | **Laplace, integral impropia** (guía `02`): §4.2 receta + ejemplo guiado 4 (multiplicación por $t$) → §5.2 receta + ejemplo guiado 6 (división por $t$). | **4.A** (parcial 2025 Tema 1) y **5.A** (1er recuperatorio 2025, el $\ln 2$ reciclado). |
| 22:30–23:15 | **Laplace, transformada con álgebra** (guía `02` §3.1 + §6.1). La regla: con $t>0$ **no** va la 2ª traslación; se desarrolla (binomio, seno de una resta) y se usa la tabla. | El Ej2 b de **los dos temas** del parcial 2026 (guía `06`). Laplace cerrado: 2 puntos. |
| 23:15–23:30 | Corte. Comé algo. | |
| 23:30–01:00 | **Z, ecuación en diferencias** (guía `04`): §3 solo la fórmula de la geométrica (10 min) → §8.2 receta de "una $z$ afuera" + ejemplo guiado 8 → §9.2 receta + ejemplo guiado 10. | **9.A** (parcial 2025 Tema 2) en papel, con la verificación de $x(2)$ escrita. |
| 01:00–01:40 | **Z, suma de una serie** (guía `04` §5.2 + ejemplo guiado 5). | **5.A** (parcial 2025 Tema 1). Z cerrado: 2 puntos. |
| 01:40–02:40 | **Sistemas, hallar $k$** (guía `03`): §3.2 receta de polos y ceros → §4.2 la tabla de los seis casos (solo mirarla) → §5.2 receta + ejemplo guiado 5. | **5.B** (parcial 2022-10-11: es el Ej3 a del Tema 2 de 2026, da $k=6$). |
| 02:40 | **A dormir.** Si a la 01:40 ya no te da la cabeza, cortá ahí: hallar $k$ pasa a mañana a las 09:00 y no se pierde nada. | |

### Martes 2026-12-01 (09:00 → 14:30) — respuesta temporal y controles

| Hora | Qué | Entregable |
|---|---|---|
| 09:00–09:30 | **Fracciones simples** (guía `02` §9.2 receta + ejemplos guiados 12, 13 y 14: raíces simples, raíz doble y complejas). Leerlos con lápiz. | Saber plantear los tres casos. |
| 09:30–11:30 | **Sistemas, respuesta temporal** (guía `03`): §7.1 entradas → §7.3 receta + ejemplo guiado 9. | **7.C** (parcial 2022-10-11 = Ej3 c del Tema 2 de 2026: da $y(t)=3-3\cos(t)e^{-4t}+5\operatorname{sen}(t)e^{-4t}$). Después el Ej3 c del Tema 1 de 2026 (guía `06`), que tiene polo doble. |
| 11:30–12:30 | **Control con el parcial real** (guía `06`), del tema que **no** rendiste en octubre: Ej4 completo (Z) y Ej2 a (Laplace), sin mirar. | Resultados iguales al tablero de `06`. Lo que falle se anota para la tarde. |
| 12:30–13:15 | Almuerzo. | |
| 13:15–14:15 | **Si todo lo anterior salió:** Sistemas ítem b (guía `03` §10.2 módulo gráfico + **10.A**, o §6.2 corte por el eje real + **6.A**; elegí uno solo). **Si algo falló en el control:** rehacer ese ítem, y el ítem b se entrega. | Un ítem más, o un error menos. |
| 14:15–14:30 | Releer lo que anotaste como error y los recuadros "qué dejar escrito" de los cuatro temas. | **Se corta a las 14:30.** Nada nuevo después. |
| 17:00 | Salís. Llevás el ayudamemoria oficial y la tabla de integrales. | |

**En el examen:** arrancá por lo que tenés más firme (Z y Fourier), dejá el ítem b de Sistemas para
el final, controlá dos veces el $k$ antes de seguir (si está mal arrastra la respuesta temporal) y
escribí siempre la verificación de $x(2)$ en Z.

## Qué cambió respecto del plan anterior

- **Se perdió un día entero** (el plan anterior arrancaba el domingo a las 17:00): de ≈ 20 h quedan
  ≈ 11 h.
- **Cae el simulacro completo** y el bloque de errores de la noche; lo reemplaza un control de una
  hora con ejercicios sueltos del parcial 2026.
- **Z pasa a esta noche** (antes lunes a las 13:15) y **la respuesta temporal pasa al martes a la
  mañana**, para no hacer las cuentas más largas de madrugada.
- **Sistemas ítem b** queda condicionado al martes a las 13:15. **Z por paridad** se cae.

---

*Generado el 2026-11-30 con: MATERIA.md (1er recuperatorio el 2026-12-01), examenes/INDICE.md
(18 hojas; las dos del 2026-10-06 definen el temario), estrategia.md (2026-09-10, anterior al
parcial 2026), las recetas y los "tu turno" de las guías `apuntes/md/01–06`, registro.md (vacío),
plan.md anterior (2026-11-29), que-saltear.md (no existe), input del usuario (lunes 21:00, Fourier
visto, estudia hasta las 03:00 y retoma el martes a las 09:00).*
