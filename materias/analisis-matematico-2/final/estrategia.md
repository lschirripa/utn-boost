# Estrategia — Final de Análisis Matemático II

> **Mesa objetivo:** **miércoles 2026-12-16** (2º intento; el del 2026-09-29 se rindió y se desaprobó).
> **Actualizado:** 2026-12-07 → quedan **9 días**, con el último recuperatorio del 1P de
> Análisis Numérico el 15/12 y **2–3 h por día** declaradas para AM2.
> **Evidencia:** **26 finales reales** (2024-03-05 → 2026-12-01) indexados en
> [`examenes/INDICE.md`](examenes/INDICE.md). Todo lo que sigue sale de ahí, no de intuición.
> **Apuntes:** 7 guías "desde cero" en [`apuntes/md/`](apuntes/md/) (generadas el 2026-12-07),
> organizadas por familia de ejercicio de final.

---

## 0. Cómo leer este documento

§1 la regla de aprobación · §2 qué cae (frecuencias sobre 26 finales) y qué cambió en las dos
últimas mesas · §3 con qué material se cubre cada tema · §4 banco de problemas tipo ·
§5 checklist teórico · §6 cómo se convierte en días ([`plan.md`](plan.md)).

**Diagnóstico en una línea:** los dos prácticos siguen saliendo de flujo y circulación, pero
**el teórico obligatorio se mudó a varias variables** (derivada direccional, función implícita,
plano tangente) y a los V/F dobles; ese bloque es exactamente el que el plan de septiembre dejó
afuera, y es la brecha a cerrar ahora.

> **Actualización 2026-12-07 — dos finales nuevos (2026-09-29 y 2026-12-01) y un intento fallido.**
>
> 1. **El patrón de prácticos se confirma.** En las dos mesas hubo flujo (los dos resolubles
>    por Gauss: semiesfera abierta con tapa; esfera ∩ cono en el 1er octante) y circulación
>    (Green en las dos, Stokes en diciembre). Flujo pasa a 25/26 y circulación a 24/26.
> 2. **El teórico cambió.** De febrero a julio de 2026 el inciso (a) era *enunciar* Green, Gauss
>    o Stokes. En septiembre fue **definir derivada direccional y su relación con el gradiente**
>    (+ calcularla por definición en `x³/(x²+y²)`); en diciembre, **condiciones suficientes del
>    teorema de la función implícita** (+ verificar y derivada direccional máxima). Ninguno de los
>    dos estaba entre los cuatro teóricos que se prepararon para septiembre.
> 3. **T2 ya es "dos V/F de temas distintos"** en 4 de las últimas 5 mesas (2026-05-19,
>    2026-07-14, 2026-09-29, 2026-12-01). En las dos últimas: plano tangente + conservativo, y
>    ecuación diferencial de una familia + signo de un flujo. Para que T2 cuente hay que tener
>    amplitud, no un tema solo.
> 4. **Green viene con una EDO adentro.** `2026-09-29 P4`: el borde de la región es la solución
>    de una EDO de 2º orden con condiciones iniciales. `2026-12-01 P4`: el borde es la curva del
>    haz ortogonal a `y² = Cx⁴` por `(1,1)`. Sin EDO no se llega a plantear la región: EDO deja de
>    ser «el tercer práctico de respaldo» y pasa a ser **herramienta del segundo**.
> 5. **P1 fue de varias variables en las dos mesas** (composición + plano tangente dado →
>    dirección de máxima; plano tangente ⊥ recta tangente a una curva). Derivada direccional /
>    gradiente aparece en las **últimas 3 mesas seguidas**, como T y como P.
> 6. **Brecha de apuntes cerrada:** ya no se depende de los machetes para el bloque del 1P. Las 7
>    guías cubren todos los ítems de los 26 finales, cada uno con su resolución.

---

## 1. La regla que define TODA la estrategia

En el encabezado de los 26 finales, sin excepción:

> *Condición de aprobación (6 puntos): tres ejercicios correctamente resueltos
> (**uno de T1 o T2** y **dos de P1, P2, P3 o P4**).*

| Lo que hay que hacer | Lo que NO hay que hacer |
|---|---|
| **1 teórico** de los 2 → elegís el que sabés | Saber los dos teóricos |
| **2 prácticos** de los 4 → elegís los dos mejores | Resolver los cuatro |
| **3 de 6 ítems** | 6 de 6 |

Estructura por posición (no es rígida, pero en 2026 se estabilizó así):

