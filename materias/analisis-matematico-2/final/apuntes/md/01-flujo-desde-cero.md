# Flujo desde cero — para el final

> Fuentes: `examenes/INDICE.md` (los 33 ítems con `#Flujo` o `#Divergencia` de los 26 finales, 2024-03-05 → 2026-12-01), resoluciones de `examenes/resueltos/` (respuestas oficiales de cátedra del 2024-07-23; Sylvina 2026-02-10 y 2026-05-19; A. Rojas Torres 2024-03-05, 2024-05-10, 2024-07-30, 2024-10-09, 2025-02-11, 2025-02-18 y 2025-07-29), `repaso/practica-flujo.md`, `repaso/machete.md` (§1, §7.4, §8, §9), `repaso/formulario.md` (coordenadas), `repaso/patrones-por-mesa.md`, `simulacros/2026-09-28-simulacro-03.md` y los apuntes de clase `../segundo-parcial/apuntes/md/14-flujo.md` y `15-divergencia.md`. Todos los resultados verificados con sympy/mpmath. Generado 2026-12-07.
>
> **Cómo usarla:** leé de arriba abajo. Los **Ejemplos guiados** son ítems reales de final resueltos a la vista: leelos con lápiz y rehacé cada cuenta. Los **Tu turno** se hacen en papel y **sin mirar**; la corrección está plegada (el enunciado va en texto plano en el título desplegable, porque ahí no se renderizan fórmulas). Cada ítem lleva su origen (`AAAA-MM-DD Pn`) y su prioridad: 🔴 hacelo sí o sí · 🟠 si hay tiempo · ⚪ solo leé la resolución. Tiempo total: ≈ 5 h; la ruta corta, 90 min.
>
> **Qué sale de los finales y qué es mío:** los enunciados son los del `INDICE.md` (transcripción de los finales); la forma de presentar cada resolución (qué hipótesis se nombran, cómo se indica la orientación, la notación $\Phi_{\text{total}}$, $\Phi_{\text{tapa}}$) está copiada de las respuestas oficiales y de las resoluciones de `resueltos/`; el enunciado del teorema de Gauss es el del apunte de clase `15-divergencia.md`. Son agregados míos: las explicaciones "en criollo", la regla de decisión del §3, las cuentas intermedias, los chequeos por un segundo camino, las figuras y el **Checkpoint** (armado con variantes declaradas de ítems reales). Donde mi resultado difiere de una resolución del repo lo marco con ⚠.
>
> **Notación:** campo $f=(P,Q,R)$; versor normal $\check n$ (así lo escriben los enunciados); normal sin normalizar $N$; flujo $\Phi=\iint_S f\cdot\check n\,d\sigma$. Cilíndricas $(\rho,\varphi,z)$ y esféricas $(\rho,\theta,\varphi)$ con $\theta$ medido desde $z^+$, como en tu `formulario.md` (los finales escriben $r,\theta$ para las cilíndricas: es lo mismo).

---

> **🧭 Ruta corta (90 minutos, si solo hay una sesión para flujo)**
>
> - **Leé (40 min):** §0 (5 min) → **§3** la regla de decisión (5 min) → **§4.1–§4.3** y el Ejemplo guiado 1, `2026-12-01 P3` (10 min) → **§5.1–§5.2** y el Ejemplo guiado 3, `2026-09-29 P3`, el de tu mesa (10 min) → **§6.1** con la tabla de normales y el Ejemplo guiado 5, `2026-12-01 T2b` (5 min) → **§7.1** el enunciado de Gauss, escribilo una vez de memoria (5 min).
> - **Hacé (50 min), en este orden:** **4.A** `2026-07-14 P2` (8 min) → **5.A** `2025-09-25 P2` (10 min) → **5.D** `2025-02-11 P2` (7 min) → **6.A** `2025-12-09 P1` (12 min) → **7.A** `2025-02-18 T1` (5 min) → **4.B** `2026-05-19 P3` (8 min).
> - **Salteá:** §1–§2 si ya sabés sacar una normal (mirá solo la tabla del §2.5), §6.3 (cilindro), §8 y todo lo ⚪.
> - **Para que el práctico de flujo cuente alcanza con…** reconocer si la superficie es cerrada, calcular bien las tres derivadas de la divergencia, plantear el volumen en cilíndricas o esféricas y **escribir** las hipótesis de Gauss y la orientación. En 2026 eso resolvió el práctico de flujo de 6 de las 7 mesas que lo tomaron como P.

## 0. Qué te toman

El flujo es **el práctico más seguro del final**: aparece en **25 de los 26 finales** (falta solo en `2024-12-17`) y en **los 8 de 2026**. Son 33 ítems, que se reparten en cinco familias:

| Familia | Qué te dan | Cómo se resuelve | Ítems | Dónde cayó | Sección |
|---|---|---|---|---|---|
| **A · Frontera de un cuerpo** | "flujo saliente a través de la frontera de $V$", cuerpo dado por desigualdades; campo con términos feos ($e^{yz}$, $y^9$, funciones desconocidas) | **Gauss** directo: $\iiint_V\operatorname{div}f$ | **10** (8 calcular + 2 plantear) | `2024-03-05 P3` · `2024-07-30 P2` · `2024-10-09 P2` · `2024-12-10 P1` · `2025-02-25 P4` · `2025-07-29 P4` · `2026-05-19 P3` · `2026-07-14 P2` · `2026-07-28 P1` · **`2026-12-01 P3`** | §4 |
| **B · Superficie abierta con campo feo** | paraboloide o semiesfera **sin tapa**, "normal de tercera componente positiva"; campo con $\operatorname{sen}(yz)$, $e^{-xz}$, $h$ desconocida, o del que solo conocés el valor en $z=0$ | **Gauss cerrando con una tapa** y restando | **8** | `2024-05-10 P3` · `2024-07-23 T1a` · `2025-02-11 P2` · `2025-05-20 P3` · `2025-09-25 P2` · `2025-12-09 P2` · `2026-03-03 P4` · **`2026-09-29 P3`** | §5 |
| **C · Superficie abierta con campo simple** | porción de plano, gráfica $z=g(x,y)$ o $y=g(x,z)$, cilindro; orientación dada por una componente | **Directo**: $\iint_D f\cdot N$ | **8** | `2024-10-09 P1` · `2024-12-03 P3` · `2025-07-15 P4` · `2025-12-02 P4` · `2025-12-09 P1` · `2025-12-16 P3` · `2026-02-10 P2` · **`2026-12-01 T2b`** | §6 |
| **D · Teórico** | "Enuncie el teorema de Gauss con hipótesis" + un inciso corto: ¿aplicable a esta superficie?, ¿es nulo?, hallar $a$, inventar un campo | enunciado de memoria + una divergencia | **6** (3 teóricos de dos incisos) | `2025-02-18 T1a,T1b` · `2026-02-10 T1a,T1b` · `2026-02-24 T2a,T2b` | §7 |
| **E · "Flujo del rotor"** | flujo de $\operatorname{rot}F$ por una superficie | no es un flujo: es **Stokes** | **1** | `2024-07-23 P3` | §8 |

**Qué cambió en 2026.** En 2024–2025 las tres familias prácticas venían parejas (6 ítems de cada una). En 2026:

- El práctico de flujo pasó a ser casi siempre **"se resuelve con la divergencia"**: de los 7 prácticos de flujo del año, 4 son Gauss sobre un cuerpo (`05-19`, `07-14`, `07-28`, `12-01`), 2 son superficie abierta con tapa (`03-03`, `09-29`) y solo 1 es directo (`02-10 P2`).
- El campo trae **"basura" puesta a propósito** que muere al derivar: $y^9$, $z^{10}$, $e^{2xz}$, $e^{yz}$, $x\operatorname{sen}(z^4)$, $ye^{z}$, $x\cos(z^2)$. La divergencia queda constante o corta: $2z$, $2$, $3x^2+4+3z^2$, $1$, $3$.
- El cuerpo viene **recortado**: "$x\ge0$, $z\ge0$", "primer octante", "$\sqrt{x^2+y^2}\le z$". La dificultad real se mudó del flujo al **planteo de la integral triple** (límites en cilíndricas o esféricas).
- El teorema de Gauss cayó como **teórico** dos veces seguidas (`02-10 T1`, `02-24 T2`).

**Las dos últimas mesas.**

- `2026-09-29 P3` (la que rendiste): semiesfera **abierta** $z=\sqrt{4-x^2-y^2}$ con $f=(ye^{z},\ x\cos(z^2),\ 3+z)$ → Gauss con tapa, $\tfrac{52\pi}{3}$ (Ejemplo guiado 3). Es la misma superficie de `2025-02-11 P2`.
- `2026-12-01 P3`: frontera de esfera ∩ cono en el primer octante, $f=(e^{yz},\ x\operatorname{sen}(z^4),\ 3z)$ → Gauss, $\pi(\sqrt2-1)$ (Ejemplo guiado 1). Y además `T2b`, un V/F de **signo** de un flujo por un plano (Ejemplo guiado 5): primera vez que el flujo directo aparece dentro de un teórico.

**Lectura rápida:** si el 16/12 el práctico de flujo es como los de 2026, lo resolvés con cuatro cosas: (1) decidir cerrada / abierta, (2) tres derivadas, (3) una integral triple o un volumen conocido, (4) si era abierta, el flujo por un disco. El flujo directo sigue vivo, pero como ítem corto (plano o gráfica con $f\cdot N$ que se simplifica).

---

## 1. Qué es un flujo

### 1.1 La idea en criollo

Pensá el campo $f$ como la velocidad del agua en cada punto y la superficie $S$ como una red. El **flujo** es cuánta agua atraviesa la red por unidad de tiempo. Dos cosas lo determinan:

- **Solo cuenta lo que cruza de frente.** El agua que corre paralela a la red no la atraviesa. Lo que cruza es la componente del campo en la dirección perpendicular a la superficie: $f\cdot\check n$, con $\check n$ el versor normal.
- **Hay que decir hacia qué lado se cuenta.** Una superficie tiene dos caras, o sea dos versores normales posibles ($\check n$ y $-\check n$). Elegir uno es **orientar** la superficie. Si el campo cruza en el sentido de $\check n$, el flujo es positivo; si cruza al revés, negativo.

Sumando sobre toda la superficie:

$$
\Phi=\iint_S f\cdot\check n\,d\sigma
$$

![El mismo campo da flujo positivo o negativo según la normal elegida; en una superficie cerrada la orientación natural es la saliente](../img/01-fig1-idea-flujo.png)

**Consecuencia que se toma** (`2026-12-01 T2b`): si cambiás la orientación, el flujo **cambia de signo** y nada más. Por eso todo enunciado de flujo trae la orientación, o te pide que la indiques vos.

### 1.2 Cómo dicen la orientación los enunciados

| El enunciado dice… | Significa |
|---|---|
| "orientada con $\check n$ de tercera componente positiva", "normal hacia $z^+$" | de los dos normales, el que tiene la componente $z$ positiva (apunta "hacia arriba") |
| "versores normales con segunda componente negativa" | el que tiene la componente $y$ negativa |
| "normales salientes", "campo normal exterior", "flujo saliente" | la superficie es **cerrada** (frontera de un cuerpo) y el normal apunta hacia afuera del cuerpo |
| "indique la orientación elegida", "indicar el versor normal utilizado" | no te la dan: **la elegís vos y la escribís**. Sin eso el ítem está incompleto |

### 1.3 Cómo se calcula (la definición de clase)

Si $S$ está parametrizada por $\sigma(u,v)$ con $(u,v)\in D$:

$$
\iint_S f\cdot\check n\,d\sigma=\iint_D f\big(\sigma(u,v)\big)\cdot\big(\sigma'_u\times\sigma'_v\big)\,du\,dv
$$

El vector $N=\sigma'_u\times\sigma'_v$ es normal a la superficie pero **no** es un versor, y está bien que no lo sea: $\check n=\dfrac{N}{\lVert N\rVert}$ y $d\sigma=\lVert N\rVert\,du\,dv$, así que las normas se cancelan:

$$
\check n\,d\sigma=N\,du\,dv
$$

**En un flujo nunca calculás $\lVert N\rVert$.** (Eso es para área de superficie y masa de una chapa, que son otro ejercicio.) Calcular la norma en un flujo es perder tiempo y casi siempre termina en un error.

### 1.4 Qué dejar escrito en la hoja

En cualquier flujo, pase lo que pase: **(1)** qué superficie es (una frase o un dibujito), **(2)** el vector normal que usás y **hacia dónde apunta**, **(3)** la integral planteada con sus límites, **(4)** el resultado **con** su orientación ("$\Phi=\ldots$ con $\check n$ saliente").

---

## 2. Parametrizar la superficie y sacar la normal

Todo flujo directo (y toda tapa del §5) empieza acá. Hay tres tipos de superficie y un atajo.

![Las tres superficies: gráfica (se proyecta), cilindro (ángulo y altura), esfera (dos ángulos)](../img/01-fig2-normales.png)

### 2.1 Gráfica: se puede despejar una variable

Si de la ecuación podés **despejar una variable de forma única**, los parámetros son las otras dos. Para $z=g(x,y)$:

$$
\sigma(x,y)=\big(x,\ y,\ g(x,y)\big),\qquad \sigma'_x\times\sigma'_y=\big(-g'_x,\ -g'_y,\ 1\big)
$$

Esa normal tiene tercera componente $+1$: apunta hacia $z^+$. La región $D$ donde integrás es la **proyección** (la sombra) de la superficie sobre el plano $xy$.

Si la variable despejada es otra, la regla es la misma: **la variable despejada lleva el $1$ y las otras llevan menos la derivada**.

- $y=g(x,z)$: $N=(-g'_x,\ 1,\ -g'_z)$, apunta a $y^+$; se proyecta sobre el plano $xz$.
- $x=g(y,z)$: $N=(1,\ -g'_y,\ -g'_z)$, apunta a $x^+$; se proyecta sobre el plano $yz$.

**Atajo de la cátedra (el gradiente).** Si la superficie es $G(x,y,z)=0$, el gradiente $\nabla G$ ya es normal. Dividilo por la derivada respecto de la variable despejada y tenés la misma $N$ de arriba (salvo el signo, que igual hay que mirar). Así lo hace la resolución del `2026-02-10 P2`: de $x^2-y=0$ saca $N=(2x,-1,0)$ y "proyecta en $xz$".

### 2.2 Plano

