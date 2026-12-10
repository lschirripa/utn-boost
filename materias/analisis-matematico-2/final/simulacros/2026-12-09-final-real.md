# Final real del 2026-12-09 — para hacer como simulacro (Análisis Matemático II)

> **Duración:** 2 horas. **Estructura:** `T1`, `T2` (teóricos con incisos a/b) y `P1`–`P4`.
> **Aprobación:** tres ejercicios correctamente resueltos, **uno** de T1/T2 y **dos** de P1–P4.
> Todas las respuestas se justifican. En flujos y circulaciones, **indicá la orientación** elegida.
>
> Es el final que tomaron en la **2ª mesa de diciembre de 2026**, transcripto de una foto
> (`examenes/2026-12-09_Final.png`). Los enunciados son los reales; las resoluciones son propias,
> no de la cátedra. Para rendirlo sin las correcciones a la vista, usá la versión de sólo enunciados.

---

## T1)

**a)** Sea $f:\mathbb{R}^2\to\mathbb{R}$. Defina derivada direccional de $f$ en un punto $(x_0,y_0)$ respecto de un vector unitario $\check u=(u_1,u_2)$.

**b)** Sea

$$
f(x,y)=\begin{cases}\dfrac{(x-y)^3}{x^2+y^2} & \text{si }(x,y)\neq(0,0)\\[2mm] 0 & \text{si }(x,y)=(0,0)\end{cases}
$$

Halle, si existe, $\check u=(u_1,u_2)$ tal que $u_1^2+u_2^2=1$ y la derivada direccional de $f$ en $(0,0)$ respecto de $\check u$ valga $0$.

<details>
<summary><strong>Corrección T1</strong></summary>

<details>
<summary>Resolución completa</summary>

**a)** Sea $f:\mathbb{R}^2\to\mathbb{R}$, $(x_0,y_0)$ un punto y $\check u=(u_1,u_2)$ con $\lVert\check u\rVert=1$. La derivada direccional de $f$ en $(x_0,y_0)$ respecto de $\check u$ es, si el límite existe y es finito,

$$
f'\big((x_0,y_0),\check u\big)=\lim_{t\to0}\frac{f(x_0+t\,u_1,\ y_0+t\,u_2)-f(x_0,y_0)}{t}
$$

Es el texto modelo de la guía 07, §2.1.

**b) Paso 1 — se calcula por definición.** La función está partida en el origen, así que no se puede usar $\nabla f\cdot\check u$ sin probar antes que es diferenciable. Para $t\neq0$:

$$
f(t\,u_1,t\,u_2)=\frac{t^3(u_1-u_2)^3}{t^2(u_1^2+u_2^2)}=t\,(u_1-u_2)^3
$$

porque $u_1^2+u_2^2=1$.

**Paso 2 — el límite.**

$$
f'\big((0,0),\check u\big)=\lim_{t\to0}\frac{t\,(u_1-u_2)^3-0}{t}=(u_1-u_2)^3
$$

Existe para todo versor.

**Paso 3 — cuándo vale cero.** $(u_1-u_2)^3=0\iff u_1=u_2$. Con $u_1^2+u_2^2=1$ queda $2u_1^2=1$.

**Respuesta:** existen dos versores,

$$
\check u=\left(\tfrac{1}{\sqrt2},\tfrac{1}{\sqrt2}\right)\qquad\text{y}\qquad\check u=\left(-\tfrac{1}{\sqrt2},-\tfrac{1}{\sqrt2}\right)
$$

</details>

**Puntaje sugerido:** (a) definición con el límite, el versor y «si existe»: mitad del ítem. (b) cociente incremental bien armado, límite y los dos versores: la otra mitad. Error que lo invalida: usar $\nabla f(0,0)\cdot\check u$ sin justificar.

</details>

## T2)

Determine si las siguientes proposiciones son verdaderas o falsas. Justifique su respuesta.

**a)** La función $y=1$ es una solución particular de la ecuación $y'=2x(y-1)^2$.