| Posición | Qué cayó en las últimas mesas |
|---|---|
| **T1** | (a) enunciar / definir / indicar condiciones + (b) aplicarlo en un caso. 2026: Gauss, Green ×2, Stokes, demostrar `f'(X₀,ǔ) = ∇f·ǔ`, **definir derivada direccional** (sep), **función implícita** (dic) |
| **T2** | **dos V/F justificados**, de temas distintos entre sí |
| **P1** | varias variables (plano tangente, composición, implícita) o Stokes |
| **P2–P4** | un flujo, una circulación (Green con EDO adentro, o Stokes), y un tercero que rota: masa/volumen, EDO de 2º orden, extremos, área de superficie |

**Regla de oro para el día del examen:** los primeros 10 minutos son de lectura y descarte.
Marcá los 2 prácticos que resolvés y el teórico que escribís, y no vuelvas a mirar los otros tres.

---

## 2. Frecuencia real por tema (26 finales)

> **Actualización 2026-12-10:** se indexó el final del **2026-12-09** (el 27º). Las tablas de esta
> sección siguen contadas sobre 26; lo que ese final confirma y lo que cambia para el 16 está en el
> **Anexo D**.

«Presencia» = en cuántos de los 26 exámenes aparece al menos un ítem del tema.
Escala: 🔴 ≥ 85% · 🟠 50–84% · 🟡 25–49% · ⚪ < 25%.

| Prioridad | Tema | Presencia | Últimas 3 mesas (07-28 · 09-29 · 12-01) | Guía |
|---|---|---|---|---|
| 🔴 | **Flujo** (directo o Gauss) | **25/26 · 96%** | P · P · P+V/F | 01 |
| 🔴 | **Circulación / trabajo** (Green, Stokes, conservativo) | **24/26 · 92%** | P+V/F · P · P+P | 02 |
| 🔴 | **EDO** (1er o 2º orden, trayectorias ortogonales) | **24/26 · 92%** | P · dentro de Green · V/F + dentro de Green | 03 |
| 🟠 | **Teoremas integrales enunciados** (Green, Stokes, Gauss, cambio de variables) | ~20/26 · 77% | Stokes · — · — | 07 |
| 🟠 | **Plano tangente / recta normal** | 18/26 · 69% | — · V/F+P · P | 04 |
| 🟠 | **Gradiente** (máx/mín crecimiento, ⊥ a nivel) | 14/26 · 54% | T+P · T+V/F+P · T | 04 |
| 🟠 | **Derivación implícita** | 14/26 · 54% | P · — · **T** | 04 |
| 🟠 | **Integrales múltiples** (volumen, masa, área, cambio de variables) | 14/26 · 54% | — · P · — | 06 |
| 🟠 | **Conservativo / potencial / equipotenciales** | 14/26 · 54% | V/F · V/F · — | 02 |
| 🟡 | **Derivada direccional** (incl. por definición en función partida) | 12/26 · 46% | **T** · **T+P** · **T** | 04 |
| 🟡 | **Extremos** (Hessiano, absolutos, silla) | 12/26 · 46% | — · — · — | 05 |
| 🟡 | **Área de superficie** / integral de superficie escalar | 9/26 · 35% | — · — · — | 06 |
| 🟡 | **Curva en el espacio / punto regular** | 9/26 · 35% | — · — · P | 04 |
| 🟡 | **Regla de la cadena** | 8/26 · 31% | — · P · — | 04 |
| 🟡 | **Diferenciabilidad / continuidad / límite de función partida** | 8/26 · 31% | V/F · — · — | 04 |
| ⚪ | **Taylor grado 2 · aproximación lineal** | 6/26 · 23% | — · — · — | 05 |
| ⚪ | **Superficie parametrizada** | 2/26 · 8% | — | 04 |
| ⚪ | **Longitud de curva** | 1/27 | cayó por primera vez el `2026-12-09` (T2b, V/F) | 2P, apunte 06 |
| ⚪ | **Baricentro · momento de inercia · superposición** | **0/27** | **nunca cayeron en un final** | — |

### Lectura del patrón

1. **Núcleo duro: flujo + circulación + EDO.** Juntos dan los 2 prácticos en prácticamente
   cualquier mesa. La novedad es que **EDO ya no es opcional**: en las dos últimas mesas el Green
   no se podía ni plantear sin resolver antes una ecuación diferencial.
2. **Tema rey: flujo** (25/26). En las dos últimas mesas el camino fue Gauss; el cálculo real es
   una integral triple en cilíndricas o esféricas, así que el flujo arrastra la habilidad de
   plantear límites (guía 06, §coordenadas).