Un plano $ax+by+cz=d$ tiene normal **constante** $(a,b,c)$. Como gráfica $z=\dfrac{d-ax-by}{c}$ da $N=\left(\dfrac ac,\ \dfrac bc,\ 1\right)$: el mismo vector, dividido por $c$. Por eso el flujo por un plano es el más corto de todos: $f\cdot N$ sale en un renglón.

Cuando el plano es "el plano tangente a la superficie $G=0$ en $A$" (`2024-10-09 P1`, `2025-12-09 P1`), la normal es $\nabla G(A)$ y el plano es $\nabla G(A)\cdot(X-A)=0$.

### 2.3 Cilindro: no se puede despejar

En $x^2+y^2=R^2$ no aparece $z$: a un punto $(x,y)$ del borde le corresponden infinitos $z$. No es gráfica de nada cómodo, así que se parametriza con el **ángulo** y la **altura**:

$$
\sigma(t,z)=\big(R\cos t,\ R\operatorname{sen}t,\ z\big),\qquad \sigma'_t\times\sigma'_z=\big(R\cos t,\ R\operatorname{sen}t,\ 0\big)
$$

Es la normal **saliente** (apunta desde el eje hacia afuera). Si el cilindro está corrido, $(x-a)^2+(y-b)^2=R^2$, sumás el centro: $\sigma(t,z)=(a+R\cos t,\ b+R\operatorname{sen}t,\ z)$ y la normal es la misma.

### 2.4 Esfera

Para $x^2+y^2+z^2=R^2$, con $\theta$ desde $z^+$ y $\varphi$ el giro:

$$
\sigma(\theta,\varphi)=\big(R\operatorname{sen}\theta\cos\varphi,\ R\operatorname{sen}\theta\operatorname{sen}\varphi,\ R\cos\theta\big),\qquad \sigma'_\theta\times\sigma'_\varphi=R\operatorname{sen}\theta\,(x,y,z)
$$

Saliente. El versor es $\check n=\dfrac{(x,y,z)}{R}$. En los finales **nunca hizo falta integrar un flujo sobre una esfera parametrizada**: cuando aparece una esfera o una semiesfera, el ejercicio sale por Gauss (§4, §5). Alcanza con saber cuál es el versor saliente para poder **indicarlo**.

### 2.5 Tabla de normales (lo único que hay que saber de memoria de esta sección)

| Superficie | $N$ sin normalizar | Apunta hacia | Parámetros / dónde se integra |
|---|---|---|---|
| gráfica $z=g(x,y)$ | $(-g'_x,\ -g'_y,\ 1)$ | $z^+$ | $(x,y)$ en la proyección $D_{xy}$ |
| gráfica $y=g(x,z)$ | $(-g'_x,\ 1,\ -g'_z)$ | $y^+$ | $(x,z)$ en $D_{xz}$ |
| gráfica $x=g(y,z)$ | $(1,\ -g'_y,\ -g'_z)$ | $x^+$ | $(y,z)$ en $D_{yz}$ |
| plano $ax+by+cz=d$ | $(a,b,c)$ (o dividido por $c$) | según el signo de la componente que nombre el enunciado | proyección sobre un plano coordenado |
| tapa plana $z=k$ | $(0,0,1)$ o $(0,0,-1)$ | arriba / abajo | el disco (o la región) de la tapa |
| cilindro $(x-a)^2+(y-b)^2=R^2$ | $(R\cos t,\ R\operatorname{sen}t,\ 0)$ | saliente | $(t,z)$ |
| esfera de radio $R$ | $R\operatorname{sen}\theta\,(x,y,z)$; versor $\frac{(x,y,z)}{R}$ | saliente | $(\theta,\varphi)$ |

**Cómo se fija la orientación con la tabla:** mirá en tu $N$ la componente que nombra el enunciado. Si tiene el signo pedido, listo. Si no, usás $-N$ (todas las componentes cambian de signo). Y lo escribís.

**Errores que cuestan el ítem en esta sección:** olvidar el signo menos de $-g'_x$, $-g'_y$; normalizar $N$ y después multiplicar otra vez por $\lVert N\rVert$; usar la normal de $z=g(x,y)$ para una superficie donde la despejada es $y$.

---

## 3. La regla de decisión: directo, Gauss o Gauss con tapa

Antes de escribir una sola integral, tres preguntas en este orden. Se contestan en un minuto y deciden todo el ejercicio.

**Pregunta 1 — ¿La superficie encierra un cuerpo?** Lo dice el enunciado con las palabras "**frontera** de $V$", "superficie frontera del cuerpo", "flujo **saliente**", "normal **exterior**". → **Gauss** (§4). No hay nada más que pensar.

**Pregunta 2 — Es abierta. ¿Cuánto vale la divergencia?** Calculala igual, **siempre**: son tres derivadas y lo hacés mentalmente.

- Si el campo trae algo que no se puede integrar ($\operatorname{sen}(yz)$, $e^{-xz}$, $\cos(z^2)$, una $h$ desconocida) **y** la divergencia es constante o corta **y** cerrar el cuerpo es **una** tapa plana (un disco) → **Gauss con tapa** (§5).
- Si del campo solo te dan el valor sobre un plano ("$f(x,y,0)=\ldots$") y te dicen que es solenoidal → **Gauss con tapa obligado** (§5).

**Pregunta 3 — Si no, ¿cómo queda $f\cdot N$?** Si la superficie es un **plano** (normal constante), o $f\cdot N$ se simplifica a un polinomio corto, o cerrar necesitaría dos o más tapas → **directo** (§6).

| Señal en el enunciado | Camino | Casos reales |
|---|---|---|
| "frontera de…", "saliente", "exterior" | Gauss | los 10 de la familia A |
| paraboloide / semiesfera abierta + campo con funciones raras o desconocidas | Gauss con tapa | `2026-09-29 P3`, `2026-03-03 P4`, `2025-12-09 P2`, `2025-09-25 P2`, `2025-05-20 P3`, `2024-05-10 P3` |
| "campo solenoidal" + valor del campo solo en $z=0$ | Gauss con tapa (no hay otra) | `2025-02-11 P2` |
| "porción del plano…", "plano tangente a… en…" | directo | `2026-12-01 T2b`, `2025-12-09 P1`, `2024-10-09 P1` |
| gráfica recortada con campo polinómico; "primer octante" con cilindro | directo | `2026-02-10 P2`, `2024-12-03 P3`, `2025-07-15 P4`, `2025-12-02 P4` |
| "flujo de $\operatorname{rot}F$" | Stokes (§8) | `2024-07-23 P3` |
| "¿es aplicable Gauss en forma directa a…?" | completar cuadrados y ver si es cerrada (§7) | `2026-02-10 T1a` |

**Lo que nunca hay que hacer:** arrancar la integral directa sobre un paraboloide o una semiesfera sin haber mirado la divergencia. En `2026-09-29 P3` el camino directo deja $ye^{z}$ y $x\cos(z^2)$ evaluados en $z=\sqrt{4-x^2-y^2}$ dentro de la integral; por Gauss son dos renglones.

### Tu turno 3: decidí sin calcular

<details>
<summary>🔴 <strong>3.A (ocho enunciados reales)</strong> — Para cada uno decí solo el camino: Gauss, Gauss con tapa o directo. (1) f = (x + y⁹, z¹⁰ − y, x⁵ + 2z), frontera de x² + y² ≤ z ≤ 5 en el 1er octante. (2) f = (x, y, x + 2y + xz), S: y = x² con 0 ≤ z ≤ 9 − x², normal de 2.ª componente negativa. (3) f = (3x + yz, xy·e^(−xz), e^(−xz)), z = 1 − x²/4 − y² sobre el plano xy, normal hacia z⁺. (4) f = (y, 0, 0), porción del plano tangente con 4x² + y² ≤ 4, y ≥ 0. (5) f solenoidal con f(x,y,0) = (x, y − 2, y²), Σ: z = √(4 − x² − y²). (6) f = (−y, x, xz), cilindro x² + y² = 2x con z ≤ 4 − (x² + y²), 1er octante. (7) f = (7x + yz, ln x² − h(x,z), −3z), z = 5 − 4x² − 4y² con z ≥ 1. (8) f = (xy², yz², zx²), frontera de 1 ≤ x² + y² + z² ≤ 9, z ≥ 0.</summary>

<details>
<summary><strong>Respuestas</strong></summary>

1. **Gauss** ("frontera"). $\operatorname{div}f=1-1+2=2$. → 4.A.
2. **Directo**: abierta, campo polinómico, y cerrarla pediría dos tapas curvas. → Ejemplo guiado 6.
3. **Gauss con tapa**: $e^{-xz}$ no se integra, $\operatorname{div}f=3$, la tapa es la elipse en $z=0$. → 5.B.
4. **Directo**: es un plano, la normal es constante. → 6.B.
5. **Gauss con tapa**, obligado: no conocés $f$ sobre la semiesfera, solo sobre $z=0$. → 5.D.
6. **Directo** con el cilindro parametrizado: en el primer octante cerrar pide tres caras más. → Ejemplo guiado 7.
7. **Gauss con tapa**: $h$ desconocida, $\operatorname{div}f=7-3=4$, la tapa es el disco $z=1$. → Ejemplo guiado 4.
8. **Gauss** ("frontera"). $\operatorname{div}f=x^2+y^2+z^2$, esféricas. → 4.E.

</details>

</details>

---

## 4. Familia A — Flujo saliente por la frontera de un cuerpo: Gauss

### 4.1 La idea

Lo que sale por la piel de un cuerpo es lo que se "fabrica" adentro. La **divergencia** mide cuánto campo nace en cada punto; sumada sobre todo el cuerpo da el flujo saliente total:

$$
\oiint_{S}f\cdot\check n\,d\sigma=\iiint_V\operatorname{div}f\,dx\,dy\,dz,\qquad \operatorname{div}f=P'_x+Q'_y+R'_z
$$

En lugar de una integral de superficie por **cada cara** del cuerpo (en `2026-12-01 P3` son cuatro caras), hacés **una** integral triple. Y como cada componente se deriva solo respecto de **su propia variable**, todo lo que no dependa de esa variable muere: en $f=(e^{yz},\ x\operatorname{sen}(z^4),\ 3z)$, $e^{yz}$ no tiene $x$ y $x\operatorname{sen}(z^4)$ no tiene $y$. Queda $\operatorname{div}f=3$. Para eso está puesta la "basura".

### 4.2 Receta

1. **Reconocé** que es cerrada ("frontera de $V$") y **dibujá el cuerpo** (un corte vertical y la sombra sobre el piso alcanzan).
2. **Hipótesis**, una línea: "$f\in C^1(\mathbb R^3)$; $S$ es la frontera del sólido $V$, superficie cerrada orientada con normales salientes ⇒ vale el teorema de la divergencia".
3. **Divergencia:** $P$ respecto de $x$, $Q$ respecto de $y$, $R$ respecto de $z$. Escribí las tres derivadas por separado.
4. **Integral triple.** Si la divergencia es **constante** $k$: $\Phi=k\cdot\operatorname{vol}(V)$, y si el volumen es conocido (tabla de abajo) no integrás nada. Si no, planteá en cilíndricas o esféricas (§4.4).
5. **Orientación:** Gauss da el flujo **saliente**. Si pidieran entrante, cambiás el signo al final. Escribí "con normales salientes (hacia el exterior de $V$)".

Volúmenes que ahorran la integral cuando $\operatorname{div}f$ es constante:

| Cuerpo | Volumen |
|---|---|
| esfera de radio $R$ (semiesfera: la mitad; un octante: la octava parte) | $\tfrac43\pi R^3$ |
| cilindro de radio $R$ y altura $h$ | $\pi R^2h$ |
| paraboloide $z=h-c\,(x^2+y^2)$ sobre su base (radio $R$, altura $h$) | $\tfrac12\pi R^2h$ (la mitad del cilindro que lo contiene) |
| paraboloide elíptico de semiejes $a,b$ y altura $h$ | $\tfrac12\pi abh$ |
| cono de radio $R$ y altura $h$ | $\tfrac13\pi R^2h$ |
| sector esférico: esfera de radio $R$ ∩ cono $z\ge\sqrt{x^2+y^2}$ | $\tfrac{2\pi}{3}R^3\left(1-\tfrac{\sqrt2}{2}\right)$ |
| tetraedro de interceptos $a,b,c$ | $\tfrac{abc}{6}$ |

### 4.3 Qué dejar escrito en la hoja

Así presenta la resolución de `2026-05-19 P3` (Sylvina), y es lo que el corrector busca:

> Superficie frontera ⇒ Gauss directo. $f\in C^1$ (polinomios) ✓. $S$ cerrada, frontera de $V$ (región de $\mathbb R^3$), orientada al exterior ⇒ $\oiint_S f\cdot\check n\,d\sigma=\iiint_V\operatorname{div}f\,dx\,dy\,dz$. $\operatorname{div}f=P'_x+Q'_y+R'_z=\ldots$

Después el dibujo del cuerpo con sus límites, la integral y el resultado recuadrado con la orientación. Si en vez de polinomios hay exponenciales o senos, la justificación es "composición de funciones $C^1$". Si hay una función desconocida, usás la hipótesis que te dan ("$g\in C^1$", "$h$ armónica").

### 4.4 Los límites: cilíndricas o esféricas

| El cuerpo es… | Sistema | Límites |
|---|---|---|
| entre un piso y un techo $z_1(x,y)\le z\le z_2(x,y)$ (paraboloide con tapa, cilindro) | cilíndricas, $\lvert J\rvert=\rho$ | $z$ entre piso y techo; $\rho$ hasta donde se cortan piso y techo; $\varphi$ según el recorte |
| lo mismo con el eje en $y$ ($x^2+z^2\le\ldots$) | cilíndricas con eje $y$: $x=\rho\cos\varphi$, $z=\rho\operatorname{sen}\varphi$ | $y$ entre las dos tapas |
| esfera, semiesfera, capa esférica | esféricas, $\lvert J\rvert=\rho^2\operatorname{sen}\theta$ | $\rho$ entre radios; $\theta\in[0,\pi]$ entera, $[0,\tfrac\pi2]$ si $z\ge0$ |
| esfera ∩ cono $z\ge\sqrt{x^2+y^2}$ | esféricas | $\theta\in[0,\tfrac\pi4]$, $\rho\in[0,R]$ |
| poliedro (planos) | cartesianas | una variable entre dos planos, las otras dos sobre la proyección |