**b)** La longitud de la curva definida por la intersección de las superficies $S_1: 2x^2+z^2=2$ y $S_2: y=x$ es $2\sqrt2\,\pi$.

<details>
<summary><strong>Corrección T2</strong></summary>

<details>
<summary>Resolución completa</summary>

**a) Paso 1 — ¿es solución?** Con $y=1$: $y'=0$ y $2x(1-1)^2=0$. Verifica la ecuación para todo $x$: es solución.

**Paso 2 — solución general.** Para $y\neq1$ se separan variables:

$$
\frac{dy}{(y-1)^2}=2x\,dx\ \Longrightarrow\ -\frac{1}{y-1}=x^2+C\ \Longrightarrow\ y=1-\frac{1}{x^2+C}
$$

**Paso 3 — ¿sale de la general?** Para que $y=1$ haría falta $\dfrac{1}{x^2+C}=0$, que no pasa para ningún valor de $C$.

**Respuesta: Falso** ⚠. $y=1$ es solución, pero no se obtiene de la solución general para ningún valor de la constante: es una solución **singular**, no particular (definiciones de la guía 03, §1). Es la solución que se pierde al dividir por $(y-1)^2$.

⚠ **Reserva:** no hay resolución de cátedra. El veredicto depende de que «solución particular» signifique «la que sale de la general fijando la constante», que es la definición de la materia. Escribí los tres pasos: aunque el corrector esperara otro veredicto, la justificación es la que vale.

**b) Paso 1 — parametrizar.** Sobre $y=x$, la ecuación $2x^2+z^2=2$ es $x^2+\dfrac{z^2}{2}=1$:

$$
r(t)=(\cos t,\ \cos t,\ \sqrt2\,\operatorname{sen}t),\qquad t\in[0,2\pi]
$$

**Paso 2 — norma de la derivada.**

$$
r'(t)=(-\operatorname{sen}t,\ -\operatorname{sen}t,\ \sqrt2\cos t),\qquad \lVert r'(t)\rVert=\sqrt{2\operatorname{sen}^2t+2\cos^2t}=\sqrt2
$$

**Paso 3 — longitud.**

$$
L=\int_0^{2\pi}\lVert r'(t)\rVert\,dt=\int_0^{2\pi}\sqrt2\,dt=2\sqrt2\,\pi
$$

**Respuesta: Verdadero.** La curva es una circunferencia de radio $\sqrt2$ contenida en el plano $y=x$.

</details>

**Puntaje sugerido:** mitad cada inciso; el veredicto sin justificación no suma. Longitud de curva no había caído nunca en un final: la fórmula está en el apunte 06 del 2º parcial.

</details>

## P1)

Sean $f:\mathbb{R}^2\to\mathbb{R}$ diferenciable tal que $f(3,3)=4$ y $\nabla f(3,3)=(-2,1)$, y $h(x,y)=f(x+y,\ x^2-y^3)$. Halle una ecuación del plano tangente al gráfico de $h$ en el punto $(2,1,h(2,1))$.

<details>
<summary><strong>Corrección P1</strong></summary>

<details>
<summary>Resolución completa</summary>

**Paso 1 — dónde se evalúa $f$.** Con $u=x+y$, $v=x^2-y^3$: en $(2,1)$ es $(u,v)=(3,3)$. Entonces $h(2,1)=f(3,3)=4$.

**Paso 2 — regla de la cadena.** $h$ es diferenciable por ser composición de diferenciables.

$$
h'_x=f'_u\cdot1+f'_v\cdot2x,\qquad h'_y=f'_u\cdot1+f'_v\cdot(-3y^2)
$$

En $(2,1)$, con $f'_u=-2$, $f'_v=1$:

$$
h'_x(2,1)=-2+4=2,\qquad h'_y(2,1)=-2-3=-5
$$

**Paso 3 — plano tangente.**

$$
z=4+2(x-2)-5(y-1)\iff 2x-5y-z+5=0
$$

