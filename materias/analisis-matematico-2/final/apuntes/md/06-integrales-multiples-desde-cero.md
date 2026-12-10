# Integrales múltiples y de superficie desde cero: volumen, masa, área y cambio de variables — para el final

> Fuentes: `examenes/INDICE.md` (los 26 finales, 2024-03-05 → 2026-12-01; de ahí salen todos los enunciados), resoluciones de `examenes/resueltos/` leídas en los ítems de este tema (`2024-03-05_resuelto.pdf` P1, `2024-05-10_resuelto.pdf` y `2024-05-10_resuelto-b.pdf` P4, `2024-07-23_respuestas-oficiales.pdf` y `2024-07-23_resuelto.pdf` P2, `2024-07-30_resuelto.pdf` P1, `2024-10-09_resuelto.pdf` T2b, `2025-02-11_resuelto.pdf` T2 y P4, `2025-02-18_resuelto.pdf` P3 y P4, `2025-07-29_resuelto.pdf` P3, `2026-05-19_resuelto-sylvina.pdf` P2), `repaso/machete.md` (§7 y §9), `repaso/formulario.md` (§6, §8.1 y §10), `repaso/flashcards.md` (11 a 13), `repaso/patrones-por-mesa.md`, `simulacros/2026-09-28-simulacro-02.md` (T2a), apuntes del 2º parcial `01`, `02`, `04`, `05`, `12` y `13` de `../segundo-parcial/apuntes/md/`, y `../segundo-parcial/examenes/INDICE.md` (los teóricos reciclados de cambio de variables). Todos los resultados verificados con sympy. Generado 2026-12-07.
>
> **Cómo usarla:** leé de arriba abajo. Los **Ejemplos guiados** son ítems reales de final resueltos a la vista: seguilos con lápiz. Los **Tu turno** se hacen en papel y **sin mirar**; el enunciado va en texto plano en el título desplegable (ahí no se renderizan fórmulas) y se repite en limpio adentro. 🔴 = hacelo sí o sí · 🟠 = hacelo si te queda tiempo · ⚪ = opcional. Cada ítem lleva su origen (`AAAA-MM-DD Pn`). Tiempo total: ≈ 5 h; la ruta corta de abajo son 90 minutos.
>
> **Qué sale de los finales y qué es agregado mío:** los enunciados, las familias de ejercicio y las frecuencias salen del índice de finales; la forma de presentar (qué se escribe, en qué orden) sale de las resoluciones de `resueltos/`, incluida una hoja corregida con "B" (`2025-07-29 P3`) y las respuestas oficiales de cátedra del `2024-07-23`. Las fórmulas son las del machete y de los apuntes del 2º parcial. Son agregados míos las explicaciones "en criollo", los cortes $r$–$z$, las figuras, los chequeos de resultado, el atajo de calcular la integral dada en los V/F y el **Checkpoint** (armado con variantes declaradas de ítems reales). Donde una resolución del repo tiene un error lo marco con ⚠.

---

> **🧭 Ruta corta (si solo tenés 90 minutos para este tema)**
>
> - **Leé, en este orden:** §0 (5 min) → **§4.1 a §4.3** y el **Ejemplo guiado 3** (`2026-09-29 P2`, el que te tomaron; 20 min) → **§5.2** y el **Ejemplo guiado 6** (plantear dos integrales; 10 min) → **§6** con el Ejemplo guiado 8 (V/F; 10 min) → **§7.2 y §7.3** con el Ejemplo guiado 9 (área de superficie; 10 min) → **§3.1** (el enunciado del teorema, para el teórico; 5 min) → "Resumen en una página".
> - **Hacé estos 6, en este orden (≈ 30 min):** **4.A** (`2025-02-11 P4`) · **5.A** (`2024-12-17 P4`) · **6.A** (`2025-12-16 T1a`) · **7.A** (`2025-07-29 P3`) · **3.A** (`2024-12-17 T2`) · **5.B** (`2024-12-03 P1`).
> - **Salteá:** §2 si ya sabés escribir límites tipo I y II, la deducción del jacobiano de esféricas (plegada en §4.4), los ⚪ y el Checkpoint.
> - **Para el práctico alcanza con…** saber hacer **un** cuerpo en cilíndricas de punta a punta (intersección → proyección → integral con el jacobiano) y **un** área de cono o de plano (constante por área de la proyección). Son dos de las cuatro P que necesitás tener blindadas.
> - **No se puede llevar nada al final:** los jacobianos, $\sqrt2$ del cono y las áreas de disco y elipse van de memoria. Están todos en el "Resumen en una página".

## 0. Qué te toman

En **20 de los 26 finales** hay al menos un ítem de este tema. No tiene posición fija: cayó como P1, P2, P3, P4 y como inciso de T1 o T2.

| Familia | Veces | Fechas · ítems | Sección |
|---|---|---|---|
| **A. Masa o volumen de un cuerpo, calculando** (siempre sale en cilíndricas) | 4 | `2025-02-11 P4` (dice "exprese") · `2025-07-15 P3` · `2025-12-16 P1` · **`2026-09-29 P2`** | §4 |
| **B. Plantear sin calcular** el volumen o la masa; a veces "**dos integrales distintas**" | 6 | `2024-05-10 P4` · `2024-07-23 P2` · `2024-12-03 P1` · `2024-12-17 P4` · `2025-02-18 P4` · `2026-03-03 P1` | §5 |
| **C. V/F:** "esta integral iterada calcula el volumen de…" | 3 | `2024-10-09 T2b` · `2025-12-16 T1a` · `2026-07-14 T2b` | §6 |
| **D. Cambio de variables en integrales dobles** (teórico): enunciar el teorema, jacobiano de polares, graficar una región y pasarla de un sistema a otro, `Área(D*)` | 4 teóricos (8 incisos) | `2024-12-17 T2a,b` · `2025-02-11 T2a,b` · `2025-09-25 T2a,b` · `2026-03-03 T2a,b` | §3 |
| **E. Área de una región plana** con cambio de variables | 1 | `2025-05-20 P2` | §3 |
| **F. Área de una superficie** (cono o plano sobre una región) | 5 | `2024-03-05 P1` · `2024-12-10 P4` (plantear) · `2025-02-18 P3` · `2025-07-29 P3` · `2025-12-02 P1` | §7 |
| **G. Integral de superficie de campo escalar** (masa de una chapa) | 2 | `2024-07-30 P1` · `2026-05-19 P2` | §7 |

**Tres datos que ordenan el estudio:**

- En **todos** los ítems de área de superficie que hubo que calcular, la superficie fue un **cono o un plano**. Ahí el elemento de área es una constante ($\sqrt2$ para el cono $z=\sqrt{x^2+y^2}$) y el problema se reduce a **constante × área de la proyección**. No hubo que integrar ninguna raíz.
- En todos los cuerpos que hubo que calcular, la cuenta salió en **cilíndricas**. Las esféricas sirven para el cuerpo "cono ∩ esfera", que cayó como V/F (`2026-07-14 T2b`) y adentro de un flujo (`2026-12-01 P3`).
- Cuando el enunciado dice **"exprese"** o **"plantee"**, el ítem es la integral con todos sus límites. No se calcula.

**Qué cambió en 2026.** El tema bajó: estuvo en 8/8 finales de 2024, 8/10 de 2025 y **4/8 de 2026**. Los cuatro de 2026 fueron uno de cada tipo: un teórico de polares más un "dos integrales distintas" (`2026-03-03`), una integral de superficie (`2026-05-19`), un V/F de volumen (`2026-07-14`) y una masa calculada (`2026-09-29`).

**Las dos últimas mesas.**

- **`2026-09-29`** (la que rendiste): **P2**, masa del cuerpo $x^2+y^2\le z\le 6-\sqrt{x^2+y^2}$, $x\ge0$, $y\ge0$, densidad constante. Es el Ejemplo guiado 3.
- **`2026-12-01`**: ningún ítem "de integrales", pero el **P3** (flujo saliente por Gauss) obliga a integrar sobre el cuerpo cono ∩ esfera en el primer octante. Los límites de esa triple son exactamente lo que se aprende acá; es el Ejemplo guiado 5. Lo mismo pasó en `2026-05-19 P3` y `2026-07-14 P2`.

O sea: aunque no haya un ítem con el título "volumen", **escribir los límites de una integral triple te lo piden igual, adentro del flujo**.

**Lo que es de otra guía** (acá solo se nombra): el **flujo** y los ítems de "plantear el flujo" (`2024-03-05 P3`, `2024-12-10 P1`) van en la guía 01; la **fórmula del área por Green** (`2024-12-03 T2a`, `2026-02-10 T2a`, `2026-03-03 T1a`) va en la guía 02; "expresar como integral doble una circulación" (`2024-12-17 P2`) es Stokes y va con circulación.

**Lo que no se toma.** Baricentro y momento de inercia **nunca cayeron en un final** (0 de 27): no se desarrollan en esta guía. **Longitud de curva** cayó por primera vez el `2026-12-09` (T2b, un V/F): tampoco se desarrolla acá; alcanza con $L=\int_a^b\lVert r'(t)\rVert\,dt$ y el apunte 06 del 2º parcial.

## 1. La idea en criollo: tres integrales, una sola receta

Las tres integrales del tema suman "pedacitos" de algo sobre una región:

| Integral | Dónde se suma | Si el integrando es 1 | Si el integrando es una densidad $\delta$ |
|---|---|---|---|
| doble $\iint_D f\,dA$ | una región **plana** $D$ | área de $D$ | masa de una placa plana |
| triple $\iiint_V f\,dV$ | un **cuerpo** $V$ | volumen de $V$ | masa del cuerpo |
| de superficie $\iint_S h\,d\sigma$ | una **superficie curva** $S$ (una "chapa") | área de $S$ | masa de la chapa |

Y hay un atajo que conecta las dos primeras: si el cuerpo está entre un **piso** y un **techo**, su volumen es la integral doble de la altura:

$$
V=\iint_D\big(z_{\text{techo}}-z_{\text{piso}}\big)\,dA
$$

**La receta es siempre la misma, en cuatro pasos:**

1. **Entender la región**: dibujarla o, como mínimo, saber qué superficie es el piso, cuál el techo y cuál es la "sombra" $D$ sobre un plano coordenado.
2. **Elegir coordenadas y orden de integración.**
3. **Escribir la integral**: límites, integrando (con la densidad si es masa) y **jacobiano**.
4. **Integrar de adentro hacia afuera.**

El 80 % del puntaje está en los pasos 1 a 3. Las cuentas del paso 4 son polinomios.

**Las palabras del enunciado deciden cuánto hay que hacer:**

- "**Calcule**…" → los cuatro pasos, con el número final.
- "**Exprese**…", "**Plantee** (sin calcular)…", "No es necesario resolver la integral" → pasos 1 a 3. La respuesta es una integral con todos sus límites.
- "**Exprese y calcule**…" (`2025-02-18 P3`) → las dos cosas: dejá la integral escrita y recuadrada, y después el valor.
- "**Dos integrales distintas**" → el mismo cuerpo proyectado sobre dos planos coordenados distintos (§5.3).
- **V/F** con una integral ya escrita → revisás los límites de esa integral contra el cuerpo (§6).

**Letras.** En toda la guía: polares y cilíndricas $(r,\varphi)$ con $r$ = distancia al eje $z$ y $\varphi$ = ángulo en el plano $xy$ medido desde el eje $x^+$; esféricas $(\rho,\theta,\varphi)$ con $\rho$ = distancia al origen y $\theta$ = ángulo desde el eje $z^+$. Los enunciados de final cambian de letras: en los V/F de cilíndricas escriben $(r,\theta)$ y en `2025-02-11 T2` escriben $(\rho,\theta)$ para polares. Es lo mismo. **Si el enunciado trae una integral escrita, respondé con las letras del enunciado**; si la escribís vos, usá las que quieras pero aclarando qué es cada una.

## 2. Regiones planas: cómo se dibujan y cómo se escriben los límites

Todo lo demás se apoya en esto: una integral triple o de superficie termina siempre en una integral doble sobre una región plana.

### 2.1 Cartesianas: la regla de la flecha

Una integral iterada tiene los **números afuera** y las **funciones adentro**:

$$
\iint_D f\,dA=\int_a^b\!\left(\int_{g_1(x)}^{g_2(x)} f(x,y)\,dy\right)dx
\qquad\text{o}\qquad
\int_c^d\!\left(\int_{h_1(y)}^{h_2(y)} f(x,y)\,dx\right)dy
$$

**Receta para escribir los límites:**

1. Dibujá cada curva del borde y marcá los puntos donde se cortan (igualando las ecuaciones).
2. Decidí qué lado de cada curva vale con un **punto de prueba** (por ejemplo, para $y\ge x$ probá $(0,1)$: $1\ge0$ ✓, entonces es el lado de arriba de la recta).
3. **Tipo I ($dy$ adentro):** trazá una flecha vertical que cruce la región. Entra por la curva de abajo $y=g_1(x)$ y sale por la de arriba $y=g_2(x)$: esos son los límites de adentro. Los de afuera son el menor y el mayor valor de $x$ de la región.
4. **Tipo II ($dx$ adentro):** lo mismo con una flecha horizontal: entra por $x=h_1(y)$, sale por $x=h_2(y)$; afuera, los valores extremos de $y$.
5. Si al mover la flecha **cambia la curva por la que entra o sale**, hay que partir la región en dos integrales. Probá el otro orden: muchas veces evita partir (pasa en el Ejemplo guiado 7).

**Chequeo de forma** (sirve también para los V/F): los límites de afuera son números; los de adentro pueden depender **solo** de las variables que todavía no se integraron; el límite de abajo es menor que el de arriba en todo el rango.

### 2.2 Las curvas que aparecen siempre

| En el enunciado | Qué es | En polares |
|---|---|---|
| $y=x$ / $y\ge x$ | recta a 45° / el semiplano de arriba | $\varphi=\frac{\pi}{4}$ (y $\frac{5\pi}{4}$ del otro lado) / $\frac{\pi}{4}\le\varphi\le\frac{5\pi}{4}$ |
| $y=-x$ | recta a 135° | $\varphi=\frac{3\pi}{4}$ |
| $x\ge0,\ y\ge0$ ("primer cuadrante") | cuarto de plano | $0\le\varphi\le\frac{\pi}{2}$ |
| $0\le x\le y$ | entre la recta $y=x$ y el eje $y$ | $\frac{\pi}{4}\le\varphi\le\frac{\pi}{2}$ |
| $x^2+y^2\le R^2$ | disco de radio $R$ centrado en el origen | $0\le r\le R$ |
| $R_1^2\le x^2+y^2\le R_2^2$ | corona | $R_1\le r\le R_2$ |
| $x^2+y^2\le 2ax$ | **disco corrido**: $(x-a)^2+y^2\le a^2$, centro $(a,0)$, radio $a$ | $0\le r\le 2a\cos\varphi$, $-\frac{\pi}{2}\le\varphi\le\frac{\pi}{2}$ |
| $x^2+y^2\le 2ay$ | **disco corrido**: $x^2+(y-a)^2\le a^2$, centro $(0,a)$, radio $a$ | $0\le r\le 2a\operatorname{sen}\varphi$, $0\le\varphi\le\pi$ |
| $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}\le1$ | elipse de semiejes $a$ (en $x$) y $b$ (en $y$) | polares elípticas (§3.3): $0\le r\le1$ |