3. **El teórico es el punto débil.** Por frecuencia histórica mandan los enunciados de Green,
   Stokes y Gauss (77%), pero la **tendencia** de las tres últimas mesas es varias variables:
   derivada direccional cayó como teórico tres veces seguidas. La columna «últimas 3 mesas» pesa
   más que el porcentaje histórico para decidir qué teórico escribir primero.
4. **Comodines del tercer práctico:** masa/volumen, extremos, área de superficie, EDO de 2º orden
   suelta. Rotan; con «2 de 4» podés dejarlos en blanco.
5. **Podés ignorar sin culpa:** baricentro, momento de inercia, superposición. Longitud de curva
   cayó por primera vez el 2026-12-09 como V/F: alcanza con la fórmula (Anexo D).

### Problemas reciclados (el mayor retorno por minuto)

- **Implícita `xz + z + y + ln(z − xy) = 10` cerca de `(2,1)`:** `2024-05-10 P2` ≡ `2026-03-03 P2` ≡ `2025-07-29 T1a`. Tres veces en dos años.
- **Función partida tipo `xy²/(x²+y²)`: ¿diferenciable / admite plano tangente en el origen?:** `2024-03-05 T2b` ≡ `2025-12-16 T2b` ≡ `2026-07-28 T1b`; y su prima «derivada direccional por definición»: `2025-07-29 T2` ≈ `2026-09-29 T1`.
- **Direccional máxima / nula con implícita o composición:** `2024-10-09 P3` ≈ `2024-12-17 P3` ≈ `2026-07-28 P4` ≈ `2026-09-29 P1` ≈ `2026-12-01 T1b`.
- **Semiesfera abierta `z = √(4 − x² − y²)`:** `2025-02-11 P2` ≈ `2026-09-29 P3`.
- **Plano tangente ⊥ recta tangente a una curva paramétrica:** `2026-05-19 T2a` ≈ `2026-12-01 P1`.
- **Green con el borde saliendo de una EDO:** `2026-09-29 P4` ≈ `2026-12-01 P4`.
- **Circulación por `x+y+z = 2 ∩ x²+y² = y` con `Df` dada:** `2025-07-15 P1` ≡ `2025-12-02 P2`.
- **Flujo por paraboloide abierto orientado `z⁺`:** `2025-09-25 P2` ≈ `2025-12-09 P2` ≈ `2026-03-03 P4`.

---

## 3. Contraste con el material

| Tema | Material | Estado |
|---|---|---|
| Flujo | **guía 01** + machete §1 + `repaso/practica-flujo.md` + apuntes 2P 12–15 | ✅ |
| Circulación, Green, Stokes, conservativos | **guía 02** + machete §2 + apuntes 2P 08–11, 16 | ✅ |
| EDO, trayectorias ortogonales, líneas de campo | **guía 03** + machete §3 + `repaso/practica-edo1.md` + apuntes 2P 17–19 | ✅ |
| Direccional, gradiente, cadena, implícita, plano tangente, curvas, función partida | **guía 04** (antes: sólo machete del 1P) | ✅ **brecha cerrada el 2026-12-07** |
| Extremos, Taylor, aproximación lineal | **guía 05** | ✅ **brecha cerrada el 2026-12-07** |
| Integrales múltiples, cambio de variables, área de superficie | **guía 06** + machete §7 + apuntes 2P 01–05, 12, 13 | ✅ |
| Teóricos (enunciar, definir, demostrar) y V/F | **guía 07** + machete §8–§9 + flashcards | ✅ (faltaba todo lo de varias variables) |
| Resoluciones modelo | 12 resoluciones en `examenes/resueltos/` + respuestas oficiales 2024-07-23 | ✅ |
| Machete del final | `repaso/machete.md` — hecho sobre 24 finales | 🟠 le faltan función implícita (enunciado), definición de derivada direccional y los 4 V/F nuevos: **regenerar con `/machete` antes del 15/12** |
| Simulacros | 3 de septiembre (estilo feb–jul 2026) | 🟠 conviene uno nuevo con el esqueleto sep/dic (T1 de varias variables, T2 doble V/F, Green + EDO) |

**Criterio de las guías:** el final lo arma el jefe de cátedra, así que cada guía está ordenada
por *cómo aparece el tema en los finales* y resuelve los ítems reales; no sigue el material del
aula de la cursada (decisión de Lucho, 2026-12-07).

**Sobrecarga a evitar:** los 19 apuntes del 2P siguen ahí como consulta, pero no hay tiempo para
releerlos. De las guías, la 05 (extremos/Taylor) y la mitad de la 06 (área de superficie) son las
que menos rinden en 9 días: ver triaje en [`plan.md`](plan.md).

---

## 4. Banco de problemas tipo

Cada línea cita el examen exacto. Todos están resueltos en la guía indicada.