Los recortes se traducen así: "primer octante" o "$x\ge0$, $y\ge0$" → $\varphi\in[0,\tfrac\pi2]$; "$y\ge0$" → $\varphi\in[0,\pi]$; "$x\ge0$" → $\varphi\in[-\tfrac\pi2,\tfrac\pi2]$; "$z\ge0$" → $\theta\in[0,\tfrac\pi2]$ en esféricas.

### 4.5 Errores que cuestan el ítem

- Derivar $P$ respecto de $y$ o de $z$ (la divergencia **no** es "derivar todo respecto de todo").
- Olvidar el jacobiano ($\rho$ o $\rho^2\operatorname{sen}\theta$).
- Llevar $\rho$ hasta el radio de la esfera cuando el cuerpo termina en la **intersección** con el cono o con el paraboloide.
- Usar el volumen del cuerpo entero cuando el enunciado lo recorta al primer octante.
- No escribir las hipótesis ni la orientación.

### Ejemplo guiado 1 — `2026-12-01 P3`: esfera ∩ cono en el primer octante

**Enunciado.** Calcular el flujo de $f=(e^{yz},\ x\operatorname{sen}(z^4),\ 3z)$ a través de $S$, frontera de $V:\ x^2+y^2+z^2\le2,\ \sqrt{x^2+y^2}\le z,\ x\ge0,\ y\ge0$, orientada con normales salientes.

**Paso 1 — qué superficie es.** "Frontera de $V$": cerrada. $V$ es el pedazo de "cucurucho" (adentro de la esfera de radio $\sqrt2$, arriba del cono) que cae sobre el primer cuadrante. Su frontera tiene **cuatro** caras: el casquete esférico, el trozo de cono y dos caras planas (en $x=0$ y en $y=0$). Directo serían cuatro integrales con $e^{yz}$ adentro. → Gauss.

![Corte vertical del cuerpo: entre el eje z, el cono (θ = π/4) y la esfera de radio √2; visto desde arriba es un cuarto de disco](../img/01-fig3-esfera-cono.png)

**Paso 2 — hipótesis.** $f\in C^1(\mathbb R^3)$ (exponenciales, senos y polinomios); $S$ es la frontera del sólido acotado $V$, cerrada, orientada con normales salientes. Vale el teorema de la divergencia.

**Paso 3 — divergencia.**

$$
P'_x=\frac{\partial}{\partial x}\big(e^{yz}\big)=0,\qquad Q'_y=\frac{\partial}{\partial y}\big(x\operatorname{sen}(z^4)\big)=0,\qquad R'_z=\frac{\partial}{\partial z}(3z)=3\ \Longrightarrow\ \operatorname{div}f=3
$$

**Paso 4 — el volumen, en esféricas.** La esfera es $\rho=\sqrt2$. El cono $z=\sqrt{x^2+y^2}$ es $\theta=\tfrac\pi4$, y "$\sqrt{x^2+y^2}\le z$" es estar **arriba** del cono: $\theta\in[0,\tfrac\pi4]$. Con $x\ge0$, $y\ge0$: $\varphi\in[0,\tfrac\pi2]$.

$$
\operatorname{vol}(V)=\int_0^{\pi/2}d\varphi\int_0^{\pi/4}\operatorname{sen}\theta\,d\theta\int_0^{\sqrt2}\rho^2\,d\rho=\frac\pi2\cdot\left(1-\frac{\sqrt2}{2}\right)\cdot\frac{2\sqrt2}{3}
$$

Como $\left(1-\frac{\sqrt2}{2}\right)\cdot\frac{2\sqrt2}{3}=\frac{2\sqrt2-2}{3}$:

$$
\operatorname{vol}(V)=\frac{\pi(\sqrt2-1)}{3}
$$

**Paso 5 — resultado.**

$$
\Phi=\iiint_V3\,dV=3\cdot\frac{\pi(\sqrt2-1)}{3}=\pi\,(\sqrt2-1)\approx1{,}30\qquad\text{(con normales salientes)}
$$

**Chequeo por otro camino (cilíndricas).** Cono y esfera se cortan donde $\rho^2+\rho^2=2$, o sea $\rho=1$; el piso es el cono ($z=\rho$) y el techo la esfera ($z=\sqrt{2-\rho^2}$):

$$
\int_0^{\pi/2}\!\!\int_0^1\!\!\int_\rho^{\sqrt{2-\rho^2}}\rho\,dz\,d\rho\,d\varphi=\frac\pi2\left[\frac{2\sqrt2-1}{3}-\frac13\right]=\frac{\pi(\sqrt2-1)}{3}\ \checkmark
$$

### Ejemplo guiado 2 — `2026-07-28 P1`: cilindro con eje $y$ y divergencia no constante

**Enunciado.** Calcular el flujo saliente de $f=(x^3+yz^2,\ 4y+e^{2xz},\ z^3+xe^{y})$ a través de la frontera de $\Omega:\ x^2+z^2\le4,\ 0\le y\le2$.

**Paso 1.** "Frontera de $\Omega$": cerrada → Gauss. $\Omega$ es un cilindro macizo de radio 2 **acostado sobre el eje $y$** (la ecuación del círculo está en $x$ y $z$), de largo 2. $f\in C^1(\mathbb R^3)$.

**Paso 2 — divergencia.**

$$
P'_x=3x^2,\qquad Q'_y=4,\qquad R'_z=3z^2\ \Longrightarrow\ \operatorname{div}f=3x^2+3z^2+4
$$

Los términos $yz^2$, $e^{2xz}$ y $xe^{y}$ no aportan: ninguno depende de la variable respecto de la que se deriva su componente.

**Paso 3 — cilíndricas con eje $y$.** $x=\rho\cos\varphi$, $z=\rho\operatorname{sen}\varphi$, $y=y$, $\lvert J\rvert=\rho$. Entonces $x^2+z^2=\rho^2$ y $\operatorname{div}f=3\rho^2+4$, con $\rho\in[0,2]$, $\varphi\in[0,2\pi]$, $y\in[0,2]$.

$$
\Phi=\int_0^{2\pi}\!\!\int_0^2\!\!\int_0^2(3\rho^2+4)\,\rho\,dy\,d\rho\,d\varphi=2\pi\cdot2\cdot\left[\frac{3\rho^4}{4}+2\rho^2\right]_0^2=4\pi\,(12+8)
$$

$$
\Phi=80\pi\qquad\text{(saliente)}
$$

Este es el ejemplo que conviene dar si te piden "un ejemplo donde se note la practicidad del teorema" (`2026-02-24 T2a`): directo eran tres caras con exponenciales; por Gauss, una integral de polinomios.

### Tu turno 4

<details>
<summary>🔴 <strong>4.A (2026-07-14 P2)</strong> — Flujo saliente de f = (x + y⁹, z¹⁰ − y, x⁵ + 2z) por la frontera de la parte de V: x² + y² ≤ z ≤ 5 contenida en el primer octante.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** "Frontera": cerrada → Gauss. $f\in C^1(\mathbb R^3)$ (polinomios). El cuerpo es el paraboloide macizo $z\ge x^2+y^2$ tapado en $z=5$, cortado al primer octante (un cuarto).

**Paso 2 — divergencia.**

$$
P'_x=1,\qquad Q'_y=-1,\qquad R'_z=2\ \Longrightarrow\ \operatorname{div}f=2
$$

**Paso 3 — volumen en cilíndricas.** Piso $z=\rho^2$, techo $z=5$; se cortan en $\rho=\sqrt5$; primer octante: $\varphi\in[0,\tfrac\pi2]$.

$$
\operatorname{vol}=\int_0^{\pi/2}\!\!\int_0^{\sqrt5}(5-\rho^2)\,\rho\,d\rho\,d\varphi=\frac\pi2\left[\frac{5\rho^2}{2}-\frac{\rho^4}{4}\right]_0^{\sqrt5}=\frac\pi2\cdot\frac{25}{4}=\frac{25\pi}{8}
$$

(Chequeo: el paraboloide entero vale $\tfrac12\pi R^2h=\tfrac12\pi\cdot5\cdot5=\tfrac{25\pi}{2}$; un cuarto, $\tfrac{25\pi}{8}$ ✓.)

**Resultado.**

$$
\Phi=2\cdot\frac{25\pi}{8}=\frac{25\pi}{4}\qquad\text{(saliente)}
$$

</details>

</details>

<details>
<summary>🔴 <strong>4.B (2026-05-19 P3)</strong> — Flujo de f = (y² + z², x² + z², z²) por la frontera de V: x² + y² + z² ≤ 9, x ≥ 0, z ≥ 0. Indicar la orientación.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** Frontera de un cuerpo → Gauss; $f\in C^1$ (polinomios). $V$ es un cuarto de bola de radio 3. Orientación elegida: **saliente** (hacia el exterior de $V$).

**Paso 2 — divergencia.** $P'_x=0$, $Q'_y=0$, $R'_z=2z$ ⇒ $\operatorname{div}f=2z$.

**Paso 3 — integral en cilíndricas.** $z\in[0,\sqrt{9-\rho^2}]$, $\rho\in[0,3]$; "$x\ge0$" es media vuelta: $\varphi\in[-\tfrac\pi2,\tfrac\pi2]$.

$$
\Phi=\int_{-\pi/2}^{\pi/2}\!\!\int_0^3\!\!\int_0^{\sqrt{9-\rho^2}}2z\,\rho\,dz\,d\rho\,d\varphi=\pi\int_0^3\rho\,(9-\rho^2)\,d\rho=\pi\left[\frac{9\rho^2}{2}-\frac{\rho^4}{4}\right]_0^3=\pi\left(\frac{81}{2}-\frac{81}{4}\right)
$$

$$
\Phi=\frac{81\pi}{4}\qquad\text{(saliente)}
$$

Coincide con la resolución de `resueltos/2026-05-19_resuelto-sylvina.pdf`. (Ahí el ángulo va de $0$ a $\pi$, que es la mitad $y\ge0$ en vez de $x\ge0$; como el integrando no depende del ángulo, da lo mismo. En la hoja poné el intervalo que corresponde.) En esféricas también sale: $\int_{-\pi/2}^{\pi/2}\!\int_0^{\pi/2}\!\int_0^3 2\rho\cos\theta\,\rho^2\operatorname{sen}\theta\,d\rho\,d\theta\,d\varphi=\pi\cdot\tfrac12\cdot\tfrac{81}{2}$ ✓.

</details>

</details>

<details>
<summary>🟠 <strong>4.C (2025-07-29 P4)</strong> — Flujo de f = (x³ + y³, x³ + z³, x³ + y³) por S, frontera de H: 3 ≤ z ≤ 7 − x² − y², normal saliente.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** Cerrada → Gauss; $f\in C^1$. $H$ está entre el plano $z=3$ y el paraboloide $z=7-x^2-y^2$; se cortan donde $7-\rho^2=3$, o sea $\rho=2$.

**Paso 2 — divergencia.** $P'_x=3x^2$, $Q'_y=0$, $R'_z=0$ ⇒ $\operatorname{div}f=3x^2$. No es constante: hay que integrar.

**Paso 3 — cilíndricas.** $x=\rho\cos\varphi$; $z\in[3,\ 7-\rho^2]$ (alto $4-\rho^2$).

$$
\Phi=\int_0^{2\pi}\!\!\int_0^2 3\rho^2\cos^2\varphi\,(4-\rho^2)\,\rho\,d\rho\,d\varphi=3\cdot\underbrace{\int_0^{2\pi}\cos^2\varphi\,d\varphi}_{\pi}\cdot\int_0^2(4\rho^3-\rho^5)\,d\rho=3\pi\left(16-\frac{32}{3}\right)
$$

$$
\Phi=16\pi\qquad\text{(saliente)}
$$

Coincide con `resueltos/2025-07-29_resuelto.pdf`.

</details>

</details>

<details>
<summary>🟠 <strong>4.D (2025-02-25 P4)</strong> — S es la frontera de y ≥ x² + z² con y ≤ 4. Flujo saliente de f, campo conservativo con potencial U = xy + z² + C. Indicar la orientación.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — el campo.** Conservativo con potencial $U$ quiere decir $f=\nabla U$:

