# Extremos, Taylor y aproximación lineal desde cero — para el final

> Fuentes: `examenes/INDICE.md` (26 finales, tags `#Extremos`, `#Taylor` y `#AproximacionLineal`: 23 ítems); resoluciones de `examenes/resueltos/`: `2024-07-23_respuestas-oficiales.pdf` (T1b y T2b, respuestas oficiales de cátedra), `2024-03-05_resuelto.pdf` (T1b), `2024-07-30_resuelto.pdf` (T1), `2025-02-11_resuelto.pdf` (P1), `2025-07-29_resuelto.pdf` (T1b, examen corregido), `2026-02-10_resuelto-sylvina.pdf` y `2026-02-10_resuelto-fotos/` (P1, examen corregido) y `2026-05-19_resuelto-sylvina.pdf` (P4); `repaso/machete.md` §5.3, §5.4, §6 y §9; `repaso/formulario.md` §1 y §3; `simulacros/2026-09-28-simulacro-02.md` (P4); `../primer-parcial/repaso/machete.md` §5, §7 y §9; resoluciones de cátedra de `../primer-parcial/examenes/resueltos/` (1P 2018-10-05, 2019-10-11, 2022-10-12 y 2022-12-16). Todos los resultados verificados con sympy. Generado 2026-12-07.
>
> **Cómo usarla:** leé de arriba abajo. Los **Ejemplos guiados** son ítems reales de final resueltos a la vista: rehacé cada cuenta con lápiz. Los **Tu turno** se hacen en papel y **sin mirar**; la corrección está plegada (el enunciado va en texto plano en el título desplegable, porque ahí no se renderizan fórmulas). Tiempo total: ≈ 4 h. Si solo tenés 90 minutos, seguí la ruta corta de acá abajo.
>
> **Qué sale de los finales y qué es agregado mío:** los enunciados son los del `INDICE.md`; la notación ($f'_x$, $f''_{xx}$, $Hf$, $E(X_0,\delta)$), la forma de presentar y los resultados de contraste salen de las resoluciones de cátedra y de exámenes corregidos. Son agregados míos: las explicaciones "en criollo", la justificación de por qué funciona el criterio del Hessiano (§2.2), la redacción de las definiciones donde el repo no tenía una de cátedra (punto silla, estricto/amplio: matemática estándar), el teorema de Weierstrass como justificación de existencia (la resolución de 2026-05-19 lo nombra), las figuras y el **Checkpoint**, armado con ítems de primeros parciales resueltos por la cátedra (declarado ahí). En el examen **no se permite ningún material**: todo lo de esta guía va de memoria.

---

> **🧭 Ruta corta (si solo hay 90 minutos para este tema)**
>
> - **Leyenda de los "tu turno":** 🔴 obligatorio · 🟠 hacelo si sobra tiempo · ⚪ extra (ítems de 1er parcial con resolución de cátedra, o casi no se toma).
> - **Leé, en este orden (≈ 45 min):** §0 (5 min) → §1.2 las definiciones, **de memoria** (10 min) → §2.1 y §2.3 + Ejemplo guiado 1 (10 min) → §3.1–§3.2 + Ejemplo guiado 3 (8 min) → §4.1–§4.2 + Ejemplo guiado 5 (7 min) → §6.1 + Ejemplo guiado 8 (5 min).
> - **Hacé, sin mirar (≈ 45 min):** **1.A** y **1.B** (definiciones escritas, 5 min) · **2.B** (`2025-05-20 T1`: enunciar el criterio + hallar $a$ + clasificar, 10 min) · **3.A** (`2025-02-25 T2`, 5 min) · **2.A** (`2024-07-30 T1b`, 7 min) · el Ejemplo guiado 5 rehecho en blanco (`2026-05-19 P4`, 8 min) · **6.A** (`2026-03-03 P2`, el ejercicio más reciclado del dataset, 10 min).
> - **Salteá:** §2.2 (el porqué), §5 completo salvo la tabla de lectura de §5.2 (Taylor no cayó en 2026), todos los ⚪ y el Checkpoint.
> - **Para qué te sirve en el examen:** este tema te da el **teórico** cuando T1 o T2 es "defina … y clasifique" (5 finales) o un V/F de extremos, y un **práctico corto** (10–15 min) cuando cae "analizar y clasificar extremos" o una aproximación lineal. No es el tema para blindar como práctico fijo: en las tres últimas mesas no apareció (ver §0).

## 0. Qué te toman

De los 26 finales (2024-03-05 → 2026-12-01), **16 traen algo de esta guía**: extremos en 12, y Taylor o aproximación lineal en otros 4. Son 23 ítems, que se reparten en siete familias:

| Familia | Qué te piden, con las palabras del enunciado | Veces | Ítems | Sección |
|---|---|---|---|---|
| **A. Definir** | "Defina máximo local y mínimo global", "defina mínimo absoluto", "defina máximo relativo", "defina punto silla", "enuncie el criterio del Hessiano" | 5 | `2024-07-23 T2a` · `2024-07-30 T1a` · `2024-12-17 T1a` · `2025-02-25 T2a` · `2025-05-20 T1a` | §1, §2.1 |
| **B. Hallar y clasificar con el Hessiano** | "Analice y clasifique extremos locales", "puntos de máximo local y de silla", V/F "no tiene máximos locales", "halle $a$ para que el plano tangente sea horizontal y clasifique" | 4 | `2024-07-30 T1b` · `2025-02-11 P1` · `2025-05-20 T1b` · `2026-07-14 T2a` | §2 |
| **C. El Hessiano no decide (o no existe)** | "Muestre que admite punto silla", "demuestre que presenta mínimo absoluto, ¿estricto o amplio?", "¿alcanza un extremo relativo en $(0,0)$?", V/F "mínimo global" | 5 | `2024-07-23 T2b` · `2024-12-17 T1b` · `2025-02-25 T2b` · `2025-07-15 T1b` · `2025-12-16 P4` | §3 |
| **D. El extremo (o el Hessiano) es dato** | V/F donde te dicen "admite máximo local en…" o te dan $Hf$ y hay que usar $\nabla f=\bar 0$ | 2 | `2024-03-05 T1b` · `2024-07-23 T1b` | §1.3, §2 |
| **E. Extremos absolutos en un conjunto cerrado y acotado** | "Extremos relativos y absolutos de $f$ en $D: x^2+y^2\le 4$", "valores máximo y mínimo de $f$ en $[0,\pi]$" | 2 | `2026-05-19 P4` · `2025-07-29 P2` | §4 |
| **F. Taylor de grado 2** | Te dan el polinomio (o los datos) y hay que leer $f$, $\nabla f$, $Hf$: clasificar, aproximar, armar un plano tangente | 3 | `2024-12-10 P2` · `2025-07-29 T1b` · `2025-09-25 P3` | §5 |
| **G. Aproximación lineal** | "Calcule mediante una aproximación lineal conveniente", "fórmula de aproximación lineal" | 2 | `2026-02-10 P1` · `2026-03-03 P2` (≡ `2024-05-10 P2`, que no pedía este inciso) | §6 |

**Dónde cae.** En 9 finales el tema está en un **teórico** (y en 5 de ellos el T entero es "defina + aplique a un caso": toda la familia A viene con un inciso b de las familias B o C). En 8 finales está en un **práctico**. No tiene posición fija.

**Qué cambió en 2026.** Los cinco "defina…" son todos de 2024–2025: en 2026 no hubo ninguno, y tampoco hubo Taylor. Lo que cayó en 2026 fue: aproximación lineal dos veces (`2026-02-10 P1`, con una EDO de primer orden adentro, y `2026-03-03 P2`, con la implícita reciclada), extremos absolutos en un disco (`2026-05-19 P4`) y un V/F de clasificación (`2026-07-14 T2a`). O sea: en 2026 el tema pasó **del teórico de definición al práctico corto y al V/F**.

**Las dos últimas mesas.** Ni `2026-09-29` ni `2026-12-01` traen ítems de esta guía (tampoco `2026-07-28`). El ítem de primer parcial de esas mesas fue derivada direccional, función implícita y plano tangente. Tres mesas seguidas sin ningún ítem de esta guía es la racha más larga del dataset (antes, a lo sumo dos); no alcanza para predecir nada, pero sí para decidir prioridades: **dominá §1–§4 como teórico de reserva y como práctico corto, y no gastes más que la ruta corta** si venís justo.

## 1. La idea en criollo y las definiciones que se piden textual

### 1.1 Qué es un extremo

Pensá el gráfico de $z=f(x,y)$ como un terreno. Un **máximo local** es la punta de un cerro: parado ahí, todo lo que tenés **cerca** está igual o más abajo. Un **mínimo local** es el fondo de un pozo. "Local" (o "relativo": la cátedra usa las dos palabras como sinónimos) quiere decir que solo comparás con los vecinos. "Absoluto" (o "global") quiere decir que comparás con **todo** el dominio: el cerro más alto de todo el mapa.

Un **punto silla** es un paso de montaña: el terreno está plano en ese punto, pero si caminás en una dirección subís y en otra bajás. No es extremo.

![Curvas de nivel de un mínimo, un máximo y un punto silla](../img/05-fig1-tipos-de-punto-critico.png)

### 1.2 Las definiciones, como hay que escribirlas (familia A)

Esto es lo que se pide en `2024-07-30 T1a`, `2024-12-17 T1a`, `2025-02-25 T2a` y `2024-07-23 T2a`. Aprendelas con los cuantificadores: "para todo", "existe". Sea $f: D\subseteq\mathbb R^n\to\mathbb R$ y $X_0\in D$. $E(X_0,\delta)$ es el entorno de centro $X_0$ y radio $\delta$ (todos los puntos a distancia menor que $\delta$ de $X_0$).

| Nombre | Definición |
|---|---|
| **Máximo local** (o relativo) en $X_0$ | Existe $\delta>0$ tal que $f(X)\le f(X_0)$ para todo $X\in E(X_0,\delta)\cap D$ |
| **Mínimo local** (o relativo) en $X_0$ | Existe $\delta>0$ tal que $f(X)\ge f(X_0)$ para todo $X\in E(X_0,\delta)\cap D$ |
| **Máximo absoluto** (o global) en $X_0$ | $f(X)\le f(X_0)$ para todo $X\in D$ |
| **Mínimo absoluto** (o global) en $X_0$ | $f(X)\ge f(X_0)$ para todo $X\in D$ |
| **Estricto** | La desigualdad es estricta para todo $X\ne X_0$ (el valor extremo se alcanza **solo** en $X_0$) |
| **Amplio** (no estricto) | La igualdad $f(X)=f(X_0)$ se da también en otros puntos (del entorno si es local, del dominio si es absoluto) |
| **Punto crítico** (o estacionario) | $X_0$ interior a $D$ con $\nabla f(X_0)=\bar 0$. También son candidatos los puntos donde $\nabla f$ no existe |
| **Punto silla** | Punto crítico ($\nabla f(X_0)=\bar 0$) que **no** es extremo local: en todo entorno de $X_0$ hay puntos con $f(X)>f(X_0)$ y puntos con $f(X)<f(X_0)$ |

Así la escribe la cátedra (resolución del 1er parcial 2019-10-11, T2): *"Siendo $f: A\subseteq\mathbb R^n\to\mathbb R$, $A$ abierto, se dice que $f$ tiene un máximo local en $\bar x_0\in A$ si existe $\delta\in\mathbb R^+$ tal que $f(\bar x_0)\ge f(\bar x)\ \ \forall \bar x\in E(\bar x_0,\delta)$."* Si el dominio es abierto, el "$\cap D$" sobra (achicando $\delta$ el entorno queda adentro).

Tres cosas que se confunden:

- **Punto** de máximo es $X_0$ (dónde); **valor** máximo es $f(X_0)$ (cuánto). "Admite un valor máximo local 3 en el punto $(1,2)$" significa $f(1,2)=3$.
- Todo extremo absoluto es local; al revés no (Ejemplo guiado 1: mínimo local que no es absoluto).
- "Extremo" = máximo o mínimo. Un punto silla **no** es extremo.

**Cómo reconocerlo:** "defina…" como inciso a de T1 o T2; el inciso b siempre es un caso concreto (§2 o §3), y el teórico cuenta entero solo con los dos.

**Errores que cuestan el ítem:** olvidar el "existe $\delta>0$" en la definición local (queda escrita la de absoluto); definir punto silla como "$\det Hf$ negativo" (eso es un criterio, no la definición); no decir de dónde a dónde va $f$ ni quién es $X_0$.

### 1.3 Por qué el gradiente se anula (condición necesaria)

> **Condición necesaria.** Si $f$ es diferenciable en $X_0$, $X_0$ es interior al dominio y $f$ tiene un extremo local en $X_0$, entonces $\nabla f(X_0)=\bar 0$.

En criollo, para dos variables: si $(x_0,y_0)$ es la punta del cerro, también es la punta de cualquier **corte** del cerro. Dejá $y=y_0$ fijo: la función de una variable $g(x)=f(x,y_0)$ tiene un máximo en $x_0$, así que $g'(x_0)=0$ (Análisis I). Pero $g'(x_0)$ es justamente $f'_x(x_0,y_0)$. Lo mismo con $x$ fijo da $f'_y(x_0,y_0)=0$.

Geométricamente: en un extremo el **plano tangente es horizontal**, $z=f(x_0,y_0)$. Por eso "plano tangente horizontal" en un enunciado (`2025-05-20 T1b`) se traduce a $\nabla f=(0,0)$.

La condición es **necesaria, no suficiente**: $\nabla f=\bar 0$ te da *candidatos*. Un candidato puede ser máximo, mínimo o silla; para decidir hace falta §2 o §3. Y hay extremos que **no** son puntos críticos:

- donde $f$ no es diferenciable (un pico, como $9-\sqrt{4x^2+2y^4}$ en el origen, `2025-02-25 T2b`);
- en la **frontera** del dominio, cuando el dominio es cerrado (§4).

> **En la hoja (familia D).** Cuando el enunciado te *da* el extremo ("$f$ admite máximo local en $(1,2)$", "$f(2,2)=5$ es extremo local"), la frase que vale puntos es: *"como $f$ es diferenciable y tiene un extremo local en un punto interior, $\nabla f(1,2)=(0,0)$"*. De ahí sale todo lo demás.

### Tu turno 1

<details>
<summary>🔴 <strong>1.A (2024-07-23 T2a)</strong> — Defina punto silla de un campo escalar f: U ⊂ ℝ² → ℝ.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Sea $f: U\subset\mathbb R^2\to\mathbb R$ diferenciable y $X_0=(x_0,y_0)$ interior a $U$. $X_0$ es un **punto silla** de $f$ si:

1. es punto crítico: $\nabla f(X_0)=(0,0)$, y
2. no es extremo local: para todo $\delta>0$ existen $X_1, X_2\in E(X_0,\delta)$ tales que

$$
f(X_1)<f(X_0)<f(X_2)
$$

Si agregás una línea de contexto, mejor: *"si además $f\in C^2$ y $\det Hf(X_0)<0$, el punto es silla (criterio del Hessiano)"*. Pero la definición es la de arriba: el inciso b de ese mismo final (Ejemplo guiado 4) es una silla con $\det Hf=0$, y solo se puede probar con la definición.

</details>

</details>

<details>
<summary>🔴 <strong>1.B (2024-07-30 T1a)</strong> — Para un campo escalar f: U ⊆ ℝⁿ → ℝ defina máximo local y mínimo global de f.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Sea $f: U\subseteq\mathbb R^n\to\mathbb R$ y $X_0\in U$.

**Máximo local.** $f$ alcanza un máximo local en $X_0$ si existe $\delta>0$ tal que

$$
f(X)\le f(X_0)\qquad\forall X\in E(X_0,\delta)\cap U
$$

**Mínimo global.** $f$ alcanza un mínimo global (absoluto) en $X_0$ si

$$
f(X)\ge f(X_0)\qquad\forall X\in U
$$

La diferencia que tiene que quedar a la vista: en el local hay un "existe un entorno"; en el global la desigualdad vale en **todo** el dominio. Coincide con la resolución del repo (`2024-07-30_resuelto.pdf`).

</details>

</details>

<details>
<summary>🟠 <strong>1.C (2024-12-17 T1a ≡ 2025-02-25 T2a)</strong> — a) Defina mínimo absoluto de f: D ⊆ ℝ² → ℝ en D. b) Defina máximo relativo de f: D ⊆ ℝ² → ℝ.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Son las mismas dos definiciones de 1.B con $n=2$ y cambiando el sentido de la desigualdad; se anotan juntas porque practicar una sirve para la otra.