**Completar cuadrados** es el primer reflejo: $x^2+y^2\le4y$ ⇔ $x^2+y^2-4y+4\le4$ ⇔ $x^2+(y-2)^2\le4$. Y para leer una elipse hay que dividir hasta que quede un 1 a la derecha: $x^2+4y^2\le4$ ⇔ $\frac{x^2}{4}+y^2\le1$, o sea $a=2$, $b=1$.

**Áreas que van de memoria** (con ellas se terminan varios ítems sin integrar):

| Figura | Área |
|---|---|
| disco de radio $R$ (centrado o corrido) | $\pi R^2$ |
| sector de radio $R$ y ángulo $\alpha$ | $\frac12\alpha R^2$ |
| corona $R_1\le r\le R_2$ | $\pi(R_2^2-R_1^2)$ |
| elipse de semiejes $a$, $b$ | $\pi ab$ (un cuarto: $\frac14\pi ab$) |
| triángulo de base $b$ y altura $h$ | $\frac12 bh$ |

### 2.3 Cuándo conviene polares

Cuando el borde de la región es un arco de circunferencia centrada en el origen, o cuando en el integrando aparece $x^2+y^2$. La región pasa a ser un "rectángulo" en $(r,\varphi)$ y los cuatro límites son números. La figura muestra las cuatro regiones planas que se tomaron en finales, la transformación lineal de `2025-09-25` y de dónde sale el jacobiano de polares.

![Las cuatro regiones planas de los finales, la transformación lineal del 2025-09-25 y el elemento de área en polares](../img/06-fig1-regiones-y-jacobiano.png)

## 3. Cambio de variables en integrales dobles (el teórico del tema)

Cayó como T2 en cuatro finales, siempre con el mismo formato: **inciso a)** enunciar o explicar, **inciso b)** aplicar. Con esta sección tenés un teórico completo.

### 3.1 El teorema, para cuando piden "enuncie" (`2024-12-17 T2a`, `2025-09-25 T2a`)

**La idea.** Es el método de sustitución de las integrales simples, llevado a dos variables. Se cambia $(x,y)$ por otras variables $(u,v)$ en las que la región o el integrando quedan más simples. Al cambiar, los "pedacitos de área" se estiran o se achican: el factor que lo corrige es el **módulo del jacobiano**.

**Enunciado (esto es lo que se escribe):**

Sea $g:D^*\subset\mathbb R^2\to\mathbb R^2$, $g(u,v)=\big(x(u,v),\,y(u,v)\big)$, una transformación de coordenadas que lleva la región $D^*$ del plano $uv$ a la región $D=g(D^*)$ del plano $xy$, y sea $f$ continua en $D$. Si en el interior de $D^*$:

1. $g$ es **inyectiva** (a puntos distintos les corresponden imágenes distintas),
2. $g$ es de **clase $C^1$** (sus componentes tienen derivadas parciales continuas),
3. el **jacobiano** $J=\det Dg=x'_u\,y'_v-x'_v\,y'_u$ **no se anula**,

entonces

$$
\iint_D f(x,y)\,dx\,dy=\iint_{D^*}f\big(x(u,v),\,y(u,v)\big)\,\lvert J\rvert\,du\,dv
$$

**Qué dejar escrito para que el inciso cuente:** quién es $g$ y de dónde a dónde va; las **tres hipótesis** sobre $g$ más la continuidad de $f$; la fórmula con el **módulo** del jacobiano; y la aclaración "al menos en el interior de $D^*$" (por eso sirven las polares aunque $J=0$ en el origen). No se pide la demostración.

### 3.2 Polares y su jacobiano, para cuando piden "explique" (`2026-03-03 T2a`)

Cada punto $(x,y)$ del plano se describe con su distancia al origen $r\ge0$ y el ángulo $\varphi\in[0,2\pi)$ que forma con el eje $x^+$:

$$
x=r\cos\varphi,\qquad y=r\operatorname{sen}\varphi,\qquad x^2+y^2=r^2
$$

El jacobiano es el determinante de la matriz de derivadas parciales (primera fila: derivadas de $x$; segunda: derivadas de $y$):

$$
J=\begin{vmatrix}\dfrac{\partial x}{\partial r}&\dfrac{\partial x}{\partial\varphi}\\[2mm]\dfrac{\partial y}{\partial r}&\dfrac{\partial y}{\partial\varphi}\end{vmatrix}
=\begin{vmatrix}\cos\varphi&-r\operatorname{sen}\varphi\\ \operatorname{sen}\varphi&r\cos\varphi\end{vmatrix}
=r\cos^2\varphi+r\operatorname{sen}^2\varphi=r
$$

Entonces $dx\,dy$ se reemplaza por $r\,dr\,d\varphi$:

$$
\iint_D f(x,y)\,dx\,dy=\iint_{D^*}f(r\cos\varphi,\ r\operatorname{sen}\varphi)\,r\,dr\,d\varphi
$$

**Por qué da $r$ (panel inferior derecho de la figura):** el pedacito de área en polares es casi un rectángulo de lados $dr$ y $r\,d\varphi$ (un arco de radio $r$ y ángulo $d\varphi$ mide $r\,d\varphi$). Lejos del origen el mismo $d\varphi$ barre más área.

### 3.3 Los otros tres cambios que se usan

| Cambio | Fórmulas | $\lvert J\rvert$ | Para qué |
|---|---|---|---|
| **polares corridas** | $x=x_0+r\cos\varphi$, $y=y_0+r\operatorname{sen}\varphi$ | $r$ | disco de centro $(x_0,y_0)$: queda $0\le r\le R$, $0\le\varphi\le2\pi$ |
| **polares elípticas** | $x=a\,r\cos\varphi$, $y=b\,r\operatorname{sen}\varphi$ | $a\,b\,r$ | elipse $\frac{x^2}{a^2}+\frac{y^2}{b^2}\le1$: queda $0\le r\le1$ |
| **lineal** | $x=\alpha u+\beta v$, $y=\gamma u+\delta v$ | $\lvert\alpha\delta-\beta\gamma\rvert$ (constante) | relacionar áreas: área$(D)=\lvert J\rvert\cdot$área$(D^*)$ |

La última fila es el teorema con $f\equiv1$: como $\lvert J\rvert$ es constante, sale de la integral.

$$
\text{área}(D)=\iint_D dx\,dy=\iint_{D^*}\lvert J\rvert\,du\,dv=\lvert J\rvert\cdot\text{área}(D^*)
$$

### 3.4 Leer una integral que ya viene en polares (`2025-02-11 T2`)

Si te dan $\int\!\!\int(\dots)\,d\rho\,d\theta$ y piden graficar la región o pasarla a cartesianas:

1. **Región:** leé los límites. El ángulo va entre dos semirrectas que salen del origen. Si el radio llega hasta una función del ángulo, multiplicá por $\rho$ y reemplazá: $\rho=2\operatorname{sen}\theta$ ⇒ $\rho^2=2\rho\operatorname{sen}\theta$ ⇒ $x^2+y^2=2y$.
2. **Integrando:** separá **un** factor $\rho$, que es el jacobiano. Lo que queda es $f$ escrita en polares: $\rho^2\operatorname{sen}\theta=(\rho\operatorname{sen}\theta)\cdot\rho$, así que $f=y$.
3. **Límites en cartesianas:** con la región dibujada, regla de la flecha (§2.1).

**Errores que cuestan el ítem en esta sección:** olvidarse el módulo ($J=-3$ ⇒ el área se multiplica por $3$, no por $-3$); dividir cuando había que multiplicar en `Área(D*)` (escribí siempre primero área$(D)=\lvert J\rvert\cdot$área$(D^*)$ y después despejá); tomar todo $\rho^2\operatorname{sen}\theta$ como integrando sin sacarle el jacobiano; en polares elípticas, creer que $\varphi$ es el ángulo geométrico (no lo es: ver 3.C).

### Ejemplo guiado 1: explicar polares y plantear en los dos sistemas (`2026-03-03 T2a` y `T2b`)

> **a)** Explicar el cambio de coordenadas cartesianas a polares y calcular el jacobiano. **b)** Plantear $\iint_D\sqrt{x^2+y^2}\,dx\,dy$ en cartesianas y en polares, con $D:\ x^2+y^2\le4\ \wedge\ y\ge x$.

**a)** Es §3.2 completa: las dos fórmulas, qué es $r$ y qué es $\varphi$, el determinante desarrollado y la conclusión $\lvert J\rvert=r$, con la fórmula de la integral. Con eso el inciso está.

**b) Paso 1: la región.** $x^2+y^2\le4$ es el disco de radio 2. $y\ge x$ es el semiplano de arriba de la recta a 45° (punto de prueba $(0,1)$ ✓). $D$ es **medio disco** (panel superior izquierdo de la figura).

**Paso 2: en polares.** El radio va de $0$ a $2$. El ángulo va de la semirrecta $\varphi=\frac{\pi}{4}$ a la semirrecta $\varphi=\frac{5\pi}{4}$ girando en sentido antihorario (pasa por $(0,2)$ y $(-2,0)$, que están en $D$). El integrando es $\sqrt{x^2+y^2}=r$, y se multiplica por el jacobiano $r$:

$$
\iint_D\sqrt{x^2+y^2}\,dx\,dy=\int_{\pi/4}^{5\pi/4}\!\int_0^2 r\cdot r\,dr\,d\varphi=\int_{\pi/4}^{5\pi/4}\!\int_0^2 r^2\,dr\,d\varphi
$$

**Paso 3: en cartesianas.** La recta corta a la circunferencia donde $x^2+x^2=4$, o sea en $x=\pm\sqrt2$. Con flecha vertical (tipo I):

- para $-2\le x\le-\sqrt2$ la flecha entra y sale por la circunferencia (ahí todo el disco está arriba de la recta);
- para $-\sqrt2\le x\le\sqrt2$ entra por la recta $y=x$ y sale por la circunferencia;
- para $x>\sqrt2$ no hay región.

$$
\iint_D\sqrt{x^2+y^2}\,dx\,dy=\int_{-2}^{-\sqrt2}\!\int_{-\sqrt{4-x^2}}^{\sqrt{4-x^2}}\sqrt{x^2+y^2}\,dy\,dx+\int_{-\sqrt2}^{\sqrt2}\!\int_{x}^{\sqrt{4-x^2}}\sqrt{x^2+y^2}\,dy\,dx
$$

**Respuesta:** las dos expresiones recuadradas. Piden plantear, no calcular. (Si lo calculás en polares: $\pi\cdot\frac{8}{3}=\frac{8\pi}{3}$; las dos integrales cartesianas dan lo mismo, verificado numéricamente.)

**Qué deja ver este ítem:** en polares es una sola integral con límites numéricos; en cartesianas hay que partir en dos y queda una raíz adentro. Por eso existe el cambio de variables.

### Ejemplo guiado 2: `Área(D*)` con una transformación lineal (`2025-09-25 T2a` y `T2b`)

> **a)** Enunciar el teorema de cambio de variables en integrales dobles. **b)** Con $\varphi(u,v)=(u+2v,\ 2u+v)$, calcular Área$(D^*)$ sabiendo que Área$(D)=12$.

Es un **reciclado**: el mismo ejercicio fue T1 del 2º parcial `2016-07-06` (con área 6) y T2 del 2º parcial `2026-07-08` (con área 12).

**a)** El enunciado de §3.1.

**b) Paso 1: quién es quién.** La transformación va del plano $uv$ al plano $xy$: $(x,y)=(u+2v,\ 2u+v)$. $D^*$ es la región en $uv$ y $D=\varphi(D^*)$ es su imagen en $xy$.

**Paso 2: el jacobiano.**

$$
J=\begin{vmatrix}x'_u&x'_v\\ y'_u&y'_v\end{vmatrix}=\begin{vmatrix}1&2\\2&1\end{vmatrix}=1\cdot1-2\cdot2=-3\qquad\Rightarrow\qquad\lvert J\rvert=3
$$

**Paso 3: aplicar el teorema con $f\equiv1$.**

$$
\text{área}(D)=\iint_{D^*}\lvert J\rvert\,du\,dv=3\cdot\text{área}(D^*)\qquad\Rightarrow\qquad 12=3\cdot\text{área}(D^*)
$$

**Respuesta:** Área$(D^*)=4$. (Coincide con `machete.md §9`.)

En el panel central de abajo de la figura se ve qué hace la transformación: el cuadrado de área 1 del plano $uv$ va a un paralelogramo de área 3 en $xy$. Las áreas se **triplican** al pasar de $D^*$ a $D$; por eso $D^*$ es más chica que $D$.

**Si el enunciado nombra las regiones al revés** (dice que $D^*$ es la imagen), la cuenta es la otra: $12\cdot3=36$. Leé cuál es el dominio de $\varphi$ antes de despejar y escribí la relación entre áreas con palabras.

### Tu turno 3

<details>
<summary>🔴 <strong>3.A (2024-12-17 T2a y T2b)</strong> — a) Enunciar el teorema de cambio de variable en integrales dobles, con hipótesis. b) Dada ∫ de x = −1 a 0 de ∫ de y = −x a √(2 − x²) dy dx: graficar la región, plantear en polares, calcular por el sistema más conveniente e interpretar geométricamente el resultado.</summary>

**Enunciado en limpio:** $\displaystyle\int_{-1}^{0}dx\int_{-x}^{\sqrt{2-x^2}}dy$.

<details>
<summary><strong>Resolución</strong></summary>

**a)** El enunciado de §3.1: $g$ inyectiva, $C^1$ y con jacobiano no nulo en el interior de $D^*$; $f$ continua en $D=g(D^*)$; fórmula con $\lvert J\rvert$.

**b) Paso 1: la región.** Leo los límites: $-1\le x\le0$, y para cada $x$, $-x\le y\le\sqrt{2-x^2}$.

- $y=-x$ es la recta a 135°.
- $y=\sqrt{2-x^2}$ es la mitad de arriba de la circunferencia $x^2+y^2=2$, de radio $\sqrt2$.
- $x=0$ es el eje $y$.

La recta y la circunferencia se cortan donde $x^2+x^2=2$, o sea en $(-1,1)$: justo donde empieza $x$. La región es la "porción de pizza" del segundo cuadrante entre el eje $y$ y la recta $y=-x$ (panel superior central de la figura de §2.3).

**Paso 2: en polares.** $0\le r\le\sqrt2$ y $\frac{\pi}{2}\le\varphi\le\frac{3\pi}{4}$. El integrando es $1$ y se agrega el jacobiano:

$$
\int_{\pi/2}^{3\pi/4}\!\int_0^{\sqrt2}r\,dr\,d\varphi
$$

**Paso 3: calcular (conviene polares, los límites son números).**

$$
\int_0^{\sqrt2}r\,dr=\Big[\frac{r^2}{2}\Big]_0^{\sqrt2}=1,\qquad\int_{\pi/2}^{3\pi/4}1\,d\varphi=\frac{\pi}{4}\qquad\Rightarrow\qquad\frac{\pi}{4}
$$