$$
f=(U'_x,\ U'_y,\ U'_z)=(y,\ x,\ 2z)
$$

**Paso 2.** Frontera de un cuerpo → Gauss; $f\in C^1$. El cuerpo es un paraboloide macizo con **eje $y$**, tapado por el disco $y=4$.

**Paso 3 — divergencia.** $P'_x=0$, $Q'_y=0$, $R'_z=2$ ⇒ $\operatorname{div}f=2$ (es el laplaciano de $U$).

**Paso 4 — volumen.** Paraboloide de altura $h=4$ y radio de base $R=2$: $\operatorname{vol}=\tfrac12\pi R^2h=8\pi$. (Con integral: $\int_0^{2\pi}\!\int_0^2(4-\rho^2)\rho\,d\rho\,d\varphi=2\pi\,(8-4)=8\pi$ ✓.)

$$
\Phi=2\cdot8\pi=16\pi\qquad\text{con normales salientes (hacia el exterior del cuerpo)}
$$

</details>

</details>

<details>
<summary>🟠 <strong>4.E (2024-10-09 P2)</strong> — Flujo de f = (xy², yz², zx²) por la frontera de 1 ≤ x² + y² + z² ≤ 9, z ≥ 0, con normal exterior.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** Cerrada → Gauss; $f\in C^1$. El cuerpo es media **capa esférica** entre los radios 1 y 3. Su frontera tiene tres caras (semiesfera de afuera, semiesfera de adentro y la corona plana en $z=0$): por eso conviene Gauss.

**Paso 2 — divergencia.**

$$
P'_x=y^2,\qquad Q'_y=z^2,\qquad R'_z=x^2\ \Longrightarrow\ \operatorname{div}f=x^2+y^2+z^2=\rho^2
$$

**Paso 3 — esféricas.** $\rho\in[1,3]$, $\theta\in[0,\tfrac\pi2]$, $\varphi\in[0,2\pi]$.

$$
\Phi=\int_0^{2\pi}\!\!\int_0^{\pi/2}\!\!\int_1^3\rho^2\cdot\rho^2\operatorname{sen}\theta\,d\rho\,d\theta\,d\varphi=2\pi\cdot1\cdot\left[\frac{\rho^5}{5}\right]_1^3=2\pi\cdot\frac{243-1}{5}
$$

$$
\Phi=\frac{484\pi}{5}\qquad\text{(normal exterior)}
$$

</details>

</details>

<details>
<summary>🟠 <strong>4.F (2024-07-30 P2)</strong> — Flujo saliente de F = (3x + h′ₓ, −2y + h′ᵧ, 2x² + h′_z) por la frontera de T: x² + y² + z² ≤ 9, z ≥ 0, con h armónica (∇²h = 0).</summary>

**Enunciado en limpio:** $F=(3x+h'_x,\ -2y+h'_y,\ 2x^2+h'_z)$, con $\nabla^2h=h''_{xx}+h''_{yy}+h''_{zz}=0$.

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** Cerrada → Gauss. $h$ armónica es $C^2$, así que $F\in C^1$.

**Paso 2 — divergencia.**

$$
\operatorname{div}F=(3+h''_{xx})+(-2+h''_{yy})+(0+h''_{zz})=1+\nabla^2h=1
$$

Las derivadas de $h$ se juntan en el laplaciano, que vale cero por hipótesis. Ese es todo el ejercicio: "$h$ armónica" está puesto para que $h$ desaparezca.

**Paso 3.** $\Phi=\operatorname{vol}(T)$, y $T$ es la semiesfera maciza de radio 3:

$$
\Phi=\frac12\cdot\frac43\pi\cdot3^3=18\pi\qquad\text{(saliente)}
$$

Coincide con `resueltos/2024-07-30_resuelto.pdf`.

</details>

</details>

<details>
<summary>⚪ <strong>4.G (2024-03-05 P3)</strong> — Plantear (sin calcular) el flujo de ∇φ, con φ = 2x² − 4yz², por la frontera de W: 2x + y ≤ 4, x + z ≤ 2, primer octante.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — el campo.** $f=\nabla\varphi=(4x,\ -4z^2,\ -8yz)$.

**Paso 2.** Frontera de un cuerpo → Gauss; $f\in C^1$. $W$ es un poliedro de cinco caras (los tres planos coordenados, $2x+y=4$ y $x+z=2$): directo serían cinco integrales.

**Paso 3 — divergencia.** $P'_x=4$, $Q'_y=0$, $R'_z=-8y$ ⇒ $\operatorname{div}f=4-8y$.

**Paso 4 — límites.** En el primer octante, $y\le4-2x$ y $z\le2-x$ obligan a $x\le2$. Para cada $x\in[0,2]$: $0\le y\le4-2x$ y $0\le z\le2-x$.

$$
\Phi=\int_0^2\!\!\int_0^{4-2x}\!\!\int_0^{2-x}(4-8y)\,dz\,dy\,dx\qquad\text{(saliente)}
$$

Eso es lo que piden, y coincide con el planteo de `resueltos/2024-03-05_resuelto.pdf`. Si querés el valor para autocorregirte: $-\tfrac{128}{3}$.

</details>

</details>

<details>
<summary>⚪ <strong>4.H (2024-12-10 P1)</strong> — Plantear el flujo saliente de f ∈ C¹(ℝ³) por la frontera de H: 0 ≤ z ≤ √(x² + y²), x² + y² ≤ 4, x² + y² − 2y ≤ 0, x ≥ 0, y ≥ 0, con Df dada.</summary>

<details>
<summary><strong>Resolución (con una duda de enunciado)</strong></summary>

**⚠ Duda de enunciado.** El `INDICE.md` dice "con $Df$ dada" pero **no transcribe la matriz**, así que la divergencia queda indicada. Además, tal como está transcripto, la condición $x^2+y^2\le4$ es redundante (el disco $x^2+(y-1)^2\le1$ ya está adentro del de radio 2); resuelvo con esa lectura.

**Paso 1.** Frontera de un cuerpo y $f\in C^1$ → Gauss. Cuando te dan $Df$ y no $f$, la divergencia es la **traza** de la matriz (la suma de la diagonal):

$$
\operatorname{div}f=P'_x+Q'_y+R'_z=(Df)_{11}+(Df)_{22}+(Df)_{33}
$$

Las entradas fuera de la diagonal no se usan.

**Paso 2 — la región.** $x^2+y^2-2y\le0$ ⇔ $x^2+(y-1)^2\le1$: disco de radio 1 centrado en $(0,1)$. En polares, $\rho^2\le2\rho\operatorname{sen}\varphi$ ⇔ $\rho\le2\operatorname{sen}\varphi$. Con $x\ge0$, $y\ge0$: $\varphi\in[0,\tfrac\pi2]$ (la mitad derecha del disco). En altura, del piso $z=0$ al cono $z=\rho$.

**Paso 3 — planteo.**

$$
\Phi=\int_0^{\pi/2}\!\!\int_0^{2\operatorname{sen}\varphi}\!\!\int_0^{\rho}\operatorname{div}f\ \rho\,dz\,d\rho\,d\varphi\qquad\text{(saliente)}
$$

con $\operatorname{div}f$ escrita en cilíndricas. Si en el original la segunda condición fuera $x^2+y^2-2y\ge0$ (afuera del disco chico), $\rho$ iría de $2\operatorname{sen}\varphi$ a $2$.

</details>

</details>

---

## 5. Familia B — Superficie abierta con campo feo: cerrar con una tapa

### 5.1 La idea

Gauss solo vale para superficies cerradas. Pero si a un paraboloide o a una semiesfera abierta le agregás **la tapa que le falta** (un disco plano), el conjunto sí encierra un cuerpo. Aplicás Gauss al cuerpo entero y despejás la parte que te pidieron:

$$
\Phi_S+\Phi_{\text{tapa}}=\iiint_V\operatorname{div}f\,dV\quad\Longrightarrow\quad\Phi_S=\iiint_V\operatorname{div}f\,dV-\Phi_{\text{tapa}}\qquad\text{(todo con normales salientes)}
$$

![La semiesfera abierta más el disco z = 0 forman una superficie cerrada; la normal saliente de la tapa apunta hacia abajo](../img/01-fig4-semiesfera-tapa.png)

Así resuelven las **respuestas oficiales** de `2024-07-23 T1a`: escriben $\Phi_{\text{total}}$, $\Phi_{\text{tapa}}$ y despejan $\Phi_S$. El negocio es que el flujo por la tapa es fácil: en una tapa $z=k$ la normal es $(0,0,\pm1)$, así que **solo interviene la tercera componente** del campo, evaluada en $z=k$. Los términos feos de $P$ y $Q$ ni aparecen.

### 5.2 Receta

1. **Calculá la divergencia** y confirmá que es constante o corta.
2. **Elegí la tapa** $T$: el disco (o la elipse) plano que cierra el cuerpo. Sale de la condición del enunciado: "$z\ge0$" → tapa en $z=0$; "$z\ge1$" → tapa en $z=1$; "$z\le2$" → tapa en $z=2$; "$y\le4$" → tapa en $y=4$.
3. **Hipótesis:** $f\in C^1$ en el cuerpo $V$; $S\cup T$ es la frontera de $V$, cerrada, orientada con normales salientes ⇒ Gauss.
4. **Integral triple** $\iiint_V\operatorname{div}f\,dV$ como en el §4.
5. **Flujo por la tapa con la normal saliente del cuerpo.** Si la tapa es el **piso** del cuerpo, la saliente es $(0,0,-1)$ y $\Phi_T=-\iint_T R(x,y,k)\,dA$. Si es el **techo**, la saliente es $(0,0,1)$ y $\Phi_T=+\iint_T R(x,y,k)\,dA$.
6. **Restá:** $\Phi_S=\iiint-\Phi_T$. Eso es el flujo por $S$ **con la normal saliente del cuerpo**.
7. **Compará con la orientación pedida.** Fijate hacia dónde apunta la saliente sobre $S$. Si coincide con la que pide el enunciado, terminaste. Si es la opuesta, cambiás el signo. Si el enunciado dice "indique la orientación", indicás la que usaste.

El paso 7 es el que más se olvida. En una cúpula (semiesfera o paraboloide que abre hacia abajo, con el cuerpo debajo) la saliente apunta hacia **arriba**: coincide con "tercera componente positiva". En un cuenco (paraboloide que abre hacia arriba, con el cuerpo adentro, como `2024-05-10 P3`) la saliente apunta hacia **abajo**: es la opuesta, y hay que cambiar el signo.

### 5.3 Qué dejar escrito en la hoja

> $S$ es abierta: no se puede aplicar Gauss en forma directa. La cierro con la tapa $T$: (disco…), y sea $V$ el cuerpo encerrado. $f\in C^1$, $S\cup T=\partial V$ cerrada con normales salientes ⇒ $\Phi_S+\Phi_T=\iiint_V\operatorname{div}f\,dV$. En $T$ la normal saliente es $(0,0,-1)$ ⇒ $\Phi_T=\ldots$ Entonces $\Phi_S=\ldots$, con $\check n$ saliente, que en $S$ tiene tercera componente positiva (la pedida).

### 5.4 Errores que cuestan el ítem

- Aplicar Gauss y **olvidarse de restar la tapa** (da el flujo del cuerpo entero, no el de $S$).
- Poner la normal de la tapa hacia adentro del cuerpo: un signo, y el resultado queda mal.
- No evaluar $R$ en $z=k$ (dejar la $z$ suelta dentro de la integral de la tapa).
- Olvidar el paso 7.
- Elegir como tapa algo que no cierra (en `2026-03-03 P4` la tapa está en $z=1$, no en $z=0$).

### Ejemplo guiado 3 — `2026-09-29 P3`: la semiesfera abierta (tu mesa)

**Enunciado.** $\Sigma:\ z=\sqrt{4-x^2-y^2}$ (superficie abierta), orientada con $\check n$ de tercera componente positiva; $f=(ye^{z},\ x\cos(z^2),\ 3+z)$. Calcular el flujo de $f$ a través de $\Sigma$.

**Paso 1 — decisión.** $\Sigma$ es la semiesfera superior de radio 2, sin el disco de abajo: abierta. Miro la divergencia:

$$
P'_x=\frac{\partial}{\partial x}\big(ye^{z}\big)=0,\qquad Q'_y=\frac{\partial}{\partial y}\big(x\cos(z^2)\big)=0,\qquad R'_z=\frac{\partial}{\partial z}(3+z)=1\ \Longrightarrow\ \operatorname{div}f=1
$$

Campo feo, divergencia constante y falta una sola tapa plana → Gauss con tapa.

**Paso 2 — cerrar.** Tapa $T$: el disco $x^2+y^2\le4$ en $z=0$. Cuerpo $V$: la semiesfera maciza. $f\in C^1(\mathbb R^3)$ y $\Sigma\cup T=\partial V$ es cerrada; con normales salientes:

$$
\Phi_\Sigma+\Phi_T=\iiint_V\operatorname{div}f\,dV
$$

**Paso 3 — la integral triple.** Divergencia $1$: es el volumen de media bola de radio 2.

$$
\iiint_V1\,dV=\frac12\cdot\frac43\pi\cdot2^3=\frac{16\pi}{3}
$$

**Paso 4 — la tapa.** En $z=0$ el campo vale $f(x,y,0)=(y,\ x,\ 3)$. La normal saliente del cuerpo en el piso es $(0,0,-1)$:

$$
f\cdot\check n=-3\quad\Longrightarrow\quad\Phi_T=\iint_T(-3)\,dA=-3\cdot\text{área}(T)=-3\cdot4\pi=-12\pi
$$

**Paso 5 — despejar.**

$$
\Phi_\Sigma=\frac{16\pi}{3}-(-12\pi)=\frac{16\pi}{3}+\frac{36\pi}{3}=\frac{52\pi}{3}
$$

**Paso 6 — orientación.** La normal saliente del cuerpo sobre la semiesfera es $\check n=\tfrac12(x,y,z)$, cuya tercera componente $\tfrac z2$ es positiva: es la que pide el enunciado. No hay cambio de signo.

$$
\Phi_\Sigma=\frac{52\pi}{3}\approx54{,}45\qquad\text{con }\check n=\tfrac12(x,y,z)
$$

(Verificado integrando directo sobre la semiesfera con mpmath: $54{,}4543$ ✓. Los términos $ye^{z}$ y $x\cos(z^2)$ dan cero por simetría, pero verlo a mano en el examen es mucho más riesgoso que este camino.)

### Ejemplo guiado 4 — `2026-03-03 P4`: paraboloide con $h$ desconocida y tapa en $z=1$

**Enunciado.** Flujo de $f=(7x+yz,\ \ln x^2-h(x,z),\ -3z)$, $h\in C^1$, por $z=5-4x^2-4y^2$ con $z\ge1$; indicar la orientación.

**Paso 1 — decisión.** Paraboloide que abre hacia abajo, cortado en $z=1$: abierto. Hay una $h$ desconocida y un logaritmo: directo no se puede. Divergencia:

$$
P'_x=7,\qquad Q'_y=\frac{\partial}{\partial y}\big(\ln x^2-h(x,z)\big)=0,\qquad R'_z=-3\ \Longrightarrow\ \operatorname{div}f=4
$$

**Paso 2 — cerrar.** El borde está donde $5-4\rho^2=1$, o sea $\rho=1$. Tapa $T$: disco $x^2+y^2\le1$ en $z=1$ (**no** en $z=0$). Cuerpo $V$: $1\le z\le5-4\rho^2$.

**Paso 3 — integral triple.**

$$
\operatorname{vol}(V)=\int_0^{2\pi}\!\!\int_0^1(4-4\rho^2)\,\rho\,d\rho\,d\varphi=2\pi\,(2-1)=2\pi\quad\Longrightarrow\quad\iiint_V4\,dV=8\pi
$$

(Chequeo: paraboloide de altura 4 y radio 1, $\tfrac12\pi\cdot1^2\cdot4=2\pi$ ✓.)

**Paso 4 — la tapa.** Es el piso del cuerpo: normal saliente $(0,0,-1)$. Solo interviene $R=-3z$ en $z=1$:

$$
f\cdot\check n=-(-3\cdot1)=3\quad\Longrightarrow\quad\Phi_T=3\cdot\pi\cdot1^2=3\pi
$$

**Paso 5 — despejar y orientar.**

$$
\Phi_S=8\pi-3\pi=5\pi
$$

con la normal saliente del cuerpo, que sobre el paraboloide es $N=(8x,\ 8y,\ 1)$: **tercera componente positiva** (hacia arriba). Esa es la orientación que indico. Con la opuesta sería $-5\pi$.

**⚠ Detalle fino (agregado mío).** $\ln x^2$ no está definido en $x=0$, y ese plano corta al cuerpo: estrictamente $f$ no es $C^1$ en todo $V$. El resultado igual es correcto: haciendo el flujo directo, el término con $Q$ es $8y\cdot Q$, impar en $y$ sobre un disco simétrico, y se anula; lo demás da $56\iint x^2-3\iint z=14\pi-9\pi=5\pi$ ✓ (verificado también numéricamente con una $h$ de prueba). Si te pasa en el examen, resolvé por Gauss con tapa, que es lo que el ejercicio busca, y agregá un renglón: "el término $\ln x^2-h(x,z)$ no depende de $y$, así que no aporta a la divergencia".

### Tu turno 5

<details>
<summary>🔴 <strong>5.A (2025-09-25 P2)</strong> — Flujo de F = (x + sen(yz), y + sen(xz), 3z + 2) por S: z = 9 − x² − y², z ≥ 0, orientada con z⁺.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** Paraboloide abierto con senos adentro → miro la divergencia:

$$
P'_x=1,\qquad Q'_y=1,\qquad R'_z=3\ \Longrightarrow\ \operatorname{div}F=5
$$

Constante y falta una tapa plana → Gauss con tapa. $F\in C^1(\mathbb R^3)$.

**Paso 2.** Tapa $T$: disco $x^2+y^2\le9$ en $z=0$. Cuerpo $V$: $0\le z\le9-\rho^2$, $\rho\le3$.

**Paso 3.** Volumen del paraboloide de radio 3 y altura 9: $\tfrac12\pi\cdot9\cdot9=\tfrac{81\pi}{2}$.

$$
\iiint_V5\,dV=5\cdot\frac{81\pi}{2}=\frac{405\pi}{2}
$$

**Paso 4 — tapa.** Normal saliente $(0,0,-1)$; $R(x,y,0)=3\cdot0+2=2$:

$$
\Phi_T=-\iint_T2\,dA=-2\cdot9\pi=-18\pi
$$

**Paso 5.**

$$
\Phi_S=\frac{405\pi}{2}-(-18\pi)=\frac{405\pi}{2}+\frac{36\pi}{2}=\frac{441\pi}{2}
$$

La saliente sobre el paraboloide es $(2x,2y,1)$, hacia $z^+$: es la pedida. $\Phi_S=\tfrac{441\pi}{2}$ (verificado por integración directa: $692{,}72$ ✓).

</details>

</details>

<details>
<summary>🔴 <strong>5.B (2025-12-09 P2)</strong> — Flujo de f = (3x + yz, xy·e^(−xz), e^(−xz)) por z = 1 − x²/4 − y² sobre el plano xy, con normal hacia z⁺.</summary>

**Enunciado en limpio:** $f=(3x+yz,\ xy\,e^{-xz},\ e^{-xz})$, $S:\ z=1-\dfrac{x^2}{4}-y^2$ con $z\ge0$.

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — divergencia.**

$$
P'_x=3,\qquad Q'_y=x\,e^{-xz},\qquad R'_z=-x\,e^{-xz}\ \Longrightarrow\ \operatorname{div}f=3
$$

Acá las exponenciales **no** mueren solas: se cancelan entre $Q'_y$ y $R'_z$. Hay que derivar bien las dos. $f\in C^1(\mathbb R^3)$ → Gauss con tapa.

**Paso 2.** "Sobre el plano $xy$" es $z\ge0$: el borde es la elipse $\dfrac{x^2}{4}+y^2=1$ (semiejes $a=2$, $b=1$). Tapa $T$: esa elipse en $z=0$.

**Paso 3 — volumen.** Con polares elípticas $x=2\rho\cos\varphi$, $y=\rho\operatorname{sen}\varphi$, $\lvert J\rvert=2\rho$:

$$
\operatorname{vol}(V)=\int_0^{2\pi}\!\!\int_0^1(1-\rho^2)\,2\rho\,d\rho\,d\varphi=2\pi\cdot2\cdot\left(\frac12-\frac14\right)=\pi\quad\Longrightarrow\quad\iiint_V3\,dV=3\pi
$$

(Tabla: paraboloide elíptico, $\tfrac12\pi abh=\tfrac12\pi\cdot2\cdot1\cdot1=\pi$ ✓.)

**Paso 4 — tapa.** Normal saliente $(0,0,-1)$; $R(x,y,0)=e^{0}=1$:

$$
\Phi_T=-\iint_T1\,dA=-\pi ab=-2\pi
$$

**Paso 5.**

$$
\Phi_S=3\pi-(-2\pi)=5\pi\qquad\text{con normal hacia }z^+\text{ (la saliente del cuerpo; es la pedida)}
$$

Verificado por integración directa: $15{,}708=5\pi$ ✓.

</details>

</details>

<details>
<summary>🟠 <strong>5.C (2025-05-20 P3)</strong> — Flujo de f = (x·g(xz), y², 1 − z·g(xz)), g ∈ C¹, por Σ: y = x² + z², y ≤ 4. Indicar la orientación.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — divergencia** (regla del producto y cadena con $g$):

$$
P'_x=g(xz)+xz\,g'(xz),\qquad Q'_y=2y,\qquad R'_z=-g(xz)-xz\,g'(xz)\ \Longrightarrow\ \operatorname{div}f=2y
$$

La $g$ desconocida se cancela entre $P'_x$ y $R'_z$. $f\in C^1$ porque $g\in C^1$ → Gauss con tapa.

**Paso 2.** $\Sigma$ es un paraboloide con **eje $y$**, abierto. Tapa $T$: disco $x^2+z^2\le4$ en $y=4$. Cuerpo $V$: $\rho^2\le y\le4$, con $x=\rho\cos\varphi$, $z=\rho\operatorname{sen}\varphi$, $\rho\le2$.

**Paso 3 — integral triple.**

$$
\iiint_V2y\,dV=\int_0^{2\pi}\!\!\int_0^2\!\!\int_{\rho^2}^{4}2y\,\rho\,dy\,d\rho\,d\varphi=2\pi\int_0^2(16-\rho^4)\,\rho\,d\rho=2\pi\left(32-\frac{32}{3}\right)=\frac{128\pi}{3}
$$

**Paso 4 — tapa.** Es el "techo" en la dirección $y$: normal saliente $(0,1,0)$. Solo interviene $Q=y^2$ en $y=4$:

$$
\Phi_T=\iint_T16\,dA=16\cdot4\pi=64\pi
$$

**Paso 5.**

$$
\Phi_\Sigma=\frac{128\pi}{3}-64\pi=-\frac{64\pi}{3}
$$

**Orientación.** Es el flujo con la normal saliente del cuerpo, que sobre el paraboloide es $N=(2x,\ -1,\ 2z)$: **segunda componente negativa**. Con la opuesta (segunda componente positiva) el flujo es $+\tfrac{64\pi}{3}$. Cualquiera de las dos respuestas vale si decís cuál elegiste.

(Verificado integrando directo con $N=(-2x,1,-2z)$ y $g=\cos$: $67{,}02=\tfrac{64\pi}{3}$ ✓.)

</details>

</details>

<details>
<summary>🔴 <strong>5.D (2025-02-11 P2)</strong> — f es un campo solenoidal (divergencia nula) tal que f(x, y, 0) = (x, y − 2, y²). Calcular el flujo de f a través de Σ: z = √(4 − x² − y²) e indicar el versor normal utilizado. Reciclado: misma superficie que 2026-09-29 P3.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — leer el enunciado.** "Solenoidal" es $\operatorname{div}f=0$. No te dan $f$: solo su valor en el plano $z=0$. Sobre la semiesfera no conocés el campo, así que el flujo directo es **imposible**. El único camino es cerrar con la tapa $z=0$, justo donde sí conocés $f$.

**Paso 2.** $\Sigma$: semiesfera superior de radio 2. Tapa $T$: disco $x^2+y^2\le4$ en $z=0$. Cuerpo $V$: semiesfera maciza. Suponiendo $f\in C^1$ en $V$ (campo solenoidal), con normales salientes:

$$
\Phi_\Sigma+\Phi_T=\iiint_V0\,dV=0\quad\Longrightarrow\quad\Phi_\Sigma=-\Phi_T
$$

**Paso 3 — tapa.** Normal saliente $(0,0,-1)$; $f\cdot\check n=-y^2$:

$$
\Phi_T=-\iint_Ty^2\,dA=-\int_0^{2\pi}\!\!\int_0^2\rho^2\operatorname{sen}^2\varphi\,\rho\,d\rho\,d\varphi=-\underbrace{\int_0^{2\pi}\operatorname{sen}^2\varphi\,d\varphi}_{\pi}\cdot\underbrace{\int_0^2\rho^3\,d\rho}_{4}=-4\pi
$$

**Paso 4.**

$$
\Phi_\Sigma=4\pi\qquad\text{con }\check n=\tfrac12(x,y,z)\ \text{(saliente, tercera componente positiva)}
$$

Coincide con `resueltos/2025-02-11_resuelto.pdf`. Como el enunciado no fija la orientación, **indicar el versor es parte de la respuesta**: con el opuesto sería $-4\pi$. (Verificado con un campo solenoidal de prueba, $f=(x,\ y-2,\ y^2-2z)$: flujo directo $12{,}566=4\pi$ ✓.)

</details>

</details>

<details>
<summary>🟠 <strong>5.E (2024-05-10 P3)</strong> — Flujo de f = (g(y,z), h(x,z), z) por la superficie abierta z = 1 + x² + y², z ≤ 2, con normal de tercera componente positiva.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — divergencia.** $g(y,z)$ no depende de $x$ y $h(x,z)$ no depende de $y$:

$$
\operatorname{div}f=0+0+1=1
$$

Funciones desconocidas y divergencia constante → Gauss con tapa (suponiendo $g,h\in C^1$).

**Paso 2.** El paraboloide abre hacia **arriba** (cuenco) y está cortado en $z=2$: borde donde $1+\rho^2=2$, $\rho=1$. Tapa $T$: disco $x^2+y^2\le1$ en $z=2$. Cuerpo $V$: $1+\rho^2\le z\le2$.

**Paso 3.**

$$
\iiint_V1\,dV=\int_0^{2\pi}\!\!\int_0^1(1-\rho^2)\,\rho\,d\rho\,d\varphi=2\pi\left(\frac12-\frac14\right)=\frac\pi2
$$

**Paso 4 — tapa.** Acá la tapa es el **techo**: normal saliente $(0,0,1)$. $R=z=2$:

$$
\Phi_T=\iint_T2\,dA=2\pi
$$

**Paso 5.**

$$
\Phi_S^{\text{saliente}}=\frac\pi2-2\pi=-\frac{3\pi}{2}
$$

**Paso 6 — orientación (acá está la trampa).** En un cuenco la normal saliente del cuerpo apunta hacia **abajo y afuera**: tercera componente **negativa**. El enunciado pide tercera componente positiva, que es la opuesta:

$$
\Phi_S=+\frac{3\pi}{2}\qquad\text{con normal de tercera componente positiva}
$$

**⚠ Diferencia con el repo:** la resolución de `resueltos/2024-05-10_resuelto.pdf` (Rojas Torres) llega a $-\tfrac{3\pi}{2}$ y lo deja ahí, "con la orientación indicada en el gráfico" (la saliente). Con la orientación que pide el enunciado el resultado es $+\tfrac{3\pi}{2}$. Verificado directo: $N=(-2x,-2y,1)$, $f\cdot N=-2x\,g-2y\,h+z$; los dos primeros términos son impares y se anulan, y $\iint(1+\rho^2)\,dA=\pi+\tfrac\pi2=\tfrac{3\pi}{2}$ ✓.

</details>

</details>

<details>
<summary>🟠 <strong>5.F (2024-07-23 T1a, V/F)</strong> — Verdadero o falso: el flujo de F = (x + y, y + z, x + z) a través de S: x² + y² + z² − 2z = 0 con z ≥ 1, orientada con la normal de componente z positiva, es igual a π/2.</summary>

<details>
<summary><strong>Resolución (respuesta oficial de cátedra: Falso)</strong></summary>

**Paso 1 — qué superficie es.** Completando cuadrados: $x^2+y^2+(z-1)^2=1$, esfera de radio 1 centrada en $(0,0,1)$. Con $z\ge1$ es su mitad superior: abierta.

**Paso 2.** $\operatorname{div}F=1+1+1=3$. Tapa $T$: disco $x^2+y^2\le1$ en $z=1$. Cuerpo $V$: media bola de radio 1.

$$
\Phi_{\text{total}}=3\cdot\frac12\cdot\frac43\pi=2\pi
$$

**Paso 3 — tapa.** Normal saliente $(0,0,-1)$; $R(x,y,1)=x+1$:

$$
\Phi_{\text{tapa}}=\iint_T(-x-1)\,dA=-0-\pi=-\pi
$$

($\iint x\,dA=0$ por simetría del disco.)

**Paso 4.**

$$
\Phi_S=2\pi-(-\pi)=3\pi\neq\frac\pi2\quad\Longrightarrow\quad\textbf{Falso}
$$

La saliente sobre la semiesfera tiene componente $z$ positiva: es la del enunciado. Es exactamente la cuenta de `resueltos/2024-07-23_respuestas-oficiales.pdf` ($\Phi_{\text{total}}=2\pi$, $\Phi_{\text{tapa}}=-\pi$, $\Phi_S=3\pi$ ⇒ F).

</details>

</details>

---

## 6. Familia C — Flujo directo por una superficie abierta

### 6.1 Receta

1. **Identificá la superficie** y elegí los parámetros (§2): gráfica → las dos variables libres; plano → gráfica; cilindro → $(t,z)$.
2. **Normal $N$** de la tabla del §2.5 y **orientación**: mirá la componente que nombra el enunciado y, si hace falta, cambiá a $-N$. Escribilo.
3. **Reemplazá la superficie en el campo:** si $z=g(x,y)$, toda $z$ que aparezca en $P$, $Q$, $R$ se cambia por $g(x,y)$.
4. **Producto escalar** $f\cdot N$. Simplificá: en los finales siempre se achica mucho (queda $-x^2$, $x^2$, $4$, $z$, $\operatorname{sen}t$).
5. **Región $D$:** la proyección de la superficie sobre el plano de los parámetros, sacada de las condiciones del enunciado ("primer octante", "$z\ge0$", "$4x^2+y^2\le4$").
6. **Integrá** sobre $D$ y respondé con la orientación.

**Por qué $f\cdot N$ se simplifica.** La cátedra arma el campo para eso: una componente con $\cos z$ o una función fea va justo donde la normal vale $0$ (en `2024-12-03 P3`, $\cos z+x$ está en $Q$ y $N=(2x,0,1)$), o los términos se cancelan (`2025-12-09 P1`: $f\cdot N=4$). Si tu $f\cdot N$ queda monstruoso, revisá la normal antes de integrar.

![Los dominios de integración de cuatro flujos directos reales: siempre la proyección sobre el plano de los parámetros](../img/01-fig6-proyecciones.png)

### 6.2 El signo sin hacer la integral (los V/F)

En un V/F de signo alcanza con mirar $f\cdot N$: si es $\le0$ en toda la región (y no idénticamente nulo), el flujo es negativo; si es $\ge0$, positivo. Igual conviene hacer la integral: es un renglón y deja el ítem blindado.

### 6.3 Cilindro

Con $\sigma(t,z)=(a+R\cos t,\ b+R\operatorname{sen}t,\ z)$ y $N=(R\cos t,\ R\operatorname{sen}t,\ 0)$ (saliente):

- la tercera componente del campo **no interviene** (la normal no tiene componente $z$);
- el rango de $t$ sale del recorte ("primer octante" en un cilindro corrido sobre el eje $x$ → $t\in[0,\pi]$);
- el rango de $z$ va del piso al techo **escritos en función de $t$**.

### 6.4 Qué dejar escrito en la hoja

> $S$ es abierta (porción de plano / gráfica / cilindro) ⇒ calculo el flujo por definición. Parametrizo… $N=\ldots$, que tiene tercera componente positiva (la pedida). $f\cdot N=\ldots$ Proyección: $D=\ldots$ (con el dibujo). $\Phi=\iint_Df\cdot N\,dA=\ldots$

### 6.5 Errores que cuestan el ítem

- No reemplazar $z=g(x,y)$ en el campo.
- Quedarse con la normal de la tabla sin chequear contra la orientación pedida (es el error de la resolución de `2024-10-09 P1` que está en el repo: ver 6.B).
- Integrar sobre la superficie "en 3D" en vez de sobre la proyección.
- En el cilindro: olvidar que el techo depende de $t$.

### Ejemplo guiado 5 — `2026-12-01 T2b`: V/F de signo por un plano

**Enunciado.** V/F: el flujo de $f=(0,0,x^2)$ a través de $S$, la porción del plano $x+y+z=4$ contenida en el primer octante, es negativo si $S$ se orienta con el campo de versores normales de tercera componente negativa.

**Paso 1 — normal.** Plano $x+y+z=4$: normal $(1,1,1)$, de tercera componente positiva. La pedida es la opuesta:

$$
N=(-1,-1,-1)
$$

(Como gráfica $z=4-x-y$: $(-g'_x,-g'_y,1)=(1,1,1)$, y se cambia de signo.)

**Paso 2 — producto escalar.**

$$
f\cdot N=(0,0,x^2)\cdot(-1,-1,-1)=-x^2
$$

**Paso 3 — signo.** $-x^2\le0$ en toda la región y no es idénticamente nulo ⇒ el flujo es negativo. **Verdadero.**

**Paso 4 — para blindarlo, el valor.** Proyección $D$: el triángulo $x\ge0$, $y\ge0$, $x+y\le4$.

$$
\Phi=-\int_0^4\!\!\int_0^{4-x}x^2\,dy\,dx=-\int_0^4x^2(4-x)\,dx=-\left[\frac{4x^3}{3}-\frac{x^4}{4}\right]_0^4=-\left(\frac{256}{3}-64\right)=-\frac{64}{3}<0\ \checkmark
$$

**Qué escribir:** "Verdadero", la normal elegida, $f\cdot N=-x^2\le0$ y la integral. Un "Verdadero" sin justificación vale cero.

### Ejemplo guiado 6 — `2026-02-10 P2`: gráfica con $y$ despejada

**Enunciado.** Flujo de $F=(x,\ y,\ x+2y+xz)$ a través de $S:\ y=x^2$ con $0\le z\le9-x^2$, con versores normales de segunda componente negativa.

**Paso 1 — decisión.** $y=x^2$ es un cilindro parabólico (una pared curva vertical), recortado: abierta. Cerrarla pediría dos tapas curvas y el campo es polinómico → directo.

**Paso 2 — parámetros y normal.** La despejada es $y$: los parámetros son $x$ y $z$, $\sigma(x,z)=(x,\ x^2,\ z)$. De la tabla, $N=(-g'_x,\ 1,\ -g'_z)=(-2x,\ 1,\ 0)$ apunta a $y^+$; la pedida es la opuesta:

$$
N=(2x,\ -1,\ 0)
$$

(Es el gradiente de $x^2-y$, como en la resolución de Sylvina.)

**Paso 3 — producto escalar**, reemplazando $y=x^2$:

$$
F\cdot N=2x\cdot x-y+0=2x^2-x^2=x^2
$$

La tercera componente, $x+2y+xz$, no aparece: la normal no tiene componente $z$.

**Paso 4 — región en el plano $xz$.** $0\le z\le9-x^2$ necesita $9-x^2\ge0$: $x\in[-3,3]$.

**Paso 5 — integral.**

$$
\Phi=\int_{-3}^{3}\!\!\int_0^{9-x^2}x^2\,dz\,dx=\int_{-3}^{3}x^2(9-x^2)\,dx=2\left[3x^3-\frac{x^5}{5}\right]_0^3=2\left(81-\frac{243}{5}\right)=\frac{324}{5}
$$

$$
\Phi=\frac{324}{5}\qquad\text{con }N=(2x,-1,0)\ \text{(segunda componente negativa)}
$$

Coincide con `resueltos/2026-02-10_resuelto-sylvina.pdf`.

### Ejemplo guiado 7 — `2025-07-15 P4`: cilindro corrido en el primer octante

**Enunciado.** Flujo de $F=(-y,\ x,\ xz)$ a través de la superficie abierta $x^2+y^2=2x$ con $z\le4-(x^2+y^2)$, en el primer octante.

**Paso 1 — qué superficie es.** Completando cuadrados, $(x-1)^2+y^2=1$: cilindro de radio 1 con eje vertical por $(1,0)$. Abierta; en el primer octante cerrarla pediría el techo curvo y dos caras más → directo, parametrizando.

![El cilindro corrido visto desde arriba y su dominio de parámetros](../img/01-fig5-cilindro-corrido.png)

**Paso 2 — parametrización.**

$$
\sigma(t,z)=(1+\cos t,\ \operatorname{sen}t,\ z),\qquad N=\sigma'_t\times\sigma'_z=(\cos t,\ \operatorname{sen}t,\ 0)\quad\text{(saliente)}
$$

El enunciado no fija orientación: **elijo la saliente y lo digo**.

**Paso 3 — límites.** Primer octante: $y=\operatorname{sen}t\ge0$ ⇒ $t\in[0,\pi]$ (ahí $x=1+\cos t\ge0$ siempre). Sobre el cilindro $x^2+y^2=2x$, así que el techo es $z=4-2x=2-2\cos t$; el piso, $z=0$.

**Paso 4 — producto escalar.**

$$
F\cdot N=(-\operatorname{sen}t)\cos t+(1+\cos t)\operatorname{sen}t=\operatorname{sen}t
$$

**Paso 5 — integral.**

$$
\Phi=\int_0^{\pi}\!\!\int_0^{2-2\cos t}\operatorname{sen}t\,dz\,dt=\int_0^\pi\operatorname{sen}t\,(2-2\cos t)\,dt=2\cdot2-\Big[\operatorname{sen}^2t\Big]_0^\pi=4
$$

$$
\Phi=4\qquad\text{con la normal saliente (alejándose del eje del cilindro)}
$$

### Tu turno 6

<details>
<summary>🔴 <strong>6.A (2025-12-09 P1)</strong> — β₀ es el plano tangente a xyz + ln(xyz) − z = 0 en (1, 1, 1). Flujo de f = (−xy + z, xy/2, xy − 2z + 4) por la porción de β₀ en el primer octante. Indicar la orientación. Equivalente a 2024-10-09 P1.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — el plano.** $G(x,y,z)=xyz+\ln(xyz)-z$; el punto verifica $1+0-1=0$ ✓.

$$
\nabla G=\left(yz+\frac1x,\ xz+\frac1y,\ xy+\frac1z-1\right)\ \Longrightarrow\ \nabla G(1,1,1)=(2,2,1)
$$

$$
\beta_0:\ 2(x-1)+2(y-1)+(z-1)=0\ \Longleftrightarrow\ 2x+2y+z=5
$$

**Paso 2 — normal y orientación.** Elijo $N=(2,2,1)$: tercera componente positiva (se aleja del origen). Como gráfica $z=5-2x-2y$ da lo mismo: $(-g'_x,-g'_y,1)=(2,2,1)$.

**Paso 3 — producto escalar.**

$$
f\cdot N=2(-xy+z)+2\cdot\frac{xy}{2}+(xy-2z+4)=-2xy+2z+xy+xy-2z+4=4
$$

Constante: ni siquiera hizo falta reemplazar $z$.

**Paso 4 — región.** Primer octante: $x\ge0$, $y\ge0$ y $z=5-2x-2y\ge0$. Es el triángulo de catetos $\tfrac52$ y $\tfrac52$, de área $\tfrac12\cdot\tfrac52\cdot\tfrac52=\tfrac{25}{8}$.

**Paso 5.**

$$
\Phi=\iint_D4\,dA=4\cdot\frac{25}{8}=\frac{25}{2}\qquad\text{con }N=(2,2,1)
$$

Con la orientación opuesta, $-\tfrac{25}{2}$.

</details>

</details>

<details>
<summary>🟠 <strong>6.B (2024-10-09 P1)</strong> — Π es el plano tangente a x² + y³ + z³ − z = 2 en (1, 1, 0). Flujo de f = (y, 0, 0) por la porción de Π con 4x² + y² ≤ 4, y ≥ 0, orientada con normales de tercera componente positiva.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — el plano.** $G=x^2+y^3+z^3-z$, $\nabla G=(2x,\ 3y^2,\ 3z^2-1)$, $\nabla G(1,1,0)=(2,3,-1)$.

$$
\Pi:\ 2(x-1)+3(y-1)-z=0\ \Longleftrightarrow\ z=2x+3y-5
$$

**Paso 2 — normal.** El gradiente $(2,3,-1)$ tiene tercera componente **negativa**: no es el pedido. Uso el opuesto:

$$
N=(-2,-3,1)
$$

**Paso 3.** $f\cdot N=(y,0,0)\cdot(-2,-3,1)=-2y$.

**Paso 4 — región.** $4x^2+y^2\le4$ ⇔ $x^2+\dfrac{y^2}{4}\le1$: elipse de semiejes $a=1$, $b=2$; con $y\ge0$, la mitad de arriba.

**Paso 5.**

$$
\Phi=\int_{-1}^{1}\!\!\int_0^{2\sqrt{1-x^2}}(-2y)\,dy\,dx=\int_{-1}^{1}-4(1-x^2)\,dx=-4\left(2-\frac23\right)=-\frac{16}{3}
$$

$$
\Phi=-\frac{16}{3}\qquad\text{con }N=(-2,-3,1)
$$

El signo tiene sentido: $f$ apunta hacia $x^+$ (porque $y\ge0$) y la normal tiene componente $x$ negativa.

**⚠ Diferencia con el repo:** `resueltos/2024-10-09_resuelto.pdf` (Rojas Torres) da $+\tfrac{16}{3}$ porque usa $N=(2,3,-1)$, el gradiente tal cual, que tiene tercera componente negativa. Con la orientación que pide el enunciado es $-\tfrac{16}{3}$ (coincide con `repaso/practica-flujo.md`). Es el error típico del §6.5.

</details>

</details>

<details>
<summary>🟠 <strong>6.C (2024-12-03 P3)</strong> — Flujo de f = (y, cos z + x, z − 2xy) por z = 4 − x² con y ≥ x, 4 − x ≥ y, primer octante, normal de tercera componente positiva.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** $z=4-x^2$ es un cilindro parabólico (un techo curvo), gráfica en $z$ → directo.

**Paso 2 — normal.** $N=(-g'_x,-g'_y,1)=(2x,\ 0,\ 1)$: tercera componente positiva ✓.

**Paso 3 — producto escalar.**

$$
f\cdot N=2x\cdot y+0\cdot(\cos z+x)+(z-2xy)=z=4-x^2
$$

El $\cos z$ muere porque la normal no tiene componente $y$, y los $2xy$ se cancelan.

**Paso 4 — región.** Primer octante: $x\ge0$, $y\ge0$, y $z=4-x^2\ge0$ ⇒ $x\le2$. Además $x\le y\le4-x$ (para $x\in[0,2]$ se cumple $x\le4-x$).

**Paso 5.**

$$
\Phi=\int_0^2\!\!\int_x^{4-x}(4-x^2)\,dy\,dx=\int_0^2(4-x^2)(4-2x)\,dx=\int_0^2(16-8x-4x^2+2x^3)\,dx=32-16-\frac{32}{3}+8
$$

$$
\Phi=\frac{40}{3}\qquad\text{con }N=(2x,0,1)
$$

</details>

</details>

<details>
<summary>🟠 <strong>6.D (2025-12-02 P4)</strong> — Flujo de f = (xy, x, xz) por la superficie abierta x² + y² = 2x con z ≤ 4 − x² − y², primer octante. Reciclado: mismo cilindro que 2025-07-15 P4 (Ejemplo guiado 7), cambia el campo.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Pasos 1 a 3:** idénticos al Ejemplo guiado 7. $\sigma(t,z)=(1+\cos t,\ \operatorname{sen}t,\ z)$, $N=(\cos t,\ \operatorname{sen}t,\ 0)$ saliente (elegida), $t\in[0,\pi]$, $z\in[0,\ 2-2\cos t]$.

**Paso 4 — producto escalar.**

$$
f\cdot N=xy\cos t+x\operatorname{sen}t=x\operatorname{sen}t\,(\cos t+1)=(1+\cos t)^2\operatorname{sen}t
$$

**Paso 5 — integral**, con $u=\cos t$, $du=-\operatorname{sen}t\,dt$:

$$
\Phi=\int_0^\pi(1+\cos t)^2\operatorname{sen}t\,(2-2\cos t)\,dt=2\int_{-1}^{1}(1+u)^2(1-u)\,du=2\int_{-1}^{1}(1+u-u^2-u^3)\,du=2\left(2-\frac23\right)
$$

$$
\Phi=\frac83\qquad\text{con la normal saliente}
$$

</details>

</details>

<details>
<summary>⚪ <strong>6.E (2025-12-16 P3)</strong> — f = ∇φ con φ = x²y + y²z. Flujo por la superficie abierta x = 4 − y² − z², x ≥ 0. Indicar la orientación.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — el campo.** $f=\nabla\varphi=(2xy,\ x^2+2yz,\ y^2)$.

**Paso 2.** La superficie es un paraboloide con eje $x$ (gráfica con $x$ despejada), abierto. Parámetros $(y,z)$ sobre el disco $y^2+z^2\le4$ (de $x\ge0$). Normal de la tabla: $N=(1,\ -g'_y,\ -g'_z)=(1,\ 2y,\ 2z)$, hacia $x^+$ (elegida).

**Paso 3 — producto escalar.**

$$
f\cdot N=2xy+2y\,(x^2+2yz)+2z\,y^2=2xy+2x^2y+6y^2z,\qquad x=4-y^2-z^2
$$

**Paso 4 — simetría.** Sobre la superficie $x$ es par en $y$ y en $z$. Entonces $2xy$ y $2x^2y$ son **impares en $y$**, y $6y^2z$ es **impar en $z$**. El disco es simétrico respecto de los dos ejes, así que los tres términos integran cero:

$$
\Phi=0\qquad\text{(con cualquiera de las dos orientaciones)}
$$

**Chequeo por Gauss con tapa:** $\operatorname{div}f=2y+2z$, que integra $0$ sobre el cuerpo por la misma simetría; en la tapa $x=0$, $f\cdot(-1,0,0)=-2xy=0$. Entonces $\Phi=0-0=0$ ✓.

</details>

</details>

---

## 7. Familia D — El teórico: enunciar Gauss y el inciso corto

### 7.1 El enunciado que escribís en el examen

> **Teorema de la divergencia (o de Gauss).** Sea $f=(P,Q,R):A\subseteq\mathbb R^3\to\mathbb R^3$ un campo vectorial de clase $C^1$. Sea $V\subset A$ una región simple del espacio (un sólido acotado) cuya frontera $S=\partial V$ es una superficie **cerrada**, simple y orientable por partes, orientada con el campo de versores normales $\check n$ **hacia el exterior** de $V$. Entonces el flujo de $f$ a través de $S$ es igual a la integral triple de la divergencia de $f$ sobre $V$.

$$
\oiint_{S}f\cdot\check n\,d\sigma=\iiint_V\operatorname{div}f\,dx\,dy\,dz,\qquad\operatorname{div}f=P'_x+Q'_y+R'_z
$$

Son **cuatro hipótesis** y cada una tiene su porqué (si te falta una, el enunciado está incompleto):

1. **$f\in C^1$ en todo el cuerpo**, no solo sobre la superficie: la divergencia tiene que existir y ser continua en cada punto de $V$ para poder integrarla.
2. **$V$ región simple (sólido acotado)** incluida en el dominio de $f$.
3. **$S$ cerrada**: es la frontera de $V$. Una superficie abierta no encierra nada.
4. **Normales salientes.** Con la entrante la igualdad vale con el signo cambiado.

Versión mínima que usa la resolución de `2026-02-10 T1a` (Sylvina) y alcanza: "$W$ una región de $\mathbb R^3$; $S$ superficie cerrada, frontera de $W$, con normal saliente; $F=(P,Q,R)\in C^1$ ⇒ $\oiint_SF\cdot\check n\,d\sigma=\iiint_W\operatorname{div}(F)\,dx\,dy\,dz$, con $\operatorname{div}(F)=P'_x+Q'_y+R'_z$".

### 7.2 Los cuatro incisos cortos que acompañan

| Inciso | Cómo se contesta |
|---|---|
| "¿Es posible aplicarlo **en su forma directa** al flujo por tal superficie?" | completá cuadrados, reconocé la superficie y mirá si es **cerrada**. Si es abierta: **no**, no encierra ningún sólido; se podría usar solo cerrándola con tapas y restando (§5) |
| "¿Es nulo el flujo a través de una esfera de radio $R$?" | es cerrada ⇒ Gauss: $\Phi=\iiint\operatorname{div}f$. Si $\operatorname{div}f=k$ constante, $\Phi=k\cdot\tfrac43\pi R^3$; es nulo solo si $k=0$ |
| "Hallar $a$ para que el flujo por la frontera de $V$ sea $8\cdot\operatorname{vol}(V)$" | pedí $\operatorname{div}f=8$ y despejá |
| "Proponer un campo cuyo flujo por cualquier superficie cerrada sea $3\cdot\operatorname{vol}$" | cualquier campo $C^1$ con $\operatorname{div}f=3$: el más simple es $f=(x,y,z)$ |

Todo se apoya en una sola consecuencia: **si $\operatorname{div}f=k$ constante, el flujo saliente por la frontera de cualquier cuerpo $V$ es $k\cdot\operatorname{vol}(V)$**. Y si $k=0$ (campo **solenoidal**), el flujo por toda superficie cerrada es nulo.

**Qué dejar escrito:** en cada inciso, además de la cuenta, la frase "como $f\in C^1(\mathbb R^3)$ y la superficie es cerrada, con normales salientes vale Gauss". Es lo que están evaluando.

### Ejemplo guiado 8 — `2026-02-10 T1` completo

**T1a.** *Enuncie el teorema de Gauss con las hipótesis correspondientes. ¿Es posible aplicarlo, en su forma directa, para calcular el flujo de $f=(xy,\ x^2,\ z-3)$ a través de la superficie $x^2-2x+y^2=0$ con $-1\le z\le1$? Justifique.*

**Paso 1.** Enunciado del §7.1.

**Paso 2 — la superficie.** Completando cuadrados:

$$
x^2-2x+y^2=0\ \Longleftrightarrow\ (x-1)^2+y^2=1
$$

Es un cilindro de radio 1 con eje paralelo al eje $z$ por $(1,0)$; con $-1\le z\le1$ es su **pared lateral, sin tapas**.

**Paso 3 — respuesta.** **No.** Es una superficie abierta: no es frontera de ningún sólido, falla la hipótesis de superficie cerrada. No se puede aplicar el teorema en forma directa. (El campo sí es $C^1$: esa hipótesis se cumple.) Se lo puede usar **indirectamente**, cerrando con las tapas $z=1$ y $z=-1$ y restando sus flujos.

**Si sobra tiempo, mostralo** (no lo piden, suma): $\operatorname{div}f=y+0+1$. Sobre el cilindro macizo, $\iiint y\,dV=0$ por simetría y $\iiint1\,dV=\pi\cdot1^2\cdot2=2\pi$. Tapa de arriba, $(0,0,1)$: $f\cdot\check n=z-3=-2$ → $-2\pi$. Tapa de abajo, $(0,0,-1)$: $f\cdot\check n=-(z-3)=4$ → $4\pi$. Flujo lateral saliente: $2\pi-(-2\pi)-4\pi=0$ (verificado parametrizando el cilindro ✓).

**T1b.** *Sea $f=(2x,\ z^2+y,\ z-8)$. ¿Es nulo el flujo de $f$ a través de una esfera de radio 2? Fundamente.*

**Paso 1.** La esfera es cerrada, frontera de la bola $W$; la oriento con normal saliente. $f\in C^1$ (componentes polinómicas) ⇒ vale Gauss.

**Paso 2.**

$$
\operatorname{div}f=2+1+1=4
$$

**Paso 3.**

$$
\oiint_Sf\cdot\check n\,d\sigma=\iiint_W4\,dV=4\cdot\frac43\pi\cdot2^3=\frac{128\pi}{3}\neq0
$$

**Respuesta: no es nulo** (vale $\tfrac{128\pi}{3}$ con normal saliente). No importa dónde esté centrada la esfera: la divergencia es constante. El $z^2$ y el $-8$ no aportan nada. Coincide con `resueltos/2026-02-10_resuelto-sylvina.pdf`.

### Tu turno 7

<details>
<summary>🔴 <strong>7.A (2025-02-18 T1a y T1b)</strong> — a) Enunciar el teorema de la divergencia con las hipótesis necesarias. b) Determinar a ∈ ℝ tal que el flujo de f = (2xy, z − y², 2az) a través de la superficie frontera del cuerpo V sea igual a 8 veces el volumen de V.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**a)** Enunciado del §7.1, con las cuatro hipótesis y la fórmula. Escribilo sin mirar y comparalo.