**a)** $f$ presenta un mínimo absoluto en $(x_0,y_0)\in D$ si $f(x,y)\ge f(x_0,y_0)$ para todo $(x,y)\in D$. Es **estricto** si $f(x,y)>f(x_0,y_0)$ para todo $(x,y)\ne(x_0,y_0)$ y **amplio** si la igualdad se da también en otros puntos. (Tener a mano "estricto/amplio": el inciso b de `2024-12-17 T1` lo pregunta; está en el Ejemplo guiado 3.)

**b)** $f$ alcanza un máximo relativo en $(x_0,y_0)\in D$ si existe $\delta>0$ tal que $f(x,y)\le f(x_0,y_0)$ para todo $(x,y)\in E\big((x_0,y_0),\delta\big)\cap D$. (El inciso b de `2025-02-25 T2` es el Tu turno 3.A.)

</details>

</details>

<details>
<summary>🟠 <strong>1.D (2024-07-23 T1b, V/F)</strong> — La ecuación del plano tangente a la superficie z = f(x,y) + x² en el punto (1,2,4) es z = 2x + 2, sabiendo que f es de clase C²(ℝ²) y admite un valor máximo local 3 en el punto (1,2).</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — traducir el dato.** "Valor máximo local 3 en $(1,2)$" dice dos cosas: $f(1,2)=3$ y, como $f\in C^2$ es diferenciable y $(1,2)$ es interior, $\nabla f(1,2)=(0,0)$ (condición necesaria, §1.3).

**Paso 2 — la superficie.** $z(x,y)=f(x,y)+x^2$:

$$
z(1,2)=3+1=4\ \checkmark\qquad z'_x=f'_x+2x=0+2=2\qquad z'_y=f'_y=0
$$

**Paso 3 — plano tangente.**

$$
z=4+2(x-1)+0\cdot(y-2)=2x+2
$$

**Verdadero.** Coincide con la respuesta oficial de cátedra (`2024-07-23_respuestas-oficiales.pdf`), que hace exactamente estas cuatro líneas.

</details>

</details>

## 2. Puntos críticos y criterio del Hessiano

### 2.1 El enunciado (lo que pide `2025-05-20 T1a`)

**Criterio del Hessiano.** Sea $f:\mathbb R^2\to\mathbb R$ de clase $C^2$ y $P_0=(x_0,y_0)$ un punto crítico de $f$, es decir, $\nabla f(P_0)=(0,0)$. Sea la matriz Hessiana de $f$ en $P_0$ y su determinante:

$$
Hf(P_0)=\begin{pmatrix}f''_{xx}(P_0)&f''_{xy}(P_0)\\ f''_{yx}(P_0)&f''_{yy}(P_0)\end{pmatrix},\qquad \det Hf(P_0)=f''_{xx}\,f''_{yy}-\big(f''_{xy}\big)^2
$$

Entonces:

- si $\det Hf(P_0)>0$ y $f''_{xx}(P_0)>0$, $f$ tiene un **mínimo local** en $P_0$;
- si $\det Hf(P_0)>0$ y $f''_{xx}(P_0) < 0$, $f$ tiene un **máximo local** en $P_0$;
- si $\det Hf(P_0) < 0$, $P_0$ es un **punto silla** (no hay extremo);
- si $\det Hf(P_0)=0$, **el criterio no decide**.

Eso es el enunciado completo: hipótesis, matriz, determinante y los cuatro casos.

Como $f\in C^2$, las derivadas cruzadas son iguales ($f''_{xy}=f''_{yx}$, teorema de Schwarz) y por eso la matriz es simétrica. En `machete.md` esto mismo está escrito con $f_{xx}$ y $D$; acá uso $f''_{xx}$ y $\det Hf$, que es como lo escriben las resoluciones de cátedra (y porque $D$ en los enunciados suele ser el dominio).

### 2.2 Por qué funciona (agregado mío, salteable)

Cerca de un punto crítico el término lineal de Taylor no está ($\nabla f=\bar 0$), así que lo que manda es el término cuadrático (§5):

$$
f(x_0+\Delta x,\ y_0+\Delta y)-f(x_0,y_0)\approx\tfrac12\left(f''_{xx}\,\Delta x^2+2f''_{xy}\,\Delta x\,\Delta y+f''_{yy}\,\Delta y^2\right)
$$

Completando cuadrados (con $f''_{xx}\ne 0$):

$$
f''_{xx}\,\Delta x^2+2f''_{xy}\,\Delta x\,\Delta y+f''_{yy}\,\Delta y^2=f''_{xx}\left(\Delta x+\frac{f''_{xy}}{f''_{xx}}\,\Delta y\right)^2+\frac{\det Hf}{f''_{xx}}\,\Delta y^2
$$

- $\det Hf>0$ y $f''_{xx}>0$: dos cuadrados con coeficiente positivo. La diferencia $f(X)-f(P_0)$ es positiva para cualquier movimiento: **mínimo**.
- $\det Hf>0$ y $f''_{xx}<0$: los dos coeficientes negativos: **máximo**.
- $\det Hf<0$: los coeficientes tienen signo distinto. Moviéndote en una dirección sube y en otra baja: **silla**.
- $\det Hf=0$: hay una dirección en la que el término cuadrático vale cero y deciden los términos de orden 3 o 4, que el Hessiano no ve.

De acá sale un dato que sirve para los V/F: si $\det Hf>0$, entonces $f''_{xx}$ y $f''_{yy}$ **tienen el mismo signo** (su producto es mayor que $(f''_{xy})^2\ge 0$). Da lo mismo mirar uno u otro.

### 2.3 Receta

