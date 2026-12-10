# Plan de estudio — 2do recuperatorio del primer parcial · Análisis Numérico

> **En pausa.** El 2026-12-10 se supo que el 2do recuperatorio no es el 2026-12-15: pasa a
> **febrero de 2027, con fecha a confirmar** (último recuperatorio: si no se aprueba, se recursa).
> Hasta el final de AM2 (2026-12-16) no hay horas de AN. Cuando salga la fecha de febrero se
> recalcula con `/plan`; abajo queda **el orden de trabajo**, que sigue valiendo, sin fechas.
> Material: [`01` Fourier](../apuntes/html/01-fourier-desde-cero.html) ·
> [`02` Laplace](../apuntes/html/02-laplace-desde-cero.html) ·
> [`03` Sistemas estables](../apuntes/html/03-sistemas-estables-desde-cero.html) ·
> [`04` Transformada Z](../apuntes/html/04-transformada-z-desde-cero.html) ·
> [`06` Parcial 2026 resuelto](../apuntes/html/06-parcial-2026-resuelto.html) ·
> [machete](machete.html) · [integrales y trucos](integrales-y-trucos.html).

---

## ⚠️ No entra todo: qué se practica y qué no

Para el 1er recuperatorio (2026-12-01) llegaste con cuatro ítems sin practicar en papel, y tres de
ellos son de los más tomados. Este plan arranca por ahí y recién después repasa lo que ya sabías.

| Ítem | Frecuencia en las 18 hojas | Estado al 2026-12-01 | Día |
|---|---|---|---|
| Sistemas: respuesta temporal | 16/18 | sin practicar | mar 8 |
| Z: ecuación en diferencias | 10/18 (los dos temas del parcial 2026) | sin practicar | mié 9 |
| Sistemas: corte por el eje real | 8/18 | sin practicar | jue 10 |
| Fourier: sumar una serie numérica | 5/18 (los dos temas del parcial 2026) | sin practicar | vie 11 |
| Sistemas: módulo por el método gráfico | 3/18 | sin practicar | jue 10 (solo la receta y un ítem) |
| Fourier, Laplace, hallar $k$, Z por paridad, suma por Z | — | practicado con los ejemplos guiados | repaso con reloj, vie 11 y sáb 12 |

**Se cae:** $G(s)$ desde la ecuación diferencial (1/18), fasores, verdadero o falso de Fourier, los
ítems de la guía 04 §11 y el sistema de ecuaciones diferenciales por Laplace (salió solo en el 2do
recuperatorio del 2025-02-13, con otro formato de examen). Si el lunes 14 sobra media hora, se lee
ese último (guía `02` §12, ítem 12.C).

**Regla de trabajo, distinta a la de la vez pasada:** primero el ejercicio en papel, con el
ayudamemoria y el machete al lado y **sin mirar la resolución**; recién después se corrige. Leer
ejemplos guiados solo cuando la receta no alcanza para arrancar.

**Falta saber:** qué ítems tomó el recuperatorio del 2026-12-01 y en cuáles perdiste puntos. Con
ese dato se recalcula el orden.

## Orden de trabajo (los días son los del plan del 2026-12-07; se reasignan en febrero)

| Día | Turno y horas | Foco | Entregable del día |
|---|---|---|---|
| Lun 2026-12-07 | — | Sin AN (hoy va AM2). | |
| Mar 2026-12-08 | 2º turno, 1½ h | 🔴 **Sistemas: respuesta temporal.** Guía `03` §7.3 receta + ejemplo guiado 9 (20 min). | **7.C** (parcial 2022-10-11 = Tema 2 del parcial 2026) y **7.A** (1er recuperatorio 2025) en papel. Después, el polo doble: Ej3 c del Tema 1 del parcial 2026 (apunte `06`). |
| Mié 2026-12-09 | 2º turno, 1½ h | 🔴 **Z: ecuación en diferencias.** Guía `04` §8.2 "una $z$ afuera" + §9.2 receta + ejemplo guiado 11 (25 min). | **9.A** (parcial 2025 Tema 2) y **9.C** (parcial 2015-05-29 = Tema 1 del parcial 2026) en papel, con la verificación escrita. Leer el ejemplo guiado 12 (2º orden). |
| Jue 2026-12-10 | 2º turno, 1½ h | 🟠 **Sistemas: lo que queda.** Corte por el eje real (guía `03` §6.2) y módulo gráfico (§10.2). | **6.A** y **6.D** dibujados (25 min); **10.A** (parcial 2024-1C Tema 2) (25 min); **checkpoint de la guía `03`** con reloj, 35 min: hallar $k$, corte y respuesta temporal de corrido. |
| Vie 2026-12-11 | 2º turno, 1½ h | 🟠 **Fourier con reloj + sumar una serie.** Guía `01` §11.2 receta. | **Checkpoint de la guía `01`** (35 min); **5.H + 11.B** (parcial 2024-1C Tema 2: $t^2$ en cosenos y la suma que sale de ahí, es el Tema 2 del parcial 2026); **11.A**. |
| Sáb 2026-12-12 | 2º turno, 2 h | 🟠 **Laplace y Z con reloj.** | **Checkpoint de la guía `02`** (35 min) + Ej2 de los dos temas del parcial 2026 (apunte `06`, 25 min); **checkpoint de la guía `04`** (30 min) + **4.F** y **10.C** (30 min). |
| Dom 2026-12-13 | 2º turno, 2 h | **Simulacro completo cronometrado**, generado con `/simulacro` (no quedan hojas reales sin usar). | Los 4 ejercicios en 1 h 30, sin machete, solo con el ayudamemoria; 30 min de corrección, anotando qué ítems fallaron. |
| Lun 2026-12-14 | **1er turno**, 3½ h | **Cierre.** | (1 h) rehacer en papel lo que falló el domingo. (1 h 15) El 2do recuperatorio del 2025-02-13, que es la única muestra de un 2do recuperatorio: **9.E** y **8.D** de Fourier, **5.E + 7.I** de Sistemas, **4.F** de Z. (45 min) Machete completo y las frases que valen puntos (§5), escritas de memoria. (30 min) Ítems baratos: espectro de amplitudes, secuencia finita, tipo de respuesta. NADA nuevo. |
| Mar 2026-12-15 | — | **Rendís AN.** | Llevás el ayudamemoria oficial y la tabla de integrales. |

**En el examen:** hacé primero el ejercicio que más seguro tengas; controlá el $k$ dos veces; de la
respuesta temporal y de la ecuación en diferencias escribí el planteo completo aunque no llegues al
final; en Z escribí la verificación.

## Qué cambió respecto del plan anterior

- **El examen se corrió a febrero de 2027** (fecha a confirmar). Se liberan las 13½ h que AN tenía
  entre el 8 y el 14 de diciembre: pasan a AM2.
- **El contenido no cambia:** primero los ítems que nunca se practicaron en papel, después los
  checkpoints con reloj, un simulacro completo y el 2do recuperatorio del 2025-02-13.
- En febrero se suman, si dan los tiempos, el final de AN y el de Sintaxis y Semántica: eso se
  decide con `/carrera`.

---

*Generado el 2026-12-10 con: MATERIA.md (2do recuperatorio en febrero de 2027, sin fecha),
plan.md anterior (2026-12-07), examenes/INDICE.md (18 hojas), guías `apuntes/md/01–06`,
registro.md (vacío), input del usuario (el recuperatorio pasa a febrero).*