**b) Paso 1.** $f\in C^1(\mathbb R^3)$ (polinomios) y la superficie es la frontera de $V$, cerrada; con normales salientes vale el teorema.

**Paso 2 — divergencia.**

$$
P'_x=2y,\qquad Q'_y=-2y,\qquad R'_z=2a\ \Longrightarrow\ \operatorname{div}f=2a
$$

**Paso 3.**

$$
\oiint_Sf\cdot\check n\,d\sigma=\iiint_V2a\,dV=2a\cdot\operatorname{vol}(V)=8\cdot\operatorname{vol}(V)\ \Longrightarrow\ a=4
$$

Vale para cualquier cuerpo $V$. Coincide con `resueltos/2025-02-18_resuelto.pdf`.

</details>

</details>

<details>
<summary>🔴 <strong>7.B (2026-02-24 T2a y T2b)</strong> — a) Enunciar el teorema de Gauss con todas sus hipótesis y dar un ejemplo donde se note su practicidad. b) Inventar un campo f(x, y, z) tal que el flujo por cualquier superficie cerrada sea 3 veces el volumen del cuerpo encerrado. Justificar.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**a)** Enunciado del §7.1. **Ejemplo de practicidad** (corto, para escribir en cinco renglones): flujo saliente de $f=(x+\operatorname{sen}(yz),\ y+e^{xz},\ z)$ por la esfera $x^2+y^2+z^2=1$. Directo habría que integrar $\operatorname{sen}(yz)$ y $e^{xz}$ sobre la esfera parametrizada: inviable. Por Gauss, $f\in C^1(\mathbb R^3)$, la esfera es cerrada con normal saliente, y