### 🔴 Núcleo — los que hay que poder hacer solo y con reloj

| # | Tipo | Practicar con | Guía |
|---|---|---|---|
| B1 | **Flujo por Gauss** (cuerpo cerrado; términos feos que mueren en la divergencia) | `2026-12-01 P3`, `2026-07-28 P1`, `2026-07-14 P2`, `2026-05-19 P3`, `2025-07-29 P4` | 01 |
| B2 | **Flujo por superficie abierta cerrando con tapa** | `2026-09-29 P3` (el que te tomaron), `2025-02-11 P2` | 01 |
| B3 | **Flujo directo** (paraboloide / cilindro / plano con orientación) + V/F de signo | `2026-12-01 T2b`, `2025-09-25 P2`, `2025-12-09 P2`, `2026-03-03 P4`, `2025-12-02 P4` | 01 |
| B4 | **Green** con campo que no se integra directo | `2026-07-28 P2`, `2025-12-09 P3`, `2026-07-14 P3` (curva abierta), `2026-05-19 T1b` (datos parciales) | 02 |
| B5 | **Green + EDO / haz ortogonal** (formato de las dos últimas mesas) | `2026-09-29 P4`, `2026-12-01 P4` | 02 + 03 |
| B6 | **Stokes** (curva intersección; a veces con `Df` o `rot f` dados) | `2026-12-01 P2`, `2026-07-14 T1b`, `2026-05-19 P1`, `2025-07-15 P1` ≡ `2025-12-02 P2`, `2025-07-29 P1` | 02 |
| B7 | **EDO de 2º orden** completa + condiciones | `2026-07-28 P3`, la de `2026-09-29 P4`, `2025-12-09 P4`, `2025-07-29 P2`, `2025-05-20 P4` | 03 |
| B8 | **EDO de 1er orden / familia de curvas / trayectorias ortogonales** | `2026-12-01 T2a`, la de `2026-12-01 P4`, `2026-03-03 P3`, `2026-05-19 T2b`, `2025-02-11 P3` | 03 |
| B9 | **Derivada direccional:** definir + por definición en función partida; máxima / nula | `2026-09-29 T1`, `2026-12-01 T1b`, `2026-07-28 P4`, `2025-07-29 T2` | 04 |
| B10 | **Implícita** (verificar hipótesis → derivadas → lo que piden encima) | `2026-12-01 T1`, `2026-03-03 P2` ≡ `2024-05-10 P2`, `2025-12-09 P1` | 04 |
| B11 | **Plano tangente** (paralelo a…, ⊥ a una recta, con composición) | `2026-12-01 P1`, `2026-09-29 P1`, `2026-09-29 T2a`, `2026-07-14 P1`, `2026-05-19 T2a` | 04 |

### 🟠 Alta — uno de cada fila si queda tiempo

| # | Tipo | Practicar con | Guía |
|---|---|---|---|
| B12 | **Conservativo:** hallar `g` / potencial / equipotencial / V/F en dominio con agujero | `2026-09-29 T2b`, `2026-07-14 P4`, `2025-12-09 T2b`, `2025-07-15 T2b` | 02 |
| B13 | **Masa / volumen** planteando límites | `2026-09-29 P2`, `2026-03-03 P1`, `2025-12-16 P1`, `2026-07-14 T2b` (V/F) | 06 |
| B14 | **Función partida:** diferenciabilidad en el origen (V/F reciclado) | `2026-07-28 T1b`, `2025-12-16 T2b`, `2026-02-24 T1a` | 04 |
| B15 | **Extremos:** clasificar por Hessiano / absolutos en región | `2026-07-14 T2a`, `2026-05-19 P4`, `2025-02-11 P1` | 05 |

### ⚪ Sólo si sobra tiempo

Área de superficie (`2026-05-19 P2`, `2025-07-29 P3`), Taylor grado 2 (`2025-09-25 P3`,
`2024-12-10 P2`), cambio de variables con `Área(D*)` (`2025-09-25 T2b`), superficie parametrizada
(`2025-02-11 T1b`), límite de función partida (`2024-10-09 T2a`).

> **Simulacros:** ya no quedan finales «a ciegas» (los 26 están resueltos en las guías). Para
> rendir con reloj: `/simulacro` genera uno nuevo con variantes; los simulacros 02 y 03 de
> septiembre sirven si no se rindieron.

---

## 5. Checklist teórico — el que decide si aprobás

**Sólo necesitás UNO de T1/T2**, pero no elegís cuál toman. Orden de estudio = tendencia reciente
primero, frecuencia histórica después. Tenés que poder **escribirlos**, no reconocerlos. Todos
están desarrollados en la guía 07 (texto modelo para la hoja + versión mínima + errores).