**Paso 4: interpretar.** Como el integrando es $1$, la integral es el **área de la región**: un sector circular de radio $\sqrt2$ y ángulo $\frac{\pi}{4}$, es decir **un octavo del disco** de radio $\sqrt2$. Chequeo: área del disco $=\pi(\sqrt2)^2=2\pi$, y $\frac{2\pi}{8}=\frac{\pi}{4}$ ✓.

**Respuesta:** $\dfrac{\pi}{4}$, el área del sector. (En cartesianas daba lo mismo, pero había que integrar $\sqrt{2-x^2}$ con una sustitución trigonométrica.)

</details>

</details>

<details>
<summary>🟠 <strong>3.B (2025-02-11 T2a y T2b)</strong> — a) Graficar el conjunto de integración de ∫ de θ = 0 a π/4 de ( ∫ de ρ = 0 a 2 sen θ de ρ² sen θ dρ ) dθ. b) Expresar dicha integral en coordenadas cartesianas.</summary>

**Enunciado en limpio:** $\displaystyle\int_0^{\pi/4}\left(\int_0^{2\operatorname{sen}\theta}\rho^2\operatorname{sen}\theta\,d\rho\right)d\theta$ (el enunciado llama $\rho,\theta$ a las polares).

<details>
<summary><strong>Resolución</strong></summary>

**a) Paso 1: el borde del radio.** $\rho=2\operatorname{sen}\theta$. Multiplico por $\rho$: $\rho^2=2\rho\operatorname{sen}\theta$, o sea $x^2+y^2=2y$. Completo cuadrados: $x^2+(y-1)^2=1$. Es la circunferencia de centro $(0,1)$ y radio $1$, que pasa por el origen. $0\le\rho\le2\operatorname{sen}\theta$ es el interior.

**Paso 2: el ángulo.** $0\le\theta\le\frac{\pi}{4}$: entre el eje $x^+$ y la recta $y=x$.

**Paso 3: la región.** La recta $y=x$ corta a la circunferencia donde $2x^2=2x$, en $(0,0)$ y $(1,1)$. El conjunto es el **gajo del disco que queda por debajo de la recta $y=x$**, entre el origen y $(1,1)$ (panel superior derecho de la figura de §2.3). El eje $x$ es tangente a la circunferencia en el origen, por eso el gajo arranca en punta.

**b) Paso 4: el integrando.** $\rho^2\operatorname{sen}\theta=(\rho\operatorname{sen}\theta)\cdot\rho=y\cdot\rho$. El factor $\rho$ es el jacobiano, así que $f(x,y)=y$.

**Paso 5: límites en cartesianas.** Flecha vertical: entra por el arco de abajo de la circunferencia y sale por la recta. Del arco: $(y-1)^2=1-x^2$ ⇒ $y=1-\sqrt{1-x^2}$ (signo menos porque es la mitad de abajo).

$$
\int_0^{1}\!\int_{1-\sqrt{1-x^2}}^{x}y\,dy\,dx
$$

También vale con flecha horizontal (entra por la recta $x=y$, sale por el arco $x=\sqrt{2y-y^2}$): $\displaystyle\int_0^1\!\int_y^{\sqrt{2y-y^2}}y\,dx\,dy$.

**Respuesta:** el gráfico del gajo y cualquiera de las dos integrales. Coincide con la resolución de `resueltos/2025-02-11_resuelto.pdf`. No piden el valor; las tres expresiones dan $\frac{\pi}{4}-\frac23\approx0{,}119$ (verificado).

</details>

</details>

<details>
<summary>🟠 <strong>3.C (2025-05-20 P2)</strong> — Calcular el área de D = {(x, y): x² + 2y² ≤ 4, 0 ≤ 2y ≤ x}.</summary>

**Enunciado en limpio:** área de $D=\{x^2+2y^2\le4,\ 0\le2y\le x\}$.

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1: la región.** Divido por 4: $\frac{x^2}{4}+\frac{y^2}{2}\le1$. Es una elipse con $a=2$ y $b=\sqrt2$. Las otras condiciones: $y\ge0$ (arriba del eje $x$) y $2y\le x$ (debajo de la recta $y=\frac{x}{2}$). $D$ es un "sector" de la elipse pegado al eje $x^+$ (panel inferior izquierdo de la figura de §2.3).

**Paso 2: polares elípticas.** $x=2r\cos\varphi$, $y=\sqrt2\,r\operatorname{sen}\varphi$, con $\lvert J\rvert=a\,b\,r=2\sqrt2\,r$. La elipse queda $0\le r\le1$.

**Paso 3: los ángulos.** $y\ge0$ ⇒ $\operatorname{sen}\varphi\ge0$ ⇒ arranco en $\varphi=0$. La recta $2y=x$:

$$
2\sqrt2\,r\operatorname{sen}\varphi=2r\cos\varphi\quad\Rightarrow\quad\tan\varphi=\frac{1}{\sqrt2}\quad\Rightarrow\quad\varphi_0=\arctan\frac{\sqrt2}{2}\approx0{,}6155
$$

**Ojo:** en polares elípticas $\varphi$ **no** es el ángulo que se ve en el dibujo. La recta $y=\frac{x}{2}$ forma con el eje $x$ un ángulo $\arctan\frac12\approx0{,}4636$; el parámetro que le corresponde es $\varphi_0\approx0{,}6155$. Hay que reemplazar la recta en el cambio de variables, como arriba.

**Paso 4: integrar.**

$$
\text{área}(D)=\int_0^{\varphi_0}\!\int_0^1 2\sqrt2\,r\,dr\,d\varphi=2\sqrt2\cdot\frac12\cdot\varphi_0=\sqrt2\,\arctan\frac{\sqrt2}{2}
$$

**Respuesta:** $\text{área}(D)=\sqrt2\,\arctan\dfrac{\sqrt2}{2}\approx0{,}870$.

**Chequeo (verificado con sympy):** en cartesianas, con flecha horizontal, $\int_0^{\sqrt{2/3}}\big(\sqrt{4-2y^2}-2y\big)dy=\sqrt2\operatorname{arcsen}\frac{\sqrt3}{3}\approx0{,}870$. Es el mismo número. Y tiene sentido: la elipse entera mide $\pi ab=2\sqrt2\,\pi\approx8{,}89$ y $D$ es un sector fino.

</details>

</details>

<details>
<summary>⚪ <strong>3.D (del 2º parcial 2023-07-28 T1, la misma familia reciclada)</strong> — Enunciar el teorema de cambio de variables. Con (x, y) = (u + 3v, 2u + 2v), calcular área(D*) sabiendo que área(D) = 6.</summary>

<details>
<summary><strong>Resolución</strong></summary>

$$
J=\begin{vmatrix}1&3\\2&2\end{vmatrix}=2-6=-4\qquad\Rightarrow\qquad\lvert J\rvert=4
$$

área$(D)=\lvert J\rvert\cdot$área$(D^*)$ ⇒ $6=4\cdot$área$(D^*)$.

**Respuesta:** área$(D^*)=\dfrac32$.

</details>

</details>

> **La fórmula del área por Green** ($A=\frac12\oint x\,dy-y\,dx$; `2024-12-03 T2a`, `2026-02-10 T2a`, `2026-03-03 T1a`) es otra forma de calcular un área plana, pero es un teórico de circulación: está en la guía 02.

## 4. Volumen y masa de un cuerpo, calculando: cilíndricas y esféricas

Es la familia que te tomaron el `2026-09-29`. El cuerpo viene dado por desigualdades entre un paraboloide, un cono, una esfera, un cilindro y planos.

### 4.1 La idea: piso, techo y sombra

Casi todos los cuerpos de final son de la forma

$$
\text{piso}(x,y)\ \le\ z\ \le\ \text{techo}(x,y)\qquad\text{para }(x,y)\in D
$$

donde $D$ es la **sombra** del cuerpo sobre el plano $xy$ (su proyección). La integral triple se arma así: afuera se recorre $D$, y para cada punto de $D$ se integra $z$ desde el piso hasta el techo.

$$
\iiint_V f\,dV=\iint_D\left(\int_{\text{piso}}^{\text{techo}}f\,dz\right)dA
$$

El borde de $D$ sale de **igualar el piso con el techo**: es donde las dos superficies se cortan y el cuerpo "se cierra". Esa cuenta es el corazón del ejercicio (y es exactamente lo que está mal en los V/F de §6).

**El corte $r$–$z$ (agregado mío, ahorra el dibujo 3D).** Si todas las superficies dependen de $x^2+y^2$, el cuerpo es de revolución alrededor del eje $z$. Entonces alcanza con dibujar en un papel el eje horizontal $r=\sqrt{x^2+y^2}$ y el eje vertical $z$: cada superficie es una curva, el cuerpo es la zona entre dos curvas, y el punto donde se cruzan da el radio de $D$.

### 4.2 Las superficies que aparecen y cómo quedan en cilíndricas

| Ecuación | Qué es | Con $r=\sqrt{x^2+y^2}$ |
|---|---|---|
| $z=x^2+y^2$ | paraboloide que abre hacia arriba, vértice en el origen | $z=r^2$ |
| $z=c-x^2-y^2$ | paraboloide que abre hacia abajo, vértice en $(0,0,c)$ | $z=c-r^2$ |
| $z=\sqrt{x^2+y^2}$ | cono con vértice en el origen, a 45° | $z=r$ |
| $z=c-\sqrt{x^2+y^2}$ | cono invertido, vértice en $(0,0,c)$ | $z=c-r$ |
| $x^2+y^2+z^2=R^2$ | esfera de radio $R$; la mitad de arriba es $z=\sqrt{R^2-x^2-y^2}$ | $z=\sqrt{R^2-r^2}$ |
| $x^2+y^2=R^2$ | cilindro: una **pared** vertical, no es piso ni techo | $r=R$ |
| $z=c$ | plano horizontal (tapa) | $z=c$ |
| $z=c-ax-by$ | plano inclinado | no simplifica: se trabaja con techo − piso (4.B) |

Cómo saber cuál es el piso: la desigualdad lo dice. $x^2+y^2\le z$ significa "$z$ por encima del paraboloide": el paraboloide es el piso. $z\le6-\sqrt{x^2+y^2}$: el cono es el techo.

### 4.3 Coordenadas cilíndricas y la receta

Son las polares del plano $xy$ más la altura $z$ sin tocar:

$$
x=r\cos\varphi,\qquad y=r\operatorname{sen}\varphi,\qquad z=z,\qquad \lvert J\rvert=r,\qquad dV=r\,dz\,dr\,d\varphi
$$

(El jacobiano es el mismo de polares: la fila y la columna de $z$ aportan un 1.)

**Receta (es la que sigue cada resolución de `resueltos/`):**

1. **Reconocé las superficies** y escribilas con $r$: quién es piso, quién es techo, si hay pared.
2. **Intersección:** igualá piso y techo y despejá $r$. Descartá las raíces negativas. Comprobá con un valor (por ejemplo $r=0$) que adentro el piso queda debajo del techo.
3. **Sombra $D$:** el disco hasta ese radio. Si el enunciado trae además un cilindro ($x^2+y^2\le4$), manda el radio **más chico**. Los recortes ("$x\ge0$, $y\ge0$", "$y\ge x$", "primer octante") acotan el ángulo $\varphi$ (tabla de §2.2).
4. **Densidad** (§4.5), si piden masa.
5. **Escribí la integral** con sus seis límites, la densidad y el jacobiano $r$:

$$
m=\int_{\varphi_1}^{\varphi_2}\!\int_{0}^{r_0}\!\int_{\text{piso}(r)}^{\text{techo}(r)}\delta\cdot r\,dz\,dr\,d\varphi
$$

6. **Integrá de adentro hacia afuera:** primero $z$ (si $\delta$ no depende de $z$ queda $\delta\cdot r\cdot(\text{techo}-\text{piso})$), después $r$ (un polinomio), después $\varphi$ (casi siempre multiplica por el ángulo total).

**Chequeo:** el resultado tiene que ser positivo y menor que el volumen del cilindro que contiene al cuerpo ($\pi R^2h$, o la fracción que corresponda).

### 4.4 Coordenadas esféricas: solo cuando hay una esfera

$$
x=\rho\operatorname{sen}\theta\cos\varphi,\qquad y=\rho\operatorname{sen}\theta\operatorname{sen}\varphi,\qquad z=\rho\cos\theta,\qquad\lvert J\rvert=\rho^2\operatorname{sen}\theta
$$

$\rho\ge0$ es la distancia al origen, $\theta\in[0,\pi]$ el ángulo que se abre **desde el eje $z^+$**, y $\varphi\in[0,2\pi)$ el mismo ángulo del plano $xy$ que en cilíndricas. Se cumple $x^2+y^2+z^2=\rho^2$ y $r=\rho\operatorname{sen}\theta$.

| En el enunciado | En esféricas |
|---|---|
| $x^2+y^2+z^2\le R^2$ (adentro de la esfera) | $0\le\rho\le R$ |
| $z\ge\sqrt{x^2+y^2}$ (adentro del cono, arriba) | $0\le\theta\le\frac{\pi}{4}$ |
| $z\ge0$ (semiesfera de arriba) | $0\le\theta\le\frac{\pi}{2}$ |
| $x\ge0,\ y\ge0$ | $0\le\varphi\le\frac{\pi}{2}$ |
| $x\ge0$ solamente | $-\frac{\pi}{2}\le\varphi\le\frac{\pi}{2}$ |

**Cuándo sí:** esfera sola (o un pedazo: semiesfera, octante) y **cono ∩ esfera**, donde los seis límites son números. **Cuándo no:** si aparece un cilindro, un paraboloide o un plano que no pasa por el origen; ahí los límites en esféricas se complican y conviene cilíndricas.

**Aviso de notación:** el apunte `04` del 2º parcial mide $\theta$ desde el plano $xy$ (como una latitud) y entonces le queda $z=\rho\operatorname{sen}\theta$ y $\lvert J\rvert=\rho^2\cos\theta$. Es el mismo sistema con el ángulo medido desde otro lado. Acá uso el del machete (desde el eje $z$). Elegí uno y no los mezcles.

<details>
<summary>⚪ <strong>De dónde sale ρ² sen θ</strong> (deducción del jacobiano de esféricas; nunca la pidieron en un final)</summary>

Derivando $x$, $y$, $z$ respecto de $\rho$, $\theta$, $\varphi$ (en ese orden de columnas):

$$
J=\begin{vmatrix}\operatorname{sen}\theta\cos\varphi&\rho\cos\theta\cos\varphi&-\rho\operatorname{sen}\theta\operatorname{sen}\varphi\\ \operatorname{sen}\theta\operatorname{sen}\varphi&\rho\cos\theta\operatorname{sen}\varphi&\rho\operatorname{sen}\theta\cos\varphi\\ \cos\theta&-\rho\operatorname{sen}\theta&0\end{vmatrix}
$$

Desarrollo por la tercera fila (tiene un cero):

$$
J=\cos\theta\cdot\big(\rho^2\operatorname{sen}\theta\cos\theta\big)+\rho\operatorname{sen}\theta\cdot\big(\rho\operatorname{sen}^2\theta\big)=\rho^2\operatorname{sen}\theta\,(\cos^2\theta+\operatorname{sen}^2\theta)=\rho^2\operatorname{sen}\theta
$$