$$
\operatorname{div}f=1+1+1=3\ \Longrightarrow\ \Phi=3\cdot\frac43\pi\cdot1^3=4\pi
$$

Los términos trascendentes desaparecen porque no dependen de la variable respecto de la que se deriva su componente. (También sirve como ejemplo el `2026-07-28 P1`, Ejemplo guiado 2.)

**b)** Alcanza con que $\operatorname{div}f=3$ en todo $\mathbb R^3$. Propongo

$$
f(x,y,z)=(x,\ y,\ z),\qquad\operatorname{div}f=1+1+1=3
$$

**Justificación:** $f\in C^1(\mathbb R^3)$; para cualquier superficie cerrada $S$, frontera de un cuerpo $V$, orientada con normales salientes, vale el teorema de Gauss:

$$
\oiint_Sf\cdot\check n\,d\sigma=\iiint_V3\,dV=3\cdot\operatorname{vol}(V)
$$

También sirven $(3x,0,0)$ o $(x,\ 2y,\ 0)$: cualquier campo $C^1$ con divergencia $3$.

</details>

</details>

---

## 8. Familia E — "Flujo del rotor": no es un flujo, es Stokes

Cayó una sola vez (`2024-07-23 P3`) y pertenece a la guía de Stokes; va acá porque el enunciado dice "flujo". La señal es inequívoca: te piden el flujo de $\operatorname{rot}F$ a través de una superficie abierta y el campo trae una función desconocida que hace **imposible** calcular el rotor. Eso es el lado derecho del teorema de Stokes:

$$
\iint_S\operatorname{rot}F\cdot\check n\,d\sigma=\oint_{\partial S}F\cdot ds
$$

Se calcula la circulación por el **borde** de $S$, orientado con la regla de la mano derecha respecto de $\check n$.

<details>
<summary>⚪ <strong>8.A (2024-07-23 P3)</strong> — g ∈ C²(ℝ³) y F = (yz + 2, g(x,y,z), z). Si la circulación de F a lo largo de la curva C parametrizada por r(t) = (cos t, sen t, sen t), t ∈ [0, π], es 1, calcular el flujo del rotor de F a través de la porción del plano S: y = z contenida en x² + y² ≤ 1, y ≥ 0, con normal de componente z positiva.</summary>

<details>
<summary><strong>Resolución (respuesta oficial de cátedra: 5)</strong></summary>

**Paso 1.** $g$ es desconocida: no se puede calcular $\operatorname{rot}F$. Stokes: el flujo del rotor es la circulación de $F$ por el borde de $S$.

**Paso 2 — el borde.** $S$ es el trozo del plano $y=z$ sobre el semidisco $x^2+y^2\le1$, $y\ge0$. Su borde tiene dos partes: el arco $C$ (de $(1,0,0)$ a $(-1,0,0)$ pasando por $(0,1,1)$) y el **segmento** $C_2$ sobre el eje $x$, donde $y=z=0$.

**Paso 3 — orientación.** $S$ como gráfica $\sigma(x,y)=(x,y,y)$: $N=(0,-1,1)$, componente $z$ positiva ✓. Con esa normal el borde se recorre en sentido antihorario visto desde arriba: el arco de $(1,0,0)$ a $(-1,0,0)$, que es justo el sentido de $r(t)$, y el segmento de $(-1,0,0)$ a $(1,0,0)$. La circulación dada entra con signo $+$.

**Paso 4 — el segmento.** Sobre $y=z=0$: $F=(2,\ g(x,0,0),\ 0)$ y $ds=(1,0,0)\,dx$. La $g$ no aparece:

$$
\int_{C_2}F\cdot ds=\int_{-1}^{1}2\,dx=4
$$

**Paso 5.**

$$
\iint_S\operatorname{rot}F\cdot\check n\,d\sigma=\int_CF\cdot ds+\int_{C_2}F\cdot ds=1+4=5
$$

Es la cuenta de `resueltos/2024-07-23_respuestas-oficiales.pdf` ($1+2\cdot2=5$). Verificado con tres $g$ de prueba: flujo del rotor $-$ circulación por el arco $=4$ ✓. (⚠ En `repaso/practica-flujo.md` este ítem figura rotulado como `2024-07-30 P3`; el origen correcto según el índice y las respuestas oficiales es `2024-07-23 P3`.)

</details>

</details>

---

## Resumen en una página

**Flujo.** $\Phi=\iint_Sf\cdot\check n\,d\sigma=\iint_Df(\sigma)\cdot N\,du\,dv$, con $N=\sigma'_u\times\sigma'_v$ **sin normalizar**. Cambiar la orientación cambia el signo.

