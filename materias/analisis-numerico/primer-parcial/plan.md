# Plan de estudio — 1er recuperatorio del primer parcial · Análisis Numérico

> Examen: **martes 2026-12-01, salís a las 17:00** · Hoy: domingo 2026-11-29, 16:30 ·
> **48 horas**, de las cuales ≈ **20 h de estudio real**: hoy 17:00–00:00 (≈ 6 h), el lunes entero
> (≈ 10 h) y el martes hasta las 14:30 (≈ 4 h, livianas).
> Restricciones declaradas: todavía no arrancaste; tenés hoy desde las 17, el lunes completo y el
> martes hasta las 17.
> Material: [`06` El parcial 2026 resuelto](../apuntes/html/06-parcial-2026-resuelto.html) ·
> [`01` Fourier](../apuntes/html/01-fourier-desde-cero.html) ·
> [`02` Laplace](../apuntes/html/02-laplace-desde-cero.html) ·
> [`03` Sistemas estables](../apuntes/html/03-sistemas-estables-desde-cero.html) ·
> [`04` Transformada Z](../apuntes/html/04-transformada-z-desde-cero.html) ·
> [machete](machete.html).
> Se lleva al examen: el ayudamemoria oficial (págs. 1–3) y la tabla de integrales.

---

## ⚠️ No entra todo: se estudia para llegar a 6

Con 20 horas no entran las cuatro guías, ni siquiera por la ruta corta (son ≈ 13 h de lectura sin
contar la práctica). Se estudia **solo lo que tomó el parcial del 2026-10-06**, que es la mejor
pista del recuperatorio, y dentro de eso primero lo que da más puntos por hora. El examen son
10 ítems de 1 punto y se aprueba con 6.

**Los 10 ítems, ordenados por lo barato que es cada punto:**

| # | Ítem | Costo | Entra |
|---|---|---|---|
| 1 | Z: ecuación en diferencias de 1er orden con verificación | ≈ 1 h 30 | ✅ lunes |
| 2 | Z: suma de una serie evaluando $X(z)$ | ≈ 40 min | ✅ lunes |
| 3 | Sistemas: hallar $k$ | ≈ 1 h | ✅ lunes |
| 4 | Sistemas: respuesta temporal al escalón | ≈ 2 h | ✅ lunes |
| 5 | Fourier: completar y desarrollar la serie | ≈ 2 h | ✅ hoy |
| 6 | Fourier: pasar a $C_n$ (sale del anterior en 3 renglones) | ≈ 20 min | ✅ hoy |
| 7 | Fourier: sumar una serie numérica (sale del 5 en 3 renglones) | ≈ 30 min | ✅ hoy |
| 8 | Laplace: integral impropia (multiplicación o división por $t$) | ≈ 1 h 30 | ✅ hoy |
| 9 | Laplace: transformada con álgebra antes de la tabla | ≈ 45 min | ✅ hoy |
| 10 | Sistemas: corte por el eje real o módulo gráfico | ≈ 1 h 15 | ✅ lunes, lo primero que se recorta |

**Lo que se cae, sin culpa:** media onda, espectro, función que ya es un seno, hallar $k$ del valor
medio, convolución, ecuaciones integrales, $G(s)$ desde la ecuación diferencial, tipo de respuesta,
ecuación en diferencias de 2º orden, secuencia finita, complejos y toda la práctica `05`. La
sucesión por paridad de Z (salió en 2025, no en 2026) queda como único "extra" del martes a la
mañana, porque cuesta 30 minutos.

**Riesgo que asumís:** si el recuperatorio cambia los sub-ítems respecto del parcial (media onda en
vez de sumar una serie, convolución en vez de la transformada con álgebra), ese punto se pierde.
Con los ítems 1 a 9 bien hechos hay margen de 3 puntos para eso.

**Regla de trabajo, más estricta que antes porque no hay tiempo para leer:** de cada sección leé
**solo la receta y un ejemplo guiado**, y pasá a hacer el "tu turno" en papel. Si un "tu turno" sale
bien, no hagas otro del mismo tipo: pasá al siguiente ítem. Si a la hora indicada no terminaste un
bloque, cortalo igual y seguí: el orden está pensado para que lo que quede afuera sea lo menos
rentable.

## Plan hora por hora

### Domingo 2026-11-29 (17:00 → 00:00) — Fourier y Laplace, en el orden del parcial