En cada menor $2\times2$ aparece un $\cos^2\varphi+\operatorname{sen}^2\varphi=1$. Como $\theta\in[0,\pi]$, $\operatorname{sen}\theta\ge0$ y el módulo no cambia nada.

</details>

### 4.5 La densidad

| El enunciado dice | $\delta(x,y,z)$ | En cilíndricas |
|---|---|---|
| "densidad constante" | $k$ | $k$ |
| "proporcional a la distancia al **eje $z$**" | $k\sqrt{x^2+y^2}$ | $k\,r$ |
| "proporcional a la distancia al **plano $xy$**" | $k\lvert z\rvert$ | $k\,z$ si el cuerpo está en $z\ge0$ |
| "proporcional a la distancia al **plano $yz$**" | $k\lvert x\rvert$ | $k\,r\cos\varphi$ si $x\ge0$ |
| "proporcional a la distancia al **origen**" | $k\sqrt{x^2+y^2+z^2}$ | $k\rho$ en esféricas |

La distancia a un plano coordenado es el módulo de la coordenada **que falta** en el nombre del plano. La constante $k$ no se conoce: queda en el resultado.

### 4.6 Qué dejar escrito en la hoja

Mirando las resoluciones de `resueltos/` (todas siguen el mismo orden):

- Un **dibujo**: el corte o un croquis 3D, y al lado la **proyección** $D$ con sus medidas.
- La **cuenta de la intersección**, con el descarte de la raíz que no sirve.
- La **densidad** escrita como fórmula ("$\delta=k\lvert z\rvert$").
- El **cambio de coordenadas** con sus fórmulas y la palabra "jacobiano" señalando la $r$.
- La **integral con todos los límites**, recuadrada, antes de calcular. Si después te equivocás en una cuenta, el planteo ya está.
- El **resultado** con la $k$, recuadrado.

**Errores que cuestan el ítem:** olvidar el jacobiano $r$; poner como radio el de la esfera o el del vértice en lugar del de la **intersección**; dar vuelta piso y techo; ignorar el recorte "$x\ge0$, $y\ge0$" (el resultado sale 4 veces más grande); olvidar la densidad cuando piden masa.

### Ejemplo guiado 3: el que te tomaron (`2026-09-29 P2`)

> Calcular la masa del cuerpo $V:\ x^2+y^2\le z\le6-\sqrt{x^2+y^2}$, $x\ge0$, $y\ge0$, con densidad constante $\delta(x,y,z)=k$, $k>0$.

**Paso 1: las superficies.** Con $r=\sqrt{x^2+y^2}$: el piso es el paraboloide $z=r^2$ y el techo es el cono invertido $z=6-r$, con vértice en $(0,0,6)$.

![Corte r–z del cuerpo del 2026-09-29 P2 y su proyección sobre el plano xy](../img/06-fig2-masa-2026-09-29.png)

**Paso 2: la intersección.**

$$
r^2=6-r\ \Rightarrow\ r^2+r-6=0\ \Rightarrow\ (r+3)(r-2)=0\ \Rightarrow\ r=2\quad(\text{descarto }r=-3)
$$

Se cortan en la circunferencia de radio 2, a altura $z=4$. Chequeo en $r=0$: piso $0$, techo $6$ ✓.

**Paso 3: la sombra.** $x^2+y^2\le4$ con $x\ge0$, $y\ge0$: un **cuarto de disco**. $0\le r\le2$, $0\le\varphi\le\frac{\pi}{2}$.

**Paso 4: la densidad.** $\delta=k$.

**Paso 5: la integral.**

$$
m=\iiint_V k\,dV=\int_0^{\pi/2}\!\int_0^2\!\int_{r^2}^{6-r}k\cdot r\,dz\,dr\,d\varphi
$$

**Paso 6: integrar.** En $z$:

$$
\int_{r^2}^{6-r}k\,r\,dz=k\,r\,(6-r-r^2)=k\,(6r-r^2-r^3)
$$

En $r$:

$$
\int_0^2(6r-r^2-r^3)\,dr=\Big[3r^2-\frac{r^3}{3}-\frac{r^4}{4}\Big]_0^2=12-\frac83-4=\frac{16}{3}
$$

En $\varphi$: multiplica por $\frac{\pi}{2}$.

**Respuesta:**

$$
m=k\cdot\frac{16}{3}\cdot\frac{\pi}{2}=\frac{8\pi}{3}\,k
$$

**Chequeo:** el cuerpo entra en un cuarto de cilindro de radio 2 y altura 6, de volumen $\frac14\pi\cdot4\cdot6=6\pi\approx18{,}8$; nuestro volumen es $\frac{8\pi}{3}\approx8{,}4$ ✓. Si te hubieras olvidado el recorte al primer cuadrante te daba $\frac{32\pi}{3}k$, cuatro veces más.

### Ejemplo guiado 4: densidad variable (`2025-12-16 P1`)

> Calcular la masa de $W:\ z\le4+x^2+y^2$, $2x^2+2y^2\le z$, si la densidad en cada punto es proporcional a la distancia al eje $z$.

![Cortes r–z de tres cuerpos de final](../img/06-fig3-cortes-cuerpos.png)

**Paso 1.** Piso: $z=2r^2$ (paraboloide "angosto"). Techo: $z=4+r^2$ (paraboloide que arranca en $z=4$). Los dos abren hacia arriba; el de abajo crece más rápido y lo alcanza (panel izquierdo).

**Paso 2.** $2r^2=4+r^2$ ⇒ $r^2=4$ ⇒ $r=2$, a altura $z=8$. En $r=0$: piso $0$, techo $4$ ✓.

**Paso 3.** No hay recortes: disco completo, $0\le r\le2$, $0\le\varphi\le2\pi$.

**Paso 4.** Distancia al eje $z$ = $\sqrt{x^2+y^2}=r$, así que $\delta=k\,r$.

**Paso 5.**

$$
m=\int_0^{2\pi}\!\int_0^2\!\int_{2r^2}^{4+r^2}k\,r\cdot r\,dz\,dr\,d\varphi
$$

**Paso 6.** En $z$: $k\,r^2\,(4+r^2-2r^2)=k\,(4r^2-r^4)$. En $r$:

$$
\int_0^2(4r^2-r^4)\,dr=\Big[\frac{4r^3}{3}-\frac{r^5}{5}\Big]_0^2=\frac{32}{3}-\frac{32}{5}=\frac{64}{15}
$$

**Respuesta:** $m=2\pi k\cdot\dfrac{64}{15}=\dfrac{128\pi}{15}\,k$.

Fijate que la densidad $r$ y el jacobiano $r$ son dos factores distintos: en el integrando queda $r^2$.

### Ejemplo guiado 5: cono ∩ esfera, el cuerpo del `2026-12-01 P3`

El P3 del último final pedía el flujo saliente de $f=(e^{yz},\ x\operatorname{sen}(z^4),\ 3z)$ por la frontera de $V:\ x^2+y^2+z^2\le2$, $\sqrt{x^2+y^2}\le z$, $x\ge0$, $y\ge0$. Por Gauss, como $\operatorname{div}f=3$, el flujo es $3\cdot\text{vol}(V)$ (el desarrollo del flujo está en la guía 01). Lo que queda es **el volumen de $V$**, que es de esta guía.

**Paso 1.** Piso: el cono $z=r$. Techo: la esfera de radio $\sqrt2$, $z=\sqrt{2-r^2}$ (panel derecho de la figura de arriba). Hay una esfera y un cono: **esféricas**.

**Paso 2: los límites en esféricas.** Adentro de la esfera: $0\le\rho\le\sqrt2$. Arriba del cono: $0\le\theta\le\frac{\pi}{4}$. $x\ge0$, $y\ge0$: $0\le\varphi\le\frac{\pi}{2}$. Los seis son números.

**Paso 3.**

$$
\text{vol}(V)=\int_0^{\pi/2}\!\int_0^{\pi/4}\!\int_0^{\sqrt2}\rho^2\operatorname{sen}\theta\,d\rho\,d\theta\,d\varphi
$$

**Paso 4.** Las tres integrales se separan:

$$
\int_0^{\sqrt2}\rho^2\,d\rho=\frac{2\sqrt2}{3},\qquad\int_0^{\pi/4}\operatorname{sen}\theta\,d\theta=1-\frac{\sqrt2}{2},\qquad\int_0^{\pi/2}d\varphi=\frac{\pi}{2}
$$

$$
\text{vol}(V)=\frac{\pi}{2}\cdot\frac{2\sqrt2}{3}\Big(1-\frac{\sqrt2}{2}\Big)=\frac{\pi}{2}\cdot\frac{2\sqrt2-2}{3}=\frac{\pi(\sqrt2-1)}{3}\approx0{,}434
$$

**El mismo cuerpo en cilíndricas** (para ver la diferencia). Intersección: $r=\sqrt{2-r^2}$ ⇒ $2r^2=2$ ⇒ $r=1$, a altura $z=1$.

$$
\text{vol}(V)=\int_0^{\pi/2}\!\int_0^{1}\!\int_{r}^{\sqrt{2-r^2}}r\,dz\,dr\,d\varphi=\frac{\pi}{2}\Big[-\frac{(2-r^2)^{3/2}}{3}-\frac{r^3}{3}\Big]_0^1=\frac{\pi}{2}\cdot\frac{2\sqrt2-2}{3}=\frac{\pi(\sqrt2-1)}{3}\ \checkmark
$$

Da lo mismo, pero hay que acordarse de que $r$ llega hasta **1** y no hasta $\sqrt2$. En esféricas ese error no se puede cometer. (El flujo pedido es entonces $3\cdot\frac{\pi(\sqrt2-1)}{3}=\pi(\sqrt2-1)$.)

**Regla para el cono $z=\sqrt{x^2+y^2}$ con una esfera de radio $R$:** se cortan en $r=z=\dfrac{R}{\sqrt2}$.

### Tu turno 4

<details>
<summary>🔴 <strong>4.A (2025-02-11 P4)</strong> — Exprese la masa del cuerpo definido por z ≥ √(x² + y²), x² + y² ≤ 4, z ≤ 4, si la densidad en cada punto es proporcional a la distancia del punto al plano xy.</summary>

**Enunciado en limpio:** $z\ge\sqrt{x^2+y^2}$, $x^2+y^2\le4$, $z\le4$; $\delta$ proporcional a la distancia al plano $xy$. (El verbo del examen es "Exprese": el ítem es la integral. Calculala igual para practicar.)

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** Piso: el cono $z=r$. Techo: el plano $z=4$. Pared: el cilindro $r=2$ (panel central de la figura de §4).

**Paso 2: ¿hasta dónde llega $r$?** El cono alcanza al plano en $r=4$, pero el cilindro corta antes: manda el radio más chico, $0\le r\le2$. No hay recortes de ángulo: $0\le\varphi\le2\pi$.

**Paso 3.** Distancia al plano $xy$ = $\lvert z\rvert$; el cuerpo está en $z\ge0$, entonces $\delta=k\,z$.

**Paso 4: la integral (esto es lo que se pide).**

$$
m=\int_0^{2\pi}\!\int_0^2\!\int_r^4 k\,z\cdot r\,dz\,dr\,d\varphi
$$

**Paso 5 (no pedido).** En $z$: $k\,r\Big[\dfrac{z^2}{2}\Big]_r^4=k\,r\cdot\dfrac{16-r^2}{2}=k\Big(8r-\dfrac{r^3}{2}\Big)$. En $r$: $\Big[4r^2-\dfrac{r^4}{8}\Big]_0^2=16-2=14$. En $\varphi$: $2\pi$.

**Respuesta:** la integral del Paso 4; su valor es $m=28\pi k$. Coincide con el resultado de `resueltos/2025-02-11_resuelto.pdf` (que tiene un error en las cuentas intermedias pero recuadra $28\pi k$).

**Por qué no esféricas:** hay un cilindro y un plano que no pasa por el origen; los límites de $\rho$ quedarían partidos.

</details>

</details>

<details>
<summary>🟠 <strong>4.B (2025-07-15 P3)</strong> — Calcular el volumen del cuerpo H: (x − 1)² + y² ≤ z ≤ 5 − 2x.</summary>

**Enunciado en limpio:** $H:\ (x-1)^2+y^2\le z\le5-2x$.

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** Piso: $z=(x-1)^2+y^2$, un paraboloide con vértice en $(1,0,0)$. Techo: el plano inclinado $z=5-2x$. No es de revolución alrededor del eje $z$, así que no sirve el corte $r$–$z$: se trabaja con techo − piso.

**Paso 2: la intersección.**

$$
(x-1)^2+y^2=5-2x\ \Rightarrow\ x^2-2x+1+y^2=5-2x\ \Rightarrow\ x^2+y^2=4
$$

El $-2x$ se cancela: la sombra $D$ es el disco de radio 2 **centrado en el origen**.

**Paso 3: techo − piso.**

$$
(5-2x)-\big(x^2-2x+1+y^2\big)=4-x^2-y^2=4-r^2
$$

En el centro del disco vale $4>0$ ✓ (el plano está arriba).

**Paso 4.**

$$
V=\iint_D(4-x^2-y^2)\,dA=\int_0^{2\pi}\!\int_0^2(4-r^2)\,r\,dr\,d\varphi=2\pi\Big[2r^2-\frac{r^4}{4}\Big]_0^2=2\pi(8-4)
$$

**Respuesta:** $V=8\pi$. (Coincide con `machete.md §9`.)

**Moraleja:** restá techo − piso **antes** de elegir coordenadas. Lo que parecía un paraboloide corrido termina siendo un disco centrado.

</details>

</details>

<details>
<summary>⚪ <strong>4.C (los cuerpos que hay adentro de dos flujos de 2026)</strong> — a) 2026-07-14 P2: volumen de la parte de V: x² + y² ≤ z ≤ 5 contenida en el primer octante. b) 2026-05-19 P3: calcular la integral triple de 2z sobre V: x² + y² + z² ≤ 9, x ≥ 0, z ≥ 0.</summary>

En los dos finales el ítem era un flujo saliente por Gauss (guía 01). Acá va solo la integral triple que queda después de calcular la divergencia.

<details>
<summary><strong>Resolución</strong></summary>

**a)** Piso $z=r^2$, techo $z=5$; se cortan en $r=\sqrt5$. Primer octante: $0\le\varphi\le\frac{\pi}{2}$.

$$
\text{vol}=\int_0^{\pi/2}\!\int_0^{\sqrt5}(5-r^2)\,r\,dr\,d\varphi=\frac{\pi}{2}\Big[\frac{5r^2}{2}-\frac{r^4}{4}\Big]_0^{\sqrt5}=\frac{\pi}{2}\cdot\frac{25}{4}=\frac{25\pi}{8}
$$

(En ese final $\operatorname{div}f=2$, así que el flujo era $2\cdot\frac{25\pi}{8}=\frac{25\pi}{4}$.)

**b)** Un cuarto de esfera de radio 3: esféricas con $0\le\rho\le3$, $0\le\theta\le\frac{\pi}{2}$ ($z\ge0$) y $-\frac{\pi}{2}\le\varphi\le\frac{\pi}{2}$ ($x\ge0$). El integrando es $2z=2\rho\cos\theta$:

$$
\int_{-\pi/2}^{\pi/2}\!\int_0^{\pi/2}\!\int_0^3 2\rho\cos\theta\cdot\rho^2\operatorname{sen}\theta\,d\rho\,d\theta\,d\varphi=\pi\cdot\Big[\frac{\operatorname{sen}^2\theta}{2}\Big]_0^{\pi/2}\cdot\Big[\frac{\rho^4}{2}\Big]_0^3=\pi\cdot\frac12\cdot\frac{81}{2}=\frac{81\pi}{4}
$$

</details>

</details>

## 5. Plantear sin calcular y "dos integrales distintas"

Es la familia más frecuente del tema (6 veces) y la más barata: **no hay cuentas**. Los cuerpos están hechos con planos y cilindros parabólicos ($z=4-x^2$, $z=9-x^2$) en el primer octante, y se plantean en **cartesianas**.

### 5.1 La idea

El ítem entero es escribir bien seis límites. Un cuerpo de este tipo es una lista de desigualdades; plantear es ordenar esa lista en tres pisos: una variable entre dos superficies (adentro), y las otras dos recorriendo la sombra (afuera).

### 5.2 Receta para plantear

1. **Listá todas las desigualdades, también las escondidas.** "Primer octante" son tres: $x\ge0$, $y\ge0$, $z\ge0$. Y un techo con un piso esconden otra: si $0\le z\le4-x^2$, entonces hace falta $4-x^2\ge0$, o sea $-2\le x\le2$. Esa es la que da el borde de la sombra.
2. **Elegí la variable de adentro:** la que queda encerrada entre **una sola** fórmula de piso y **una sola** de techo en todo el cuerpo.
3. **Proyectá:** la sombra sobre el plano de las otras dos variables es una región plana. Dibujala y escribí sus límites con la regla de la flecha (§2.1).
4. **Escribí la integral:** la densidad en el integrando (o un 1 si es volumen), el jacobiano si usás cilíndricas, y los diferenciales en orden (el primero es el de adentro).
5. **Chequeo de forma:** números afuera; los límites del medio dependen solo de la variable de afuera; los de adentro, de las otras dos.

### 5.3 "Dos integrales distintas"

Es el **mismo** cuerpo mirado desde dos lados: cambiás la variable de adentro, es decir, **proyectás sobre otro plano coordenado**. El `2024-12-17 P4` lo pide con esas palabras ("proyectando sobre planos coordenados distintos").

- Proyección sobre $xy$ → adentro $dz$.
- Proyección sobre $xz$ → adentro $dy$.
- Proyección sobre $yz$ → adentro $dx$.

Elegí los dos planos donde la sombra **no haya que partirla**. Truco: si una variable aparece en una sola desigualdad con forma "$0\le y\le\text{algo}$", esa variable es buena candidata para ir adentro.

### 5.4 Qué dejar escrito

- La(s) integral(es) **recuadradas, con los seis límites** y el integrando. Si falta un límite, el ítem no está.
- El dibujo de la proyección que usaste (la respuesta oficial de cátedra del `2024-07-23` es exactamente eso: la integral y un croquis).
- Una línea que diga sobre qué plano proyectás y cuál es la densidad.
- **Nada de cuentas**: si el enunciado dice "sin calcular" o "no es necesario resolver", calcular no suma y te come tiempo.

**Errores que cuestan el ítem:** olvidar una desigualdad escondida (el $z\ge0$ del octante); dejar una variable en un límite de afuera; en "dos integrales distintas", entregar la misma proyección con los dos diferenciales de afuera permutados (es otra integral iterada, pero no es lo que pide la consigna); olvidar la densidad.

### Ejemplo guiado 6: dos integrales distintas (`2026-03-03 P1`)

> Expresar mediante dos integrales distintas la masa del cuerpo $z\le4-x^2$, $x+y\le4$, $y\ge-2$, $z\ge0$, si la densidad es proporcional a la distancia al plano $xy$.

**Paso 1: todas las desigualdades.**

- $0\le z\le4-x^2$: el piso es el plano $z=0$ y el techo es el cilindro parabólico $z=4-x^2$ (una "bóveda" a lo largo del eje $y$).
- Escondida: $4-x^2\ge0$ ⇒ $-2\le x\le2$.
- $-2\le y\le4-x$: entre dos planos verticales.

**Paso 2: la densidad.** Distancia al plano $xy$ = $\lvert z\rvert=z$ (el cuerpo está en $z\ge0$). $\delta=k\,z$.

![Proyecciones para plantear: 2026-03-03 P1, 2024-07-23 P2 y 2025-02-18 P4](../img/06-fig4-plantear-proyecciones.png)

**Paso 3: primera integral, proyectando sobre $xy$ (adentro $dz$).** La sombra es el trapecio $-2\le x\le2$, $-2\le y\le4-x$ (panel superior izquierdo). Para cada punto, $z$ va de $0$ a $4-x^2$:

$$
m=\int_{-2}^{2}\!\int_{-2}^{4-x}\!\int_{0}^{4-x^2}k\,z\,dz\,dy\,dx
$$

**Paso 4: segunda integral, proyectando sobre $xz$ (adentro $dy$).** La sombra es la región bajo la parábola: $-2\le x\le2$, $0\le z\le4-x^2$ (panel superior derecho). Para cada punto, $y$ va de $-2$ a $4-x$:

$$
m=\int_{-2}^{2}\!\int_{0}^{4-x^2}\!\int_{-2}^{4-x}k\,z\,dy\,dz\,dx
$$

**Respuesta:** las dos integrales recuadradas. No se calcula. (Chequeo mío con sympy: las dos dan $\frac{512}{5}k$.)

**Por qué no proyecté sobre $yz$:** ahí $x$ quedaría entre $-\sqrt{4-z}$ y el menor entre $\sqrt{4-z}$ y $4-y$, y habría que partir la sombra. Se puede, pero es buscar problemas.

### Ejemplo guiado 7: la respuesta oficial de cátedra (`2024-07-23 P2`)

> Plantee la integral triple (sin calcular) que permite hallar el volumen del cuerpo definido por $z\le4-x-y$, $2x+y\ge4$ en el primer octante.

**Paso 1: desigualdades.** $x\ge0$, $y\ge0$, $0\le z\le4-x-y$, $2x+y\ge4$. Escondida: $4-x-y\ge0$ ⇒ $x+y\le4$.

**Paso 2: adentro va $z$** (está entre el plano $z=0$ y el plano $z=4-x-y$).

**Paso 3: la sombra en $xy$.** Es la región del primer cuadrante **entre las dos rectas**: por encima de $2x+y=4$ (que une $(2,0)$ con $(0,4)$) y por debajo de $x+y=4$ (que une $(4,0)$ con $(0,4)$). Un triángulo de vértices $(2,0)$, $(4,0)$ y $(0,4)$ (panel inferior izquierdo de la figura).

**Paso 4: qué orden conviene.** Con flecha **horizontal** ($y$ fijo): entra por la recta $2x+y=4$, o sea $x=\frac{4-y}{2}$, y sale por $x=4-y$, para todo $y$ entre $0$ y $4$. Una sola integral:

$$
V=\int_0^4dy\int_{\frac{4-y}{2}}^{4-y}dx\int_0^{4-x-y}dz
$$

**Esta es, textual, la respuesta de `resueltos/2024-07-23_respuestas-oficiales.pdf`** (la cátedra escribe cada diferencial pegado a su integral; es la misma integral iterada).

Con flecha **vertical** ($x$ fijo) habría que partir: para $0\le x\le2$ la flecha entra por $y=4-2x$, y para $2\le x\le4$ entra por $y=0$.

$$
V=\int_0^2\!\int_{4-2x}^{4-x}\!\int_0^{4-x-y}dz\,dy\,dx+\int_2^4\!\int_{0}^{4-x}\!\int_0^{4-x-y}dz\,dy\,dx
$$

También es correcta, pero es el doble de escritura. (Las dos dan $\frac83$, verificado.)

### Tu turno 5

<details>
<summary>🔴 <strong>5.A (2024-12-17 P4)</strong> — Expresar mediante dos integrales múltiples distintas (proyectando sobre planos coordenados distintos) el volumen del cuerpo H: z ≤ 9 − x², x + y ≤ 5, en el primer octante.</summary>

**Enunciado en limpio:** $H:\ z\le9-x^2$, $x+y\le5$, primer octante.

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1: desigualdades.** $x\ge0$, $y\ge0$, $0\le z\le9-x^2$, $y\le5-x$. Escondida: $9-x^2\ge0$ con $x\ge0$ ⇒ $0\le x\le3$. (En ese rango $5-x\ge2>0$, así que $y$ siempre tiene lugar.)

**Paso 2: proyección sobre $xy$ (adentro $dz$).** Sombra: $0\le x\le3$, $0\le y\le5-x$ (un trapecio).

$$
V=\int_0^3\!\int_0^{5-x}\!\int_0^{9-x^2}dz\,dy\,dx
$$

**Paso 3: proyección sobre $xz$ (adentro $dy$).** Sombra: bajo la parábola, $0\le x\le3$, $0\le z\le9-x^2$.

$$
V=\int_0^3\!\int_0^{9-x^2}\!\int_0^{5-x}dy\,dz\,dx
$$

**Respuesta:** las dos integrales. No se calcula. (Chequeo: las dos dan $\int_0^3(5-x)(9-x^2)\,dx=\frac{279}{4}$.)

Es el mismo esquema del Ejemplo guiado 6: un cilindro parabólico de techo, y una variable ($y$) que solo aparece en una desigualdad lineal.

</details>

</details>

<details>
<summary>🔴 <strong>5.B (2024-12-03 P1)</strong> — Plantear la masa del cuerpo H₃: z ≤ 4 − x² − y², y ≥ x, x² + y² ≥ 2, en el primer octante, si la densidad es proporcional a la distancia al eje z.</summary>

**Enunciado en limpio:** $z\le4-x^2-y^2$, $y\ge x$, $x^2+y^2\ge2$, primer octante; $\delta$ proporcional a la distancia al eje $z$.

<details>
<summary><strong>Resolución</strong></summary>

Acá hay $x^2+y^2$ por todos lados: se plantea en **cilíndricas**.

**Paso 1: desigualdades con $r$.** $0\le z\le4-r^2$ (piso $z=0$, techo el paraboloide). Escondida: $4-r^2\ge0$ ⇒ $r\le2$. Además $r^2\ge2$ ⇒ $r\ge\sqrt2$. Entonces $\sqrt2\le r\le2$: la sombra es un pedazo de **corona**.

**Paso 2: el ángulo.** Primer octante ($x\ge0$, $y\ge0$) y $y\ge x$: entre la recta a 45° y el eje $y$. $\frac{\pi}{4}\le\varphi\le\frac{\pi}{2}$.

**Paso 3: densidad.** $\delta=k\sqrt{x^2+y^2}=k\,r$.

**Paso 4: la integral.**

$$
m=\int_{\pi/4}^{\pi/2}\!\int_{\sqrt2}^{2}\!\int_{0}^{4-r^2}k\,r\cdot r\,dz\,dr\,d\varphi
$$

**Respuesta:** esa integral (con $r^2$ en el integrando: una $r$ de la densidad y otra del jacobiano). No se calcula. (Chequeo: vale $\frac{\pi k}{15}(16-7\sqrt2)\approx1{,}28\,k$.)

</details>

</details>

<details>
<summary>🟠 <strong>5.C (2025-02-18 P4)</strong> — Exprese la masa del cuerpo (con todos sus límites de integración) definido por x² + z² ≤ 4, x + z ≥ 2, y ≤ 3, en el 1º octante, si su densidad en cada punto es proporcional a la distancia desde dicho punto al plano yz. No es necesario resolver la integral.</summary>

**Enunciado en limpio:** $x^2+z^2\le4$, $x+z\ge2$, $y\le3$, primer octante; $\delta$ proporcional a la distancia al plano $yz$.

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1: mirar qué variable está "suelta".** $y$ aparece solo en $0\le y\le3$ (primer octante más $y\le3$): va **adentro**, y se proyecta sobre el plano $xz$.

**Paso 2: la sombra en $xz$.** $x^2+z^2\le4$ es el disco de radio 2 (es un cilindro acostado a lo largo del eje $y$). $x+z\ge2$ es el lado de arriba de la recta que une $(2,0)$ con $(0,2)$. Con $x\ge0$, $z\ge0$, queda la **lúnula entre la cuerda y el arco** (panel inferior derecho de la figura de §5). Flecha vertical: entra por la recta $z=2-x$ y sale por el arco $z=\sqrt{4-x^2}$, para $0\le x\le2$.

**Paso 3: densidad.** Distancia al plano $yz$ = $\lvert x\rvert=x$. $\delta=k\,x$.

**Paso 4.**

$$
m=\int_0^2\!\int_{2-x}^{\sqrt{4-x^2}}\!\int_0^3 k\,x\,dy\,dz\,dx
$$

**Respuesta:** esa integral. Coincide con la de `resueltos/2025-02-18_resuelto.pdf`. (Chequeo: vale $4k$.)

</details>

</details>

<details>
<summary>⚪ <strong>5.D (2024-05-10 P4)</strong> — Exprese, mediante una integral múltiple, el volumen del cuerpo limitado por z = 0, x = y² y el plano normal a la curva C en (3, 3, 6), sabiendo que C queda definida por la intersección de y = 3 con x + 1 = (z − 4)².</summary>

**Enunciado en limpio:** cuerpo limitado por $z=0$, $x=y^2$ y el plano normal a $C$ en $(3,3,6)$, con $C:\ y=3\ \cap\ x+1=(z-4)^2$.

⚠ **Sobre el enunciado:** el `INDICE.md` lo transcribe como "$x\le y^2$"; en el escaneo nítido (`resueltos/2024-05-10_resuelto-b.pdf`, pág. 1) se lee "$x=y^2$", que es la lectura que uso.

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1: el plano normal** (curvas en el espacio: es tema de 1er parcial). Parametrizo $C$ con $z=t$: $x=(t-4)^2-1$, $y=3$.

$$
\lambda(t)=\big((t-4)^2-1,\ 3,\ t\big),\qquad\lambda'(t)=\big(2(t-4),\ 0,\ 1\big),\qquad\lambda'(6)=(4,0,1)
$$

El punto $(3,3,6)$ corresponde a $t=6$ ✓. El plano normal tiene a $\lambda'(6)$ como vector normal:

$$
4(x-3)+0\,(y-3)+1\,(z-6)=0\quad\Rightarrow\quad z=18-4x
$$

**Paso 2: el cuerpo.** Piso $z=0$, techo $z=18-4x$. Escondida: $18-4x\ge0$ ⇒ $x\le\frac92$. La pared es el cilindro parabólico $x=y^2$. El cuerpo acotado es el de **adentro de la parábola**: $y^2\le x\le\frac92$.

**Paso 3: la integral.** Con flecha vertical en el plano $xy$ ($x$ fijo, $y$ entre $-\sqrt x$ y $\sqrt x$):

$$
V=\int_0^{9/2}\!\int_{-\sqrt x}^{\sqrt x}\!\int_0^{18-4x}dz\,dy\,dx
$$