**Decisión (un minuto).** ¿Dice "frontera", "saliente", "exterior"? → **Gauss**. ¿Abierta con campo feo, divergencia corta y una tapa plana? → **Gauss con tapa**. ¿Plano, o $f\cdot N$ simple? → **directo**. ¿"Flujo del rotor"? → Stokes. La divergencia se calcula **siempre**, antes de decidir.

**Gauss.** Hipótesis: $f\in C^1$ en $V$; $S=\partial V$ cerrada; normales salientes.

$$
\oiint_Sf\cdot\check n\,d\sigma=\iiint_V\operatorname{div}f\,dV,\qquad\operatorname{div}f=P'_x+Q'_y+R'_z
$$

$P$ respecto de $x$, $Q$ de $y$, $R$ de $z$: lo que no depende de su variable muere. Divergencia constante $k$ ⇒ $\Phi=k\cdot\operatorname{vol}(V)$. Límites: paraboloide/cilindro → cilíndricas ($\rho$); esfera, cono ∩ esfera → esféricas ($\rho^2\operatorname{sen}\theta$, cono en $\theta=\tfrac\pi4$); primer octante → $\varphi\in[0,\tfrac\pi2]$.

**Gauss con tapa.**

$$
\Phi_S=\iiint_V\operatorname{div}f\,dV-\Phi_{\text{tapa}}
$$

Tapa $z=k$ con normal saliente: piso $(0,0,-1)$ ⇒ $\Phi_T=-\iint R(x,y,k)\,dA$; techo $(0,0,1)$ ⇒ $+\iint R(x,y,k)\,dA$. Al final, comparar la saliente sobre $S$ con la orientación pedida: cúpula → coincide con $z^+$; cuenco → opuesta, cambia el signo.

**Directo.** Normales: $z=g(x,y)$ → $(-g'_x,-g'_y,1)$; $y=g(x,z)$ → $(-g'_x,1,-g'_z)$; $x=g(y,z)$ → $(1,-g'_y,-g'_z)$; plano → $(a,b,c)$; cilindro → $(R\cos t,R\operatorname{sen}t,0)$ con parámetros $(t,z)$. Ajustar el signo a la orientación pedida, reemplazar la superficie en el campo, $f\cdot N$, integrar sobre la **proyección**.

**Teórico.** Enunciado con cuatro hipótesis. Superficie abierta ⇒ Gauss no se aplica en forma directa. $\operatorname{div}f=k$ ⇒ flujo $=k\cdot\operatorname{vol}$. Campo con flujo $3\cdot\operatorname{vol}$: $(x,y,z)$. Solenoidal: $\operatorname{div}f=0$ ⇒ flujo nulo por toda superficie cerrada.

**En la hoja, siempre:** qué superficie es · hipótesis del teorema que uses · la normal y hacia dónde apunta · la integral con sus límites · el resultado con su orientación.

**Resultados para autocorregirte:**

| Ítem | Resultado | Ítem | Resultado |
|---|---|---|---|
| `2026-12-01 P3` | $\pi(\sqrt2-1)$ | `2026-09-29 P3` | $\tfrac{52\pi}{3}$ |
| `2026-07-28 P1` | $80\pi$ | `2026-03-03 P4` | $5\pi$ ($z^+$) |
| `2026-07-14 P2` | $\tfrac{25\pi}{4}$ | `2025-12-09 P2` | $5\pi$ |
| `2026-05-19 P3` | $\tfrac{81\pi}{4}$ | `2025-09-25 P2` | $\tfrac{441\pi}{2}$ |
| `2025-07-29 P4` | $16\pi$ | `2025-05-20 P3` | $-\tfrac{64\pi}{3}$ (saliente) |
| `2025-02-25 P4` | $16\pi$ | `2025-02-11 P2` | $4\pi$ |
| `2024-10-09 P2` | $\tfrac{484\pi}{5}$ | `2024-05-10 P3` | $\tfrac{3\pi}{2}$ ($z^+$) |
| `2024-07-30 P2` | $18\pi$ | `2024-07-23 T1a` | $3\pi$ ⇒ Falso |
| `2024-03-05 P3` | planteo ($-\tfrac{128}{3}$) | `2026-12-01 T2b` | $-\tfrac{64}{3}$ ⇒ Verdadero |
| `2026-02-10 P2` | $\tfrac{324}{5}$ | `2025-12-09 P1` | $\tfrac{25}{2}$ con $(2,2,1)$ |
| `2025-07-15 P4` | $4$ (saliente) | `2025-12-02 P4` | $\tfrac83$ (saliente) |
| `2024-10-09 P1` | $-\tfrac{16}{3}$ | `2024-12-03 P3` | $\tfrac{40}{3}$ |
| `2025-12-16 P3` | $0$ | `2024-07-23 P3` | $5$ |
| `2026-02-10 T1b` | $\tfrac{128\pi}{3}\ne0$ | `2025-02-18 T1b` | $a=4$ |

## Errores típicos

1. **No escribir la orientación.** "Indique la orientación elegida" está en casi todos los prácticos; sin eso el ítem no cuenta entero.
2. **No escribir las hipótesis de Gauss** ($f\in C^1$, superficie cerrada, normal saliente). La consigna del examen es "todas las respuestas deben ser justificadas".
3. **Aplicar Gauss a una superficie abierta** sin cerrarla, o cerrarla y **no restar la tapa**.
4. **Normal de la tapa hacia adentro** del cuerpo (piso → $(0,0,-1)$; techo → $(0,0,1)$).
5. **Olvidar el último paso de la tapa:** comparar la saliente con la orientación pedida (cuenco de `2024-05-10 P3`).
6. **Derivar mal la divergencia:** derivar $P$ respecto de $y$; no ver que $e^{yz}$ en $P$ da cero; no aplicar la regla del producto en $x\,g(xz)$.
7. **Jacobiano olvidado** ($\rho$, $\rho^2\operatorname{sen}\theta$, $ab\rho$ en elipses).
8. **Límites de $\rho$ hasta el radio de la esfera** cuando el cuerpo termina en la intersección (cono ∩ esfera en cilíndricas: $\rho\le1$, no $\sqrt2$).
9. **Volumen entero** cuando piden el primer octante o media esfera.
10. **Tapa en el lugar equivocado:** "$z\ge1$" → tapa en $z=1$, y $R$ se evalúa ahí.
11. **Normalizar $N$** o multiplicar por $\lVert N\rVert$ en un flujo.
12. **No reemplazar $z=g(x,y)$** en el campo antes del producto escalar.
13. **Usar el gradiente tal cual como normal** sin mirar si tiene el signo pedido (`2024-10-09 P1`).
14. **No completar cuadrados:** $x^2+y^2=2x$, $x^2-2x+y^2=0$, $x^2+y^2+z^2-2z=0$ son cilindros y esferas **corridos**.
15. **Intentar calcular $\operatorname{rot}F$** con una $g$ desconocida en vez de ir por el borde (Stokes).

## Checkpoint (≈ 60 min, con reloj)

Mini-final de flujo, con la regla real: **el teórico + dos de los tres prácticos** bien resueltos. Está **armado**: como todos los ítems reales del tema ya aparecen arriba, estos son **variantes declaradas** (cambian números y campo, no el método). Sin apuntes.

<details>
<summary>🔴 <strong>T1</strong> — a) Enuncie el teorema de la divergencia con todas sus hipótesis. b) Halle k ∈ ℝ tal que el flujo saliente de f = (kx + y², 2y − e^(xz), z + x³) a través de la frontera de cualquier cuerpo V sea igual a 5 veces el volumen de V. (Variante de 2025-02-18 T1.)</summary>

**Enunciado en limpio:** $f=(kx+y^2,\ 2y-e^{xz},\ z+x^3)$.

<details>
<summary><strong>Resolución y criterio</strong></summary>

**a)** Enunciado del §7.1. *Cuenta si están las cuatro hipótesis ($f\in C^1$ en $V$, $V$ sólido, $S=\partial V$ cerrada, normales salientes) y la igualdad con la definición de divergencia. Si falta "cerrada" o "saliente", no cuenta.*

**b)** $f\in C^1(\mathbb R^3)$, frontera cerrada, normales salientes ⇒ Gauss.

$$
\operatorname{div}f=k+2+1=k+3\ \Longrightarrow\ \Phi=(k+3)\operatorname{vol}(V)=5\operatorname{vol}(V)\ \Longrightarrow\ k=2
$$

*Cuenta con la divergencia bien calculada (el $y^2$, el $e^{xz}$ y el $x^3$ no aportan), la frase que invoca el teorema y $k=2$.*

</details>

</details>

<details>
<summary>🔴 <strong>P1</strong> — Calcule el flujo de f = (sen(yz), x·e^(z²), 2z) a través de S, frontera de V: x² + y² + z² ≤ 8, √(x² + y²) ≤ z, y ≥ 0, orientada con normales salientes. (Variante de 2026-12-01 P3.)</summary>

**Enunciado en limpio:** $f=(\operatorname{sen}(yz),\ x\,e^{z^2},\ 2z)$.

<details>
<summary><strong>Resolución y criterio</strong></summary>

Frontera ⇒ Gauss; $f\in C^1(\mathbb R^3)$. $\operatorname{div}f=0+0+2=2$.

Esféricas: $\rho\in[0,2\sqrt2]$, $\theta\in[0,\tfrac\pi4]$ (arriba del cono), $\varphi\in[0,\pi]$ ($y\ge0$).

$$
\operatorname{vol}(V)=\int_0^{\pi}d\varphi\int_0^{\pi/4}\operatorname{sen}\theta\,d\theta\int_0^{2\sqrt2}\rho^2\,d\rho=\pi\left(1-\frac{\sqrt2}{2}\right)\frac{16\sqrt2}{3}=\frac{16\pi(\sqrt2-1)}{3}
$$

$$
\Phi=2\operatorname{vol}(V)=\frac{32\pi(\sqrt2-1)}{3}\approx13{,}88\qquad\text{(saliente)}
$$

*Cuenta con: hipótesis nombradas, divergencia, límites correctos ($\theta$ hasta $\tfrac\pi4$ y $\varphi$ hasta $\pi$), jacobiano y resultado. Un error de cuentas al final con todo lo demás bien suele dejarlo como "regular"; un límite mal puesto, no cuenta.*

</details>

</details>

<details>
<summary>🔴 <strong>P2</strong> — Sea Σ: z = √(9 − x² − y²) (superficie abierta), orientada con ň de tercera componente positiva, y f = (z·cos(y²), x·e^z, 2z + 1). Calcule el flujo de f a través de Σ. (Variante de 2026-09-29 P3.)</summary>

**Enunciado en limpio:** $f=(z\cos(y^2),\ x\,e^{z},\ 2z+1)$.

<details>
<summary><strong>Resolución y criterio</strong></summary>

$\Sigma$ abierta (semiesfera de radio 3); $\operatorname{div}f=0+0+2=2$ ⇒ Gauss con tapa. Tapa $T$: disco $x^2+y^2\le9$ en $z=0$; $V$: semiesfera maciza; $f\in C^1(\mathbb R^3)$.

$$
\iiint_V2\,dV=2\cdot\frac12\cdot\frac43\pi\cdot27=36\pi
$$

Tapa, normal saliente $(0,0,-1)$; $R(x,y,0)=1$:

$$
\Phi_T=-\iint_T1\,dA=-9\pi
$$

$$
\Phi_\Sigma=36\pi-(-9\pi)=45\pi\qquad\text{con }\check n=\tfrac13(x,y,z)\text{, de tercera componente positiva (la pedida)}
$$

*Cuenta con: decir que es abierta y que se cierra, la tapa con su normal saliente, la resta y la verificación de la orientación. Si da $36\pi$ (sin restar la tapa) o $27\pi$ (signo de la tapa al revés), no cuenta.*

</details>

</details>

<details>
<summary>🔴 <strong>P3</strong> — Calcule el flujo de f = (0, x, z) a través de la porción del plano 2x + y + z = 4 contenida en el primer octante, orientada con normales de tercera componente negativa. (Variante de 2026-12-01 T2b y 2025-12-09 P1.)</summary>

<details>
<summary><strong>Resolución y criterio</strong></summary>

Plano ⇒ directo. Normal del plano $(2,1,1)$, de tercera componente positiva; la pedida es $N=(-2,-1,-1)$.

Sobre el plano $z=4-2x-y$:

$$
f\cdot N=-x-z=-x-(4-2x-y)=x+y-4
$$

Proyección: $x\ge0$, $y\ge0$, $2x+y\le4$ (triángulo de vértices $(0,0)$, $(2,0)$, $(0,4)$, área $4$).

$$
\Phi=\int_0^2\!\!\int_0^{4-2x}(x+y-4)\,dy\,dx=-8
$$

(Atajo: $\iint x\,dA=\bar x\cdot\text{área}=\tfrac23\cdot4$, $\iint y\,dA=\tfrac43\cdot4$; entonces $\Phi=\tfrac83+\tfrac{16}{3}-16=-8$ ✓.)

$$
\Phi=-8\qquad\text{con }N=(-2,-1,-1)
$$

*Cuenta con: la normal con el signo pedido, el reemplazo de $z$, la región bien proyectada y el resultado. $+8$ (orientación al revés) no cuenta.*

</details>

</details>

Si te sobra tiempo, rehacé de corrido los dos de las últimas mesas sin mirar: `2026-09-29 P3` (Ejemplo guiado 3) y `2026-12-01 P3` (Ejemplo guiado 1). Tienen que salirte en menos de 12 minutos cada uno, con las hipótesis y la orientación escritas.

---

*Guía generada el 2026-12-07. Fuentes: `examenes/INDICE.md` (33 ítems `#Flujo`/`#Divergencia` de 26 finales), resoluciones de `examenes/resueltos/` (respuestas oficiales 2024-07-23; Sylvina 2026-02-10 y 2026-05-19; Rojas Torres 2024-03-05, 2024-05-10, 2024-07-30, 2024-10-09, 2025-02-11, 2025-02-18, 2025-07-29), `repaso/practica-flujo.md`, `repaso/machete.md`, `repaso/formulario.md`, `repaso/patrones-por-mesa.md`, `simulacros/2026-09-28-simulacro-03.md` y apuntes `../segundo-parcial/apuntes/md/14-flujo.md` y `15-divergencia.md`. Todos los resultados verificados con sympy/mpmath. Figuras: `apuntes/img/01-figuras.py`.*