| ✔ | Teórico | Veces | Última vez | Qué exige exactamente |
|---|---|---|---|---|
| ☐ | **Derivada direccional** — definir; relación con el gradiente si `f` es diferenciable; demostrar `f'(X₀,ǔ) = ∇f(X₀)·ǔ` | 4 | **2026-09-29** | Definición como límite. Con la función partida al lado: se calcula **por definición**, no con el gradiente. |
| ☐ | **Función implícita** — condiciones suficientes para que `G(x,y,z) = 0` defina `z = g(x,y)` | 1 | **2026-12-01** | `G(P₀) = 0`, `G ∈ C¹` en un entorno, `G'_z(P₀) ≠ 0`; y las fórmulas de `g'_x`, `g'_y`. Nuevo en el dataset. |
| ☐ | **Stokes / teorema del rotor** — enunciar | 5 | 2026-07-28 | Con hipótesis y relación entre orientación de la curva y de la superficie. |
| ☐ | **Green** — enunciar con hipótesis y deducir la fórmula del área plana | 5 | 2026-05-19 | La deducción de `A = ½∮ x dy − y dx` va la mitad de las veces. |
| ☐ | **Gauss / divergencia** — enunciar con hipótesis | 4 | 2026-02-24 | Y si es aplicable en forma directa a una superficie **abierta**: no, hay que cerrarla. |
| ☐ | **Independencia de la trayectoria** — demostrar `∫_C ∇φ·ds = φ(Q) − φ(P)` | 5 | 2025-12-02 | Regla de la cadena sobre `φ(γ(t))` + Barrow. |
| ☐ | **Extremos** — definir máx/mín local, absoluto, punto silla; criterio del Hessiano | 5 | 2025-05-20 | «Defina X» + clasificar un caso. |
| ☐ | **Cambio de variables** en integrales dobles — enunciar; polares y su jacobiano | 4 | 2026-03-03 | A veces el jacobiano deducido, a veces `Área(D*)`. |
| ☐ | **Función potencial** — definir; condición necesaria de campo conservativo y su demostración | 4 | 2025-12-09 | Con líneas equipotenciales. |
| ☐ | **Punto regular** de curva y de superficie parametrizada — definir | 4 | 2025-02-11 | Definición + verificar en un caso. |
| ☐ | **Gradiente ⊥ conjunto de nivel** — demostrar | 2 | 2025-12-09 | Derivar `F(γ(u)) = cte` con regla de la cadena. |
| ☐ | **Diferenciabilidad / continuidad** — definir para `f: R² → R` | 3 | 2026-02-24 | Siempre con una función partida para analizar en el origen. |
| ☐ | **Regla de la cadena** en forma matricial — enunciar | 1 | 2024-12-03 | Con hipótesis. |

**Mínimo para sentarse a rendir:** los cinco primeros escritos en papel de memoria al menos dos
veces, más la técnica de V/F (guía 07): verdadero se demuestra o se calcula, falso se refuta con
la cuenta o un contraejemplo, y siempre se deja escrita la justificación.

### Los V/F que se repiten

- **Función partida en el origen:** ¿diferenciable? ¿admite plano tangente? (3 veces). Se resuelve
  con la definición, nunca con el gradiente.
- **Circulación nula sobre curva cerrada:** por conservativo o por Stokes con `rot f · n = 0`.
- **Campo conservativo en dominio con agujero** (`2026-09-29 T2b`): que `Q'_x = P'_y` no alcanza
  si el dominio no es simplemente conexo; ahí se exhibe un potencial.
- **Ecuación diferencial de una familia** (`2026-12-01 T2a`): derivar y eliminar la constante.
- **Signo de un flujo según la orientación** (`2026-12-01 T2b`).
- **Volumen dado por una integral iterada** (`2026-07-14 T2b`).

---

## 6. Cómo se convierte esto en días

El plan vivo está en [`plan.md`](plan.md) (recalculado el 2026-12-07). Esqueleto:

1. **Mar 8 → jue 10:** el núcleo de prácticos, una guía por día en ruta corta: flujo, circulación, EDO.
2. **Vie 11 → sáb 12:** varias variables y teóricos, que es donde se perdió septiembre.
3. **Dom 13:** simulacro cronometrado eligiendo 3 de 6.
4. **Lun 14 → mar 15:** huecos del simulacro y enunciados de memoria (el 15 se rinde AN).

---

## Anexo A — Fuera del dataset y equivalencias