O con flecha horizontal: $\displaystyle V=\int_{-3/\sqrt2}^{3/\sqrt2}\!\int_{y^2}^{9/2}\!\int_0^{18-4x}dz\,dx\,dy$.

**Respuesta:** cualquiera de las dos. (Chequeo: valen $\frac{324\sqrt2}{5}\approx91{,}6$.)

⚠ **Las dos resoluciones del repo no coinciden.** La de `2024-05-10_resuelto-b.pdf` (un examen corregido, con este ítem calificado "B") plantea la primera integral de arriba. La de `2024-05-10_resuelto.pdf` integra $x$ de $0$ a $y^2$, es decir la región entre el plano $x=0$ y la parábola; ese plano no figura en el enunciado y da otro número ($\frac{567\sqrt2}{10}\approx80{,}2$). Vale la primera.

</details>

</details>

## 6. V/F: "esta integral calcula el volumen de…"

Cayó tres veces como inciso de un teórico (`2024-10-09 T2b`, `2025-12-16 T1a`, `2026-07-14 T2b`). Te dan un cuerpo y una integral en cilíndricas **ya escrita**, y hay que decidir si es la correcta. **Las tres veces fue Falso**, y dos de las tres por el mismo motivo: el radio llegaba hasta el radio de la esfera en vez de llegar hasta la intersección. No lo tomes como regla (pueden poner una verdadera): revisá siempre.

### 6.1 Receta: cuatro chequeos, en este orden

Plantá vos la integral del cuerpo con la receta de §4.3 y comparala con la dada, pieza por pieza:

1. **El integrando.** Para un volumen tiene que ser exactamente el jacobiano ($r$ en cilíndricas). Para $\iiint_V x\,dV$ es $x\cdot r=r\cos\theta\cdot r=r^2\cos\theta$.
2. **Los límites de $z$.** Abajo el piso y arriba el techo **del cuerpo**. "$\sqrt{x^2+y^2}\le z$" quiere decir que $z$ **arranca** en el cono, no que termina ahí.
3. **El límite de $r$.** Llega hasta la **intersección** del piso con el techo (igualalos), o hasta el cilindro si el enunciado trae uno.
4. **El ángulo.** Vuelta completa, o el recorte que diga el enunciado ("primer octante" ⇒ $0\le\theta\le\frac{\pi}{2}$).

**Atajo (agregado mío):** si la integral dada se calcula fácil, calculala. Si da **cero o negativa**, no puede ser un volumen, y eso es una justificación contundente.

### 6.2 Qué dejar escrito

"Todas las respuestas deben ser justificadas": un "Falso" solo vale cero. Lo que hay que poner:

- el **veredicto**;
- **qué límite está mal y por qué** (la cuenta de la intersección);
- **cuál sería la integral correcta**.

El valor del volumen correcto es opcional (suma si lo ponés bien, pero el inciso es sobre los límites).

En esta sección uso las letras del enunciado: $r$ y $\theta$ (su $\theta$ es el ángulo del plano $xy$).

### Ejemplo guiado 8: cono ∩ esfera (`2026-07-14 T2b`)

> V/F: $\displaystyle\int_0^{2\pi}\!\int_0^3\!\int_r^{\sqrt{9-r^2}}r\,dz\,dr\,d\theta$ calcula el volumen de $V:\ x^2+y^2+z^2\le9$, $z\ge\sqrt{x^2+y^2}$.

![Cortes r–z de los tres V/F: en azul el cuerpo, en rosa lo que integra de más o de menos la integral dada](../img/06-fig5-vf-cortes.png)

**Chequeo 1 (integrando):** $r$, el jacobiano ✓.

**Chequeo 2 (límites de $z$):** el cuerpo está arriba del cono ($z\ge r$) y adentro de la esfera ($z\le\sqrt{9-r^2}$). La dada va de $r$ a $\sqrt{9-r^2}$ ✓.

**Chequeo 3 (límite de $r$):** el cono y la esfera se cortan donde

$$
r=\sqrt{9-r^2}\ \Rightarrow\ 2r^2=9\ \Rightarrow\ r=\frac{3}{\sqrt2}\approx2{,}12
$$

La integral dada lleva $r$ hasta $3$ ✗. Para $r$ entre $\frac{3}{\sqrt2}$ y $3$ el "techo" $\sqrt{9-r^2}$ queda **por debajo** del "piso" $r$ (zona rosa del panel izquierdo): esa parte no es del cuerpo y además resta.

**Chequeo 4 (ángulo):** vuelta completa ✓.

**Atajo:** la integral dada vale

$$
2\pi\int_0^3\big(r\sqrt{9-r^2}-r^2\big)\,dr=2\pi\Big[-\frac{(9-r^2)^{3/2}}{3}-\frac{r^3}{3}\Big]_0^3=2\pi\,(-9+9)=0
$$

Un cuerpo con volumen no puede medir cero.

**Respuesta: Falso.** La integral correcta es

$$
\text{vol}(V)=\int_0^{2\pi}\!\int_0^{3/\sqrt2}\!\int_r^{\sqrt{9-r^2}}r\,dz\,dr\,d\theta=9\pi\,(2-\sqrt2)\approx16{,}6
$$

(Mismo valor en esféricas, con las letras de §4.4: $\int_0^{2\pi}\!\int_0^{\pi/4}\!\int_0^3\rho^2\operatorname{sen}\theta\,d\rho\,d\theta\,d\varphi=2\pi\cdot\big(1-\frac{\sqrt2}{2}\big)\cdot9$. Coincide con el veredicto de `machete.md §9`.)

### Tu turno 6

<details>
<summary>🔴 <strong>6.A (2025-12-16 T1a)</strong> — V/F: el volumen de V: x² + y² + z² ≤ 12, x² + y² ≤ z es ∫ de 0 a 2π ∫ de 0 a √12 ∫ de r² a √(12 − r²) de r dz dr dθ.</summary>

**Enunciado en limpio:** $V:\ x^2+y^2+z^2\le12$, $x^2+y^2\le z$; integral propuesta $\displaystyle\int_0^{2\pi}\!\int_0^{\sqrt{12}}\!\int_{r^2}^{\sqrt{12-r^2}}r\,dz\,dr\,d\theta$.

<details>
<summary><strong>Resolución</strong></summary>

**Chequeo 1:** integrando $r$ ✓. **Chequeo 2:** piso el paraboloide $z=r^2$, techo la esfera $z=\sqrt{12-r^2}$ ✓. **Chequeo 4:** vuelta completa ✓.

**Chequeo 3 (el que falla):** intersección del paraboloide con la esfera. Reemplazo $z=r^2$ en $r^2+z^2=12$:

$$
r^2+r^4=12\ \Rightarrow\ (r^2+4)(r^2-3)=0\ \Rightarrow\ r^2=3\ \Rightarrow\ r=\sqrt3\quad(z=3)
$$

La integral dada lleva $r$ hasta $\sqrt{12}$, el radio de la esfera ✗. Para $r>\sqrt3$ el techo queda debajo del piso (panel central de la figura).

**Atajo:** la dada vale $2\pi\Big[-\dfrac{(12-r^2)^{3/2}}{3}-\dfrac{r^4}{4}\Big]_0^{\sqrt{12}}=2\pi\,(8\sqrt3-36)\approx-139$. Negativa: no es un volumen.

**Respuesta: Falso.** $r$ debe ir de $0$ a $\sqrt3$:

$$
\text{vol}(V)=\int_0^{2\pi}\!\int_0^{\sqrt3}\!\int_{r^2}^{\sqrt{12-r^2}}r\,dz\,dr\,d\theta=2\pi\Big(8\sqrt3-9-\frac94\Big)=\frac{\pi}{2}\,(32\sqrt3-45)\approx16{,}4
$$

(Coincide con el veredicto de `machete.md §9`.)

</details>

</details>

<details>
<summary>🔴 <strong>6.B (2024-10-09 T2b)</strong> — V/F: si V es el cuerpo en el primer octante definido por √(x² + y²) ≤ z, x² + y² ≤ 4 y z ≤ 4, entonces la integral triple de x sobre V puede calcularse, en coordenadas cilíndricas, mediante ∫ de 0 a π/2 [ ∫ de 0 a 2 [ ∫ de 0 a r de r² cos(θ) dz ] dr ] dθ.</summary>

**Enunciado en limpio:** $\displaystyle\iiint_V x\,dx\,dy\,dz\ \overset{?}{=}\ \int_0^{\pi/2}\!\int_0^2\!\int_0^r r^2\cos\theta\,dz\,dr\,d\theta$, con $V$: primer octante, $\sqrt{x^2+y^2}\le z$, $x^2+y^2\le4$, $z\le4$.

<details>
<summary><strong>Resolución</strong></summary>

Es el mismo cuerpo de 4.A, recortado al primer octante.

**Chequeo 1 (integrando):** $x\cdot r=r\cos\theta\cdot r=r^2\cos\theta$ ✓.

**Chequeo 2 (límites de $z$, el que falla):** el cuerpo cumple $r\le z\le4$: está **arriba** del cono y debajo del plano. La integral dada pone $0\le z\le r$, que es la región **debajo** del cono ✗ (zona rosa del panel derecho de la figura).

**Chequeo 3:** el cilindro limita $r\le2$ ✓. **Chequeo 4:** primer octante, $0\le\theta\le\frac{\pi}{2}$ ✓.

**Respuesta: Falso.** La correcta es

$$
\iiint_V x\,dV=\int_0^{\pi/2}\!\int_0^2\!\int_r^4 r^2\cos\theta\,dz\,dr\,d\theta
$$

Si querés rematar con números: la dada vale $\int_0^2 r^3\,dr=4$ y la correcta $\int_0^2 r^2(4-r)\,dr=\frac{32}{3}-4=\frac{20}{3}$ (en las dos, $\int_0^{\pi/2}\cos\theta\,d\theta=1$). No coinciden. El veredicto y el planteo coinciden con `resueltos/2024-10-09_resuelto.pdf`.

</details>

</details>

<details>
<summary>⚪ <strong>6.C (armado: T2a del simulacro 02)</strong> — V/F: ∫ de 0 a 2π ∫ de 0 a √8 ∫ de ρ² a 8 − ρ² de ρ dz dρ dθ calcula el volumen del cuerpo V: x² + y² ≤ z ≤ 8 − x² − y².</summary>

<details>
<summary><strong>Resolución</strong></summary>

Dos paraboloides: piso $z=\rho^2$, techo $z=8-\rho^2$. Se cortan donde $\rho^2=8-\rho^2$, en $\rho=2$ (altura $4$). La integral dada lleva el radio hasta $\sqrt8$ ✗ (ese es el radio donde el techo toca $z=0$).

**Respuesta: Falso.** La correcta es $\displaystyle\int_0^{2\pi}\!\int_0^{2}(8-2\rho^2)\,\rho\,d\rho\,d\theta=2\pi\Big[4\rho^2-\frac{\rho^4}{2}\Big]_0^2=16\pi$. Y la dada vale $2\pi\Big[4\rho^2-\dfrac{\rho^4}{2}\Big]_0^{\sqrt8}=2\pi(32-32)=0$.

</details>

</details>

## 7. Área de una superficie e integral de superficie de campo escalar

Siete ítems en total (`#AreaSuperficie` y `#MasaChapa`). Son los más cortos del tema: en los seis que hubo que calcular, la superficie era un **cono** o un **plano** y todo terminó en "constante por área de la sombra".

### 7.1 La idea

Una superficie inclinada mide **más** que su sombra. Si la superficie es la gráfica $z=g(x,y)$ sobre una región $D$ del plano $xy$, cada pedacito $dx\,dy$ de la sombra corresponde a un pedacito inclinado de superficie que mide

$$
d\sigma=\sqrt{1+(g'_x)^2+(g'_y)^2}\;dx\,dy
$$

Cuanto más empinada es la superficie, más grande es ese factor. Si es horizontal ($g'_x=g'_y=0$) vale 1.

**De dónde sale:** parametrizando con $x$ e $y$, $\sigma(x,y)=(x,\ y,\ g(x,y))$, los vectores tangentes son $\sigma'_x=(1,0,g'_x)$ y $\sigma'_y=(0,1,g'_y)$, y su producto vectorial es el vector normal

$$
N=\sigma'_x\times\sigma'_y=(-g'_x,\ -g'_y,\ 1),\qquad\lVert N\rVert=\sqrt{1+(g'_x)^2+(g'_y)^2}
$$

La norma del producto vectorial es el área del paralelogramo tangente. Es la definición general $A=\iint_D\lVert\sigma'_u\times\sigma'_v\rVert\,du\,dv$ del apunte `12`, aplicada a una gráfica. Las resoluciones de `resueltos/` lo escriben así, con $T(u,v)=(u,v,\sqrt{u^2+v^2})$.