</details>

**Puntaje sugerido:** punto de evaluación $(3,3)$ y $h(2,1)=4$ (1/4); derivadas por cadena (1/2); ecuación del plano (1/4). Es el molde del `2026-09-29 P1` (guía 04, ejemplo guiado 7).

</details>

## P2)

Calcule la circulación de $\vec f(x,y)=\big(\operatorname{sen}(x^4)+y^2,\ 2xy+x^2\big)$ a lo largo de la frontera del recinto $D$ definido por

$$
D=\{(x,y)\in\mathbb{R}^2:\ 1\le x^2+y^2\le9,\ x\ge0,\ y\ge0\}
$$

Indique gráficamente la orientación elegida para el cálculo.

<details>
<summary><strong>Corrección P2</strong></summary>

<details>
<summary>Resolución completa</summary>

**Paso 1 — camino.** Curva cerrada plana y campo con un término sin primitiva elemental ($\operatorname{sen}(x^4)$): Green. Hipótesis: $\vec f\in C^1(\mathbb{R}^2)$; $D$ es una región acotada cuya frontera es una curva cerrada simple, regular a trozos; se orienta la frontera en sentido **positivo** (antihorario: arco de radio 3 de $(3,0)$ a $(0,3)$, segmento por el eje $y$ hasta $(0,1)$, arco de radio 1 de $(0,1)$ a $(1,0)$ en sentido horario, segmento por el eje $x$ hasta $(3,0)$).

**Paso 2 — integrando.**

$$
Q'_x-P'_y=(2y+2x)-2y=2x
$$

**Paso 3 — integral doble en polares.** $1\le r\le3$, $0\le\theta\le\pi/2$:

$$
\oint_{\partial D^+}\vec f\cdot d\vec s=\iint_D2x\,dA=\int_0^{\pi/2}\!\!\int_1^3 2r\cos\theta\ r\,dr\,d\theta=2\Big[\operatorname{sen}\theta\Big]_0^{\pi/2}\Big[\frac{r^3}{3}\Big]_1^3=2\cdot1\cdot\frac{26}{3}
$$

**Respuesta:** $\dfrac{52}{3}$ con la frontera recorrida en sentido antihorario (con la orientación opuesta, $-\dfrac{52}{3}$).

</details>

**Puntaje sugerido:** hipótesis de Green y dibujo con la orientación (1/4); $Q'_x-P'_y$ (1/4); límites en polares con el jacobiano y resultado (1/2). El campo es casi el del `2026-09-29 P4`.

</details>

## P3)

Calcule la circulación de $\vec f(x,y,z)=(2xy+z^3,\ x^2+2yz,\ 3xz^2+y^2)$ a lo largo de la curva $C$ parametrizada por $\vec r(t)=(\cos t,\ \operatorname{sen}t,\ t)$ con $t\in[0,\pi]$.

<details>
<summary><strong>Corrección P3</strong></summary>

<details>
<summary>Resolución completa</summary>

**Paso 1 — camino.** Curva abierta (un arco de hélice): antes de parametrizar, ver si el campo es conservativo. $\vec f\in C^1(\mathbb{R}^3)$, que es simplemente conexo, y

$$
P'_y=2x=Q'_x,\qquad P'_z=3z^2=R'_x,\qquad Q'_z=2y=R'_y
$$

El rotor es nulo en todo $\mathbb{R}^3$: $\vec f$ es conservativo.

**Paso 2 — función potencial.** Integrando $\varphi'_x=2xy+z^3$ respecto de $x$: $\varphi=x^2y+xz^3+g(y,z)$. De $\varphi'_y=x^2+g'_y=x^2+2yz$ sale $g=y^2z+k(z)$. De $\varphi'_z=3xz^2+y^2+k'(z)=3xz^2+y^2$ sale $k$ constante.

$$
\varphi(x,y,z)=x^2y+xz^3+y^2z
$$