| Hora | Qué | Entregable |
|---|---|---|
| 17:00–19:00 | **Fourier, completar y desarrollar** (guía `01`): §3.1–§3.2 los tres datos y las tres integrales → §4.2 qué se anula por paridad → §5.2 receta + §5.3 qué dejar escrito + ejemplo guiado 3. | **5.A** (parcial 2025 Tema 1, ítem a). |
| 19:00–19:45 | **Fourier, $C_n$ y suma de una serie** (guía `01`): §6.3 receta → §11.2 receta + ejemplo guiado 10. | **11.A** (parcial 2022-10-11 = 2024-1C Tema 1 = Ej1 del Tema 1 de 2026): la serie de $t+2$, sus $C_n$ y $\sum\frac{1}{(2k+1)^2}=\frac{\pi^2}{8}$. |
| 19:45–20:15 | **Control con el parcial real:** el Ej1 completo del tema que rendiste el 2026-10-06 (guía `06`), sin mirar. **Se corta a las 20:15 pase lo que pase.** | Los tres ítems contra el tablero de `06`. Fourier cerrado: 3 puntos. |
| 20:15–20:45 | Cena. | |
| 20:45–22:15 | **Laplace, integral impropia** (guía `02`): §4.2 receta + ejemplo guiado 4 (multiplicación por $t$) → §5.2 receta + ejemplo guiado 6 (división por $t$). | **4.A** (parcial 2025 Tema 1) y **5.A** (1er recuperatorio 2025, el $\ln 2$ reciclado). |
| 22:15–23:00 | **Laplace, transformada con álgebra** (guía `02` §3.1 + §6.1). La regla: con $t>0$ **no** va la 2ª traslación; se desarrolla (binomio, seno de una resta, potencia de seno) y se usa la tabla. | El Ej2 b de **los dos temas** del parcial 2026 (guía `06`; son dos ítems sueltos, no arruinan el simulacro) y **6.A** (parcial 2025 Tema 2, $\operatorname{sen}^3t$). |
| 23:00–00:00 | **Fracciones simples, que mañana es todo Sistemas** (guía `02` §9.2 receta + ejemplos guiados 12, 13 y 14: raíces simples, raíz doble y complejas). Solo leerlos con lápiz. | Saber plantear los tres casos. A dormir: mañana es el día largo. |

### Lunes 2026-11-30 — Sistemas, Z y el simulacro

| Hora | Qué | Entregable |
|---|---|---|
| 09:00–10:00 | **Sistemas, hallar $k$** (guía `03`): §3.2 receta de polos y ceros → §4.2 la tabla de los seis casos (solo mirarla) → §5.2 receta + ejemplo guiado 5. | **5.B** (parcial 2022-10-11: es el Ej3 a del Tema 2 de 2026, da $k=6$). |
| 10:00–12:00 | **Sistemas, respuesta temporal** (guía `03`): §7.1 entradas → §7.3 receta + ejemplo guiado 9. | **7.C** (parcial 2022-10-11: da $y(t)=3-3\cos(t)e^{-4t}+5\operatorname{sen}(t)e^{-4t}$) y **7.A** (1er recuperatorio 2025, ítem c). |
| 12:00–12:30 | **Control con el parcial real:** el Ej3 a y c del tema que rendiste (guía `06`). Si te tocó el Tema 2 ya lo hiciste recién: hacé el Ej3 a y c del Tema 1, que tiene polo doble. | Resultado igual al de `06`. |
| 12:30–13:15 | Almuerzo. | |
| 13:15–14:45 | **Z, ecuación en diferencias** (guía `04`): §3 solo la fórmula de la geométrica (10 min) → §8.2 receta de "una $z$ afuera" + ejemplo guiado 8 → §9.2 receta + ejemplo guiado 10. **Z arranca a las 13:15 aunque Sistemas no esté cerrado.** | **9.A** (parcial 2025 Tema 2) en papel, con la verificación de $x(2)$ escrita. |
| 14:45–15:30 | **Z, suma de una serie** (guía `04` §5.2 + ejemplo guiado 5). | **5.A** (parcial 2025 Tema 1) y **5.C** (parcial 2024-2C Tema 2). |
| 15:30–15:45 | Corte. | |
| 15:45–17:00 | **Sistemas, el ítem b** (guía `03`): §6.2 receta del corte por el eje real + ejemplo guiado 8 → §10.2 receta del método gráfico. *Si venís atrasado, este bloque es el que se saltea.* | **6.A** (1er recuperatorio 2025, ítem b) y **10.A** (parcial 2024-1C Tema 2). |
| 17:00–19:15 | **Simulacro cronometrado: el otro tema del parcial del 2026-10-06** (el que no rendiste), en la guía `06`, sin abrir las resoluciones. 2 h, solo con el ayudamemoria y la tabla de integrales. Los ítems Ej2 b ya los viste: salteálos. | Los ítems puntuados contra el tablero de `06`. |
| 19:15–20:00 | Cena. | |
| 20:00–22:00 | **Solo los errores del simulacro:** de cada ítem perdido, releer la receta y hacer un "tu turno" gemelo (Z: 9.B; Sistemas: 5.A y 7.B; Fourier: 5.B; Laplace: 5.B). | Cada ítem perdido rehecho bien una vez. A dormir antes de medianoche. |