1. **Dominio y clase.** Decí que $f$ es $C^2$ (polinomio, o composición de funciones derivables) y que el dominio es abierto: entonces los extremos locales solo pueden estar en puntos críticos.
2. **Puntos críticos.** Planteá el sistema $f'_x=0$, $f'_y=0$. **Factorizá** antes de resolver y abrí en casos ("$x=0$ **o** $y=-1$"); cada caso se reemplaza en la otra ecuación. Descartá los que caen fuera del dominio.
3. **Hessiano general.** Calculá $f''_{xx}$, $f''_{xy}$, $f''_{yy}$ y armá $Hf(x,y)$ una sola vez.
4. **Evaluá en cada punto crítico**: $\det Hf$ y, si es positivo, el signo de $f''_{xx}$.
5. **Concluí punto por punto**, con el nombre (mínimo local / máximo local / punto silla) y el **valor** $f(P_0)$.
6. Si $\det Hf=0$, pasá a §3.

**Cómo reconocerlo:** "analice y clasifique extremos locales", "analizar la existencia de extremos", "puntos de máximo local y de silla", "no tiene máximos locales" (V/F), "clasifique el extremo".

**Errores que cuestan el ítem:**

- Dividir por una variable al resolver el sistema ($2x(y+1)=0\Rightarrow y=-1$ y te comiste $x=0$).
- Decir "$\det Hf<0$: no hay información". **$\det<0$ es silla**; el que no informa es $\det=0$.
- Clasificar mirando solo $f''_{xx}$ sin calcular el determinante.
- Evaluar el Hessiano en puntos que no son críticos o que están fuera del dominio.
- Olvidarse del valor $f(P_0)$ o de responder lo que pregunta el V/F.

> **En la hoja.** (1) "$f\in C^2(\mathbb R^2)$, busco puntos críticos: $\nabla f=(0,0)$" · (2) el sistema resuelto con todos los casos · (3) $Hf(x,y)$ · (4) una línea por punto con $\det Hf$ y $f''_{xx}$ · (5) "por el criterio del Hessiano, $f$ tiene … en … y vale …".

### Ejemplo guiado 1 — `2025-02-11 P1`

**Dada $T(x,y)=x^2y+y^2+x^2$, analice y clasifique extremos locales.**

**Paso 1 — dominio y clase.** $T$ es un polinomio: $T\in C^2(\mathbb R^2)$, dominio abierto. Los extremos locales, si existen, están en puntos con $\nabla T=(0,0)$.

**Paso 2 — puntos críticos.**

$$
T'_x=2xy+2x=2x\,(y+1)=0\qquad\qquad T'_y=x^2+2y=0
$$

De la primera: $x=0$ **o** $y=-1$.

- Si $x=0$: la segunda da $2y=0\Rightarrow y=0$. Punto $(0,0)$.
- Si $y=-1$: la segunda da $x^2-2=0\Rightarrow x=\pm\sqrt2$. Puntos $(\sqrt2,-1)$ y $(-\sqrt2,-1)$.

**Paso 3 — Hessiano.**

$$
T''_{xx}=2y+2,\qquad T''_{xy}=2x,\qquad T''_{yy}=2\qquad\Rightarrow\qquad HT(x,y)=\begin{pmatrix}2y+2&2x\\ 2x&2\end{pmatrix}
$$

**Paso 4 — evaluar.**

| Punto crítico | $T''_{xx}$ | $T''_{xy}$ | $T''_{yy}$ | $\det HT$ | Conclusión | Valor de $T$ |
|---|---|---|---|---|---|---|
| $(0,0)$ | $2$ | $0$ | $2$ | $4>0$ | **mínimo local** ($T''_{xx}>0$) | $0$ |
| $(\sqrt2,-1)$ | $0$ | $2\sqrt2$ | $2$ | $0\cdot2-8=-8<0$ | **punto silla** | $1$ |
| $(-\sqrt2,-1)$ | $0$ | $-2\sqrt2$ | $2$ | $-8<0$ | **punto silla** | $1$ |

(En las sillas: $T=2\cdot(-1)+1+2=1$.)

**Respuesta:** $T$ tiene un único extremo local: un **mínimo local en $(0,0)$, que vale $0$**. Los puntos $(\pm\sqrt2,-1)$ son puntos silla. Coincide con `2025-02-11_resuelto.pdf`.

**Yapa (por si preguntan "¿es absoluto?"):** no. Sobre la recta $y=-2$ queda $T(x,-2)=-2x^2+4+x^2=4-x^2$, que se va a $-\infty$. El mínimo es local, no absoluto.

![Curvas de nivel de T con el mínimo local y los dos puntos silla](../img/05-fig2-criticos-2025-02-11-p1.png)

### Ejemplo guiado 2 — `2026-07-14 T2a` (V/F)

**"La función $f(x,y)=xy+x^3+y^2$ no tiene máximos locales."**

**Paso 1.** $f$ polinomio, $C^2$ en $\mathbb R^2$ (abierto): un máximo local tendría que ser punto crítico.

**Paso 2 — puntos críticos.**

$$
f'_x=y+3x^2=0\qquad\qquad f'_y=x+2y=0
$$

De la segunda, $x=-2y$. En la primera: $y+3\cdot4y^2=0\Rightarrow y\,(1+12y)=0$.

- $y=0\Rightarrow x=0$: punto $(0,0)$.
- $y=-\tfrac1{12}\Rightarrow x=\tfrac16$: punto $\left(\tfrac16,-\tfrac1{12}\right)$.

**Paso 3 — Hessiano.**

$$
Hf(x,y)=\begin{pmatrix}6x&1\\ 1&2\end{pmatrix},\qquad\det Hf=12x-1
$$

**Paso 4.** En $(0,0)$: $\det=-1<0$ ⇒ punto silla. En $\left(\tfrac16,-\tfrac1{12}\right)$: $\det=2-1=1>0$ y $f''_{xx}=1>0$ ⇒ mínimo local (vale $-\tfrac1{432}$).

**Respuesta: Verdadero.** Los únicos candidatos son una silla y un mínimo local; no hay máximos locales.

**Atajo, que conviene escribir como segunda justificación:** $f''_{yy}=2>0$ en todo punto. Si dejás $x$ fijo, $f$ como función de $y$ es una parábola con las ramas hacia arriba: no puede tener un máximo en ningún punto, y entonces $f$ tampoco.

### Tu turno 2

<details>
<summary>🔴 <strong>2.A (2024-07-30 T1b)</strong> — Determine, si existen, los puntos de máximo, de máximo local y puntos de silla de la función f(x,y) = x² − cos(y) con D = {(x,y) ∈ ℝ² : π/2 &lt; y &lt; 3π/2}.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** $f\in C^2$ y $D$ es abierto (una franja sin sus bordes): extremos locales solo en puntos críticos **que estén en $D$**.

**Paso 2 — puntos críticos.**

$$
f'_x=2x=0\Rightarrow x=0\qquad\qquad f'_y=\operatorname{sen}(y)=0\Rightarrow y=k\pi
$$

En la franja $\tfrac{\pi}{2} < y < \tfrac{3\pi}{2}$ el único múltiplo de $\pi$ es $y=\pi$. Único punto crítico en $D$: $(0,\pi)$.

**Paso 3 — Hessiano.**

$$
Hf(x,y)=\begin{pmatrix}2&0\\ 0&\cos(y)\end{pmatrix}\qquad\Rightarrow\qquad Hf(0,\pi)=\begin{pmatrix}2&0\\ 0&-1\end{pmatrix},\quad\det=-2<0
$$

**Paso 4.** $(0,\pi)$ es **punto silla**, con $f(0,\pi)=0-\cos\pi=1$.

**Máximos:** no hay máximo local (el único candidato es silla; además $f''_{xx}=2>0$ siempre). Tampoco hay máximo absoluto: $f(x,\pi)=x^2+1$ no está acotada superiormente.

**Respuesta:** no existen puntos de máximo ni de máximo local; hay un único punto silla, $(0,\pi)$.

**Ojo:** la resolución manuscrita del repo (`2024-07-30_resuelto.pdf`) evalúa también $(0,0)$, $(0,2\pi)$, $(0,3\pi)$… Esos puntos anulan el gradiente pero **no están en $D$**: no van. Filtrar con el dominio es la mitad del ejercicio.

</details>

</details>

<details>
<summary>🔴 <strong>2.B (2025-05-20 T1, completo)</strong> — a) Enuncie el criterio del Hessiano para clasificar puntos críticos de f: ℝ² → ℝ, f ∈ C². b) Halle a tal que f(x,y) = (1 + y²)(x³ − 2ax² + 10) tenga plano tangente horizontal en (2, 0, f(2,0)), y clasifique el extremo.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**a)** Es el recuadro de §2.1, completo: hipótesis ($f\in C^2$, $\nabla f(P_0)=\bar 0$), la matriz, el determinante y los **cuatro** casos (incluido "si $\det Hf=0$ el criterio no decide").

**b) Paso 1 — traducir.** Plano tangente horizontal en $(2,0,f(2,0))$ ⟺ $\nabla f(2,0)=(0,0)$.

**Paso 2 — derivadas primeras.**

$$
f'_x=(1+y^2)(3x^2-4ax)\qquad\qquad f'_y=2y\,(x^3-2ax^2+10)
$$

En $(2,0)$: $f'_y=0$ para cualquier $a$, y

$$
f'_x(2,0)=1\cdot(12-8a)=0\ \Rightarrow\ a=\tfrac32
$$

**Paso 3 — clasificar.** Con $a=\tfrac32$: $f(x,y)=(1+y^2)(x^3-3x^2+10)$ y $f(2,0)=8-12+10=6$.

$$
f''_{xx}=(1+y^2)(6x-6),\qquad f''_{xy}=2y\,(3x^2-6x),\qquad f''_{yy}=2\,(x^3-3x^2+10)
$$

$$
Hf(2,0)=\begin{pmatrix}6&0\\ 0&12\end{pmatrix},\qquad\det Hf(2,0)=72>0,\quad f''_{xx}(2,0)=6>0
$$

**Respuesta:** $a=\tfrac32$; $f$ tiene un **mínimo local en $(2,0)$ que vale $6$** (el plano tangente es $z=6$).

</details>

</details>

<details>
<summary>🟠 <strong>2.C (2024-03-05 T1b, V/F)</strong> — Se sabe que 2z² + xyz − xy² − x³ = 0 define implícitamente z = f(x,y), de clase C∞, en un entorno de (x₀,y₀,z₀) = (−12, 12√3, 24√3). Si la matriz Hessiana de f es Hf(x₀,y₀) = ((√3/2, 0), (0, √3/2)), entonces f alcanza un valor extremo local en (x₀,y₀).</summary>

**Enunciado en limpio:** $F(x,y,z)=2z^2+xyz-xy^2-x^3=0$, punto $(-12,\,12\sqrt3,\,24\sqrt3)$, dato $Hf(x_0,y_0)=\begin{pmatrix}\frac{\sqrt3}{2}&0\\ 0&\frac{\sqrt3}{2}\end{pmatrix}$.

<details>
<summary><strong>Resolución</strong></summary>