**Paso 3 — extremos de la curva.** $A=\vec r(0)=(1,0,0)$, $B=\vec r(\pi)=(-1,0,\pi)$.

$$
\int_C\vec f\cdot d\vec s=\varphi(B)-\varphi(A)=\big(0-\pi^3+0\big)-0=-\pi^3
$$

**Respuesta:** $-\pi^3$, con $C$ recorrida de $A$ a $B$ (el sentido de la parametrización).

</details>

**Puntaje sugerido:** verificar que es conservativo, con el dominio simplemente conexo (1/3); potencial (1/3); evaluar en los extremos correctos (1/3). Parametrizando sale, pero lleva el triple de tiempo. Es el molde del `2024-07-30 P4`.

</details>

## P4)

Calcule el flujo de $\vec f(x,y,z)=(x^3,\ y^3,\ z)$ a través de la superficie $S$, con

$$
S:\ \begin{cases}z=x^2+y^2\\ 0\le z\le2\end{cases}
$$

Indique la orientación elegida para el cálculo.

<details>
<summary><strong>Corrección P4</strong></summary>

<details>
<summary>Resolución completa</summary>

**Paso 1 — camino.** $S$ es un paraboloide **abierto**. Se cierra con la tapa $T: z=2$, $x^2+y^2\le2$, y se usa Gauss. Orientación elegida para $S$: normal **saliente** del cuerpo $V: x^2+y^2\le z\le2$, es decir, con tercera componente negativa. $\vec f\in C^1(\mathbb{R}^3)$ y $S\cup T$ es cerrada y regular a trozos.

**Paso 2 — divergencia.**

$$
\operatorname{div}\vec f=3x^2+3y^2+1
$$

**Paso 3 — integral triple en cilíndricas.** $r^2\le z\le2$, $0\le r\le\sqrt2$, $0\le\theta\le2\pi$:

$$
\iiint_V(3r^2+1)\,dV=\int_0^{2\pi}\!\!\int_0^{\sqrt2}(3r^2+1)(2-r^2)\,r\,dr\,d\theta=2\pi\int_0^{\sqrt2}(5r^3-3r^5+2r)\,dr
$$

$$
=2\pi\Big[\frac{5r^4}{4}-\frac{r^6}{2}+r^2\Big]_0^{\sqrt2}=2\pi\,(5-4+2)=6\pi
$$

**Paso 4 — flujo por la tapa.** En $T$, $\check n=(0,0,1)$ y $\vec f\cdot\check n=z=2$:

$$
\iint_T\vec f\cdot\check n\,dS=2\cdot\text{área}(T)=2\cdot2\pi=4\pi
$$

**Paso 5 — restar.**

$$
\iint_S\vec f\cdot\check n\,dS=6\pi-4\pi=2\pi
$$

**Respuesta:** $2\pi$ con $S$ orientada con la normal de tercera componente negativa (saliente del cuerpo). Con la orientación opuesta, $-2\pi$.

**Control por cálculo directo.** Con $N=(-2x,-2y,1)$ (hacia arriba): $\vec f\cdot N=-2x^4-2y^4+x^2+y^2$. En polares, usando $\int_0^{2\pi}(\cos^4\theta+\operatorname{sen}^4\theta)\,d\theta=\tfrac{3\pi}{2}$: $-2\cdot\tfrac{3\pi}{2}\cdot\tfrac{4}{3}+2\pi\cdot1=-2\pi$. Coincide.

</details>

**Puntaje sugerido:** decir que es abierta, cerrarla y declarar la orientación (1/4); divergencia y triple con límites correctos (1/2); tapa y resta con el signo bien (1/4). Es el grupo «paraboloide abierto» (`2025-09-25 P2`, `2025-12-09 P2`, `2026-03-03 P4`).

</details>

---

*Transcripto el 2026-12-10 de la foto del final del 2026-12-09 (`examenes/INDICE.md`). Resoluciones
propias, hechas con las recetas de las guías 01, 02, 03, 04 y 07; el veredicto del T2a queda con
reserva.*