### Martes 2026-12-01 (hasta las 14:30) — cerrar, no abrir

| Hora | Qué | Entregable |
|---|---|---|
| 09:00–09:30 | **Único extra:** Z, sucesión por paridad y región de convergencia (guía `04` §4.2 receta + ejemplo guiado 3). Si el lunes quedó algo de los ítems 1–9 sin cerrar, esta media hora va para eso y el extra no se hace. | **4.A** (parcial 2025 Tema 1). |
| 09:30–11:30 | **Una vuelta rápida a los cuatro ejercicios**, un ítem a) de cada uno en limpio y con reloj: Fourier 5.B (parcial 2025 Tema 2), Laplace 5.B (parcial 2024-2C), Sistemas 5.A (parcial 2015-05-29 Tema 2 = repaso 2026 F), Z 9.B (1er recuperatorio 2024-2C). | Cuatro ítems bien. Lo que falle se anota en una hoja de "ojo con". |
| 11:30–12:30 | "Resumen en una página" y "Errores típicos" de las cuatro guías + [machete](machete.html). Escribir de memoria lo que **no** está en el ayudamemoria: regla par/impar, $C_n=\frac12(a_n-j\,b_n)$, dónde evaluar la serie para sumar, casos de fracciones simples (incluido polo doble), receta de $k$, "una $z$ afuera". | La hoja escrita de memoria. |
| 12:30–13:15 | Almuerzo. | |
| 13:15–14:30 | Releer el tablero de `06` y la hoja de "ojo con". **Nada nuevo.** | Cortar a las 14:30. Comer algo, ducha, viaje. |

**En el examen:** hacé primero el ítem a) de cada ejercicio, que son los cuatro puntos de receta,
y dejá la respuesta temporal de Sistemas para cuando tengas el resto escrito. Controlá dos veces el
$k$ de Sistemas antes de seguir: si está mal, arrastra los otros dos puntos. En Z hacé siempre la
verificación: te dice si el punto está bien antes de entregar.

## Qué cambió respecto del plan anterior

- **Se perdieron jueves, viernes y sábado.** De ≈ 30 h quedan ≈ 20, y el punto de partida es cero.
- **El objetivo pasa a ser 6**, con los 10 ítems del parcial 2026 como único temario. Cae todo lo
  que salió en 2025 pero no en 2026 (media onda, espectro, convolución, $G$ desde la ecuación
  diferencial), salvo la paridad de Z como extra del martes.
- **Un solo simulacro** (el otro tema del parcial 2026, lunes a la tarde) en lugar de dos.
- **Orden del parcial, a pedido de Lucho** (2026-11-29): Fourier → Laplace → Sistemas → Z. Laplace
  antes que Sistemas tiene sentido porque la respuesta temporal es fracciones simples y tabla. El
  riesgo es el de octubre (Z sin tiempo), por eso Z tiene hora fija de arranque: lunes 13:15.
- **El control de cada tema se hace con el parcial que rendiste**, ejercicio por ejercicio, en
  lugar de un diagnóstico aparte.

---

*Generado el 2026-11-29 con: MATERIA.md (1er recuperatorio el 2026-12-01), examenes/INDICE.md
(18 hojas; las dos del 2026-10-06 definen el temario), estrategia.md (2026-09-10, anterior al
parcial 2026), las recetas y los "tu turno" de las guías `apuntes/md/01–06`, registro.md (vacío),
plan.md anterior (2026-11-26), que-saltear.md (no existe), input del usuario (no arrancó; domingo
desde las 17, lunes completo, martes hasta las 17).*