**Forma equivalente** si la superficie viene como $G(x,y,z)=0$ (apuntes `12` y `13`; es la que usa la resolución del `2026-05-19`): $d\sigma=\dfrac{\lVert\nabla G\rVert}{\lvert G'_z\rvert}\,dx\,dy$.

Con eso:

$$
\text{área}(S)=\iint_D\lVert N\rVert\,dx\,dy,\qquad\iint_S h\,d\sigma=\iint_D h\big(x,y,g(x,y)\big)\,\lVert N\rVert\,dx\,dy
$$

La segunda es la **integral de superficie de un campo escalar** $h$. Si $h=\delta$ es una densidad, da la **masa de la chapa**.

**No lo confundas con el flujo** (guía 01): acá no hay campo vectorial, no hay producto escalar y **no hay que elegir orientación**. Se usa la **norma** de $N$, no $N$.

### 7.2 Receta

1. **Escribí $S$ como gráfica** $z=g(x,y)$. Para un cono dado como $z^2=x^2+y^2$ con $z\ge0$: $z=\sqrt{x^2+y^2}$.
2. **Calculá $\lVert N\rVert=\sqrt{1+(g'_x)^2+(g'_y)^2}$** y simplificá. En el cono y en el plano da una **constante**.
3. **Encontrá la sombra $D$.** Tres formas en que viene dada:
   - una condición directa en $x$, $y$ ("con $x^2+y^2\le4y$"): esa es $D$;
   - "dentro de la esfera…": reemplazá $z=g(x,y)$ en la esfera y te queda una condición en $x$, $y$;
   - cotas en $z$ ("$0\le z\le1$"): reemplazá $z=g(x,y)$.
4. **Planteá** $\iint_D\lVert N\rVert\,dx\,dy$. Si $\lVert N\rVert$ es constante, **sale de la integral** y queda constante × área$(D)$, con las áreas de memoria de §2.2. Escribí igual la integral, con el cambio de variables y el jacobiano: es la justificación.
5. **Si hay un campo escalar** ($\iint_S h\,d\sigma$ o una densidad): reemplazá $z$ por $g(x,y)$ **adentro de $h$** y recién ahí integrá sobre $D$.

### 7.3 Los $\lVert N\rVert$ que aparecieron

| Superficie | $g'_x,\ g'_y$ | $\lVert N\rVert$ | Cayó en |
|---|---|---|---|
| cono $z=\sqrt{x^2+y^2}$ | $\dfrac{x}{\sqrt{x^2+y^2}},\ \dfrac{y}{\sqrt{x^2+y^2}}$ | $\sqrt2$ | `2024-03-05`, `2025-02-18`, `2025-07-29`, `2026-05-19` |
| cono $z=c\sqrt{x^2+y^2}$ | las de arriba por $c$ | $\sqrt{1+c^2}$ | `2024-07-30` ($c=\frac12$: $\frac{\sqrt5}{2}$) |
| plano $z=ax+by+d$ | $a,\ b$ | $\sqrt{1+a^2+b^2}$ | `2025-12-02` ($z=x+y$: $\sqrt3$) |
| $z=y^3$ | $0,\ 3y^2$ | $\sqrt{1+9y^4}$ | `2024-12-10` (solo plantear) |
| paraboloide $z=x^2+y^2$ | $2x,\ 2y$ | $\sqrt{1+4r^2}$ | nunca en un final |

La cuenta del cono, que es la que más vas a escribir:

$$
\lVert N\rVert=\sqrt{1+\frac{x^2}{x^2+y^2}+\frac{y^2}{x^2+y^2}}=\sqrt{1+\frac{x^2+y^2}{x^2+y^2}}=\sqrt2
$$

### 7.4 El atajo del centro

Si en una integral sobre un **disco o una elipse** el integrando es $x$ o $y$, vale

$$
\iint_D y\,dA=\bar y\cdot\text{área}(D)
$$

donde $(\bar x,\bar y)$ es el centro de la figura. Para el disco de centro $(0,2)$ y radio 2: $\iint_D y\,dA=2\cdot4\pi=8\pi$. Usalo para **verificar**; en la hoja mostrá la integral en polares corridas (Ejemplo guiado 9), que es corta y no deja dudas.

### 7.5 Qué dejar escrito

La hoja corregida del `2025-07-29` (P3 con "B") tiene exactamente esto, y nada más: la elipse llevada a forma canónica; "Parametrizo $S$" con $T(u,v)$; las dos derivadas, el producto vectorial y la norma $=\sqrt2$ con la cuenta; el dibujo de $D$ con sus semiejes; el cambio a coordenadas elípticas con el jacobiano; la integral y el resultado recuadrado.

**Errores que cuestan el ítem:** entregar el área de la sombra sin multiplicar por $\lVert N\rVert$; usar $\sqrt2$ para un cono que no es $z=\sqrt{x^2+y^2}$ (⚠ pasa en una resolución del repo, ver 7.D); no reemplazar $z$ por $g(x,y)$ en la densidad; olvidar el jacobiano del cambio a polares; no completar cuadrados y tomar $x^2+y^2\le4y$ como un disco centrado en el origen.

### Ejemplo guiado 9: integral de superficie de un campo escalar (`2026-05-19 P2`)

> Calcule la integral $\iint_S y\,d\sigma$ donde $S$ es la porción de la superficie $z=\sqrt{x^2+y^2}$ que verifica la condición $x^2+(y-2)^2\le4$.

**Paso 1: la superficie.** Ya es una gráfica: el cono $z=g(x,y)=\sqrt{x^2+y^2}$.

**Paso 2: la norma.** $g'_x=\dfrac{x}{\sqrt{x^2+y^2}}$, $g'_y=\dfrac{y}{\sqrt{x^2+y^2}}$, y por la cuenta de §7.3, $\lVert N\rVert=\sqrt2$.

**Paso 3: la sombra.** La condición ya viene en $x$, $y$: $D$ es el disco de centro $(0,2)$ y radio 2 (panel superior izquierdo de la figura).

![Proyecciones D de los ítems de área de superficie y masa de chapa](../img/06-fig6-superficies-proyecciones.png)

**Paso 4: bajar la integral a $D$.** El campo escalar es $h=y$ (no tiene $z$, no hay nada que reemplazar):

$$
\iint_S y\,d\sigma=\iint_D y\,\sqrt2\,dx\,dy
$$

**Paso 5: polares corridas** al centro del disco. $x=r\cos\varphi$, $y=2+r\operatorname{sen}\varphi$, $\lvert J\rvert=r$, con $0\le r\le2$, $0\le\varphi\le2\pi$:

$$
\sqrt2\int_0^{2\pi}\!\int_0^2(2+r\operatorname{sen}\varphi)\,r\,dr\,d\varphi=\sqrt2\int_0^{2\pi}\Big(4+\frac83\operatorname{sen}\varphi\Big)d\varphi=\sqrt2\,(8\pi+0)
$$

El término con $\operatorname{sen}\varphi$ integra cero en una vuelta completa.

**Respuesta:** $\displaystyle\iint_S y\,d\sigma=8\sqrt2\,\pi$. Coincide con `resueltos/2026-05-19_resuelto-sylvina.pdf` y con `machete.md §9`.

**Verificación con el atajo:** $\sqrt2\cdot\bar y\cdot\text{área}(D)=\sqrt2\cdot2\cdot4\pi=8\sqrt2\,\pi$ ✓.

### Ejemplo guiado 10: área de un plano (`2025-12-02 P1`)

> Calcular el área de la superficie $z=x+y$ limitada lateralmente por $x^2+\dfrac{y^2}{4}=1$, en el primer octante.

**Paso 1.** $g(x,y)=x+y$, un plano.

**Paso 2.** $g'_x=1$, $g'_y=1$ ⇒ $\lVert N\rVert=\sqrt{1+1+1}=\sqrt3$.

**Paso 3.** "Limitada lateralmente por" el cilindro elíptico $x^2+\frac{y^2}{4}=1$: la sombra es el interior de la elipse de semiejes $a=1$, $b=2$. Primer octante: $x\ge0$, $y\ge0$ (y entonces $z=x+y\ge0$ solo). $D$ es un **cuarto de elipse** (panel inferior izquierdo de la figura).

**Paso 4.** Con polares elípticas $x=r\cos\varphi$, $y=2r\operatorname{sen}\varphi$, $\lvert J\rvert=2r$:

$$
\text{área}(S)=\iint_D\sqrt3\,dx\,dy=\sqrt3\int_0^{\pi/2}\!\int_0^1 2r\,dr\,d\varphi=\sqrt3\cdot\frac{\pi}{2}
$$

**Respuesta:** $\text{área}(S)=\dfrac{\sqrt3\,\pi}{2}$. (Es $\sqrt3$ por el área del cuarto de elipse, $\frac14\pi ab=\frac{\pi}{2}$. Coincide con `machete.md §9`.)

### Tu turno 7

<details>
<summary>🔴 <strong>7.A (2025-07-29 P3)</strong> — Calcule el área del trozo de superficie de ecuación z = √(x² + y²) con x² + 4y² ≤ 4.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** Cono $z=\sqrt{x^2+y^2}$.

**Paso 2.** $\lVert N\rVert=\sqrt2$ (hay que mostrar la cuenta de §7.3).

**Paso 3.** $x^2+4y^2\le4$ ⇔ $\dfrac{x^2}{4}+y^2\le1$: elipse de semiejes $a=2$, $b=1$ (panel superior central de la figura de §7).

**Paso 4.** Polares elípticas $x=2r\cos\varphi$, $y=r\operatorname{sen}\varphi$, $\lvert J\rvert=2r$, $0\le r\le1$, $0\le\varphi\le2\pi$:

$$
\text{área}(S)=\iint_D\sqrt2\,dx\,dy=\sqrt2\int_0^{2\pi}\!\int_0^1 2r\,dr\,d\varphi=\sqrt2\cdot2\pi
$$

**Respuesta:** $2\sqrt2\,\pi$ ($\sqrt2$ por el área de la elipse, $\pi ab=2\pi$). Coincide con la hoja corregida `resueltos/2025-07-29_resuelto.pdf` (este ítem tiene "B") y con `machete.md §9`.

</details>

</details>

<details>
<summary>🟠 <strong>7.B (2024-03-05 P1)</strong> — Calcule el área del trozo de superficie de ecuación z = √(x² + y²) con x² + y² ≤ 4y.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** Completo cuadrados: $x^2+y^2\le4y$ ⇔ $x^2+(y-2)^2\le4$. Es **el mismo cono y el mismo disco** del Ejemplo guiado 9 (`2026-05-19 P2`); allá se integraba $y$, acá se integra $1$.

**Paso 2.** $\lVert N\rVert=\sqrt2$.

**Paso 3.** Con polares corridas $x=r\cos\varphi$, $y=2+r\operatorname{sen}\varphi$:

$$
\text{área}(S)=\sqrt2\int_0^{2\pi}\!\int_0^2 r\,dr\,d\varphi=\sqrt2\cdot4\pi
$$

**Respuesta:** $4\sqrt2\,\pi$. Coincide con `resueltos/2024-03-05_resuelto.pdf`.

(Con polares centradas en el origen también sale: $0\le r\le4\operatorname{sen}\varphi$, $0\le\varphi\le\pi$, y $\sqrt2\int_0^\pi8\operatorname{sen}^2\varphi\,d\varphi=4\sqrt2\,\pi$. Es más largo.)

</details>

</details>

<details>
<summary>🟠 <strong>7.C (2025-02-18 P3)</strong> — Exprese y calcule el área de la porción de la superficie de ecuación z² = x² + y² con z ≥ 0 que queda dentro de x² + y² + z² = 8 y fuera de x² + y² + z² = 2.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** $z\ge0$ ⇒ $z=\sqrt{x^2+y^2}$, el cono. $\lVert N\rVert=\sqrt2$.

**Paso 2: la sombra.** Reemplazo $z^2=x^2+y^2$ en cada esfera:

- esfera grande: $x^2+y^2+(x^2+y^2)=8$ ⇒ $x^2+y^2=4$ ⇒ $r=2$. "Dentro" ⇒ $r\le2$.
- esfera chica: $2(x^2+y^2)=2$ ⇒ $r=1$. "Fuera" ⇒ $r\ge1$.

$D$ es la **corona** $1\le r\le2$ (panel superior derecho de la figura de §7). Ojo: los radios de la sombra son $1$ y $2$, **no** $\sqrt2$ y $\sqrt8$, que son los radios de las esferas (en la resolución del repo están escritos primero esos y después tachados).

**Paso 3 ("exprese y calcule": van las dos cosas).**

$$
\text{área}(S)=\iint_D\sqrt2\,dx\,dy=\sqrt2\int_0^{2\pi}\!\int_1^2 r\,dr\,d\varphi=\sqrt2\cdot2\pi\cdot\frac{4-1}{2}
$$

**Respuesta:** $3\sqrt2\,\pi$ ($\sqrt2$ por el área de la corona, $4\pi-\pi$). Coincide con `resueltos/2025-02-18_resuelto.pdf`.

</details>

</details>

<details>
<summary>🟠 <strong>7.D (2024-07-30 P1)</strong> — Calcule la masa de una chapa cuya forma es la de la superficie S = {(x, y, z) ∈ R³ / 4z² = x² + y², 0 ≤ z ≤ 1, 0 ≤ x ≤ y} si la densidad en cada punto es proporcional a la distancia al plano (xy).</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1: la superficie como gráfica.** $4z^2=x^2+y^2$ con $z\ge0$ ⇒ $z=\dfrac12\sqrt{x^2+y^2}$. Es un cono más "abierto" que el de siempre: $c=\frac12$.

**Paso 2: la norma.** $g'_x=\dfrac{x}{2\sqrt{x^2+y^2}}$, $g'_y=\dfrac{y}{2\sqrt{x^2+y^2}}$:

$$
\lVert N\rVert=\sqrt{1+\frac{x^2+y^2}{4(x^2+y^2)}}=\sqrt{1+\frac14}=\frac{\sqrt5}{2}
$$

**Paso 3: la sombra.** $0\le z\le1$ con $z=\frac{r}{2}$ ⇒ $0\le r\le2$. $0\le x\le y$ ⇒ entre la recta a 45° y el eje $y$: $\frac{\pi}{4}\le\varphi\le\frac{\pi}{2}$ (panel inferior central de la figura de §7).

**Paso 4: la densidad sobre la chapa.** $\delta=k\lvert z\rvert=k\,z$, y sobre la superficie $z=\frac{r}{2}$: $\delta=\dfrac{k\,r}{2}$.

**Paso 5.**

$$
m=\iint_S\delta\,d\sigma=\int_{\pi/4}^{\pi/2}\!\int_0^2\frac{k\,r}{2}\cdot\frac{\sqrt5}{2}\cdot r\,dr\,d\varphi=\frac{k\sqrt5}{4}\cdot\frac{\pi}{4}\cdot\frac{8}{3}
$$

**Respuesta:** $m=\dfrac{\sqrt5\,\pi}{6}\,k\approx1{,}17\,k$.

⚠ **Difiere de la resolución del repo.** `resueltos/2024-07-30_resuelto.pdf` llega a $\dfrac{\sqrt5\,\pi}{3}k$, el doble. El planteo es el mismo (misma región, misma densidad), pero al derivar $\sqrt{\frac{u^2}{4}+\frac{v^2}{4}}$ pierde el factor $\frac14$ de la regla de la cadena y le queda $\lVert N\rVert=\sqrt5$ en vez de $\frac{\sqrt5}{2}$. Verificado con sympy: $1+(g'_x)^2+(g'_y)^2=\frac54$.

</details>

</details>

<details>
<summary>⚪ <strong>7.E (2024-12-10 P4)</strong> — Plantear el área de la superficie z = y³ con 4 − x² ≥ y ∧ y ≥ y_p, en el primer octante, hallando antes y_p, la solución de y″ − y = −3x con y(0) = 0, y′(0) = 3.</summary>

**Enunciado en limpio:** $z=y^3$, $4-x^2\ge y\ \wedge\ y\ge y_p$, primer octante; $y_p$ solución de $y''-y=-3x$, $y(0)=0$, $y'(0)=3$.

<details>
<summary><strong>Resolución</strong></summary>

Es un ítem de "dos temas en un práctico": primero la EDO (guía 03), después el planteo.

**Paso 1: la EDO.** Homogénea: $\lambda^2-1=0$ ⇒ $y_H=C_1e^{x}+C_2e^{-x}$. Particular de la forma $Ax+B$: $-(Ax+B)=-3x$ ⇒ $A=3$, $B=0$. General: $y=C_1e^{x}+C_2e^{-x}+3x$. Condiciones: $y(0)=C_1+C_2=0$ e $y'(0)=C_1-C_2+3=3$ ⇒ $C_1=C_2=0$.

$$
y_p=3x
$$

**Paso 2: la norma.** $g(x,y)=y^3$: $g'_x=0$, $g'_y=3y^2$ ⇒ $\lVert N\rVert=\sqrt{1+9y^4}$. Esta vez **no** es constante.

**Paso 3: la sombra.** $3x\le y\le4-x^2$ con $x\ge0$. La recta y la parábola se cortan donde $3x=4-x^2$ ⇒ $x^2+3x-4=0$ ⇒ $x=1$ (descarto $x=-4$). Entonces $0\le x\le1$ (panel inferior derecho de la figura de §7). En esa región $y\ge0$ y $z=y^3\ge0$ ✓.

**Paso 4.**

$$
\text{área}(S)=\int_0^1\!\int_{3x}^{4-x^2}\sqrt{1+9y^4}\;dy\,dx
$$

**Respuesta:** esa integral. Piden plantear: $\sqrt{1+9y^4}$ no tiene primitiva elemental, así que no hay nada más que hacer. (Numéricamente vale $\approx43{,}6$.)

</details>

</details>

## Resumen en una página

**Enunciado del cambio de variables.** $g:D^*\to D$ inyectiva, $C^1$ y con $J\ne0$ en el interior de $D^*$; $f$ continua en $D=g(D^*)$:

$$
\iint_D f(x,y)\,dx\,dy=\iint_{D^*}f\big(x(u,v),y(u,v)\big)\,\lvert J\rvert\,du\,dv,\qquad J=\begin{vmatrix}x'_u&x'_v\\ y'_u&y'_v\end{vmatrix}
$$

**Jacobianos (de memoria):**

| Sistema | Fórmulas | $\lvert J\rvert$ |
|---|---|---|
| polares / cilíndricas | $x=r\cos\varphi$, $y=r\operatorname{sen}\varphi$ ($z=z$) | $r$ |
| polares corridas | $x=x_0+r\cos\varphi$, $y=y_0+r\operatorname{sen}\varphi$ | $r$ |
| polares elípticas | $x=a\,r\cos\varphi$, $y=b\,r\operatorname{sen}\varphi$, $0\le r\le1$ | $a\,b\,r$ |
| esféricas ($\theta$ desde $z^+$) | $x=\rho\operatorname{sen}\theta\cos\varphi$, $y=\rho\operatorname{sen}\theta\operatorname{sen}\varphi$, $z=\rho\cos\theta$ | $\rho^2\operatorname{sen}\theta$ |
| lineal | $x=\alpha u+\beta v$, $y=\gamma u+\delta v$ | $\lvert\alpha\delta-\beta\gamma\rvert$; área$(D)=\lvert J\rvert\cdot$área$(D^*)$ |

**Cuerpo:** piso $\le z\le$ techo sobre $D$. Borde de $D$: **igualar piso y techo**. Si hay un cilindro, manda el radio más chico.

$$
V=\iint_D(\text{techo}-\text{piso})\,dA,\qquad m=\int_{\varphi_1}^{\varphi_2}\!\int_0^{r_0}\!\int_{\text{piso}}^{\text{techo}}\delta\cdot r\,dz\,dr\,d\varphi
$$

**Superficies con $r$:** paraboloide $z=r^2$ o $z=c-r^2$ · cono $z=r$ o $z=c-r$ · esfera $z=\sqrt{R^2-r^2}$ · cilindro $r=R$. Cono ∩ esfera de radio $R$: $r=z=\frac{R}{\sqrt2}$; en esféricas, $0\le\rho\le R$, $0\le\theta\le\frac{\pi}{4}$.

**Ángulos:** primer cuadrante $0\le\varphi\le\frac{\pi}{2}$ · $y\ge x$: desde $\frac{\pi}{4}$ · $0\le x\le y$: $\frac{\pi}{4}\le\varphi\le\frac{\pi}{2}$ · $x\ge0$: $-\frac{\pi}{2}\le\varphi\le\frac{\pi}{2}$.

**Densidad:** al eje $z$ → $k\,r$ · al plano $xy$ → $k\lvert z\rvert$ · al plano $yz$ → $k\lvert x\rvert$ · constante → $k$.

**Plantear:** listar desigualdades (más las escondidas: octante, techo $\ge$ piso) → variable de adentro entre dos superficies → sombra con la regla de la flecha. **Dos integrales distintas** = dos proyecciones (sobre $xy$ con $dz$ adentro, sobre $xz$ con $dy$ adentro).

**V/F de una integral dada:** (1) integrando = jacobiano, (2) $z$ del piso al techo, (3) $r$ hasta la intersección, (4) ángulo. Justificar con la cuenta de la intersección y escribir la correcta.

**Superficie $z=g(x,y)$ sobre $D$:**

$$
d\sigma=\sqrt{1+(g'_x)^2+(g'_y)^2}\,dx\,dy,\qquad\text{área}(S)=\iint_D d\sigma,\qquad\iint_S h\,d\sigma=\iint_D h\big(x,y,g(x,y)\big)\,d\sigma
$$

Cono $z=\sqrt{x^2+y^2}$: $\sqrt2$ · cono $z=c\,r$: $\sqrt{1+c^2}$ · plano $z=ax+by+d$: $\sqrt{1+a^2+b^2}$. Si es constante: **constante × área$(D)$**.

**Áreas:** disco $\pi R^2$ · elipse $\pi ab$ · corona $\pi(R_2^2-R_1^2)$ · sector $\frac12\alpha R^2$. **Disco corrido:** $x^2+y^2\le2ay$ ⇔ $x^2+(y-a)^2\le a^2$. **Centro:** $\iint_D y\,dA=\bar y\cdot$área$(D)$.

**No se toma:** baricentro, momento de inercia. **Longitud de curva** (una vez, `2026-12-09 T2b`): $L=\int_a^b\lVert r'(t)\rVert\,dt$.

## Errores típicos

1. **Olvidar el jacobiano** ($r$ en polares y cilíndricas, $\rho^2\operatorname{sen}\theta$ en esféricas, $a\,b\,r$ en elípticas). Es el error más caro y el más fácil de evitar: escribilo apenas ponés los diferenciales.
2. **Llevar $r$ hasta el radio de la esfera** (o hasta donde el techo toca $z=0$) en vez de hasta la **intersección** del piso con el techo. Es la trampa de dos de los tres V/F.
3. **Dar vuelta piso y techo**, o leer "$\sqrt{x^2+y^2}\le z$" como "$z$ llega hasta el cono".
4. **No completar cuadrados:** $x^2+y^2\le4y$ no es un disco centrado en el origen.
5. **Ignorar los recortes** ("$x\ge0$, $y\ge0$", "primer octante", "$y\ge x$"): cambian el rango del ángulo y el resultado.
6. **Olvidar la densidad** cuando piden masa, o confundir "distancia al eje $z$" ($r$) con "distancia al plano $xy$" ($\lvert z\rvert$).
7. **Calcular cuando dice "plantee"** (perdés tiempo) o **no calcular cuando dice "calcule"** (perdés el ítem). Subrayá el verbo.
8. **Dejar un límite sin escribir** en un planteo, o una variable en un límite de afuera.
9. **En `Área(D*)`:** olvidar el módulo del jacobiano o despejar al revés. Escribí primero área$(D)=\lvert J\rvert\cdot$área$(D^*)$.
10. **En área de superficie:** entregar el área de la sombra sin el factor $\lVert N\rVert$; usar $\sqrt2$ para un cono con otra pendiente; no reemplazar $z=g(x,y)$ en la densidad.
11. **En polares elípticas:** tratar a $\varphi$ como el ángulo geométrico de una recta.
12. **Responder un V/F sin justificar.** Vale cero.

## Checkpoint (≈ 60 min, con reloj y sin apuntes)

Mini-examen **armado** con formato de final, solo de este tema: dos teóricos y tres prácticos. El T1a es un inciso real; el resto son **variantes declaradas** de ítems reales (cambian los números o el recorte, no la idea). Regla del final aplicada acá: **aprobás con un T completo y dos P bien resueltos**. Elegí cuáles antes de empezar.

<details>
<summary>🔴 <strong>T1</strong> — a) Enuncie el teorema de cambio de variables en integrales dobles, con sus hipótesis (real: 2024-12-17 T2a, 2025-09-25 T2a). b) La transformación (x, y) = (3u − v, u + 2v) lleva la región D* del plano uv a la región D del plano xy. Si área(D*) = 5, calcule área(D). (Variante de 2025-09-25 T2b.)</summary>