**La trampa:** el Hessiano solo clasifica **puntos críticos**. Antes de usarlo hay que mostrar que $\nabla f(x_0,y_0)=(0,0)$, y eso sale por derivación implícita (guía 04).

**Paso 1 — el punto está en la superficie.** $2z^2=2\cdot1728=3456$; $xyz=(-12)(12\sqrt3)(24\sqrt3)=-10368$; $-xy^2=12\cdot432=5184$; $-x^3=1728$. Suma: $3456-10368+5184+1728=0\ \checkmark$

**Paso 2 — gradiente de $F$ en el punto.**

$$
F'_x=yz-y^2-3x^2=864-432-432=0
$$

$$
F'_y=xz-2xy=-288\sqrt3+288\sqrt3=0
$$

$$
F'_z=4z+xy=96\sqrt3-144\sqrt3=-48\sqrt3\ne 0
$$

**Paso 3 — gradiente de $f$.**

$$
f'_x=-\frac{F'_x}{F'_z}=0,\qquad f'_y=-\frac{F'_y}{F'_z}=0\qquad\Rightarrow\qquad\nabla f(x_0,y_0)=(0,0)
$$

Es punto crítico.

**Paso 4 — criterio.** Con el dato: $\det Hf=\tfrac{\sqrt3}{2}\cdot\tfrac{\sqrt3}{2}-0=\tfrac34>0$ y $f''_{xx}=\tfrac{\sqrt3}{2}>0$ ⇒ **mínimo local**.

**Respuesta: Verdadero** ($f$ alcanza un mínimo local en $(x_0,y_0)$, que vale $z_0=24\sqrt3$).

⚠ **Dos avisos.** (1) `machete.md` §9 deja este V/F como "no se puede decidir desde la transcripción": sí se puede, es **Verdadero**, y el paso que faltaba es justamente el 2–3. La resolución manuscrita del repo responde "Verdadero" usando solo el Hessiano, sin verificar que el punto sea crítico: eso está incompleto. (2) Calculando la derivada segunda de la implícita (sympy), $f''_{xx}=\tfrac{\sqrt3}{2}$ y $f''_{xy}=0$ coinciden con el dato, pero $f''_{yy}$ da $\tfrac{\sqrt3}{6}$ y no $\tfrac{\sqrt3}{2}$. No cambia nada (sigue siendo $\det>0$ con $f''_{xx}>0$) y en el examen se usa el Hessiano que te dan.

</details>

</details>

<details>
<summary>⚪ <strong>2.D (1er parcial 2022-12-16 P4, resuelto por la cátedra)</strong> — Analizar la existencia de extremos locales de f(x,y) = x²y − x² + y²/2 − 5y + 1 en su dominio natural (clasificarlos y calcularlos).</summary>

<details>
<summary><strong>Resolución</strong></summary>

$$
f'_x=2xy-2x=2x\,(y-1)=0\qquad\qquad f'_y=x^2+y-5=0
$$

$x=0\Rightarrow y=5$: $(0,5)$. $y=1\Rightarrow x^2=4$: $(2,1)$ y $(-2,1)$.

$$
Hf(x,y)=\begin{pmatrix}2y-2&2x\\ 2x&1\end{pmatrix}
$$

- $(0,5)$: $\det=8\cdot1-0=8>0$, $f''_{xx}=8>0$ ⇒ **mínimo local**, $f(0,5)=\tfrac{25}{2}-25+1=-11{,}5$.
- $(2,1)$ y $(-2,1)$: $\det=0\cdot1-16=-16<0$ ⇒ **puntos silla**.

Coincide con la resolución de cátedra ("$f$ tiene mínimo en $(0,5)$ y vale $-11{,}5$; $f$ tiene punto silla en $(2,1)$ y en $(-2,1)$"). Fijate el formato: tres matrices evaluadas y una frase por punto. Eso es todo lo que se espera.

</details>

</details>

## 3. Cuando el Hessiano no decide o no existe: el signo de $f(X)-f(P_0)$

### 3.1 La idea

El criterio de §2 falla en dos situaciones, y en los finales aparecieron **las dos**:

- **$\det Hf(P_0)=0$** (potencias cuartas, productos como $x^2y^2$, factores que se anulan en el punto).
- **$f$ no es $C^2$ en $P_0$** (raíces cuadradas o módulos que hacen un "pico"): ni siquiera hay gradiente.

Además, el Hessiano solo da información **local**. Si el enunciado dice "absoluto" o "global", el Hessiano no alcanza nunca.

En todos esos casos se vuelve a la **definición**: comparar $f(X)$ con $f(P_0)$ directamente.

### 3.2 Receta

1. Calculá $f(P_0)$.
2. Mirá la forma de $f$: ¿es $f(P_0)$ más (o menos) algo que **no cambia de signo** (cuadrados, potencias pares, raíces, módulos)?
   - Si $f(X)\ge f(P_0)$ para todo $X$ del dominio: **mínimo absoluto** (y por lo tanto local).
   - Si $f(X)\le f(P_0)$ para todo $X$: **máximo absoluto**.
3. **¿Estricto o amplio?** Buscá dónde se da la igualdad $f(X)=f(P_0)$. Si solo en $P_0$: estricto. Si en más puntos: amplio.
4. Para probar **silla**: mostrá que tan cerca como quieras de $P_0$ hay puntos con $f>f(P_0)$ y puntos con $f<f(P_0)$. Lo más fácil es moverse por dos rectas o dos semiplanos distintos.
5. Decí por qué no usaste el Hessiano ("$\det Hf=0$, el criterio no decide" o "$f$ no es diferenciable en el origen").

**Cómo reconocerlo:** verbos "**demuestre**", "**muestre**", "¿alcanza…?"; funciones con $(\ldots)^4$, $\sqrt{\ldots}$, $x^2\cdot(\text{algo que se anula})$; preguntas por "absoluto", "global", "estricto o amplio".

**Errores que cuestan el ítem:** responder "el criterio no decide" y parar ahí (el ítem pide la conclusión); afirmar la desigualdad sin decir **para qué puntos** vale; confundir "amplio" con "no es extremo".

> **En la hoja.** La línea que vale es la desigualdad con su cuantificador, como la escribe la cátedra (1er parcial 2022-10-12, T2): *"$f(x,y)=x^4+x^2y^4+3\ge 3=f(0,0)\ \ \forall(x,y)\in E\big((0,0),\delta\big)$ ⇒ $f$ tiene un mínimo local en $(0,0)$ y vale $3$"*.

![A la izquierda, el signo de f cerca de una silla con Hessiano nulo; a la derecha, un máximo en un pico sin gradiente](../img/05-fig3-cuando-el-hessiano-no-decide.png)

### Ejemplo guiado 3 — `2024-12-17 T1b`

**Demuestre que $f(x,y)=(x-y)^4+(y-1)^2$ presenta mínimo absoluto en $(1,1)$. ¿Estricto o amplio?** (El inciso a, "defina mínimo absoluto", es el Tu turno 1.C.)

**Paso 1.** $f(1,1)=0^4+0^2=0$.

**Paso 2 — la desigualdad.** $f$ es suma de una potencia cuarta y un cuadrado:

$$
(x-y)^4\ge 0\quad\text{y}\quad(y-1)^2\ge 0\qquad\Rightarrow\qquad f(x,y)\ge 0=f(1,1)\qquad\forall(x,y)\in\mathbb R^2
$$

Por definición, $f$ presenta un **mínimo absoluto** en $(1,1)$.

**Paso 3 — ¿estricto?** $f(x,y)=0$ exige que los dos sumandos sean cero a la vez:

$$
(y-1)^2=0\Rightarrow y=1\qquad\text{y}\qquad(x-y)^4=0\Rightarrow x=y=1
$$

La igualdad se da **solo** en $(1,1)$: $f(x,y)>f(1,1)$ para todo $(x,y)\ne(1,1)$. El mínimo es **estricto**.

**Por qué no el Hessiano.** $\nabla f(1,1)=(0,0)$, pero

$$
f''_{xx}=12(x-y)^2,\quad f''_{xy}=-12(x-y)^2,\quad f''_{yy}=12(x-y)^2+2\qquad\Rightarrow\qquad Hf(1,1)=\begin{pmatrix}0&0\\ 0&2\end{pmatrix},\ \det=0
$$

El criterio no decide; y aunque decidiera, daría "local", no "absoluto". El verbo "demuestre" ya avisaba.

### Ejemplo guiado 4 — `2024-07-23 T2b` (con respuesta oficial)

**Muestre que $f(x,y)=x^2\ln(y-5)$ admite en $(x_0,y_0)=(0,6)$ un punto silla.**

**Paso 1 — es punto crítico.** Dominio $y>5$ (abierto); $(0,6)$ es interior y $f(0,6)=0\cdot\ln 1=0$.

$$
f'_x=2x\ln(y-5)\ \Rightarrow\ f'_x(0,6)=0\qquad\qquad f'_y=\frac{x^2}{y-5}\ \Rightarrow\ f'_y(0,6)=0
$$

**Paso 2 — el Hessiano no sirve.**

$$
f''_{xx}=2\ln(y-5),\qquad f''_{xy}=\frac{2x}{y-5},\qquad f''_{yy}=-\frac{x^2}{(y-5)^2}
$$

Las tres valen $0$ en $(0,6)$: $Hf(0,6)$ es la matriz nula, $\det=0$, no decide.

**Paso 3 — signo de $f$ cerca del punto.** Me muevo a $(x,\,6+h)$ con $x\ne 0$ y $h$ chico:

$$
f(x,\,6+h)=x^2\ln(1+h)\ \begin{cases}>0&\text{si }h>0\\ <0&\text{si }-1<h<0\end{cases}
$$

porque $x^2>0$ y $\ln(1+h)$ tiene el signo de $h$.

**Paso 4 — conclusión.** En todo entorno de $(0,6)$ hay puntos donde $f>0=f(0,6)$ (los de arriba de la recta $y=6$) y puntos donde $f<0$ (los de abajo). No es máximo ni mínimo local y es punto crítico: **es punto silla**.

Es exactamente la respuesta oficial de cátedra: "$f(0,6)=0$; $f'_x=2x\ln(y-5)=0$; $f'_y=\frac{x^2}{y-5}\big|_{(0,6)}=0$; $f(x,6+h)=x^2\ln(1+h)$, $>0$ si $h>0$, $<0$ si $h<0$". Cuatro renglones.

### Tu turno 3

<details>
<summary>🔴 <strong>3.A (2025-02-25 T2b)</strong> — ¿Alcanza f(x,y) = 9 − √(4x² + 2y⁴) un extremo relativo en (0,0)? (El inciso a pide definir máximo relativo: Tu turno 1.C.)</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** $f(0,0)=9-0=9$.

**Paso 2.** La raíz cuadrada nunca es negativa:

$$
\sqrt{4x^2+2y^4}\ge 0\qquad\Rightarrow\qquad f(x,y)=9-\sqrt{4x^2+2y^4}\le 9=f(0,0)\qquad\forall(x,y)\in\mathbb R^2
$$

**Paso 3.** Por la definición del inciso a (con cualquier $\delta$), $f$ alcanza un **máximo relativo** en $(0,0)$, que vale $9$. Es además absoluto, y estricto: $4x^2+2y^4=0$ solo si $x=y=0$.

**Por qué no hay Hessiano:** sobre el eje $x$, $f(x,0)=9-2\lvert x\rvert$ tiene un pico en $0$ (derivada $-2$ por derecha y $+2$ por izquierda): $f'_x(0,0)$ no existe. El origen es candidato por ser un punto donde $f$ no es diferenciable, no por anular el gradiente.

**Respuesta:** sí, un máximo relativo (y absoluto) de valor $9$.

</details>

</details>

<details>
<summary>🟠 <strong>3.B (2025-07-15 T1b, V/F)</strong> — f(x,y) = (x² + y⁴)·√(xy) admite en (0,0) un mínimo global en U.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Sobre el enunciado:** el índice no transcribe quién es $U$. Lectura razonable: $U$ es el dominio natural de $f$, $\{(x,y): xy\ge 0\}$ (primer y tercer cuadrante, con los ejes). La conclusión no cambia para ningún $U$ contenido ahí que incluya al origen.

**Paso 1.** $f(0,0)=0$.

**Paso 2.** En $U$: $x^2+y^4\ge 0$ y $\sqrt{xy}\ge 0$, así que

$$
f(x,y)\ge 0=f(0,0)\qquad\forall(x,y)\in U
$$

**Respuesta: Verdadero.** $(0,0)$ es punto de mínimo global. Es **amplio**: $f$ también vale $0$ en todos los puntos de los ejes (ahí $xy=0$).

No intentes el Hessiano: el origen está en el borde del dominio y la raíz no es derivable ahí.

</details>

</details>

<details>
<summary>🟠 <strong>3.C (2025-12-16 P4)</strong> — Sea y_p la solución de dy/dx = (2·sec²(2x) − y)/x con y(π) = 0. Muestre que el límite de y_p cuando x → 0 es el extremo relativo (global) de g(x,y) = x²y² + 2.</summary>

**Enunciado en limpio:** $\dfrac{dy}{dx}=\dfrac{2\sec^2(2x)-y}{x}$, $y(\pi)=0$; $g(x,y)=x^2y^2+2$.

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — la EDO (detalle del método en la guía 03).** Pasando términos: $x\,y'+y=2\sec^2(2x)$, y el lado izquierdo es la derivada de un producto:

$$
(x\,y)'=2\sec^2(2x)\qquad\Rightarrow\qquad x\,y=\tan(2x)+C
$$

Con $y(\pi)=0$: $\pi\cdot 0=\tan(2\pi)+C\Rightarrow C=0$. Entonces

$$
y_p=\frac{\tan(2x)}{x}
$$

**Paso 2 — el límite.** Como $\tan(u)\approx u$ cuando $u\to 0$:

$$
\lim_{x\to 0}\frac{\tan(2x)}{x}=2
$$

**Paso 3 — el extremo de $g$.** $g(x,y)=(xy)^2+2$ y un cuadrado no es negativo:

$$
g(x,y)\ge 2\qquad\forall(x,y)\in\mathbb R^2
$$

con igualdad si y solo si $xy=0$ (los dos ejes). El **valor mínimo global** de $g$ es $2$, y se alcanza en todos los puntos de los ejes (mínimo amplio). No hay máximo: $g(t,t)=t^4+2$ no está acotada.

**Paso 4 — conclusión.** $\lim_{x\to0}y_p=2=$ mínimo global de $g$. ✓

**Si querés mostrarlo "por la receta":** $g'_x=2xy^2$, $g'_y=2x^2y$ se anulan en los ejes; ahí $\det Hg=4x^2y^2-16x^2y^2=-12x^2y^2=0$: el criterio no decide y hay que usar la desigualdad de todos modos. Coincide con `machete.md` §9.

</details>

</details>

<details>
<summary>⚪ <strong>3.D (1er parcial 2022-10-12 T2, resuelto por la cátedra)</strong> — Dada f(x,y) = x⁴ + x²y⁴ + 3, analice si f(0,0) es extremo local y clasifíquelo.</summary>

<details>
<summary><strong>Resolución</strong></summary>

$f(0,0)=3$. Como $x^4\ge 0$ y $x^2y^4\ge 0$:

$$
f(x,y)=x^4+x^2y^4+3\ge 3=f(0,0)\qquad\forall(x,y)\in E\big((0,0),\delta\big)
$$

$f$ tiene un **mínimo local en $(0,0)$ y vale $3$** (es la resolución de cátedra, textual). Es absoluto y **amplio**: $f(0,y)=3$ para todo $y$. El Hessiano en el origen es la matriz nula.

</details>

</details>

## 4. Extremos absolutos en un conjunto cerrado y acotado

### 4.1 La idea

Si el dominio es **abierto** (todo $\mathbb R^2$, una franja sin bordes), puede no haber máximo ni mínimo absoluto (Ejemplo guiado 1). Si el dominio es **cerrado y acotado** (un disco con su circunferencia, un intervalo $[a,b]$, un triángulo con sus lados) y $f$ es continua, **siempre** hay máximo y mínimo absolutos:

> **Teorema de Weierstrass.** Si $f$ es continua en un conjunto $D$ cerrado y acotado (compacto), entonces $f$ alcanza en $D$ un máximo absoluto y un mínimo absoluto.

El teorema dice que existen, no dónde. Pueden estar:

- **adentro**, y entonces son puntos críticos ($\nabla f=\bar 0$) o puntos donde $f$ no es diferenciable; o
- **en la frontera**, donde el gradiente **no** tiene por qué anularse.

### 4.2 Receta

1. **Existencia.** "$f$ es continua y $D$ es cerrado y acotado ⇒ por Weierstrass existen máximo y mínimo absolutos."
2. **Interior.** Resolvé $\nabla f=(0,0)$ y quedate con los puntos que cumplen la desigualdad **estricta** del dominio. Puede no haber ninguno: decilo.
3. **Frontera.** Parametrizala y reducí a una variable. Para la circunferencia $x^2+y^2=R^2$: $\gamma(t)=(R\cos t,\ R\operatorname{sen}t)$ con $t\in[0,2\pi]$, armás $h(t)=f(\gamma(t))$ y resolvés $h'(t)=0$. Si la frontera tiene esquinas (un triángulo, un semicírculo), cada tramo se parametriza por separado y **los vértices van a la lista** de candidatos.
4. **Comparar.** Evaluá $f$ en todos los candidatos. El mayor valor es el máximo absoluto; el menor, el mínimo absoluto. **No hace falta el Hessiano**: acá se compara, no se clasifica.
5. Si piden también los **relativos**: los del interior se clasifican con §2; los absolutos también son relativos.

En **una variable** (`2025-07-29 P2`) es lo mismo: candidatos = puntos con $f'(x)=0$ dentro de $(a,b)$ **más los dos bordes** $a$ y $b$.

**Lagrange.** Los multiplicadores de Lagrange ($\nabla f=\lambda\nabla g$ sobre la frontera $g=0$) **no fueron consigna en ninguno de los 26 finales**. La cátedra los usa como alternativa para el borde en un primer parcial (2018-10-05 P4, que está en el Checkpoint); parametrizando sale lo mismo, así que acá no se desarrollan.

**Cómo reconocerlo:** "extremos **absolutos**", "valores máximo y mínimo **en** $[0,\pi]$", un dominio dado con $\le$.

**Errores que cuestan el ítem:** buscar solo puntos críticos y, al no encontrar, responder "no tiene extremos" (en `2026-05-19 P4` no hay ninguno adentro y sin embargo hay máximo y mínimo); olvidarse de los bordes del intervalo; aceptar un punto crítico que cae fuera de $D$.

> **En la hoja.** Tres bloques con título: "Interior", "Frontera", "Comparación", y la frase de Weierstrass. La resolución de Sylvina de `2026-05-19 P4` tiene exactamente esa forma y cierra con "$f$ alcanza máximo relativo y absoluto en $(0,2)$ y vale $2$".

### Ejemplo guiado 5 — `2026-05-19 P4`

**Halle y clasifique los extremos relativos y absolutos de $f(x,y)=y$ en el conjunto $D=\{(x,y): x^2+y^2\le 4\}$.**

**Paso 1 — existencia.** $f$ es continua (polinomio) y $D$ es un disco cerrado y acotado ⇒ por el teorema de Weierstrass $f$ alcanza máximo y mínimo absolutos en $D$.

**Paso 2 — interior** ($x^2+y^2<4$).

$$
f'_x=0,\qquad f'_y=1\qquad\Rightarrow\qquad\nabla f=(0,1)\ne(0,0)\ \text{ en todo punto}
$$

No hay puntos críticos: **no hay extremos relativos en el interior**.

**Paso 3 — frontera** ($x^2+y^2=4$).

$$
\gamma(t)=(2\cos t,\ 2\operatorname{sen}t),\quad t\in[0,2\pi]\qquad\Rightarrow\qquad h(t)=f(\gamma(t))=2\operatorname{sen}t
$$

$$
h'(t)=2\cos t=0\ \Rightarrow\ t=\tfrac{\pi}{2}\ \text{ o }\ t=\tfrac{3\pi}{2}
$$

Candidatos: $\gamma\left(\tfrac{\pi}{2}\right)=(0,2)$ y $\gamma\left(\tfrac{3\pi}{2}\right)=(0,-2)$.

**Paso 4 — comparación.**

$$
f(0,2)=2\qquad\qquad f(0,-2)=-2
$$

**Respuesta:** $f$ alcanza **máximo relativo y absoluto en $(0,2)$, que vale $2$**, y **mínimo relativo y absoluto en $(0,-2)$, que vale $-2$**. No hay otros extremos. Coincide con `2026-05-19_resuelto-sylvina.pdf` y con `machete.md` §9.

**Control de sentido común:** en el disco, $-2\le y\le 2$. La función es "la altura $y$": el punto más alto del disco es el polo norte y el más bajo, el polo sur.

![El disco con las curvas de nivel de f = y, el máximo en (0,2) y el mínimo en (0,−2)](../img/05-fig4-disco-2026-05-19-p4.png)

### Tu turno 4

<details>
<summary>🟠 <strong>4.A (2025-07-29 P2)</strong> — Si y = f(x) es la solución particular de y'' + 4y = 8 que tiene recta tangente de ecuación y = 6x + 2 en el punto (0, y₀), determine cuáles son los valores máximo y mínimo de f en el intervalo [0, π].</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — la EDO (método en la guía 03).** Homogénea: $r^2+4=0\Rightarrow r=\pm2i$, $y_H=C_1\cos(2x)+C_2\operatorname{sen}(2x)$. Particular constante: $4A=8\Rightarrow y_P=2$.

$$
y=C_1\cos(2x)+C_2\operatorname{sen}(2x)+2
$$

**Paso 2 — leer la recta tangente.** $y=6x+2$ en $x=0$ dice: $y(0)=2$ (el punto) e $y'(0)=6$ (la pendiente).

$$
y(0)=C_1+2=2\Rightarrow C_1=0\qquad\qquad y'(0)=2C_2=6\Rightarrow C_2=3
$$

$$
f(x)=3\operatorname{sen}(2x)+2
$$

**Paso 3 — extremos en $[0,\pi]$.** $f$ continua en un intervalo cerrado y acotado ⇒ existen máximo y mínimo absolutos (Weierstrass). Candidatos: puntos críticos de adentro y los dos bordes.

$$
f'(x)=6\cos(2x)=0\ \Rightarrow\ 2x=\tfrac{\pi}{2}\ \text{ o }\ 2x=\tfrac{3\pi}{2}\ \Rightarrow\ x=\tfrac{\pi}{4}\ \text{ o }\ x=\tfrac{3\pi}{4}
$$

**Paso 4 — comparar.**

| $x$ | $0$ | $\tfrac{\pi}{4}$ | $\tfrac{3\pi}{4}$ | $\pi$ |
|---|---|---|---|---|
| $f(x)$ | $2$ | $5$ | $-1$ | $2$ |

**Respuesta:** el valor **máximo es $5$** (en $x=\tfrac{\pi}{4}$) y el valor **mínimo es $-1$** (en $x=\tfrac{3\pi}{4}$). La solución de la EDO coincide con `machete.md` §9; en la resolución del repo este ítem quedó sin hacer.

![La solución de la EDO en [0, π] con su máximo, su mínimo y los dos bordes](../img/05-fig5-intervalo-2025-07-29-p2.png)

</details>

</details>

## 5. Taylor de grado 2: armarlo y leerlo

### 5.1 La idea

El polinomio de Taylor de grado 2 de $f$ en $(a,b)$ es el polinomio de grado 2 que **coincide con $f$ en el valor, en el gradiente y en el Hessiano** en ese punto. Cerca de $(a,b)$ se parece a $f$ más que el plano tangente. Con $\Delta x=x-a$ y $\Delta y=y-b$:

$$
p_2(x,y)=f(a,b)+f'_x\,\Delta x+f'_y\,\Delta y+\tfrac12\left(f''_{xx}\,\Delta x^2+2f''_{xy}\,\Delta x\,\Delta y+f''_{yy}\,\Delta y^2\right)
$$

con todas las derivadas evaluadas en $(a,b)$. "Maclaurin" es el Taylor en $(0,0)$: ahí $\Delta x=x$ y $\Delta y=y$.

Los primeros tres términos son el plano tangente (la aproximación lineal de §6). Lo nuevo es el paréntesis, que es el que usa el criterio del Hessiano (§2.2).

### 5.2 Leer un polinomio dado

En los tres finales de la familia F te **dan** el polinomio (o sus datos) y lo que hay que hacer es leer:

| Dato de $f$ en $(a,b)$ | Dónde está en $p_2$ (escrito en potencias de $\Delta x$, $\Delta y$) |
|---|---|
| $f(a,b)$ | término independiente |
| $f'_x(a,b)$, $f'_y(a,b)$ | coeficientes de $\Delta x$ y de $\Delta y$ |
| $f''_{xx}(a,b)$ | **2 ×** coeficiente de $\Delta x^2$ |
| $f''_{xy}(a,b)$ | coeficiente de $\Delta x\,\Delta y$ (**sin** multiplicar por 2) |
| $f''_{yy}(a,b)$ | **2 ×** coeficiente de $\Delta y^2$ |

Con eso:

- **Plano tangente** en $(a,b)$: usa $f(a,b)$ y $\nabla f(a,b)$.
- **¿Extremo en $(a,b)$?** Solo si **no hay términos lineales** ($\nabla f=\bar 0$); entonces se clasifica con el Hessiano leído. Si hay término lineal, no es punto crítico y no hay extremo.
- **Aproximar** $f$ cerca de $(a,b)$: evaluar $p_2$.

**La trampa de `2024-12-10 P2`:** el polinomio puede venir centrado en $(1,1)$ pero **escrito en potencias de $x$ e $y$**. Ahí la tabla no se puede usar directo. La salida que nunca falla: como $p_2$ y $f$ comparten valor, gradiente y Hessiano en el punto,

$$
f(a,b)=p_2(a,b),\qquad\nabla f(a,b)=\nabla p_2(a,b),\qquad Hf(a,b)=Hp_2
$$

Derivás el polinomio y evaluás en $(a,b)$.

**Otros nombres del Hessiano en los enunciados:** "$D(\nabla f)(2,2)$" o "la matriz jacobiana del gradiente" es $Hf(2,2)$.

**Cómo reconocerlo:** "polinomio de Taylor de grado 2 en $(a,b)$", "polinomio de Maclaurin de 2º grado", "aproxime con Taylor de 2º grado".

**Errores que cuestan el ítem:** olvidar el factor 2 en $f''_{xx}$ y $f''_{yy}$ (o ponérselo a $f''_{xy}$); leer coeficientes de un polinomio que no está escrito en $\Delta x$, $\Delta y$; concluir "extremo" habiendo términos lineales; no deducir $\nabla f=\bar 0$ cuando el dato es "es extremo local".

> **En la hoja.** Escribí la fórmula general de $p_2$, al lado la lectura de cada dato ("$f(0,0)=3$; no hay términos lineales ⇒ $\nabla f(0,0)=(0,0)$; $f''_{xx}=4$…") y recién después la conclusión.

### Ejemplo guiado 6 — `2025-09-25 P3`

**Aproxime $f(1{,}98;\ 2{,}01)$ con el polinomio de Taylor de 2º grado, sabiendo que $f(2,2)=5$ es extremo local y $D(\nabla f)(2,2)=\begin{pmatrix}3&1\\ 1&2\end{pmatrix}$.**

**Paso 1 — juntar los datos en $(2,2)$.**

- $f(2,2)=5$.
- Extremo local con $f$ diferenciable ⇒ $\nabla f(2,2)=(0,0)$ (§1.3). Este dato no está escrito: hay que deducirlo.
- $D(\nabla f)=Hf$: $f''_{xx}=3$, $f''_{xy}=1$, $f''_{yy}=2$.

**Paso 2 — armar el polinomio.**

$$
p_2(x,y)=5+0\cdot\Delta x+0\cdot\Delta y+\tfrac12\left(3\,\Delta x^2+2\cdot1\cdot\Delta x\,\Delta y+2\,\Delta y^2\right)
$$

**Paso 3 — evaluar.** $\Delta x=1{,}98-2=-0{,}02$ y $\Delta y=2{,}01-2=0{,}01$ (con su signo).

$$
3\,\Delta x^2=0{,}0012\qquad 2\,\Delta x\,\Delta y=-0{,}0004\qquad 2\,\Delta y^2=0{,}0002
$$

$$
f(1{,}98;\ 2{,}01)\approx 5+\tfrac12\,(0{,}0012-0{,}0004+0{,}0002)=5+0{,}0005=5{,}0005
$$

**Respuesta:** $f(1{,}98;\ 2{,}01)\approx 5{,}0005$.

**Control:** $\det Hf=6-1=5>0$ y $f''_{xx}=3>0$: el extremo es un **mínimo**, así que cerca del punto $f$ tiene que dar un poco más que $5$. ✓ Y fijate por qué piden grado 2: la aproximación lineal daría $5$ pelado, porque el gradiente es nulo.

### Ejemplo guiado 7 — `2025-07-29 T1b` (V/F)

**"Si el polinomio de Maclaurin de 2º grado asociado a $f(x,y)$ es $T_2(x,y)=3+2x^2+y^2$, entonces el punto $(0,0)$ es un punto de mínimo local de $f$."**

**Paso 1 — leer** (Maclaurin: centro $(0,0)$, $\Delta x=x$, $\Delta y=y$).

- Término independiente: $f(0,0)=3$.
- No hay términos en $x$ ni en $y$: $\nabla f(0,0)=(0,0)$ ⇒ **es punto crítico**.
- $f''_{xx}=2\cdot2=4$, $f''_{xy}=0$ (no hay término $xy$), $f''_{yy}=2\cdot1=2$.

**Paso 2 — criterio.**

$$
Hf(0,0)=\begin{pmatrix}4&0\\ 0&2\end{pmatrix},\qquad\det=8>0,\quad f''_{xx}=4>0
$$

**Respuesta: Verdadero**, $f$ tiene un mínimo local en $(0,0)$ (y vale $3$). En el examen corregido del repo (`2025-07-29_resuelto.pdf`) esta misma justificación, con la matriz y los dos signos, tiene "B".

### Tu turno 5

<details>
<summary>🟠 <strong>5.A (2024-12-10 P2)</strong> — Sea f ∈ C³ y P(x,y) = 2 − x − 3y + 3x² + ½y² su polinomio de Taylor de grado 2 en (1,1). Halle a y b de g(x,y) = f(x,y) − 3ax + by para que el plano tangente al gráfico de g en A = (1, 1, g(1,1)) sea 20x − 10y + 2z = D.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — leer $f$ en $(1,1)$.** Ojo: $P$ está centrado en $(1,1)$ pero escrito en potencias de $x$ e $y$; los coeficientes $-1$ y $-3$ **no** son el gradiente. Uso que $P$ y $f$ comparten valor y gradiente en $(1,1)$:

$$
f(1,1)=P(1,1)=2-1-3+3+\tfrac12=\tfrac32
$$

$$
P'_x=-1+6x\ \Rightarrow\ f'_x(1,1)=5\qquad\qquad P'_y=-3+y\ \Rightarrow\ f'_y(1,1)=-2
$$

(Control: en potencias de $\Delta x=x-1$, $\Delta y=y-1$ el polinomio es $\tfrac32+5\,\Delta x-2\,\Delta y+3\,\Delta x^2+\tfrac12\,\Delta y^2$.)

**Paso 2 — datos de $g$.**

$$
g'_x(1,1)=5-3a\qquad g'_y(1,1)=-2+b\qquad g(1,1)=\tfrac32-3a+b
$$

**Paso 3 — condición de plano tangente.** El plano tangente al gráfico de $g$ es $z=g(1,1)+g'_x\,(x-1)+g'_y\,(y-1)$, con normal $(g'_x,\ g'_y,\ -1)$. El plano dado tiene normal

$$
(20,-10,2)=-2\cdot(-10,\ 5,\ -1)
$$

Igualando con la tercera componente en $-1$: $g'_x=-10$ y $g'_y=5$.

$$
5-3a=-10\ \Rightarrow\ a=5\qquad\qquad -2+b=5\ \Rightarrow\ b=7
$$

**Paso 4 — el valor de $D$** (no lo piden, pero cierra el ejercicio): $g(1,1)=\tfrac32-15+7=-\tfrac{13}{2}$, y el punto $A=\left(1,1,-\tfrac{13}{2}\right)$ está en el plano: $D=20-10+2\cdot\left(-\tfrac{13}{2}\right)=-3$.

**Respuesta:** $a=5$, $b=7$ (y entonces $D=-3$).

**El error típico:** leer $\nabla f(1,1)=(-1,-3)$ de los coeficientes. Daría $a=3$, $b=8$: mal.

</details>

</details>

## 6. Aproximación lineal

### 6.1 La idea y la fórmula

Cerca de un punto donde $f$ es diferenciable, el gráfico se confunde con su **plano tangente**. La aproximación lineal es reemplazar $f$ por ese plano (es el Taylor de grado 1):

$$
f(x,y)\approx f(x_0,y_0)+f'_x(x_0,y_0)\,(x-x_0)+f'_y(x_0,y_0)\,(y-y_0)
$$

La cátedra lo escribe así (1er parcial 2022-12-16, P2): $f(0{,}99;\ 3{,}02)\cong f(1,3)+f'_x(1,3)\cdot(-0{,}01)+f'_y(1,3)\cdot 0{,}02$.

### 6.2 Receta

1. **Punto base** $(x_0,y_0)$: el "redondo" pegado al punto pedido, donde tenés datos ($(1,0)$ para $(1{,}01;\ 0{,}02)$; $(2,1)$ para la implícita reciclada).
2. **Valor** $f(x_0,y_0)$. Si $f$ es implícita, es el $z_0$ que sale de reemplazar $(x_0,y_0)$ en la ecuación.
3. **Derivadas parciales en el punto base**: directas, por implícita ($f'_x=-F'_x/F'_z$, guía 04) o por regla de la cadena. Si la función es una combinación ($G=y_p-4F$), se deriva término a término.
4. **Incrementos con signo:** $\Delta x=x-x_0$, $\Delta y=y-y_0$ (pedido menos base).
5. Reemplazar. Si piden "la **fórmula** de aproximación lineal" (`2026-03-03 P2a`), la respuesta es la expresión con $(x-x_0)$ e $(y-y_0)$ sin evaluar.

**Cómo reconocerlo:** "mediante una aproximación lineal (conveniente)", "valor aproximado", un punto con decimales como $(1{,}01;\ 0{,}02)$.

**Errores que cuestan el ítem:** incrementos con el signo al revés; evaluar las derivadas en el punto pedido en vez de en el base; en la implícita, olvidar calcular $z_0$ antes de derivar; no justificar que la función es diferenciable ($F\in C^1$, $F'_z\ne 0$).

> **En la hoja.** La fórmula general, el punto base elegido, los tres números ($f$, $f'_x$, $f'_y$ en el base) y el reemplazo con los incrementos a la vista.

![La implícita reciclada cortada en y = 1 contra su aproximación lineal, y el error](../img/05-fig6-aproximacion-lineal.png)

### Ejemplo guiado 8 — `2026-02-10 P1`

**Sea $y_p$ la solución de $y'=2x$ con $y(1)=4$. Si $F:\mathbb R^2\to\mathbb R$ de clase $C^1$ tiene $\nabla F(1,0)=(1,-1)$, siendo $F(1,0)=0{,}5$, y $G(x,y)=y_p-4F(x,y)$, calcule mediante una aproximación lineal conveniente $G(1{,}01;\ 0{,}02)$.**

⚠ **Sobre el enunciado:** el `INDICE.md` dice $G(1{,}01;\ 2{,}02)$, que es lo que trae impreso el examen. En la hoja corregida que está en `2026-02-10_resuelto-fotos/` ese número está **corregido a mano a $0{,}02$**, y así lo resuelven las dos resoluciones del repo. Tiene sentido: el único punto con datos es $(1,0)$, y $2{,}02$ no está cerca de $0$. Se resuelve con $(1{,}01;\ 0{,}02)$.

**Paso 1 — la EDO (guía 03).** $y'=2x\Rightarrow y=x^2+C$; $y(1)=4\Rightarrow C=3$.

$$
y_p=x^2+3\qquad\Rightarrow\qquad G(x,y)=x^2+3-4F(x,y)
$$

**Paso 2 — punto base** $(1,0)$, el único donde hay datos de $F$.

$$
G(1,0)=1+3-4\cdot0{,}5=2
$$

$$
G'_x=2x-4F'_x\ \Rightarrow\ G'_x(1,0)=2-4\cdot1=-2\qquad\qquad G'_y=-4F'_y\ \Rightarrow\ G'_y(1,0)=-4\cdot(-1)=4
$$

$G$ es diferenciable en $(1,0)$ porque $y_p$ es un polinomio y $F\in C^1$.

**Paso 3 — aproximar.** $\Delta x=0{,}01$, $\Delta y=0{,}02$.

$$
G(1{,}01;\ 0{,}02)\approx 2+(-2)(0{,}01)+4\,(0{,}02)=2-0{,}02+0{,}08=2{,}06
$$

**Respuesta:** $G(1{,}01;\ 0{,}02)\approx 2{,}06$. Coincide con la resolución de Sylvina y con el examen corregido (ítem con "B").

### Tu turno 6

<details>
<summary>🔴 <strong>6.A (2026-03-03 P2 ≡ 2024-05-10 P2; misma implícita que 2025-07-29 T1a)</strong> — Sea z = f(x,y) definida por xz + z + y + ln(z − xy) = 10 en un disco centrado en (2,1). a) Obtenga la fórmula de aproximación lineal. b) Halle la recta normal al gráfico en (2, 1, f(2,1)) y analice si corta a la superficie x + y² = 7.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Es el ejercicio más reciclado del dataset (3 veces en 2 años). La derivación implícita y la recta normal están desarrolladas en la guía 04; acá va completo el inciso a.

**Paso 1 — el punto.** Con $x=2$, $y=1$: $2z+z+1+\ln(z-2)=10\Rightarrow 3z+\ln(z-2)=9$. Probando $z=3$: $9+\ln 1=9\ \checkmark$. Entonces $f(2,1)=3$.

**Paso 2 — derivadas de $F=xz+z+y+\ln(z-xy)-10$ en $(2,1,3)$** (ahí $z-xy=1$).

$$
F'_x=z-\frac{y}{z-xy}=3-1=2\qquad F'_y=1-\frac{x}{z-xy}=1-2=-1\qquad F'_z=x+1+\frac{1}{z-xy}=4
$$

$F\in C^1$ cerca del punto, $F(2,1,3)=0$ y $F'_z\ne 0$ ⇒ $f$ existe y es $C^1$ (diferenciable):

$$
f'_x(2,1)=-\frac{F'_x}{F'_z}=-\frac12\qquad\qquad f'_y(2,1)=-\frac{F'_y}{F'_z}=\frac14
$$

**a) Fórmula de aproximación lineal**, para $(x,y)$ cerca de $(2,1)$:

$$
f(x,y)\approx 3-\tfrac12\,(x-2)+\tfrac14\,(y-1)
$$

Ejemplo de uso (no lo piden): $f(2{,}02;\ 0{,}98)\approx 3-0{,}01-0{,}005=2{,}985$. El valor verdadero, resolviendo la ecuación numéricamente, es $2{,}98498$.

**b)** Dirección normal $\nabla F(2,1,3)=(2,-1,4)$:

$$
X=(2,1,3)+t\,(2,-1,4)
$$

En $x+y^2=7$: $2+2t+(1-t)^2=7\Rightarrow t^2=4\Rightarrow t=\pm2$. **Sí la corta**, en $(6,-1,11)$ y en $(-2,3,-5)$.

Coincide con `machete.md` §9 (B6) y con el P4 de `simulacros/2026-09-28-simulacro-02.md`.

</details>

</details>

---

## Resumen en una página

**Definiciones** ($f: D\subseteq\mathbb R^n\to\mathbb R$, $X_0\in D$). Máximo **local**: existe $\delta>0$ con $f(X)\le f(X_0)$ para todo $X\in E(X_0,\delta)\cap D$. Máximo **absoluto**: $f(X)\le f(X_0)$ para todo $X\in D$. Mínimos: con $\ge$. **Estricto**: el valor se alcanza solo en $X_0$; **amplio**: también en otros puntos. **Punto silla**: $\nabla f(X_0)=\bar 0$ y en todo entorno hay puntos con $f>f(X_0)$ y con $f<f(X_0)$.