- `2026-02-24_Final.pdf` trae en el encabezado `17/02/2026` **y** `24/02/2026`: examen reutilizado
  entre dos llamados. Vale como uno solo.
- La cátedra alterna **dos formatos de encabezado** (LaTeX y Word). Los dos finales nuevos son
  LaTeX; no cambia el temario.
- Los finales se publican en la página de exámenes tipo de la UDB Matemática poco después de cada
  mesa: conviene mirarla antes de cada llamado por si aparece uno nuevo (el 2026-12-07 la última
  publicada era la del 2026-12-01).

## Anexo B — Qué NO estudiar

- **Baricentro, momento de inercia, superposición de EDO:** 0 apariciones en 27 finales. (Longitud de curva dejó de estar en esta lista el 2026-12-09: ver Anexo D.)
- **Demostrar Green, Gauss o Stokes en sí mismos:** nunca los piden, sólo enunciarlos.
- **Resolver los 4 prácticos en el simulacro:** entrená para dejar dos en blanco.

---

## Anexo C — ¿Se puede predecir la mesa del 2026-12-16? (análisis de patrones, 2026-12-07)

> Escrito antes de conocer la 2ª mesa de diciembre. El **Anexo D** lo contrasta con esa mesa y
> reemplaza la tabla «Final esperado para el 16/12».

Se probaron las hipótesis una por una sobre los 26 finales del `INDICE.md` (similitud de tags
entre pares de exámenes, comparada contra el parecido promedio entre dos finales cualquiera, que
es 0,31). Con 26 exámenes sólo se detectan patrones fuertes: lo marcado «sugerente» puede ser azar.

### Lo que NO predice

| Hipótesis | Resultado |
|---|---|
| Los finales del mismo mes se parecen entre años (diciembre con diciembre) | **No.** Parecido 0,32 contra 0,31 de base. Ningún tema cae más en diciembre de forma confiable. |
| La 3ª mesa de diciembre se parece a la 3ª de diciembre del año anterior | **No.** 0,33 contra 0,31. |
| El final se parece al inmediatamente anterior | **No.** 0,30 contra 0,31. Lo que cayó en la mesa pasada no es ni más ni menos probable. |
| «Hace mucho que no cae, entonces toca» | **Casi nunca.** Los intervalos entre apariciones son irregulares en casi todos los temas. Excepciones: área de superficie (cada 3 mesas en promedio, nunca más de 6: van 4 sin caer) y el práctico de integrales múltiples (nunca faltó 3 mesas seguidas; faltó en la última). |
| Rachas del tipo de flujo o de la herramienta de circulación | **No.** El siguiente repite el tipo 44 % (flujo) y 28 % (circulación); por azar sería 41 % y 26 %. |

### Lo que SÍ predice

1. **Cupos fijos.** En los últimos 10 finales hubo siempre flujo, circulación, EDO y cálculo
   diferencial (10 de 10 cada uno). Es la base del plan y no cambia.
2. **2026 es más predecible que antes.** Los finales de 2026 se parecen entre sí 0,38; los de
   2024 y 2025, 0,28. Los más parecidos a las dos últimas mesas son `2026-07-14`, `2026-07-28` y
   `2026-05-19`. Practicar con finales de 2026 rinde más que con los viejos.
3. **Formato de los teóricos.** En las últimas 5 mesas el T2 trae V/F (en 2026 hubo V/F en 7 de 8
   finales; antes, en 8 de 18). El T1 fue «definir o enunciar + aplicar» en 7 de 8.
4. **Los enunciados teóricos de 2026 salen de una lista corta.** De los 12 que se pidieron en
   2026, 10 son Green (3), Gauss (2), Stokes (2), derivada direccional (2) y función implícita (1).
   Los otros dos: jacobiano de polares y «diferenciable ⇒ derivable». No hubo extremos, punto
   regular ni independencia de la trayectoria. Son los cinco del sábado 12.
5. **Teórico y práctico no repiten tema dentro del mismo examen** (el patrón más firme: 21
   coincidencias contra 35 esperadas, p ≈ 0,0001). Sirve el día del examen:
   - Green en el teórico → el práctico de circulación fue Stokes o no hubo (5 de 6).
   - Stokes en el teórico → el práctico fue Green o no hubo (4 de 4).
   - Gauss en el teórico → el práctico de flujo no fue por Gauss (4 de 4).
6. **Sugerente (4 casos): la 3ª mesa de un turno reusa moldes de la 1ª.** Parecido 0,36 contra
   0,31, y subiendo (0,33 en dic-2025; 0,54 en feb-2026). En dic-2025: Stokes con plano ∩ cilindro
   en P2 las dos veces, «definir + función partida» en T2 las dos veces. En feb-2026: Green +
   área, flujo por superficie abierta, implícita + plano tangente y aproximación lineal. Para el
   16: `2026-12-01` es el final a rehacer entero.