<details>
<summary><strong>Resolución y puntaje</strong></summary>

**a) (5 puntos)** Enunciado de §3.1. Puntaje: qué es $g$ y entre qué regiones va (1), las tres hipótesis: inyectiva, $C^1$, $J\ne0$ en el interior de $D^*$ (3), la fórmula con $\lvert J\rvert$ (1).

**b) (5 puntos)**

$$
J=\begin{vmatrix}3&-1\\1&2\end{vmatrix}=3\cdot2-(-1)\cdot1=7
$$

área$(D)=\lvert J\rvert\cdot$área$(D^*)=7\cdot5=35$.

Puntaje: jacobiano (2), relación entre las áreas escrita (2), resultado (1).

</details>

</details>

<details>
<summary>🔴 <strong>T2</strong> — V/F, justificando. a) La integral ∫ de 0 a 2π ∫ de 0 a √2 ∫ de r a 2 − r² de r dz dr dθ calcula el volumen de V: √(x² + y²) ≤ z ≤ 2 − x² − y². (Variante de 2026-07-14 T2b.) b) El área de la porción del cono z = √(x² + y²) que cumple x² + y² ≤ 2x es π. (Variante de 2024-03-05 P1.)</summary>

<details>
<summary><strong>Resolución y puntaje</strong></summary>

**a) Falso (5 puntos).** Piso: cono $z=r$. Techo: paraboloide $z=2-r^2$. Intersección: $r=2-r^2$ ⇒ $r^2+r-2=0$ ⇒ $(r+2)(r-1)=0$ ⇒ $r=1$. La integral dada lleva $r$ hasta $\sqrt2$ (donde el paraboloide toca $z=0$); para $r>1$ el techo queda debajo del piso. La correcta:

$$
\int_0^{2\pi}\!\int_0^{1}\!\int_r^{2-r^2}r\,dz\,dr\,d\theta=2\pi\Big[r^2-\frac{r^4}{4}-\frac{r^3}{3}\Big]_0^1=2\pi\cdot\frac{5}{12}=\frac{5\pi}{6}
$$

(La dada vale $\frac{2\pi}{3}(3-2\sqrt2)\approx0{,}36$, otro número.) Puntaje: intersección (3), explicar qué pasa más allá de $r=1$ o dar la integral correcta (2).

**b) Falso (5 puntos).** $x^2+y^2\le2x$ ⇔ $(x-1)^2+y^2\le1$: la sombra es un disco de radio 1 y área $\pi$. Pero el área de la superficie es $\lVert N\rVert\cdot$área$(D)=\sqrt2\,\pi$. El número $\pi$ es el área de la sombra, no la del cono. Puntaje: $\lVert N\rVert=\sqrt2$ con la cuenta (2), identificar el disco (2), conclusión (1).

</details>

</details>

<details>
<summary>🔴 <strong>P1</strong> — Calcule la masa del cuerpo V: x² + y² ≤ z ≤ 6 − √(x² + y²) si la densidad en cada punto es proporcional a la distancia al eje z. (Variante de 2026-09-29 P2: mismo cuerpo, sin el recorte al primer cuadrante y con otra densidad.)</summary>

<details>
<summary><strong>Resolución y puntaje</strong></summary>

Piso $z=r^2$, techo $z=6-r$, intersección en $r=2$ (Ejemplo guiado 3). Disco completo: $0\le\varphi\le2\pi$. $\delta=k\,r$.

$$
m=\int_0^{2\pi}\!\int_0^2\!\int_{r^2}^{6-r}k\,r\cdot r\,dz\,dr\,d\varphi=2\pi k\int_0^2(6r^2-r^3-r^4)\,dr=2\pi k\Big[2r^3-\frac{r^4}{4}-\frac{r^5}{5}\Big]_0^2
$$

$$
m=2\pi k\Big(16-4-\frac{32}{5}\Big)=2\pi k\cdot\frac{28}{5}=\frac{56\pi}{5}\,k
$$

Puntaje (10): superficies e intersección $r=2$ (3), densidad $k\,r$ (1), integral con límites y jacobiano (3), cuentas y resultado (3).

</details>

</details>

<details>
<summary>🔴 <strong>P2</strong> — Calcule la integral de superficie de x sobre S, donde S es la porción de z = √(x² + y²) que verifica x² + y² ≤ 2x. (Variante de 2026-05-19 P2.)</summary>

**Enunciado en limpio:** $\displaystyle\iint_S x\,d\sigma$, $S:\ z=\sqrt{x^2+y^2}$ con $x^2+y^2\le2x$.

<details>
<summary><strong>Resolución y puntaje</strong></summary>

$\lVert N\rVert=\sqrt2$. $D$: $(x-1)^2+y^2\le1$, disco de centro $(1,0)$ y radio 1. Polares corridas $x=1+r\cos\varphi$, $y=r\operatorname{sen}\varphi$, $\lvert J\rvert=r$:

$$
\iint_S x\,d\sigma=\sqrt2\int_0^{2\pi}\!\int_0^1(1+r\cos\varphi)\,r\,dr\,d\varphi=\sqrt2\int_0^{2\pi}\Big(\frac12+\frac13\cos\varphi\Big)d\varphi=\sqrt2\,\pi
$$

Verificación con el atajo: $\sqrt2\cdot\bar x\cdot$área$(D)=\sqrt2\cdot1\cdot\pi$ ✓.

Puntaje (10): norma $\sqrt2$ con la cuenta (3), disco corrido identificado (2), integral sobre $D$ con el cambio y el jacobiano (3), resultado (2).

</details>

</details>

<details>
<summary>🔴 <strong>P3</strong> — Exprese mediante dos integrales múltiples distintas (proyectando sobre planos coordenados distintos) el volumen del cuerpo H: z ≤ 4 − y², x + y ≤ 3, en el primer octante. (Variante de 2024-12-17 P4.)</summary>

<details>
<summary><strong>Resolución y puntaje</strong></summary>

Desigualdades: $x\ge0$, $y\ge0$, $0\le z\le4-y^2$, $x\le3-y$. Escondida: $4-y^2\ge0$ ⇒ $0\le y\le2$ (y ahí $3-y\ge1>0$).

**Sobre $xy$ (adentro $dz$):**

$$
V=\int_0^2\!\int_0^{3-y}\!\int_0^{4-y^2}dz\,dx\,dy
$$

**Sobre $yz$ (adentro $dx$):**

$$
V=\int_0^2\!\int_0^{4-y^2}\!\int_0^{3-y}dx\,dz\,dy
$$

No se calcula. (Chequeo: las dos valen $\int_0^2(3-y)(4-y^2)\,dy=12$.)

Puntaje (10): desigualdad escondida $0\le y\le2$ (2), cada integral con sus seis límites (4 + 4).

</details>

</details>

Si te sobra tiempo, rehacé a libro cerrado el **Ejemplo guiado 3** (`2026-09-29 P2`) y el **Ejemplo guiado 6** (`2026-03-03 P1`): son los dos formatos de práctico de este tema que cayeron en 2026.

---

*Guía generada el 2026-12-07. Fuentes: `examenes/INDICE.md` (26 finales, 2024-03-05 → 2026-12-01), resoluciones de `examenes/resueltos/` (2024-03-05, 2024-05-10 ×2, 2024-07-23 respuestas oficiales y resuelto, 2024-07-30, 2024-10-09, 2025-02-11, 2025-02-18, 2025-07-29, 2026-05-19), `repaso/machete.md` §7 y §9, `repaso/formulario.md` §6, §8.1 y §10, `repaso/flashcards.md` 11–13, `repaso/patrones-por-mesa.md`, `simulacros/2026-09-28-simulacro-02.md`, apuntes del 2º parcial 01, 02, 04, 05, 12 y 13, y `../segundo-parcial/examenes/INDICE.md`. Todos los resultados verificados con sympy/scipy. Figuras: `apuntes/img/06-figuras.py`.*