**Condición necesaria.** Extremo local en un punto interior con $f$ diferenciable ⇒ $\nabla f=\bar 0$ ⇒ plano tangente horizontal. No es suficiente.

**Criterio del Hessiano** ($f\in C^2$, $\nabla f(P_0)=\bar 0$):

$$
\det Hf=f''_{xx}\,f''_{yy}-\big(f''_{xy}\big)^2
$$

| $\det Hf>0$, $f''_{xx}>0$ | $\det Hf>0$, $f''_{xx}<0$ | $\det Hf<0$ | $\det Hf=0$ |
|---|---|---|---|
| mínimo local | máximo local | punto silla | no decide ⇒ signo de $f(X)-f(P_0)$ |

**Receta de clasificar.** Sistema $f'_x=0$, $f'_y=0$ factorizado y por casos → filtrar con el dominio → $Hf(x,y)$ → evaluar punto por punto → nombre y valor.

**Cuando no decide o no hay derivadas.** $f(X)\ge f(P_0)$ para todo $X$ ⇒ mínimo absoluto; ver dónde vale la igualdad ⇒ estricto o amplio. Silla ⇒ mostrar los dos signos cerca del punto.

**Absolutos en cerrado y acotado.** Weierstrass (existen) → críticos del **interior** → **frontera** parametrizada, $h(t)=f(\gamma(t))$, $h'(t)=0$, más vértices → comparar valores. En $[a,b]$: críticos + los dos bordes.