7. **Sugerente (4 casos): los teóricos de la 2ª y la 3ª mesa de un turno nunca compartieron tema**
   (por azar pasa 1 de cada 60 veces). Cuando se publique la 2ª mesa de diciembre de 2026, sus
   teóricos son los menos probables para el 16.

### Final esperado para el 16/12

Las probabilidades son frecuencias de 2026 (8 finales): orientan, no garantizan.

| Ítem | Lo más probable | Frecuencia en 2026 |
|---|---|---|
| T1 | Enunciar o definir + aplicar, de la lista de cinco | 7 de 8 con ese formato; 10 de 12 enunciados de la lista |
| T2 | Dos V/F de cuentas cortas (plano tangente, ED de una familia, conservativo, signo de un flujo, límites en cilíndricas) | 5 de las últimas 5 |
| Práctico de flujo | Por Gauss (cerrada, o abierta + tapa) | flujo 7 de 8; por Gauss las últimas 5 |
| Práctico de circulación | Green; con una EDO o un haz ortogonal adentro | Green 6 de 8; circulación (Green o conservativo) con EDO adentro 4 de 8 (3 de las últimas 4) |
| Práctico de cálculo diferencial | Plano tangente paralelo/perpendicular, o dirección de máxima con implícita o composición | 7 de 8 |
| Cuarto práctico (comodín) | Masa, volumen o área de superficie; si no, EDO suelta, Stokes o extremos | integrales múltiples 3 de 8 |

- **Si el T1 sigue en cálculo diferencial** (lo fue en las últimas 3 mesas), los enunciados de ese
  bloque que todavía no salieron en esta racha son diferenciabilidad (guía 07 §3) y gradiente
  perpendicular al conjunto de nivel (guía 07 §9). Es una apuesta, no un patrón medido: leerlos
  sólo si sobra tiempo el sábado.
- **Cada una de las dos últimas mesas trajo un ítem que no estaba en el dataset.** Va a haber
  alguno imposible de anticipar; para eso está la regla de elegir 3 de 6.

## Anexo D — La mesa del 2026-12-09 (2ª de diciembre) y qué se espera para el 16 (2026-12-10)

El final del 2026-12-09 se indexó el 2026-12-10 desde una foto. Todo lo de este anexo sale de
`examenes/INDICE.md` con los 27 finales.

### Qué tomaron

| Ítem | Qué pidieron | Molde |
|---|---|---|
| T1 | Definir derivada direccional + función partida `(x − y)³/(x²+y²)`: hallar el versor con derivada nula en el origen | Casi el T1 del `2026-09-29` (la mesa que rendiste) |
| T2a | V/F: `y = 1` es solución particular de `y' = 2x(y − 1)²` | Particular contra singular, como `2024-12-10 T1a` |
| T2b | V/F: longitud de la curva `2x² + z² = 2 ∩ y = x` | **Nuevo en el dataset** (0 de 26 hasta ahora) |
| P1 | Plano tangente al gráfico de `h(x,y) = f(x + y, x² − y³)` con `∇f` dado en un punto | Molde del `2026-09-29 P1` (composición) |
| P2 | Circulación por la frontera de un cuarto de corona, por Green | Campo casi igual al del `2026-09-29 P4`, esta vez **sin EDO adentro** |
| P3 | Circulación de un campo conservativo de `R³` sobre una hélice | `2024-07-30 P4`: sale por función potencial |
| P4 | Flujo por el paraboloide abierto `z = x²+y²`, `0 ≤ z ≤ 2` | Cuarta vez del grupo «paraboloide abierto» |

### Cómo le fue al Anexo C

| Predicción del 2026-12-07 | Resultado |
|---|---|
| Cupos fijos: flujo, circulación, EDO y cálculo diferencial | **Se cumplió** (11 de 11). La EDO vino sólo como V/F. |
| Los finales de 2026 se parecen entre sí | **Se cumplió.** Los dos más parecidos al del 9/12 son `2026-09-29` (0,62) y `2026-12-01` (0,56), contra 0,32 de base. Los prácticos se parecen sobre todo a los del `2026-07-14` (0,80). |
| T1 «definir + aplicar»; T2 con V/F | **Se cumplió.** El T2 fue dos V/F en las últimas 3 mesas. |
| Los enunciados salen de la lista corta | **Se cumplió:** derivada direccional, por tercera vez en cuatro mesas. |
| Teórico y práctico no repiten tema | **Se cumplió:** ninguna coincidencia. |
| Flujo por Gauss | **A medias:** superficie abierta, que sale por Gauss con tapa o directo. |
| Green con una EDO adentro | **No se cumplió:** Green vino solo y hubo una segunda circulación (campo conservativo). |
| Un ítem imposible de anticipar | **Se cumplió:** longitud de curva. |

