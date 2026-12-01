# Plan de estudio — 1er recuperatorio del primer parcial · Análisis Numérico

> Examen: **martes 2026-12-01, salís a las 17:00** · Hoy: martes 2026-12-01, 03:00 ·
> **14 horas hasta salir**, de las cuales ≈ **5 h de estudio real**: 09:00–14:45.
> Restricciones declaradas: Fourier y Laplace vistos; a las 03:00 quedaste en fracciones simples (guía `02` §9).
> Dormís y arrancás a las 09:00.
> Material: [`06` El parcial 2026 resuelto](../apuntes/html/06-parcial-2026-resuelto.html) ·
> [`01` Fourier](../apuntes/html/01-fourier-desde-cero.html) ·
> [`02` Laplace](../apuntes/html/02-laplace-desde-cero.html) ·
> [`03` Sistemas estables](../apuntes/html/03-sistemas-estables-desde-cero.html) ·
> [`04` Transformada Z](../apuntes/html/04-transformada-z-desde-cero.html) ·
> [machete](machete.html).
> Se lleva al examen: el ayudamemoria oficial (págs. 1–3) y la tabla de integrales.

---

## ⚠️ No entra todo: se estudia para llegar a 6

Tenés **5 puntos vistos** (Fourier 3, Laplace 2) y 5 horas. Entran **3 puntos seguros más y 1 a medias**;
se aprueba con 6.

| # | Ítem | Costo | Cuándo |
|---|---|---|---|
| 1–3 | Fourier: completar y desarrollar, pase a $C_n$, sumar una serie | hecho | ✅ |
| 4–5 | Laplace: integral impropia y transformada con álgebra | hecho | ✅ |
| 6 | Z: ecuación en diferencias de 1er orden con verificación | ≈ 1 h 15 | 09:30 |
| 7 | Z: suma de una serie evaluando $X(z)$ | ≈ 30 min | 10:45 |
| 8 | Sistemas: hallar $k$ | ≈ 1 h | 11:30 |
| 9 | Sistemas: respuesta temporal al escalón | ≈ 1 h 15, a medias | 13:15 |
| 10 | Sistemas: corte por el eje real o módulo gráfico | | ❌ se cae; en el examen se intenta con el machete §3.3 y §3.7 en la cabeza |

**Lo que se cae además:** el control con el otro tema del parcial 2026 y la segunda vuelta. De la
respuesta temporal se hace **un solo ejercicio** siguiendo la resolución, no dos.

**Regla de trabajo:** receta, un ejemplo guiado y un "tu turno" en papel. Nada más por ítem.

## Plan hora por hora

### Martes 2026-12-01 (09:00 → 14:45)

| Hora | Qué | Entregable |
|---|---|---|
| 03:00 | **A dormir ya.** Fracciones simples se retoma a las 09:00 con la cabeza descansada; seis horas de sueño valen más que media hora de lectura a esta hora. | |
| 09:00–09:30 | **Fracciones simples, solo lo mínimo** (guía `02` §9.2 receta + ejemplo guiado 12, raíces simples con tapado). Es lo único que necesita Z. | Saber hacer el tapado. |
| 09:30–10:45 | **Z, ecuación en diferencias** (guía `04`): §3 solo la geométrica (5 min) → §8.2 "una $z$ afuera" + ejemplo guiado 8 → §9.2 receta + ejemplo guiado 10. | **9.A** (parcial 2025 Tema 2) en papel, con la verificación de $x(2)$. |
| 10:45–11:15 | **Z, suma de una serie** (guía `04` §5.2 + ejemplo guiado 5). | **5.A** (parcial 2025 Tema 1). Z cerrado: 2 puntos. |
| 11:15–11:45 | **Z, sucesión por paridad y región de convergencia** (guía `04` §4.2 receta + ejemplo guiado 3). Es el ítem de Z que el parcial 2026 **no** tomó y los dos recuperatorios anteriores rotaron hacia lo que el parcial no había tomado. | **4.A** (parcial 2025 Tema 1). Leer además la secuencia finita en el machete §4.4 (5 min). |
| 11:45–12:30 | **Sistemas, hallar $k$** (guía `03`): §3.2 polos y ceros → §4.2 tabla de los seis casos (mirarla) → §5.2 receta + ejemplo guiado 5. | **5.B** (parcial 2022-10-11 = Ej3 a del Tema 2 de 2026, da $k=6$). |
| 12:30–13:15 | Almuerzo. | |
| 13:15–14:30 | **Sistemas, respuesta temporal** (guía `03` §7.3 receta + ejemplo guiado 9, y los ejemplos 13 y 14 de la guía `02` §9 para raíz doble y complejas). | **7.C** siguiendo la resolución paso a paso (da $y(t)=3-3\cos(t)e^{-4t}+5\operatorname{sen}(t)e^{-4t}$). Si no cierra, igual sabés plantear $Y=G\cdot\frac1s$ y las fracciones: eso ya suma. |
| 14:30–15:00 | **Los ítems baratos que un recuperatorio suele rotar**, solo la receta en el [machete](machete.html): espectro de amplitudes (§1.1, último punto; salió en los dos recuperatorios anteriores), transformar una integral de convolución (§2.5), potencias de seno y coseno (§2.4), entrada $e^{-at}$ y tipo de respuesta (§3.1 y §3.5), corte por el eje real (§3.3). | **Se corta a las 15:00.** Comer, ducha. |
| 17:00 | Salís. Llevás el ayudamemoria oficial y la tabla de integrales. | |

**En el examen:** primero Fourier y Laplace (lo que estudiaste con más tiempo), después Z, después
hallar $k$. Controlá el $k$ dos veces. De la respuesta temporal escribí siempre el planteo aunque no
llegues al final. En Z escribí la verificación.

## Qué cambió respecto del plan anterior

- **La noche rindió menos de lo planeado:** a las 03:00 estaban Fourier y Laplace; Z y hallar $k$ pasan
  a la mañana.
- **Cae el ítem b de Sistemas** y el control con el otro tema del parcial 2026.
- **La respuesta temporal se reduce** a un ejercicio guiado después del almuerzo.
- **Vuelve Z por paridad** (30 min) y se agrega media hora final de ítems baratos, por la comparación
  parcial → recuperatorio de 2024-2C y 2025-1C: el recuperatorio conserva el núcleo de cada ejercicio y
  rota los ítems secundarios hacia lo que el parcial no tomó. El corte se corre a las 15:00.

---

*Generado el 2026-12-01 con: MATERIA.md (1er recuperatorio el 2026-12-01), examenes/INDICE.md
(18 hojas; las dos del 2026-10-06 definen el temario), estrategia.md (2026-09-10, anterior al
parcial 2026), las recetas y los "tu turno" de las guías `apuntes/md/01–06`, registro.md (vacío),
plan.md anterior (2026-11-30), que-saltear.md (no existe), input del usuario (martes 03:00, va por fracciones simples de Laplace).*