**Taylor grado 2** ($\Delta x=x-a$, $\Delta y=y-b$):

$$
p_2=f+f'_x\,\Delta x+f'_y\,\Delta y+\tfrac12\left(f''_{xx}\,\Delta x^2+2f''_{xy}\,\Delta x\,\Delta y+f''_{yy}\,\Delta y^2\right)
$$

Leer: $f''_{xx}=2\cdot$coef$(\Delta x^2)$, $f''_{xy}=$ coef$(\Delta x\,\Delta y)$, $f''_{yy}=2\cdot$coef$(\Delta y^2)$. Sin términos lineales ⇒ punto crítico. Si viene en potencias de $x$, $y$: $\nabla f(a,b)=\nabla p_2(a,b)$. "$D(\nabla f)$" $=Hf$.

**Aproximación lineal.**

$$
f(x,y)\approx f(x_0,y_0)+f'_x(x_0,y_0)\,(x-x_0)+f'_y(x_0,y_0)\,(y-y_0)
$$

Punto base redondo; incrementos = pedido − base, con signo; derivadas en el base.

**Resultados para autocorregirte:** `2025-02-11 P1` mín local $(0,0)$, sillas $(\pm\sqrt2,-1)$ · `2026-07-14 T2a` V · `2024-07-30 T1b` solo silla en $(0,\pi)$ · `2025-05-20 T1b` $a=\tfrac32$, mín local $6$ · `2024-03-05 T1b` V · `2024-07-23 T1b` V · `2024-12-17 T1b` mín absoluto estricto · `2025-02-25 T2b` máx $9$ · `2025-07-15 T1b` V · `2025-12-16 P4` límite $2$ = mín de $g$ · `2026-05-19 P4` máx $2$ en $(0,2)$, mín $-2$ en $(0,-2)$ · `2025-07-29 P2` máx $5$, mín $-1$ · `2025-07-29 T1b` V · `2025-09-25 P3` $5{,}0005$ · `2024-12-10 P2` $a=5$, $b=7$ · `2026-02-10 P1` $2{,}06$ · `2026-03-03 P2` $3-\tfrac12(x-2)+\tfrac14(y-1)$.