### Qué cambia para el 16/12

Cada regla de esta lista se apoya en pocos casos (los turnos de tres mesas son 4). Orientan el
orden de estudio; no garantizan nada.

1. **Derivada direccional deja de ser el teórico más probable.** En los 4 turnos de tres mesas,
   los teóricos de la 2ª y la 3ª nunca compartieron tema. Lo menos probable para el 16: definir
   derivada direccional, el V/F «¿es solución de la EDO?» y longitud de curva. No se saca del
   plan: se escribe en cinco minutos y cayó en 3 de las últimas 4 mesas.
2. **Toca un enunciado de teorema integral.** En 27 finales nunca pasaron 4 mesas seguidas sin que
   el teórico pidiera enunciar Green, Gauss, Stokes o la independencia de la trayectoria. Ya van 3
   (`2026-09-29`, `2026-12-01`, `2026-12-09`).
3. **La 3ª mesa suele compartir un tema teórico con la 1ª** (3 de 4 turnos). Los teóricos del
   `2026-12-01` fueron función implícita, «ecuación diferencial de una familia» y el signo de un
   flujo.
4. **Sube el práctico de integrales múltiples.** Nunca faltó 3 mesas seguidas un práctico de masa,
   volumen o área, y ya faltó en las dos de diciembre. Área de superficie lleva 5 mesas sin caer,
   que es su máximo histórico. La guía 06 pasa de «fórmula + un ejemplo» a un bloque propio.
5. **EDO como práctico suelto:** lleva 3 mesas sin caer (en dos vino dentro de Green), una más que
   su máximo anterior. EDO en alguna forma hubo en las últimas 11 mesas.
6. **Aviso sobre «hace mucho que no cae»:** extremos lleva 4 mesas sin aparecer y su máximo era 3.
   La regla falla; por eso los puntos 2 y 4 mueven horas pero extremos sigue fuera del plan.
7. **Longitud de curva:** alcanza con la fórmula `L = ∫ ‖r'(t)‖ dt` y parametrizar la curva
   (apunte 06 del 2º parcial). Diez minutos.

### Final esperado para el 16/12 (reemplaza la tabla del Anexo C)

| Ítem | Lo más probable | Respaldo |
|---|---|---|
| T1 | Enunciar o definir + aplicar. En orden: (1) Green con la fórmula del área, Gauss o Stokes; (2) función implícita o diferenciabilidad; (3) cambio de variables o jacobiano de polares | Regla de las 4 mesas; 1ª y 3ª comparten tema en 3 de 4 turnos; cambio de variables cayó en 2 de las 4 terceras mesas |
| T2 | Dos V/F de cuentas cortas | Las últimas 3 mesas; 5 de 9 en 2026 |
| Práctico de flujo | Por Gauss, cerrada o abierta con tapa | Flujo en 26 de 27; Gauss o abierta con tapa en las últimas 6 |
| Práctico de circulación | Green (práctico en las últimas 5 mesas) o Stokes; puede traer una EDO adentro | EDO adentro en 2 de las últimas 3 |
| Práctico de cálculo diferencial | Plano tangente, composición o implícita | 8 de 9 en 2026 |
| Cuarto práctico | Masa, volumen o área de superficie; si no, EDO de 2º orden suelta | Puntos 4 y 5 |

- **Finales para rehacer enteros:** `2026-12-01` (1ª mesa del turno) y `2026-07-14` (el de
  prácticos más parecidos). El `2026-12-09` se usa como simulacro con reloj.
- **Sigue valiendo** la pista del día del examen: si el teórico trae Green, el práctico de
  circulación suele ser Stokes; si trae Stokes, Green; si trae Gauss, el flujo no sale por Gauss.

---

_Generado el 2026-09-09 y actualizado el 2026-12-07 (26 finales, intento del 2026-09-29
desaprobado, 7 guías nuevas) · Fuentes: `examenes/INDICE.md` (26 finales), `apuntes/md/` (7 guías),
`registro.md`, `repaso/machete.md`, `segundo-parcial/apuntes/md/` (19 apuntes),
`carrera/datos/calendario.json`. Anexo C: análisis de patrones del 2026-12-07 sobre `examenes/INDICE.md`. Anexo D: agregado el 2026-12-10 con el final del 2026-12-09 (27 finales)._