## Errores típicos

1. **"$\det Hf<0$: el criterio no informa."** Falso: $\det<0$ es **punto silla**. El que no informa es $\det=0$.
2. **Usar el Hessiano en un punto que no es crítico.** Si te dan $Hf$ pero no el gradiente (`2024-03-05 T1b`), primero hay que mostrar $\nabla f=\bar 0$.
3. **Perder puntos críticos por dividir** en lugar de factorizar ($2x(y+1)=0$ tiene dos casos).
4. **No filtrar con el dominio**: en `2024-07-30 T1b` solo $(0,\pi)$ está en la franja.
5. **Responder "local" cuando preguntan "absoluto"** (o al revés). El Hessiano nunca prueba "absoluto".
6. **Quedarse en "no decide"**: si $\det=0$ hay que seguir con el signo de $f(X)-f(P_0)$ y dar la conclusión.
7. **Olvidar la frontera** en un dominio cerrado, o los bordes del intervalo. Sin críticos adentro igual hay máximo y mínimo.
8. **Escribir la desigualdad sin el "para todo"**: $f(x,y)\ge f(1,1)$ ¿para qué $(x,y)$? Ahí está la diferencia entre local y absoluto.
9. **Taylor: olvidar el factor 2** ($f''_{xx}=2\cdot$coef de $\Delta x^2$) o ponérselo al término cruzado.
10. **Taylor: leer coeficientes de un polinomio escrito en $x$, $y$ como si estuviera en $\Delta x$, $\Delta y$** (`2024-12-10 P2`).
11. **Concluir extremo de un Taylor con términos lineales**: si $\nabla f\ne\bar 0$, no hay extremo.
12. **Aproximación lineal con los incrementos al revés** o con las derivadas evaluadas en el punto pedido.
13. **No traducir los datos disfrazados**: "plano tangente horizontal", "admite máximo local en", "es extremo local" ⇒ $\nabla f=\bar 0$; "valor máximo 3 en $(1,2)$" ⇒ $f(1,2)=3$.
14. **Dar el punto sin el valor** (o el valor sin el punto) cuando el enunciado dice "calcularlos".

## Checkpoint (≈ 45 min, con reloj)

Mini-examen con formato de final **armado**: ningún ítem es de un final (los 23 ya están arriba). Son ítems reales de **primeros parciales** de la misma cátedra, con resolución de cátedra en `../primer-parcial/examenes/resueltos/`, y un inciso agregado que se declara. Sin material. Regla del final a escala: aprobás con **T + dos de los tres P**.

<details>
<summary>🔴 <strong>T (1er parcial 2019-10-11 T2, más un inciso de enunciar)</strong> — a) Defina máximo local de una función escalar de n variables y enuncie el criterio del Hessiano para f: ℝ² → ℝ de clase C². b) Determine si f(x,y) = x² + xy − y² + y + 1 tiene extremos locales y, en caso afirmativo, clasifíquelos.</summary>

<details>
<summary><strong>Resolución y puntaje</strong></summary>

**a) (5 puntos)** Definición (2 pts): sea $f: A\subseteq\mathbb R^n\to\mathbb R$, $A$ abierto; $f$ tiene un máximo local en $\bar x_0\in A$ si existe $\delta>0$ tal que $f(\bar x_0)\ge f(\bar x)$ para todo $\bar x\in E(\bar x_0,\delta)$. Criterio (3 pts): el recuadro de §2.1 con hipótesis y los cuatro casos; sin el caso $\det=0$, 2 pts.

**b) (5 puntos)**

$$
f'_x=2x+y=0\ \Rightarrow\ y=-2x\qquad\qquad f'_y=x-2y+1=0\ \Rightarrow\ x+4x+1=0\ \Rightarrow\ x=-\tfrac15,\ y=\tfrac25
$$

$$
Hf=\begin{pmatrix}2&1\\ 1&-2\end{pmatrix},\qquad\det Hf=-4-1=-5<0
$$

$f$ tiene un **punto silla** en $\left(-\tfrac15,\tfrac25\right)$. Como es el único punto crítico y el dominio es abierto, **$f$ no tiene extremos locales**. Coincide con la resolución de cátedra. *Puntaje: punto crítico 2, Hessiano 1, conclusión con las dos frases 2.*

</details>

</details>

<details>
<summary>🔴 <strong>P1 (1er parcial 2018-10-05 P4; variante de 2026-05-19 P4 con un punto crítico adentro)</strong> — Analice la existencia de extremos absolutos de f(x,y) = x² + y² − 2x en la región definida por x² + y² ≤ 4.</summary>

<details>
<summary><strong>Resolución y puntaje</strong></summary>

**Existencia (2 pts).** $f$ continua, región cerrada y acotada ⇒ existen máximo y mínimo absolutos (Weierstrass).

**Interior (3 pts).** $f'_x=2x-2=0$, $f'_y=2y=0$ ⇒ $(1,0)$, que está adentro ($1<4$). $f(1,0)=-1$.

**Frontera (3 pts).** $\gamma(t)=(2\cos t,\ 2\operatorname{sen}t)$:

$$
h(t)=4-4\cos t,\qquad h'(t)=4\operatorname{sen}t=0\ \Rightarrow\ t=0\ \text{ o }\ t=\pi
$$

Candidatos $(2,0)$ y $(-2,0)$: $f(2,0)=0$, $f(-2,0)=8$.

**Comparación (2 pts).**

| Punto | $(1,0)$ | $(2,0)$ | $(-2,0)$ |
|---|---|---|---|
| $f$ | $-1$ | $0$ | $8$ |

**Mínimo absoluto $-1$ en $(1,0)$; máximo absoluto $8$ en $(-2,0)$.** Coincide con la resolución de cátedra, que trata el borde con Lagrange ($(2x-2,\,2y)=\lambda\,(2x,\,2y)$ con $x^2+y^2=4$) y llega a los mismos dos puntos.

Atajo de control: $f=(x-1)^2+y^2-1$ es la distancia al cuadrado a $(1,0)$, menos $1$. El punto del disco más lejano a $(1,0)$ es $(-2,0)$.

</details>

</details>

<details>
<summary>🟠 <strong>P2 (1er parcial 2019-10-11 P4; el inciso c es agregado, variante de 2025-09-25 P3)</strong> — Siendo f ∈ C² tal que su polinomio de Taylor de grado 2 en el punto (0,1) es p(x,y) = 5 + x² + x(y−1) + 4(y−1)²: a) halle la ecuación del plano tangente a la gráfica de f en (0, 1, f(0,1)); b) analice si f tiene extremo local en (0,1); c) aproxime f(0,1; 0,9) con ese polinomio.</summary>

<details>
<summary><strong>Resolución y puntaje</strong></summary>

**Lectura (3 pts).** Centro $(0,1)$: $\Delta x=x$, $\Delta y=y-1$. $f(0,1)=5$; no hay términos lineales ⇒ $\nabla f(0,1)=(0,0)$; $f''_{xx}=2\cdot1=2$, $f''_{xy}=1$, $f''_{yy}=2\cdot4=8$.

**a) (2 pts)** $z=5+0\cdot x+0\cdot(y-1)$, es decir $z=5$.

**b) (3 pts)** Es punto crítico y

$$
\det Hf(0,1)=2\cdot8-1^2=15>0,\qquad f''_{xx}=2>0
$$

⇒ **mínimo local** en $(0,1)$, que vale $5$. (Cátedra: "$\det(Hf)_{(0,1)}=15>0$, $f''_{xx}(0,1)=2$; $f$ tiene mínimo local en $(0,1)$".)

**c) (2 pts)** $\Delta x=0{,}1$, $\Delta y=-0{,}1$:

$$
p(0{,}1;\ 0{,}9)=5+0{,}01+(0{,}1)(-0{,}1)+4\,(0{,}01)=5+0{,}01-0{,}01+0{,}04=5{,}04
$$

</details>

</details>

<details>
<summary>🟠 <strong>P3 (1er parcial 2022-12-16 P2; mismo formato que 2026-03-03 P2a)</strong> — Dada z = f(x,y) definida implícitamente por x·ln(z + x − 2) + y·e^(yz−6) − 3 = 0, calcule aproximadamente f(0,99; 3,02) mediante una aproximación lineal.</summary>

**Enunciado en limpio:** $x\ln(z+x-2)+y\,e^{yz-6}-3=0$.

<details>
<summary><strong>Resolución y puntaje</strong></summary>

**Punto base (2 pts).** $(1,3)$: $\ln(z_0-1)+3e^{3z_0-6}-3=0$ se cumple con $z_0=2$ ($\ln 1=0$, $3e^0=3$). $f(1,3)=2$.

**Derivadas (5 pts).** Con $G=x\ln(z+x-2)+y\,e^{yz-6}-3$ en $(1,3,2)$:

$$
G'_x=\ln(z+x-2)+\frac{x}{z+x-2}=0+1=1
$$

$$
G'_y=e^{yz-6}+yz\,e^{yz-6}=1+6=7\qquad\qquad G'_z=\frac{x}{z+x-2}+y^2e^{yz-6}=1+9=10
$$

$$
f'_x(1,3)=-\frac{1}{10}\qquad\qquad f'_y(1,3)=-\frac{7}{10}
$$

**Aproximación (3 pts).** $\Delta x=-0{,}01$, $\Delta y=0{,}02$:

$$
f(0{,}99;\ 3{,}02)\approx 2-\frac{1}{10}\,(-0{,}01)-\frac{7}{10}\,(0{,}02)=2+0{,}001-0{,}014=1{,}987
$$

Coincide con la resolución de cátedra ($1{,}987$). El valor verdadero es $1{,}98708$.

</details>

</details>

**Cómo leer tu resultado:** T bien + dos P bien = el tema está para el final. Si fallaste el T, releé §1.2 y §2.1 y escribí las definiciones de nuevo en blanco. Si fallaste P1, rehacé el Ejemplo guiado 5. Si fallaste P2 o P3, es cuenta: repasá la tabla de §5.2 y la receta de §6.2.

---

*Generado el 2026-12-07 desde `examenes/INDICE.md` (26 finales; 23 ítems con los tags `#Extremos`, `#Taylor` y `#AproximacionLineal`, todos incluidos como ejemplo guiado o tu turno), las resoluciones de `examenes/resueltos/` (2024-03-05, 2024-07-23 oficial, 2024-07-30, 2025-02-11, 2025-07-29, 2026-02-10, 2026-05-19), `repaso/machete.md`, `repaso/formulario.md`, `simulacros/2026-09-28-simulacro-02.md`, `../primer-parcial/repaso/machete.md` y las resoluciones de cátedra de `../primer-parcial/examenes/resueltos/` (2018-10-05, 2019-10-11, 2022-10-12, 2022-12-16). Resultados verificados con sympy; figuras en `../img/05-fig1…6` (script `../img/05-figuras.py`).*
