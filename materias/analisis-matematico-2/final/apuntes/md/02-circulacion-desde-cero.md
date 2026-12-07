# Circulación desde cero: Green, Stokes y campos conservativos — para el final

> Fuentes: `examenes/INDICE.md` (los 26 finales, 2024-03-05 → 2026-12-01: todos los enunciados salen de ahí), resoluciones de `examenes/resueltos/` (`2024-03-05_resuelto.pdf`, `2024-05-10_resuelto.pdf` y `-b.pdf` —esta última corregida por la cátedra—, `2024-07-23_respuestas-oficiales.pdf`, `2024-07-30_resuelto.pdf`, `2025-02-18_resuelto.pdf`, `2025-07-29_resuelto.pdf` —corregida—, `2026-02-10_resuelto-sylvina.pdf`, `2026-05-19_resuelto-sylvina.pdf`), `repaso/machete.md` (§0, §2, §8, §9), `repaso/practica-edo1.md`, `repaso/patrones-por-mesa.md`, `estrategia.md` y los apuntes del 2º parcial `08-trabajo-de-un-campo-vectorial`, `09-rotor-en-el-plano`, `10-campos-conservativos`, `11-función-potencial` y `16-rotor-en-el-espacio`. Todos los resultados verificados con sympy. Generado 2026-12-07.
>
> **Cómo usarla:** leé de arriba abajo. Los **Ejemplos guiados** son ítems reales de final resueltos a la vista: leelos con lápiz y rehacé cada cuenta. Los **Tu turno** se hacen en papel y **sin mirar**; la corrección está plegada (el enunciado va en texto plano en el título desplegable, porque ahí no se renderizan fórmulas; si hace falta se repite en limpio adentro). Prioridades: 🔴 hacelo sí o sí · 🟠 hacelo si te queda tiempo · ⚪ alcanza con leer la resolución.
>
> **Qué sale de los finales y qué es agregado mío:** los enunciados, la notación ($Q'_x-P'_y$, $D\vec f$, $C^+$, "indique la orientación elegida") y la forma de presentar salen de los finales y de las resoluciones de `resueltos/` (dos de ellas corregidas por la cátedra con "B" en estos ítems). Las recetas y los enunciados de los teoremas son los de los apuntes del 2º parcial y del machete. Son agregados míos las explicaciones "en criollo", las cuentas intermedias, los gráficos, las verificaciones directas con sympy y el **Checkpoint**, que está armado con variantes declaradas de ítems reales.

---

> **🧭 Ruta corta (90 minutos para todo el tema)**
>
> - **Leé (45 min), en este orden:** §2 el árbol de decisión (5) → §5.1–§5.3 Green y el ejemplo guiado 6 (10) → §6 los ejemplos guiados 8 y 9, que son los P4 de las dos últimas mesas (10) → §7 el ejemplo guiado 10 (5) → §8.1–§8.4 Stokes y el ejemplo guiado 12 (10) → §3.2–§3.4 conservativo (5).
> - **Hacé (45 min), sin mirar:** 🔴 **5.A** (`2026-03-03 T1b`) · 🔴 **7.A** (`2026-02-10 P3`) · 🔴 **8.A** (`2026-07-14 T1b`) · 🔴 **8.B** (`2026-05-19 P1`) · 🔴 **3.A** (`2025-12-02 T1b`) · 🔴 **6.A** (`2024-05-10 P1`).
> - **Teórico (si te sobran 10 min):** escribí de memoria el enunciado de Green + la deducción del área (§9.1) y el de Stokes (§9.2).
> - **Salteá sin culpa:** §1 si ya sabés parametrizar, §4 (hallar $g$), todo lo ⚪ y el Checkpoint.
> - **Para que el práctico cuente alcanza con…** identificar el teorema, escribir $Q'_x-P'_y$ o $\operatorname{rot}\vec f$, dibujar la región o la curva **con la flecha de la orientación**, y llegar al número. En las dos últimas mesas el integrando dio constante: la circulación fue $k\cdot\text{área}(D)$ y todo el trabajo estuvo en encontrar $D$.

## 0. Qué te toman

Circulación (con cualquiera de sus tres caras: Green, Stokes o conservativo) cae en **24 de los 26 finales**; solo faltó en `2024-10-09` y `2025-02-11`. Es el tema con más ítems del dataset junto con flujo.

| Familia | Veces | Fechas · ítems | Sección |
|---|---|---|---|
| **1. Green sobre región plana cerrada**, con campo que no se integra directo ($e^{x^2}$, $\operatorname{sen}(x^2)$, $g(y)$ desconocida) o con $D\vec f$ dada | 6 | `2024-03-05 T1a` · `2024-12-03 T2b` · `2025-02-25 P1` · `2025-12-09 P3` · `2026-03-03 T1b` · `2026-07-28 P2` | §5 |
| **2. Green con curva abierta**: se cierra con un segmento | 3 | `2026-02-10 P3` · `2026-05-19 T1b` · `2026-07-14 P3` | §7 |
| **3. Green cuando el borde de la región sale de otro tema** (una EDO, una trayectoria ortogonal) | 3 | `2024-05-10 P1` · **`2026-09-29 P4`** · **`2026-12-01 P4`** | §6 |
| **4. Green con datos parciales** ($Q'_x-P'_y$ dado, $\vec f(x,0)$ dado, "circulación $=4\cdot$área") y **fórmula del área** | 5 | `2026-05-19 T1b` · `2026-02-10 P3` · `2026-02-24 P2` · teóricos `2024-12-03 T2a`, `2026-02-10 T2a`, `2026-03-03 T1a` | §5, §7, §9.1 |
| **5. Stokes**: curva intersección de dos superficies; con $\vec f$, con $D\vec f$ o con $\operatorname{rot}\vec f$ | 12 | `2024-03-05 P4` · `2024-07-23 P3` · `2024-12-10 P3` · `2024-12-17 P2` · `2025-07-15 P1` ≡ `2025-12-02 P2` · `2025-07-29 P1` · `2025-09-25 P4` · `2025-12-16 P2` · `2026-05-19 P1` · `2026-07-14 T1b` · **`2026-12-01 P2`** | §8 |
| **5b. V/F o "demuestre" de circulación nula / signo** (Stokes) | 3 | `2025-02-25 T1b` · `2025-05-20 T2b` · `2026-07-28 T2b` | §8 |
| **6a. Conservativo: potencial y $\varphi(B)-\varphi(A)$** | 5 | `2024-07-30 P4` · `2025-02-18 P2` · `2025-09-25 T1b` · `2025-12-02 T1b` · `2026-02-24 P3` | §3 |
| **6b. Conservativo: ¿lo es? / circulación cerrada nula / dominio con agujero** | 3 | `2024-12-10 T2b` · `2025-12-16 T1b` · **`2026-09-29 T2b`** | §3 |
| **6c. Línea equipotencial por un punto** | 2 | `2025-07-15 T2b` · `2025-12-09 T2b` | §3.6 |
| **6d. Hallar $g$ para que el campo sea conservativo** (termina en una EDO) | 2 | `2024-12-17 P1` · `2026-07-14 P4` | §4 |
| **6e. Conservativo como dato de un flujo** ($\vec f=\nabla\varphi$) | 2 | `2025-02-25 P4` · `2025-12-16 P3` | §3 (⚪) |
| **7. Teóricos pegados**: enunciar Green (+ área), enunciar Stokes, independencia de la trayectoria, condición necesaria, definir potencial, líneas de campo y equipotenciales | 15 | Green: `2024-12-03 T2a` · `2026-02-10 T2a` · `2026-03-03 T1a` · `2026-05-19 T1a` — Stokes: `2025-02-25 T1a` · `2026-07-14 T1a` · `2026-07-28 T2a` — independencia: `2024-03-05 T2a` · `2024-12-10 T2a` · `2025-09-25 T1a` · `2025-12-02 T1a` — otros: `2024-05-10 T1` · `2025-07-15 T2a` · `2025-12-09 T2a` · `2024-07-30 T2a` | §9 |
| Cálculo por definición (V/F) | 1 | `2026-02-10 T2b` | §1 |

**Qué cambió en 2026 (8 finales):**

- **Green cayó en los 8**, siempre como cálculo: `02-10 P3`, `02-24 P2`, `03-03 T1b`, `05-19 T1b`, `07-14 P3`, `07-28 P2`, `09-29 P4`, `12-01 P4`. En 2024–2025 había caído en 5 de 18.
- La forma típica de 2026 es **Green con algo escondido**: campo con una función desconocida o trascendente que muere al derivar, y además una dificultad extra: curva abierta que hay que cerrar (3 veces), datos parciales (3 veces) o un borde que sale de otro tema (las 2 últimas mesas).
- **Stokes** apareció en 4 de los 8, pero como práctico solo 2 veces (`05-19 P1` y `12-01 P2`, con el campo dado); en julio vino como teórico "enuncie + calcule" (`07-14 T1`) y "enuncie + V/F" (`07-28 T2`).
- La **demostración de independencia de la trayectoria** no se pide desde `2025-12-02`. En 2026 el teórico del tema fue "enuncie Green" o "enuncie Stokes" (5 de 8).

**Las dos últimas mesas:**

- `2026-09-29` (la que rendiste): **T2b** V/F de campo conservativo en $\mathbb R^2-\{(0,0)\}$ (ejemplo guiado 4) y **P4** Green sobre una región cuyo borde es la solución de una EDO de 2º orden (ejemplo guiado 8). Resultado: $9/2$.
- `2026-12-01`: **P2** Stokes con el campo dado sobre paraboloide ∩ plano (ejemplo guiado 12, $18\pi$) y **P4** Green sobre la elipse ortogonal a $y^2=Cx^4$ (ejemplo guiado 9, $3\sqrt2\,\pi$).
- En los dos Green el integrando $Q'_x-P'_y$ dio **constante** ($1$ y $2$): la circulación es esa constante por el área. El ejercicio se gana o se pierde en el paso previo (resolver la EDO, hallar la curva ortogonal).

---

## 1. La integral de línea de un campo: qué es y cómo se calcula a mano

### 1.1 La idea en criollo

Un campo vectorial $\vec f$ le pega un vector a cada punto. Una curva $C$ es un camino. La **integral de línea** de $\vec f$ sobre $C$ suma, a lo largo del camino, **cuánto del campo empuja a favor del movimiento**: si en un tramo el campo apunta en el sentido en que caminás, suma; si apunta en contra, resta; si es perpendicular, no aporta. Por eso en física es el **trabajo** de la fuerza $\vec f$.

En los finales aparece con cuatro nombres que significan lo mismo: *circulación* (sobre todo si la curva es cerrada, con el símbolo $\oint$), *trabajo*, *integral de línea* e *integral curvilínea*.

$$
\int_C \vec f\cdot d\vec s=\int_a^b \vec f\big(\vec\lambda(t)\big)\cdot\vec\lambda'(t)\,dt
$$

donde $\vec\lambda:[a,b]\to\mathbb R^n$ es una parametrización de $C$ (los enunciados de final escriben $\int_C \vec f\cdot d\vec s$; las resoluciones, $\int_C \bar f\,d\bar l$: es lo mismo).

### 1.2 Receta (cálculo por definición)

1. **Parametrizá** la curva: $\vec\lambda(t)$ con $t\in[a,b]$, de modo que $\vec\lambda(a)$ sea el punto inicial pedido y $\vec\lambda(b)$ el final.
2. **Derivá**: $\vec\lambda'(t)$.
3. **Evaluá el campo sobre la curva**: reemplazá $x,y,z$ por las componentes de $\vec\lambda(t)$.
4. **Producto escalar** $\vec f(\vec\lambda(t))\cdot\vec\lambda'(t)$ e integrá entre $a$ y $b$.

### 1.3 Las parametrizaciones que se usan siempre

| Curva | Parametrización | Sentido |
|---|---|---|
| segmento de $A$ a $B$ | $A+t\,(B-A)$, $t\in[0,1]$ | de $A$ hacia $B$ |
| segmento sobre el eje $x$ | $(t,0)$, $t$ de $x_A$ a $x_B$ | $y=0$, $dy=0$: solo queda $\int P(x,0)\,dx$ |
| circunferencia $x^2+y^2=R^2$ | $(R\cos t,\ R\operatorname{sen}t)$, $t\in[0,2\pi]$ | antihorario |
| circunferencia corrida $(x-a)^2+(y-b)^2=R^2$ | $(a+R\cos t,\ b+R\operatorname{sen}t)$ | antihorario |
| elipse $\frac{x^2}{a^2}+\frac{y^2}{b^2}=1$ | $(a\cos t,\ b\operatorname{sen}t)$ | antihorario |
| gráfica $y=g(x)$ | $(t,\ g(t))$ | hacia $x$ creciente |
| curva en el espacio $y=g(x)$, $z=h(x)$ | $(t,\ g(t),\ h(t))$ | hacia $x$ creciente |
| cilindro $x^2+y^2=R^2$ cortado por el plano $z=ax+by+c$ | $(R\cos t,\ R\operatorname{sen}t,\ aR\cos t+bR\operatorname{sen}t+c)$ | antihorario visto desde arriba |

![Tres parametrizaciones: circunferencia antihoraria, elipse corrida después de completar cuadrados, y gráfica recorrida al revés](../img/02-fig5-parametrizar.png)

Dos avisos que valen para todo el tema:

- **Completá cuadrados antes de parametrizar.** $x^2+y^2=y$ es $x^2+(y-\tfrac12)^2=\tfrac14$ (centro $(0,\tfrac12)$, radio $\tfrac12$). $x^2+y^2=2x$ es $(x-1)^2+y^2=1$. $\tfrac{x^2}{4}+y^2=2y$ es $\tfrac{x^2}{4}+(y-1)^2=1$ (elipse con centro $(0,1)$, semiejes $2$ y $1$).
- **Si te conviene parametrizar al revés del sentido pedido**, hacelo y poné los límites en el orden del recorrido (por ejemplo $t$ de $2$ a $0$) o cambiá el signo al final. Las dos cosas son lo mismo.

### 1.4 Orientación: tres reglas

1. Recorrer la curva **al revés cambia el signo**: $\int_{-C}\vec f\cdot d\vec s=-\int_C\vec f\cdot d\vec s$.
2. Si la curva está hecha de tramos, **se suma tramo por tramo**: $\int_{C_1\cup C_2}=\int_{C_1}+\int_{C_2}$.
3. Para una curva **plana cerrada**, sentido **positivo** = **antihorario** (la región queda a tu izquierda al caminar), y se anota $C^+$. Sentido negativo = horario. Para una curva abierta no existe "positivo/negativo": se dice desde qué punto hasta qué punto.

### 1.5 Qué dejar escrito en la hoja

- La parametrización **con su intervalo** y a qué punto corresponde cada extremo ($t=0\to A$, $t=\pi\to B$).
- $\vec\lambda'(t)$ y el campo evaluado, en una línea cada uno.
- Un dibujito de la curva con la flecha del sentido.

### Ejemplo guiado 1 — `2026-02-10 T2b` (V/F)

> V/F: la circulación de $\vec f(x,y)=(y,-x)$ a lo largo de la semicircunferencia de centro en el origen y radio 3, con $y\ge0$, es $24\pi$.

**Paso 1 — parametrizo.** $C:\ \vec\beta(t)=(3\cos t,\ 3\operatorname{sen}t)$, $t\in[0,\pi]$. Va de $A=(3,0)$ a $B=(-3,0)$, en sentido antihorario.

**Paso 2 — derivo.** $\vec\beta'(t)=(-3\operatorname{sen}t,\ 3\cos t)$.

**Paso 3 — campo sobre la curva.** $\vec f(\vec\beta(t))=(3\operatorname{sen}t,\ -3\cos t)$.

**Paso 4 — producto escalar e integral.**

$$
\int_C\vec f\cdot d\vec s=\int_0^\pi\big(-9\operatorname{sen}^2t-9\cos^2t\big)\,dt=-9\int_0^\pi dt=-9\pi
$$

Recorrida al revés da $+9\pi$. En ningún sentido da $24\pi$: **Falso**. (Coincide con la resolución de `resueltos/2026-02-10_resuelto-sylvina.pdf`.)

**Chequeo con Green (agregado mío):** cerrando con el segmento del eje $x$, $Q'_x-P'_y=-1-1=-2$ y el medio disco tiene área $\tfrac{9\pi}{2}$, así que la curva cerrada da $-9\pi$; sobre el segmento $y=0$ y $dy=0$, con $P(x,0)=0$: aporta $0$. Queda $-9\pi$ ✓.

**Cuándo NO calcular por definición:** si el campo trae $e^{x^2}$, $\operatorname{sen}(y^2)$, una función desconocida $g$, o directamente no te dan $\vec f$ sino $D\vec f$ o $\operatorname{rot}\vec f$, la integral por definición **no sale**. Ahí entra el árbol de la sección que sigue. En los finales el cálculo por definición solo aparece como paso auxiliar: el segmento que cierra una curva en Green (§7) y el "segundo procedimiento" de un campo conservativo (§3).

---

## 2. El árbol de decisión

Antes de escribir una sola integral, tres preguntas **en este orden**:

| # | Pregunta | Si la respuesta es sí | Sección |
|---|---|---|---|
| 1 | **¿El campo es conservativo?** (derivadas cruzadas iguales y dominio sin agujeros, o se ve un potencial) | $\int_C\vec f\cdot d\vec s=\varphi(B)-\varphi(A)$; si la curva es cerrada, $0$. La curva no importa. | §3 |
| 2 | **¿La curva es plana y cerrada?** ("frontera de la región $D$", "frontera del recinto") | **Green**: $\oint_{C^+}\vec f\cdot d\vec s=\iint_D(Q'_x-P'_y)\,dx\,dy$ | §5, §6 |
| 2b | ¿Es plana pero **abierta**, y el campo es feo o está dado a medias? | **Cerrala con un segmento** y aplicá Green; después restá el segmento | §7 |
| 3 | **¿La curva está en el espacio?** ("curva intersección de las superficies…") ¿O te dan $D\vec f$ / $\operatorname{rot}\vec f$ en $\mathbb R^3$? | **Stokes**: $\oint_{C}\vec f\cdot d\vec s=\iint_S\operatorname{rot}\vec f\cdot\check n\,d\sigma$ con $S$ plana | §8 |
| 4 | Nada de lo anterior (campo simple, curva simple) | por definición | §1 |

Cómo se reconoce cada caso en el enunciado:

| El enunciado dice… | Es… |
|---|---|
| "de $A$ a $B$", "desde… hasta…", "por dos procedimientos distintos", campo con $e^{xy}$ y productos simétricos | conservativo (pregunta 1) |
| "a lo largo de cualquier curva cerrada… es nula", "por cualquier circunferencia" | conservativo o Green con $Q'_x-P'_y=0$ |
| "frontera de la región/recinto $D$", "en sentido positivo / antihorario / negativo" | Green |
| $g(y)$, $h(y)$, $H(x)$, $M(y)$ "de clase $C^1$" metidas en el campo; $e^{x^2}$, $\operatorname{sen}(x^2)$, $e^{y^2}$ | Green (mueren al derivar) |
| "sabiendo que $Q'_x-P'_y=3$", "con matriz jacobiana $D\vec f=\dots$" ($2\times2$) | Green con datos parciales |
| "a lo largo de la curva $y=\dots$ desde $(4,0)$ hasta $(0,0)$" + función desconocida | Green cerrando con un segmento |
| "curva intersección de las superficies", "sabiendo que $\operatorname{rot}\vec f=\dots$", $D\vec f$ de $3\times3$ | Stokes |
| "indique (gráficamente) la orientación elegida" | Green o Stokes: **hay que dibujar la flecha** |
| "halle $g$ para que el campo sea conservativo / el trabajo por toda curva cerrada sea nulo" | $P'_y=Q'_x$ → EDO (§4) |
| "línea equipotencial que pasa por…" | curva de nivel del potencial (§3.6) |

La pregunta 1 va primero porque es la más barata: mirar si $P'_y=Q'_x$ son dos derivadas, y si se cumple un práctico de 30 minutos pasa a ser de 10.

---

## 3. Campos conservativos y función potencial

### 3.1 La idea en criollo

Un campo $\vec f$ es **conservativo** (o *campo de gradientes*) si es el gradiente de un campo escalar: existe $\varphi$ con $\nabla\varphi=\vec f$ en todo el dominio. Esa $\varphi$ se llama **función potencial**. Lo que se gana es enorme: la integral de línea deja de depender del camino,

$$
\int_C\vec f\cdot d\vec s=\varphi(B)-\varphi(A)
$$

y sobre cualquier curva **cerrada** da $0$ (porque $A=B$). Las tres cosas son equivalentes para un campo continuo: (1) $\vec f=\nabla\varphi$; (2) la integral solo depende de los extremos; (3) la circulación por toda curva cerrada del dominio es nula.

### 3.2 Cómo se decide si un campo es conservativo

**Paso 1 — condición necesaria (derivadas cruzadas).** La matriz jacobiana tiene que ser simétrica:

$$
\text{en }\mathbb R^2:\ P'_y=Q'_x\qquad\qquad\text{en }\mathbb R^3:\ P'_y=Q'_x,\quad P'_z=R'_x,\quad Q'_z=R'_y\ \ (\operatorname{rot}\vec f=\vec 0)
$$

Si **no** se cumple: no es conservativo, fin.

**Paso 2 — mirar el dominio.**

- Si el dominio **no tiene agujeros** (es simplemente conexo: todo $\mathbb R^2$, todo $\mathbb R^3$, un semiplano) y $\vec f\in C^1$: la condición necesaria alcanza. **Es conservativo.**
- Si el dominio **tiene un agujero** (típico: un denominador que se anula en el origen, dominio $\mathbb R^2-\{(0,0)\}$): la igualdad de las cruzadas **no alcanza**. Hay dos salidas: **(a)** exhibir un potencial $\varphi$ que sea $C^1$ en **todo** el dominio (entonces sí es conservativo), o **(b)** calcular la circulación por una curva cerrada que rodee al agujero: si da distinto de $0$, no es conservativo.

### 3.3 Cómo se arma el potencial

1. $\varphi=\int P\,dx+c(y,z)$. La "constante" de integrar en $x$ es una **función de las otras variables**.
2. Derivá respecto de $y$ e igualá a $Q$: sale $c'_y$; integrás y queda $c=\dots+d(z)$.
3. (En $\mathbb R^3$) derivá respecto de $z$ e igualá a $R$: sale $d'(z)$.
4. **Verificá derivando** que $\nabla\varphi=\vec f$. Es una línea y te blinda el ítem.
5. Si hay un dato ($\varphi(1,0)=3$), ajustá la constante al final.

### 3.4 Cómo se usa

- **De $A$ a $B$:** $\varphi(B)-\varphi(A)$. La curva solo sirve para leer los extremos (ojo: a veces hay que calcularlos, como en `2026-02-24 P3`, donde dan $P_0=(0,2,z_0)$).
- **Curva cerrada:** $0$.
- **"Por dos procedimientos distintos"** (`2025-02-18 P2`): uno es el potencial y el otro es por definición (§1). Tienen que dar lo mismo.

### 3.5 Los dos campos con agujero que hay que conocer

![A la izquierda el campo radial (2x,2y)/(x²+y²) con sus equipotenciales circulares; a la derecha el campo (−y,x)/(x²+y²), que no es conservativo en el plano agujereado pero sí en el semiplano y>0](../img/02-fig4-conservativo-agujero.png)

| Campo | Cruzadas | ¿Conservativo en $\mathbb R^2-\{(0,0)\}$? | Potencial |
|---|---|---|---|
| $\dfrac{(2x,\,2y)}{x^2+y^2}$ | iguales | **Sí** | $\varphi=\ln(x^2+y^2)+C$, definido en todo el dominio |
| $\dfrac{(-y,\,x)}{x^2+y^2}$ | iguales | **No**: la circulación por $x^2+y^2=1$ vale $2\pi$ | solo en dominios sin el agujero; en $y\gt0$: $\varphi=\tfrac{\pi}{2}-\operatorname{arctg}\tfrac{x}{y}+C$ (el ángulo polar) |
| $\left(\dfrac{2x}{\sqrt{2x^2+y^2}},\ \dfrac{y}{\sqrt{2x^2+y^2}}\right)$ | iguales | **Sí** (`2026-09-29 T2b`) | $\varphi=\sqrt{2x^2+y^2}+C$ |

Moraleja: "tiene un agujero" **no** significa "no es conservativo". Significa "las cruzadas no alcanzan, hay que mirar más".

### 3.6 Líneas equipotenciales

Una **línea equipotencial** es una curva de nivel del potencial: $\varphi(x,y)=k$. La que pasa por un punto $P_0$ es $\varphi(x,y)=\varphi(P_0)$. Receta: armás $\varphi$ (§3.3), ajustás la constante con el dato, igualás a $\varphi(P_0)$ y **decís qué curva es** (una circunferencia, una semirrecta), recortada al dominio.

Las **líneas de campo** (curvas tangentes al campo, EDO $y'=Q/P$) son **ortogonales** a las equipotenciales, porque $\vec f=\nabla\varphi$ es perpendicular a las curvas de nivel de $\varphi$. Cómo se calculan las líneas de campo resolviendo la EDO está en la **guía 03** (ecuaciones diferenciales); acá solo hace falta la relación.

### 3.7 Errores que cuestan el ítem

- Decir "es conservativo porque $P'_y=Q'_x$" **sin mirar el dominio**. En `2026-09-29 T2b` la respuesta es Verdadero, pero la justificación "las cruzadas son iguales" sola está incompleta: el dominio tiene agujero.
- Integrar en $x$ y poner "$+C$" en vez de "$+c(y)$".
- No verificar $\nabla\varphi=\vec f$ (las resoluciones de alumnos de `resueltos/` se olvidan de chequear la tercera componente).
- Calcular $\varphi(A)-\varphi(B)$ (al revés).
- En una equipotencial, dejar "$\ln(x^2+y^2)=0$" sin decir que es la circunferencia $x^2+y^2=1$.

### 3.8 Qué dejar escrito en la hoja

1. "$\vec f\in C^1$ en [dominio]" y las igualdades de las cruzadas, una por una.
2. "El dominio es simplemente conexo ⇒ $\vec f$ es conservativo" (o el potencial explícito si hay agujero).
3. El potencial y la verificación $\nabla\varphi=\vec f$.
4. "Por ser conservativo la integral no depende de la trayectoria: $\int_C\vec f\cdot d\vec s=\varphi(B)-\varphi(A)$", con $A$ y $B$ nombrados.

### Ejemplo guiado 2 — `2025-02-18 P2` (dos procedimientos)

> Sea $\vec F(x,y,z)=(2xy,\ x^2+z^2,\ 2yz)$. Calcule, mediante dos procedimientos distintos, el trabajo de $\vec F$ desde $A=(2,4,4)$ hasta $B=(0,0,0)$ a lo largo de la curva $C:\ y=x^2,\ z=2x$.

**Procedimiento 1 — potencial.**

**Paso 1.** $\vec F\in C^1(\mathbb R^3)$ (componentes polinómicas). Cruzadas: $P'_y=2x=Q'_x$ ✓, $P'_z=0=R'_x$ ✓, $Q'_z=2z=R'_y$ ✓. Como el dominio es $\mathbb R^3$ (simplemente conexo), $\vec F$ es conservativo.

**Paso 2.** $\varphi=\int 2xy\,dx=x^2y+c(y,z)$. Derivo en $y$: $x^2+c'_y=x^2+z^2\Rightarrow c'_y=z^2\Rightarrow c=yz^2+d(z)$. Derivo en $z$: $2yz+d'(z)=2yz\Rightarrow d'=0$.

$$
\varphi(x,y,z)=x^2y+yz^2
$$

**Paso 3 — verifico.** $\nabla\varphi=(2xy,\ x^2+z^2,\ 2yz)=\vec F$ ✓.

**Paso 4.** $\displaystyle\int_C\vec F\cdot d\vec s=\varphi(B)-\varphi(A)=0-(2^2\cdot4+4\cdot4^2)=-(16+64)=-80$.

**Procedimiento 2 — por definición.**

**Paso 1.** Con $x=t$: $\vec\lambda(t)=(t,\ t^2,\ 2t)$. El punto $A$ es $t=2$ y $B$ es $t=0$: integro **de $2$ a $0$**.

**Paso 2.** $\vec\lambda'(t)=(1,\ 2t,\ 2)$ y $\vec F(\vec\lambda(t))=(2t^3,\ t^2+4t^2,\ 4t^3)=(2t^3,\ 5t^2,\ 4t^3)$.

**Paso 3.** $\vec F\cdot\vec\lambda'=2t^3+10t^3+8t^3=20t^3$.

$$
\int_2^0 20t^3\,dt=\Big[5t^4\Big]_2^0=-80
$$

Los dos dan $-80$ ✓ (coincide con `resueltos/2025-02-18_resuelto.pdf`).

### Ejemplo guiado 3 — `2025-12-09 T2b` (equipotencial, campo con agujero restringido)

> Sabiendo que $\vec f=\left(\dfrac{-y}{x^2+y^2},\ \dfrac{x}{x^2+y^2}\right)$ admite función potencial $\phi$ en $A:\ y\gt0$ con $\phi(1,1)=\pi/4$, determine la línea equipotencial que pasa por $(1,1)$.

**Paso 1 — potencial.** Integro $Q$ en $y$ (es más cómodo): $\displaystyle\int\frac{x}{x^2+y^2}\,dy=\operatorname{arctg}\frac{y}{x}$, pero eso no está definido en $x=0$, que sí pertenece a $A$. Uso la forma equivalente que vale en todo $y\gt0$:

$$
\phi(x,y)=-\operatorname{arctg}\frac{x}{y}+C
$$

**Paso 2 — verifico.** $\phi'_x=-\dfrac{1/y}{1+x^2/y^2}=\dfrac{-y}{x^2+y^2}$ ✓ y $\phi'_y=-\dfrac{-x/y^2}{1+x^2/y^2}=\dfrac{x}{x^2+y^2}$ ✓.

**Paso 3 — constante.** $\phi(1,1)=-\tfrac{\pi}{4}+C=\tfrac{\pi}{4}\Rightarrow C=\tfrac{\pi}{2}$. Entonces $\phi=\tfrac{\pi}{2}-\operatorname{arctg}\tfrac{x}{y}$ (es el ángulo polar del punto).

**Paso 4 — equipotencial.** $\phi(x,y)=\phi(1,1)=\tfrac{\pi}{4}\Rightarrow\operatorname{arctg}\tfrac{x}{y}=\tfrac{\pi}{4}\Rightarrow\tfrac{x}{y}=1$.

**Respuesta:** la **semirrecta $y=x$ con $y\gt0$** (sin el origen, que no está en $A$). Tiene sentido: las equipotenciales de este campo son las semirrectas que salen del origen, y las líneas de campo son circunferencias.

### Ejemplo guiado 4 — `2026-09-29 T2b` (V/F, dominio con agujero)

> V/F: el campo $\vec f:\mathbb R^2-\{(0,0)\}\to\mathbb R^2$, $\vec f(x,y)=\left(\dfrac{2x}{\sqrt{2x^2+y^2}},\ \dfrac{y}{\sqrt{2x^2+y^2}}\right)$, es conservativo.

**Paso 1 — cruzadas.**

$$
P'_y=2x\cdot\Big(-\tfrac12\Big)(2x^2+y^2)^{-3/2}\cdot2y=\frac{-2xy}{(2x^2+y^2)^{3/2}},\qquad Q'_x=y\cdot\Big(-\tfrac12\Big)(2x^2+y^2)^{-3/2}\cdot4x=\frac{-2xy}{(2x^2+y^2)^{3/2}}
$$

Son iguales. Pero el dominio **tiene un agujero** en el origen: esto solo no decide.

**Paso 2 — busco un potencial en todo el dominio.** Con $u=2x^2+y^2$, $du=4x\,dx$:

$$
\varphi=\int\frac{2x}{\sqrt{2x^2+y^2}}\,dx=\tfrac12\int u^{-1/2}\,du=\sqrt{2x^2+y^2}+c(y)
$$

Derivo en $y$: $\dfrac{y}{\sqrt{2x^2+y^2}}+c'(y)=Q\Rightarrow c'(y)=0$.

**Paso 3 — conclusión.** $\varphi(x,y)=\sqrt{2x^2+y^2}$ es $C^1$ en todo $\mathbb R^2-\{(0,0)\}$ y $\nabla\varphi=\vec f$ en todo ese conjunto. Por definición, $\vec f$ es conservativo: **Verdadero**.

**Chequeo (agregado mío):** la circulación por la elipse $2x^2+y^2=1$, que rodea al agujero, da $0$ (sobre ella $\vec f=(2x,y)$, y con $\vec\lambda=(\tfrac{1}{\sqrt2}\cos t,\operatorname{sen}t)$ el producto escalar es $-\cos t\operatorname{sen}t+\operatorname{sen}t\cos t=0$).

**Lo que había que escribir:** que las cruzadas iguales no alcanzan por el agujero, **y** el potencial. Compará con $\frac{(-y,x)}{x^2+y^2}$ de la tabla de §3.5: mismas cruzadas iguales, mismo agujero, y ese **no** es conservativo.

### Tu turno 3

<details>
<summary>🔴 <strong>3.A (2025-12-02 T1b)</strong> — Circulación de f = (2x·e^(xy) + x²y·e^(xy), x³·e^(xy) + 3y²) a lo largo de una curva abierta que va de (1,0) a (0,2).</summary>

**Enunciado en limpio:** $\vec f(x,y)=\big(2xe^{xy}+x^2ye^{xy},\ x^3e^{xy}+3y^2\big)$, de $A=(1,0)$ a $B=(0,2)$. (El inciso a) del mismo teórico pedía demostrar $\int_C\vec f\cdot d\vec s=\varphi(x_2)-\varphi(x_1)$: está en §9.3.)

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** $\vec f\in C^1(\mathbb R^2)$. $P'_y=2x\cdot xe^{xy}+x^2e^{xy}+x^2y\cdot xe^{xy}=3x^2e^{xy}+x^3ye^{xy}$ y $Q'_x=3x^2e^{xy}+x^3ye^{xy}$. Iguales, y el dominio es $\mathbb R^2$: conservativo.

**Paso 2.** Conviene integrar $Q$ en $y$: $\varphi=\int(x^3e^{xy}+3y^2)\,dy=x^2e^{xy}+y^3+c(x)$. Derivo en $x$: $2xe^{xy}+x^2ye^{xy}+c'(x)=P\Rightarrow c'=0$.

$$
\varphi(x,y)=x^2e^{xy}+y^3
$$

**Paso 3.** $\varphi(B)-\varphi(A)=\varphi(0,2)-\varphi(1,0)=8-1=7$.

**Respuesta:** $\displaystyle\int_C\vec f\cdot d\vec s=7$, para cualquier curva de $(1,0)$ a $(0,2)$.

</details>

</details>

<details>
<summary>🔴 <strong>3.B (2026-02-24 P3)</strong> — Integral de línea de F = (yz, zx, xy + 2z) desde P₀ = (0,2,z₀) hasta P₁ = (1,1,z₁) a lo largo de la curva z = x − y ∩ y = 2 − x².</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — extremos.** Los puntos están sobre la curva, así que $z=x-y$: $z_0=0-2=-2$ y $z_1=1-1=0$. (Chequeo $y=2-x^2$: $2=2-0$ ✓, $1=2-1$ ✓.) $P_0=(0,2,-2)$, $P_1=(1,1,0)$.

**Paso 2 — ¿conservativo?** $P'_y=z=Q'_x$ ✓, $P'_z=y=R'_x$ ✓, $Q'_z=x=R'_y$ ✓. $\vec F\in C^1(\mathbb R^3)$: conservativo.

**Paso 3 — potencial.** $\varphi=\int yz\,dx=xyz+c(y,z)$; en $y$: $xz+c'_y=zx\Rightarrow c=d(z)$; en $z$: $xy+d'(z)=xy+2z\Rightarrow d=z^2$.

$$
\varphi=xyz+z^2
$$

**Paso 4.** $\varphi(P_1)-\varphi(P_0)=0-\big(0+(-2)^2\big)=-4$.

**Respuesta:** $-4$. (Verificado también por definición con $\vec\lambda(t)=(t,\ 2-t^2,\ t^2+t-2)$, $t\in[0,1]$.)

</details>

</details>

<details>
<summary>🔴 <strong>3.C (2025-07-15 T2b)</strong> — Comprobar que F(x,y) = (2x, 2y)/(x²+y²) admite función potencial φ en R² − {(0,0)}; si φ(1,0) = 3, hallar la línea equipotencial que pasa por (1,0).</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — potencial.** $\varphi=\displaystyle\int\frac{2x}{x^2+y^2}\,dx=\ln(x^2+y^2)+c(y)$. Derivo en $y$: $\dfrac{2y}{x^2+y^2}+c'(y)=Q\Rightarrow c'=0$.

**Paso 2 — comprobación.** $\varphi=\ln(x^2+y^2)+C$ es $C^1$ en $\mathbb R^2-\{(0,0)\}$ (ahí $x^2+y^2\gt0$) y $\nabla\varphi=\left(\dfrac{2x}{x^2+y^2},\dfrac{2y}{x^2+y^2}\right)=\vec F$ en todo el dominio. Entonces $\vec F$ admite potencial (aunque el dominio tenga un agujero).

**Paso 3 — constante.** $\varphi(1,0)=\ln1+C=3\Rightarrow C=3$.

**Paso 4 — equipotencial.** $\ln(x^2+y^2)+3=3\Rightarrow\ln(x^2+y^2)=0\Rightarrow x^2+y^2=1$.

**Respuesta:** la circunferencia $x^2+y^2=1$. (El inciso a) pedía definir función potencial: §9.5.)

</details>

</details>

<details>
<summary>🟠 <strong>3.D (2025-09-25 T1b)</strong> — f(x,y) = (4xy² + 1, 4x²y): circulación a lo largo de γ(t) = (t·sen t, t·cos t), t ∈ [0,π], con su parametrización natural.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Por definición es un infierno (queda $t\operatorname{sen}t$, $t\cos t$ al cubo). Miro si es conservativo.

**Paso 1.** $P'_y=8xy=Q'_x$, $\vec f\in C^1(\mathbb R^2)$: conservativo.

**Paso 2.** $\varphi=\int(4xy^2+1)\,dx=2x^2y^2+x+c(y)$; $\varphi'_y=4x^2y+c'=4x^2y\Rightarrow c'=0$. $\varphi=2x^2y^2+x$.

**Paso 3 — extremos.** $A=\gamma(0)=(0,0)$ y $B=\gamma(\pi)=(\pi\operatorname{sen}\pi,\ \pi\cos\pi)=(0,-\pi)$.

**Paso 4.** $\varphi(B)-\varphi(A)=0-0=0$.

**Respuesta:** $0$. Ojo: no da cero "por ser conservativo" (la curva no es cerrada), da cero porque $\varphi$ vale lo mismo en los dos extremos.

</details>

</details>

<details>
<summary>🟠 <strong>3.E (2024-07-30 P4)</strong> — Trabajo de G = (y·e^(xy) − z·sen(xz), x·e^(xy), −x·sen(xz)) sobre X(t) = (cos t, sen t, t), t ∈ [0, 2π]. Justificar claramente.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — cruzadas.** $P'_y=e^{xy}+xye^{xy}=Q'_x$ ✓. $P'_z=-\operatorname{sen}(xz)-xz\cos(xz)=R'_x$ ✓. $Q'_z=0=R'_y$ ✓. $\vec G\in C^1(\mathbb R^3)$: conservativo.

**Paso 2 — potencial.** $\varphi=\int\big(ye^{xy}-z\operatorname{sen}(xz)\big)dx=e^{xy}+\cos(xz)+c(y,z)$. En $y$: $xe^{xy}+c'_y=xe^{xy}\Rightarrow c=d(z)$. En $z$: $-x\operatorname{sen}(xz)+d'(z)=-x\operatorname{sen}(xz)\Rightarrow d'=0$.

$$
\varphi=e^{xy}+\cos(xz)
$$

**Paso 3 — extremos.** $A=X(0)=(1,0,0)$, $B=X(2\pi)=(1,0,2\pi)$.

**Paso 4.** $\varphi(B)-\varphi(A)=\big(1+\cos2\pi\big)-\big(1+\cos0\big)=2-2=0$.

**Respuesta:** el trabajo es $0$. (Coincide con `resueltos/2024-07-30_resuelto.pdf`; esa resolución no verifica la componente $z$ del potencial: vos sí.)

</details>

</details>

<details>
<summary>🟠 <strong>3.F (2025-12-16 T1b)</strong> — V/F: la circulación de f = (cos(x²) + y², sen(y²) + 2xy) a lo largo de cualquier circunferencia de radio r es nula.</summary>

<details>
<summary><strong>Resolución</strong></summary>

$\vec f\in C^1(\mathbb R^2)$ y $Q'_x-P'_y=2y-2y=0$ en todo el plano.

**Camino 1 (Green):** toda circunferencia es la frontera de un disco $D$ contenido en el dominio; $\oint_{C^+}\vec f\cdot d\vec s=\iint_D0\,dx\,dy=0$.

**Camino 2 (conservativo):** cruzadas iguales + dominio $\mathbb R^2$ simplemente conexo ⇒ conservativo ⇒ circulación nula por toda curva cerrada.

**Verdadero.** Fijate que $\cos(x^2)$ y $\operatorname{sen}(y^2)$ no tienen primitiva elemental: no se puede (ni hace falta) escribir el potencial.

</details>

</details>

<details>
<summary>🟠 <strong>3.G (2024-12-10 T2b)</strong> — Comprobar que ∮_C (x·f(x²+y²) i + y·f(x²+y²) j)·dr = 0 para toda curva C plana, cerrada, suave, orientada positivamente.</summary>

<details>
<summary><strong>Resolución</strong></summary>

El inciso a) pedía definir campo de gradiente y demostrar la independencia de la trayectoria (§9.3): la idea es usarlo.

**Paso 1 — exhibo un potencial.** Sea $G$ una primitiva de $f$ ($G'=f$; existe si $f$ es continua). Defino

$$
\varphi(x,y)=\tfrac12\,G(x^2+y^2)
$$

Por regla de la cadena, $\varphi'_x=\tfrac12f(x^2+y^2)\cdot2x=x\,f(x^2+y^2)$ y $\varphi'_y=y\,f(x^2+y^2)$. O sea $\nabla\varphi=\vec F$: el campo es un campo de gradientes.

**Paso 2.** Por la independencia de la trayectoria, $\oint_C\vec F\cdot d\vec r=\varphi(B)-\varphi(A)$ con $A=B$ (curva cerrada) $=0$.

**Camino alternativo (si $f\in C^1$):** $Q'_x-P'_y=y\,f'\cdot2x-x\,f'\cdot2y=0$; por Green, $\oint_{C^+}\vec F\cdot d\vec r=\iint_D0=0$.

</details>

</details>

<details>
<summary>⚪ <strong>3.H (2025-02-25 P4 y 2025-12-16 P3)</strong> — Flujos donde el campo viene dado como "conservativo con potencial U" o "f = ∇φ". Son ítems de flujo; acá solo el paso que toca este tema.</summary>

<details>
<summary><strong>Resolución (corta)</strong></summary>

Lo único de este tema es **pasar del potencial al campo**: $\vec f=\nabla U$. Después es un flujo (se desarrolla en la guía de flujo).

**`2025-02-25 P4`** — $U=xy+z^2+C$, $S$ = frontera de $y\ge x^2+z^2$, $y\le4$, flujo saliente. $\vec f=\nabla U=(y,\ x,\ 2z)$; $\operatorname{div}\vec f=0+0+2=2$. Por Gauss, flujo $=2\cdot\text{vol}$. El cuerpo es un paraboloide de eje $y$ con base de radio $2$ y altura $4$: $\text{vol}=\tfrac12\pi\cdot2^2\cdot4=8\pi$. **Flujo saliente $=16\pi$.**

**`2025-12-16 P3`** — $\varphi=x^2y+y^2z$, superficie abierta $x=4-y^2-z^2$, $x\ge0$. $\vec f=\nabla\varphi=(2xy,\ x^2+2yz,\ y^2)$. Con normal hacia $x^+$: $N=(1,\ 2y,\ 2z)$ y $\vec f\cdot N=2xy+2x^2y+4y^2z+2y^2z$. Cada término es impar en $y$ o impar en $z$, y la proyección $y^2+z^2\le4$ es simétrica: **flujo $=0$** (con cualquiera de las dos orientaciones).

</details>

</details>

---

## 4. "Hallar $g$ para que el campo sea conservativo" (termina en una EDO)

### 4.1 La idea

El campo trae una función desconocida $g(x)$ y su derivada $g'(x)$. Pedir que sea conservativo (o que "el trabajo a lo largo de toda curva cerrada sea nulo", que es lo mismo) es pedir $P'_y=Q'_x$. Al derivar $Q$ respecto de $x$ aparece $g''$: queda una **EDO de 2º orden** en $g$. El dato $\vec f(0,1)=(\dots)$ da $g(0)$ y $g'(0)$.

### 4.2 Receta

1. Escribí $P'_y$ y $Q'_x$ (derivando $g$ como función de $x$).
2. Igualá: los términos sin $g$ suelen cancelarse y queda $g''+a\,g'+b\,g=h(x)$.
3. Resolvé: homogénea por ecuación característica + particular por coeficientes indeterminados (la teoría, y el caso de resonancia, están en la **guía 03**).
4. Evaluá el campo en el punto dato: una componente da $g(0)$, la otra $g'(0)$.
5. Sistema $2\times2$ para las constantes. **Verificá** reemplazando.

Con el mismo esquema: "circulación $=k\cdot$área$(D)$ para toda $D$" es $Q'_x-P'_y\equiv k$ (ver **5.E**).

### 4.3 Qué dejar escrito

"$\vec f$ conservativo en $\mathbb R^2$ (simplemente conexo), $\vec f\in C^1$ ⇔ $P'_y=Q'_x$", la EDO, la solución general, cómo salen $g(0)$ y $g'(0)$ del dato, y $g$ recuadrada.

### Ejemplo guiado 5 — `2026-07-14 P4`

> Hallar $g$ tal que $\vec f(x,y)=\big(y^2+4y\,g(x),\ 2xy-4x^2+g'(x)\big)$ sea conservativo y $\vec f(0,1)=(13,4)$.

**Paso 1 — condición.** $P'_y=2y+4g(x)$ y $Q'_x=2y-8x+g''(x)$. Igualo:

$$
2y+4g=2y-8x+g''\quad\Longrightarrow\quad g''-4g=8x
$$

**Paso 2 — homogénea.** $r^2-4=0\Rightarrow r=\pm2$: $g_H=C_1e^{2x}+C_2e^{-2x}$.

**Paso 3 — particular.** El término independiente es un polinomio de grado 1: pruebo $g_p=ax+b$ (no hay resonancia, $r=0$ no es raíz). $g_p''=0$, entonces $-4ax-4b=8x\Rightarrow a=-2,\ b=0$. $g_p=-2x$.

$$
g(x)=C_1e^{2x}+C_2e^{-2x}-2x
$$

**Paso 4 — datos.** $P(0,1)=1+4g(0)=13\Rightarrow g(0)=3$. $Q(0,1)=0-0+g'(0)=4\Rightarrow g'(0)=4$.

**Paso 5 — constantes.** $g(0)=C_1+C_2=3$. $g'(x)=2C_1e^{2x}-2C_2e^{-2x}-2\Rightarrow g'(0)=2C_1-2C_2-2=4\Rightarrow C_1-C_2=3$. Entonces $C_1=3$, $C_2=0$.

$$
g(x)=3e^{2x}-2x
$$

**Verificación:** $g''-4g=12e^{2x}-12e^{2x}+8x=8x$ ✓; $\vec f(0,1)=(1+12,\ 6-2)=(13,4)$ ✓.

**Yapa (el ítem está tagueado con función potencial, por si la piden):** con esa $g$, $P=y^2+12ye^{2x}-8xy$ y $Q=2xy-4x^2+6e^{2x}-2$; integrando, $\varphi=xy^2-4x^2y+6ye^{2x}-2y+C$.

### Tu turno 4

<details>
<summary>🟠 <strong>4.A (2024-12-17 P1)</strong> — f(x,y) = (3 − g(x)·y, g′(x) − 2·sen x): hallar g ∈ C²(R) para que el trabajo de f a lo largo de toda curva simple cerrada suave sea nulo, con f(0,1) = (3,0).</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** Trabajo nulo por toda curva cerrada ⇔ $\vec f$ conservativo. Con $\vec f\in C^1(\mathbb R^2)$: $P'_y=Q'_x$.

$P'_y=-g(x)$ y $Q'_x=g''(x)-2\cos x$. Igualo: $g''+g=2\cos x$.

**Paso 2 — homogénea.** $r^2+1=0\Rightarrow r=\pm i$: $g_H=C_1\cos x+C_2\operatorname{sen}x$.

**Paso 3 — particular (resonancia).** $2\cos x$ ya es solución de la homogénea, así que el candidato lleva una $x$: $g_p=x\,(A\cos x+B\operatorname{sen}x)$. Derivando dos veces y sumando: $g_p''+g_p=-2A\operatorname{sen}x+2B\cos x=2\cos x\Rightarrow A=0,\ B=1$. $g_p=x\operatorname{sen}x$.

**Paso 4 — datos.** $P(0,1)=3-g(0)=3\Rightarrow g(0)=0$. $Q(0,1)=g'(0)-0=0\Rightarrow g'(0)=0$.

**Paso 5.** $g(0)=C_1=0$. $g'(x)=C_2\cos x+\operatorname{sen}x+x\cos x\Rightarrow g'(0)=C_2=0$.

$$
g(x)=x\operatorname{sen}x
$$

**Verificación:** $g''=2\cos x-x\operatorname{sen}x$, y $g''+g=2\cos x$ ✓.

</details>

</details>

---

## 5. Green: circulación por una curva plana cerrada

### 5.1 La idea en criollo

El teorema de Green cambia una integral **sobre el borde** de una región plana por una integral doble **sobre la región**:

$$
\oint_{C^+}\vec f\cdot d\vec s=\iint_D\big(Q'_x-P'_y\big)\,dx\,dy
$$

con $\vec f=(P,Q)\in C^1$, $D$ un recinto compacto del plano y $C$ su curva frontera, cerrada, suave a trozos, **orientada positivamente** (antihoraria). El integrando $Q'_x-P'_y$ es el "rotor en el plano" del apunte 09.

Por qué la cátedra lo usa tanto: al derivar **mueren las partes feas del campo**. Un $e^{x^2}$ o un $\operatorname{sen}(x^2)$ que está en $P$ y depende solo de $x$ desaparece al hacer $P'_y$; una $g(y)$ desconocida o un $e^{y^2}$ en $Q$ desaparece al hacer $Q'_x$. Lo que queda es un polinomio corto, muchas veces una **constante**.

### 5.2 Receta

1. **Identificá $P$ y $Q$** y calculá $Q'_x-P'_y$. Si te dan la matriz jacobiana $D\vec f=\begin{pmatrix}P'_x&P'_y\\ Q'_x&Q'_y\end{pmatrix}$, leé $P'_y$ (fila 1, columna 2) y $Q'_x$ (fila 2, columna 1); la diagonal no se usa.
2. **Dibujá $D$**: completá cuadrados, buscá las intersecciones de las curvas del borde y marcá la flecha antihoraria.
3. **Si $Q'_x-P'_y=k$ constante:** la circulación es $k\cdot\text{área}(D)$. No integres: usá el área conocida (tabla de abajo) o una integral simple.
4. **Si no es constante:** integrá sobre $D$. Disco o medio disco → polares (centradas en el centro del disco si está corrido); elipse → polares elípticas $x=a\rho\cos\theta$, $y=b\rho\operatorname{sen}\theta$, $\lvert J\rvert=ab\rho$; región entre dos gráficas → cartesianas. Aprovechá simetrías: $\iint_D x\,dx\,dy=\bar x\cdot\text{área}(D)$.
5. **Orientación:** Green da la antihoraria. Si el enunciado pide "sentido negativo" u "horario", **cambiá el signo** al final. Si te deja elegir, elegí la antihoraria y escribilo.

| Región | Área |
|---|---|
| disco de radio $R$ (medio: la mitad; cuarto: un cuarto) | $\pi R^2$ |
| elipse de semiejes $a$, $b$ | $\pi ab$ |
| triángulo de base $b$ y altura $h$ | $\tfrac12bh$ |
| entre $y=g_1(x)$ (abajo) e $y=g_2(x)$ (arriba), de $x_1$ a $x_2$ | $\int_{x_1}^{x_2}\big(g_2-g_1\big)\,dx$ |

### 5.3 Errores que cuestan el ítem

- **Restar al revés**: es $Q'_x-P'_y$, "la segunda derivada en $x$ menos la primera derivada en $y$".
- **Olvidarse del sentido** cuando piden el negativo (`2025-12-09 P3`, `2024-03-05 T1a`).
- Integrar sobre el **disco entero** cuando la región es medio disco o un cuarto.
- No ver que $x^2+y^2\le2x$ es un disco **corrido** (centro $(1,0)$): en polares comunes los límites se complican; conviene $x=1+\rho\cos\theta$.
- Aplicar Green a una curva **abierta** sin cerrarla (eso es §7).
- Intentar integrar $e^{x^2}$ por definición. Si aparece, es la señal de que hay que usar Green.

### 5.4 Qué dejar escrito en la hoja

1. "$\vec f=(P,Q)\in C^1(\mathbb R^2)$ (y si hay una desconocida: porque $g\in C^1$); $D$ recinto compacto con frontera $C$ cerrada, suave a trozos ⇒ vale el **teorema de Green**."
2. $Q'_x-P'_y$ con la cuenta a la vista.
3. El **gráfico de $D$ con las flechas** y la palabra "antihorario" (o "$C^+$"). En las dos resoluciones corregidas por la cátedra el sentido está escrito sobre el dibujo.
4. La integral doble con sus límites y el resultado recuadrado, aclarando el sentido: "$\oint_{C^+}\vec f\cdot d\vec s=\dots$".

![Cuatro regiones de Green de los finales: cuarto de elipse, medio disco corrido, triángulo bajo la solución de una EDO y elipse ortogonal a una familia de curvas](../img/02-fig2-regiones-green.png)

### Ejemplo guiado 6 — `2026-07-28 P2`

> Circulación de $\vec f=\big(e^{x^2}-y,\ \tfrac{x^4}{4}+e^{y}\big)$ a lo largo de la frontera de $D:\ 9x^2+y^2\le9,\ x\ge0,\ y\ge0$, en sentido antihorario.

**Paso 1 — por qué Green.** $e^{x^2}$ no tiene primitiva elemental: por definición no sale. La curva es plana y cerrada (frontera de $D$) y $\vec f\in C^1(\mathbb R^2)$: Green.

**Paso 2 — integrando.** $Q'_x=x^3$ y $P'_y=-1$:

$$
Q'_x-P'_y=x^3+1
$$

**Paso 3 — región.** $9x^2+y^2\le9\iff x^2+\tfrac{y^2}{9}\le1$: elipse de semiejes $a=1$ (en $x$) y $b=3$ (en $y$). Con $x\ge0$, $y\ge0$ queda **un cuarto** (panel de arriba a la izquierda de la figura). Área $=\tfrac14\pi\cdot1\cdot3=\tfrac{3\pi}{4}$.

**Paso 4 — integral.** La parte del $1$ es el área. Para $x^3$ uso polares elípticas $x=\rho\cos\theta$, $y=3\rho\operatorname{sen}\theta$, $\lvert J\rvert=3\rho$, con $\rho\in[0,1]$, $\theta\in[0,\tfrac{\pi}{2}]$:

$$
\iint_D x^3\,dx\,dy=\int_0^{\pi/2}\cos^3\theta\,d\theta\cdot\int_0^1 3\rho^4\,d\rho=\frac23\cdot\frac35=\frac25
$$

(usé $\int_0^{\pi/2}\cos^3\theta\,d\theta=\tfrac23$).

**Paso 5 — resultado.** El enunciado pide sentido antihorario, que es el de Green:

$$
\oint_{C^+}\vec f\cdot d\vec s=\frac{3\pi}{4}+\frac25\approx2{,}756
$$

(Verificado con la integral directa numérica sobre los tres tramos del borde.)

### Ejemplo guiado 7 — `2025-12-09 P3` (sentido negativo, disco corrido)

> Circulación de $\vec f=\big(-3y+xe^{-2x},\ ye^{-3y+1}-3x+x^2\big)$ a lo largo de la frontera de $D:\ x^2+y^2\le2x,\ y\ge x-1$, en sentido **negativo**.

**Paso 1 — integrando.** $Q'_x=-3+2x$ y $P'_y=-3$: $\ Q'_x-P'_y=2x$. Los términos $xe^{-2x}$ e $ye^{-3y+1}$ murieron.

**Paso 2 — región.** $x^2+y^2\le2x\iff(x-1)^2+y^2\le1$: disco de centro $(1,0)$ y radio $1$. La recta $y=x-1$ **pasa por el centro**, así que $y\ge x-1$ deja **medio disco**, el de arriba a la izquierda de la recta (panel de arriba a la derecha de la figura).

**Paso 3 — polares centradas en $(1,0)$.** $x=1+\rho\cos\theta$, $y=\rho\operatorname{sen}\theta$, $\lvert J\rvert=\rho$. La condición $y\ge x-1$ es $\rho\operatorname{sen}\theta\ge\rho\cos\theta$, o sea $\theta\in\big[\tfrac{\pi}{4},\tfrac{5\pi}{4}\big]$; $\rho\in[0,1]$.

$$
\iint_D2x\,dx\,dy=\int_{\pi/4}^{5\pi/4}\!\!\int_0^1 2\,(1+\rho\cos\theta)\,\rho\,d\rho\,d\theta=2\left[\frac12\cdot\pi+\frac13\Big(\operatorname{sen}\tfrac{5\pi}{4}-\operatorname{sen}\tfrac{\pi}{4}\Big)\right]=\pi-\frac{2\sqrt2}{3}
$$

**Paso 4 — sentido.** Eso es la circulación **antihoraria**. Piden la negativa (horaria): cambio el signo.

$$
\oint_{C^-}\vec f\cdot d\vec s=\frac{2\sqrt2}{3}-\pi\approx-2{,}199
$$

(Verificado con la integral directa numérica sobre el arco y el segmento.)

### Tu turno 5

<details>
<summary>🔴 <strong>5.A (2026-03-03 T1b)</strong> — Circulación de F a lo largo de la frontera de la región y ≥ x² − 2x, y ≤ 2x, sabiendo que DF = ((5y, 5x), (2x, 4y)); indicar la orientación.</summary>

**Enunciado en limpio:** $D\vec F=\begin{pmatrix}5y&5x\\ 2x&4y\end{pmatrix}$, región entre la parábola $y=x^2-2x$ y la recta $y=2x$. (El inciso a) pedía enunciar Green y deducir la fórmula del área: §9.1.)

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — leo la jacobiana.** Fila 1 $=(P'_x,P'_y)$, fila 2 $=(Q'_x,Q'_y)$: $P'_y=5x$, $Q'_x=2x$.

$$
Q'_x-P'_y=2x-5x=-3x
$$

**Paso 2 — región.** $x^2-2x=2x\Rightarrow x=0$ o $x=4$. En $[0,4]$ la recta va por arriba. $D:\ 0\le x\le4,\ x^2-2x\le y\le2x$.

**Paso 3.**

$$
\iint_D-3x\,dx\,dy=-3\int_0^4x\,(4x-x^2)\,dx=-3\left[\frac{4x^3}{3}-\frac{x^4}{4}\right]_0^4=-3\left(\frac{256}{3}-64\right)=-64
$$

**Respuesta:** $\oint_{C^+}\vec F\cdot d\vec s=-64$, con la frontera recorrida en **sentido antihorario** (por la parábola de $(0,0)$ a $(4,8)$ y vuelta por la recta). En sentido horario sería $+64$.

</details>

</details>

<details>
<summary>🟠 <strong>5.B (2024-12-03 T2b)</strong> — Con Df = ((6xy+1, 3x²+3), (3x², 2y)), circulación de f por la frontera del triángulo de vértices (−1,0), (2,0), (0,3) en sentido positivo.</summary>

<details>
<summary><strong>Resolución</strong></summary>

$P'_y=3x^2+3$ y $Q'_x=3x^2$: $\ Q'_x-P'_y=-3$, **constante**.

Triángulo: base de $-1$ a $2$ sobre el eje $x$ (largo $3$), altura $3$: área $=\tfrac12\cdot3\cdot3=\tfrac92$.

$$
\oint_{C^+}\vec f\cdot d\vec s=-3\cdot\frac92=-\frac{27}{2}
$$

(El inciso a) pedía deducir la fórmula del área con Green: §9.1.)

</details>

</details>

<details>
<summary>🟠 <strong>5.C (2025-02-25 P1)</strong> — Trabajo de f = (H(x) + 6, x² + M(y)), con H, M ∈ C¹(R), a lo largo de la frontera de D: (x−1)² + y² ≤ 1, x ≥ 1; indicar la orientación.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** $\vec f\in C^1(\mathbb R^2)$ porque $H,M\in C^1$. $Q'_x=2x$ ($M(y)$ no depende de $x$) y $P'_y=0$ ($H(x)$ no depende de $y$): $\ Q'_x-P'_y=2x$.

**Paso 2 — región.** Disco de centro $(1,0)$ y radio $1$; $x\ge1$ deja la **mitad derecha**. Polares centradas: $x=1+\rho\cos\theta$, $\theta\in[-\tfrac{\pi}{2},\tfrac{\pi}{2}]$, $\rho\in[0,1]$.

**Paso 3.**

$$
\iint_D2x\,dx\,dy=\int_{-\pi/2}^{\pi/2}\!\!\int_0^12\,(1+\rho\cos\theta)\,\rho\,d\rho\,d\theta=2\left[\frac12\cdot\pi+\frac13\cdot2\right]=\pi+\frac43
$$

**Respuesta:** $\pi+\tfrac43\approx4{,}475$ con la frontera recorrida en **sentido antihorario** (subiendo por el arco de $(1,-1)$ a $(1,1)$ y bajando por el segmento $x=1$). (Verificado por definición con $H=\operatorname{sen}x$, $M=e^y$.)

</details>

</details>

<details>
<summary>🟠 <strong>5.D (2024-03-05 T1a)</strong> — V/F: la circulación de f = (y² − g(y−x), y² + g(y−x)), g ∈ C¹, a lo largo de la frontera de D: x ≥ y², x ≤ 2 − y², recorrida en sentido negativo, es 3√2.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** Por la regla de la cadena, $P'_y=2y-g'(y-x)$ y $Q'_x=g'(y-x)\cdot(-1)=-g'(y-x)$.

$$
Q'_x-P'_y=-g'(y-x)-2y+g'(y-x)=-2y
$$

**Paso 2 — región.** Las parábolas $x=y^2$ y $x=2-y^2$ se cortan en $y^2=1$, $y=\pm1$. $D:\ -1\le y\le1,\ y^2\le x\le2-y^2$, **simétrica respecto del eje $x$**.

**Paso 3.** $\displaystyle\iint_D-2y\,dx\,dy=\int_{-1}^1-2y\,(2-2y^2)\,dy=\int_{-1}^1(4y^3-4y)\,dy=0$ (integrando impar en intervalo simétrico).

**Paso 4.** La circulación antihoraria es $0$; la negativa, $-0=0$. No es $3\sqrt2$: **Falso**. (Coincide con `resueltos/2024-03-05_resuelto.pdf`.)

</details>

</details>

<details>
<summary>🟠 <strong>5.E (2026-02-24 P2)</strong> — f ∈ C¹, f(x,y) = (y·h′(x), h′(x) + 2h(x)) con f(0,1) = (2,2): determinar h(x) usando Green para que la circulación en sentido positivo por la frontera de una región D sea 4·área(D).</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — qué significa.** Por Green, $\oint_{C^+}\vec f\cdot d\vec s=\iint_D(Q'_x-P'_y)\,dx\,dy$. Para que eso sea $4\cdot\text{área}(D)=\iint_D4\,dx\,dy$ en cualquier región, pido $Q'_x-P'_y\equiv4$.

**Paso 2 — la EDO.** $Q'_x=h''+2h'$ y $P'_y=h'$:

$$
h''+2h'-h'=4\quad\Longrightarrow\quad h''+h'=4
$$

**Paso 3 — homogénea.** $r^2+r=0\Rightarrow r=0,\ r=-1$: $h_H=C_1+C_2e^{-x}$.

**Paso 4 — particular (resonancia escondida).** El término independiente es una constante y las constantes ya son solución de la homogénea ($r=0$): el candidato es $h_p=Ax$. $h_p''+h_p'=A=4$. $h_p=4x$.

$$
h(x)=C_1+C_2e^{-x}+4x
$$

**Paso 5 — datos.** $P(0,1)=1\cdot h'(0)=2\Rightarrow h'(0)=2$. $Q(0,1)=h'(0)+2h(0)=2\Rightarrow h(0)=0$.

**Paso 6.** $h(0)=C_1+C_2=0$. $h'(x)=-C_2e^{-x}+4\Rightarrow h'(0)=-C_2+4=2\Rightarrow C_2=2$, $C_1=-2$.

$$
h(x)=4x-2+2e^{-x}
$$

**Verificación:** $h'=4-2e^{-x}$, $h''=2e^{-x}$, $h''+h'=4$ ✓; $h(0)=0$, $h'(0)=2$ ✓.

Nota: hasta el 2026-12-07 el índice y `repaso/practica-edo1.md` (ejercicio K) tenían la primera componente como $y\,h(x)$, un error de transcripción que daba raíces $-1\pm\sqrt2$. Ya están corregidos; el enunciado bueno es este.

</details>

</details>

---

## 6. Green cuando el borde de la región sale de otro tema

### 6.1 La idea

Es el formato "dos temas en un práctico" de las **dos últimas mesas**. El Green en sí es trivial (el integrando da constante); lo que te toman es **encontrar la región**: una de las curvas del borde es la solución de una ecuación diferencial o la curva ortogonal a una familia. Si ese paso previo sale mal, se cae todo el ejercicio.

### 6.2 Receta

1. **Mirá primero $Q'_x-P'_y$.** Si da una constante $k$, ya sabés que la respuesta es $k\cdot\text{área}(D)$ y que solo necesitás el área.
2. **Resolvé el paso previo completo** y escribí la curva explícita:
   - *EDO de 2º orden con condiciones iniciales:* homogénea (ecuación característica) + particular (coeficientes indeterminados) + condiciones sobre la solución **completa**.
   - *"Recta tangente $y=mx+c$ en $(x_0,y_0)$":* significa $y(x_0)=mx_0+c$ **y** $y'(x_0)=m$.
   - *Curva del haz ortogonal a una familia:* derivá la familia, **eliminá la constante**, invertí la pendiente ($y'_\perp=-1/y'$), resolvé (separable) y ajustá con el punto.
3. **Dibujá la región** con todas las curvas del borde, buscá las intersecciones y calculá el área.
4. Multiplicá, indicá la orientación.

La teoría de las EDO y de las trayectorias ortogonales está en la **guía 03**; acá los pasos previos están resueltos completos.

### 6.3 Qué dejar escrito

El paso previo **con su verificación** (reemplazar la solución en la EDO y en las condiciones lleva una línea y te asegura la región), el gráfico de $D$ con la flecha, el teorema con sus hipótesis y "$\oint_{C^+}=k\cdot\text{área}(D)$".

### Ejemplo guiado 8 — `2026-09-29 P4` (el borde es la solución de una EDO de 2º orden)

> Circulación de $\vec f=\big(y^2+\operatorname{sen}(x^2),\ 2xy+x+e^{y^2}\big)$ a lo largo de la frontera de $D$ en sentido antihorario, siendo $D$ la región acotada del primer cuadrante delimitada por el eje $x$, la recta $x=3$ y el gráfico de $y=\varphi(x)$, solución de $y''+y'-2y=-2x+1$ con $\varphi(0)=0$, $\varphi'(0)=1$.

**Paso 1 — el integrando.** $\vec f\in C^1(\mathbb R^2)$. $Q'_x=2y+1$ y $P'_y=2y$:

$$
Q'_x-P'_y=1
$$

Entonces $\oint_{C^+}\vec f\cdot d\vec s=\iint_D1\,dx\,dy=\text{área}(D)$. Solo falta $D$.

**Paso 2 — la EDO: homogénea.** $r^2+r-2=0\Rightarrow r=1,\ r=-2$: $y_H=C_1e^{x}+C_2e^{-2x}$.

**Paso 3 — particular.** Segundo miembro polinomio de grado 1 → $y_p=Ax+B$ (sin resonancia). $y_p'=A$, $y_p''=0$:

$$
0+A-2(Ax+B)=-2x+1\ \Rightarrow\ -2A=-2,\quad A-2B=1\ \Rightarrow\ A=1,\ B=0
$$

$y_p=x$ y la general es $y=C_1e^{x}+C_2e^{-2x}+x$.

**Paso 4 — condiciones (sobre la solución completa).** $y(0)=C_1+C_2=0$. $y'(x)=C_1e^x-2C_2e^{-2x}+1\Rightarrow y'(0)=C_1-2C_2+1=1\Rightarrow C_1=2C_2$. Junto con $C_1=-C_2$: $C_1=C_2=0$.

$$
\varphi(x)=x
$$

**Verificación:** $0+1-2x=-2x+1$ ✓, $\varphi(0)=0$ ✓, $\varphi'(0)=1$ ✓. (Que las exponenciales desaparezcan no es un error: el enunciado está armado para que la curva sea una recta.)

**Paso 5 — la región.** Eje $x$ ($y=0$), recta $x=3$ y recta $y=x$: triángulo de vértices $(0,0)$, $(3,0)$, $(3,3)$ (panel de abajo a la izquierda de la figura). Área $=\tfrac12\cdot3\cdot3=\tfrac92$.

**Paso 6 — resultado.**

$$
\oint_{C^+}\vec f\cdot d\vec s=1\cdot\frac92=\frac92
$$

con la frontera recorrida en sentido antihorario: $(0,0)\to(3,0)\to(3,3)\to(0,0)$. (Verificado con la integral directa numérica sobre los tres lados.)

### Ejemplo guiado 9 — `2026-12-01 P4` (el borde es una trayectoria ortogonal)

> Circulación de $\vec f=\big(3y,\ 5x+g(y)\big)$, $g\in C^1$, a lo largo de la frontera del recinto $D$ encerrado por la curva del haz ortogonal a la familia $y^2=Cx^4$ que pasa por $(1,1)$; indicar la orientación elegida.

**Paso 1 — el integrando.** $\vec f\in C^1(\mathbb R^2)$ porque $g\in C^1$. $Q'_x=5$ ($g(y)$ no depende de $x$) y $P'_y=3$:

$$
Q'_x-P'_y=2\quad\Longrightarrow\quad\oint_{C^+}\vec f\cdot d\vec s=2\cdot\text{área}(D)
$$

**Paso 2 — pendiente de la familia dada.** Derivo $y^2=Cx^4$ respecto de $x$: $2y\,y'=4Cx^3$. **Elimino la constante** con $C=\dfrac{y^2}{x^4}$:

$$
2y\,y'=\frac{4y^2}{x}\quad\Longrightarrow\quad y'=\frac{2y}{x}
$$

**Paso 3 — familia ortogonal.** Pendiente inversa y de signo contrario:

$$
y'=-\frac{x}{2y}\ \Longrightarrow\ 2y\,dy=-x\,dx\ \Longrightarrow\ y^2=-\frac{x^2}{2}+K\ \Longrightarrow\ x^2+2y^2=K'
$$

**Paso 4 — la que pasa por $(1,1)$.** $1+2=3$:

$$
x^2+2y^2=3\iff\frac{x^2}{3}+\frac{y^2}{3/2}=1
$$

Es una **elipse** de semiejes $a=\sqrt3$ y $b=\sqrt{3/2}$ (panel de abajo a la derecha de la figura): curva cerrada, encierra un recinto.

**Paso 5 — área.** $\text{área}(D)=\pi ab=\pi\sqrt3\cdot\sqrt{\tfrac32}=\dfrac{3\pi}{\sqrt2}=\dfrac{3\sqrt2\,\pi}{2}$.

**Paso 6 — resultado.**

$$
\oint_{C^+}\vec f\cdot d\vec s=2\cdot\frac{3\sqrt2\,\pi}{2}=3\sqrt2\,\pi\approx13{,}33
$$

**Orientación elegida:** antihoraria (positiva), por ejemplo $\vec\lambda(t)=\big(\sqrt3\cos t,\ \sqrt{3/2}\,\operatorname{sen}t\big)$, $t\in[0,2\pi]$. Con la horaria daría $-3\sqrt2\,\pi$. (Verificado por definición con $g=\operatorname{sen}y$.)

### Tu turno 6

<details>
<summary>🔴 <strong>6.A (2024-05-10 P1)</strong> — Circulación ∮ F·dr con F(x,y) = (x + 2y, g(y) − x), g ∈ C¹, siendo C_F la frontera del recinto limitado por y = 2x + 1 y la curva solución de 2xy dx − y dy = 0 cuya recta tangente en (1, y₀) es y = 2x. Indicar en un gráfico el sentido.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — integrando.** $Q'_x=-1$, $P'_y=2$: $\ Q'_x-P'_y=-3$ (y $g$ desaparece).

**Paso 2 — la EDO.** $2xy\,dx-y\,dy=0\iff y\,(2x\,dx-dy)=0$. Descartando $y\equiv0$: $dy=2x\,dx\Rightarrow y=x^2+C$.

**Paso 3 — la condición.** El punto $(1,y_0)$ está sobre la recta tangente $y=2x$: $y_0=2$. Entonces $y(1)=1+C=2\Rightarrow C=1$. (Chequeo de pendiente: $y'(1)=2\cdot1=2$ ✓.) La curva es $y=x^2+1$.

**Paso 4 — región.** $x^2+1=2x+1\Rightarrow x=0$ o $x=2$; en $[0,2]$ la recta va por arriba. Puntos de corte $(0,1)$ y $(2,5)$.

$$
\text{área}(D)=\int_0^2\big[(2x+1)-(x^2+1)\big]\,dx=\int_0^2(2x-x^2)\,dx=4-\frac83=\frac43
$$

**Paso 5.**

$$
\oint_{C^+}\vec F\cdot d\vec r=-3\cdot\frac43=-4
$$

con sentido **antihorario** (por la parábola de $(0,1)$ a $(2,5)$ y vuelta por la recta). Coincide con las dos resoluciones de `resueltos/` (la `-b`, corregida por la cátedra, tiene "B" en este ítem y escribe "antihorario" sobre el gráfico). Verificado por definición con $g=e^y$.

</details>

</details>

---

## 7. Green con curva abierta: cerrar con un segmento

### 7.1 La idea

Te piden la integral de línea sobre una curva plana **abierta** (una semicircunferencia, un arco de parábola) que empieza y termina sobre el eje $x$, y el campo no se puede integrar por definición porque trae una función desconocida o porque directamente no te lo dan entero. La salida: **agregás el segmento que falta** para cerrar la curva, aplicás Green a la curva cerrada y **restás** lo que aporta el segmento, que es fácil.

$$
\underbrace{\int_C\vec f\cdot d\vec s+\int_L\vec f\cdot d\vec s}_{\text{curva cerrada }C\cup L\text{, antihoraria}}=\iint_D(Q'_x-P'_y)\,dx\,dy\quad\Longrightarrow\quad\int_C\vec f\cdot d\vec s=\iint_D(Q'_x-P'_y)\,dx\,dy-\int_L\vec f\cdot d\vec s
$$

![A la izquierda el arco de parábola de 2026-07-14 P3 cerrado con un segmento del eje x; a la derecha la semicircunferencia de 2026-05-19 T1b](../img/02-fig1-cerrar-curva.png)

### 7.2 Receta

1. **Dibujá $C$ con su sentido** (de dónde a dónde). Agregá el segmento $L$ que va del punto final de $C$ al punto inicial, así $C\cup L$ es cerrada.
2. **Chequeá que $C\cup L$ quede antihoraria** (la región a la izquierda al caminar). Si queda horaria, la integral doble va con signo menos.
3. Green sobre $D$ (la región encerrada): $\iint_D(Q'_x-P'_y)\,dx\,dy$.
4. **El segmento:** sobre el eje $x$ es $y=0$ y $dy=0$, así que solo queda $\int_L\vec f\cdot d\vec s=\int_{x_{\text{inicial}}}^{x_{\text{final}}}P(x,0)\,dx$, con los límites **en el sentido en que se recorre $L$**. La componente $Q$ no interviene. Por eso los enunciados dan "$\vec f(x,0)=(x^2,6x)$" o "la integral a lo largo del eje $x$ vale $-1/3$": es el dato para este paso.
5. Despejá $\int_C$.

### 7.3 Errores que cuestan el ítem

- Recorrer $L$ en el sentido equivocado (cambia el signo de lo que restás). Si te dan la integral por el eje "de $(2,0)$ a $(-2,0)$" y tu $L$ va de $(-2,0)$ a $(2,0)$, **cambiá el signo del dato**.
- Olvidarse de restar el segmento y entregar la integral doble como respuesta.
- Usar un área equivocada: en `2026-05-19 T1b` el radio es $2$ ($x^2+y^2=4$), el semidisco tiene área $2\pi$.
- Querer usar la $Q(x,0)$ del dato: no hace falta, $dy=0$.

### 7.4 Qué dejar escrito

"$C$ es abierta; agrego el segmento $L$ de … a …; $C_F=C\cup L$ es cerrada, suave a trozos, orientada positivamente; $D$ es la región compacta que encierra; $\vec f\in C^1$ ⇒ Green", el gráfico con las dos flechas, las dos integrales por separado y el despeje.

### Ejemplo guiado 10 — `2026-07-14 P3`

> Sea $h\in C^1$ y $\vec f=\big(x^2-y^2,\ h(y)\big)$. Circulación a lo largo de $C:\ y=4x-x^2$, $y\ge0$, desde $(4,0)$ hasta $(0,0)$.

**Paso 1 — por qué no sale directo.** $h$ es desconocida. La curva es abierta: la cierro.

**Paso 2 — cierro.** $C$ es el arco de parábola recorrido de derecha a izquierda. Agrego $L$: el segmento del eje $x$ de $(0,0)$ a $(4,0)$. $C\cup L$ es cerrada y queda **antihoraria** (panel izquierdo de la figura). $D:\ 0\le x\le4,\ 0\le y\le4x-x^2$.

**Paso 3 — Green.** $\vec f\in C^1(\mathbb R^2)$. $Q'_x=0$ ($h(y)$ no depende de $x$), $P'_y=-2y$: $\ Q'_x-P'_y=2y$.

$$
\iint_D2y\,dx\,dy=\int_0^4\Big[y^2\Big]_0^{4x-x^2}dx=\int_0^4(16x^2-8x^3+x^4)\,dx=\frac{1024}{3}-512+\frac{1024}{5}=\frac{512}{15}
$$

**Paso 4 — el segmento.** Sobre $L$: $y=0$, $dy=0$, $x$ de $0$ a $4$, $P(x,0)=x^2$:

$$
\int_L\vec f\cdot d\vec s=\int_0^4x^2\,dx=\frac{64}{3}
$$

**Paso 5 — despejo.**

$$
\int_C\vec f\cdot d\vec s=\frac{512}{15}-\frac{64}{3}=\frac{512-320}{15}=\frac{64}{5}=12{,}8
$$

(Verificado por definición con $h=\cos y$: la parte de $h$ aporta $\int_0^0h(y)\,dy=0$.)

### Ejemplo guiado 11 — `2026-05-19 T1b` (datos parciales)

> Circulación de $\vec f=(P,Q)\in C^1$ a lo largo de la semicircunferencia $x^2+y^2=4$, $y\ge0$, orientada de $(2,0)$ a $(-2,0)$, sabiendo que $Q'_x-P'_y=3$ y que $\vec f(x,0)=(x^2,6x)$.

**Paso 1 — cierro.** $C$ va de $(2,0)$ a $(-2,0)$ por arriba: antihoraria. Agrego $L$: segmento de $(-2,0)$ a $(2,0)$. $C_F=C\cup L$ es cerrada, orientada positivamente, y encierra el semidisco $D$ de radio $2$ (panel derecho de la figura).

**Paso 2 — Green.** $\vec f\in C^1$:

$$
\oint_{C_F^+}\vec f\cdot d\vec s=\iint_D3\,dx\,dy=3\cdot\text{área}(D)=3\cdot\frac{\pi\cdot2^2}{2}=6\pi
$$

**Paso 3 — el segmento.** $L:\ \vec\beta(t)=(t,0)$, $t\in[-2,2]$, $\vec\beta'=(1,0)$:

$$
\int_L\vec f\cdot d\vec s=\int_{-2}^2(t^2,\ 6t)\cdot(1,0)\,dt=\int_{-2}^2t^2\,dt=\frac{16}{3}
$$

**Paso 4 — despejo.**

$$
\int_C\vec f\cdot d\vec s=6\pi-\frac{16}{3}\approx13{,}52
$$

⚠ **Discrepancia con `resueltos/2026-05-19_resuelto-sylvina.pdf`:** esa resolución sigue exactamente este camino pero toma "área de $D=\tfrac{\pi\cdot3^2}{2}$" y llega a $\tfrac{27}{2}\pi-\tfrac{16}{3}$. El radio es $2$ (porque $x^2+y^2=4$), el área es $2\pi$ y el resultado correcto es $6\pi-\tfrac{16}{3}$ (verificado con un campo concreto que cumple los datos, $\vec f=(x^2+3y,\ 6x)$, integrando por definición). El método de esa resolución es el que hay que imitar; el número, no.

### Tu turno 7

<details>
<summary>🔴 <strong>7.A (2026-02-10 P3)</strong> — f ∈ C¹ en R² con matriz jacobiana Df = ((g(x,y), 3x), (y, h(x,y))). Si la integral de línea de f desde (2,0) hasta (−2,0) a lo largo del eje x vale −1/3, calcular la integral entre esos puntos a lo largo de y = √(4 − x²), con la misma orientación.</summary>

**Enunciado en limpio:** $D\vec f(x,y)=\begin{pmatrix}g(x,y)&3x\\ y&h(x,y)\end{pmatrix}$, curva $y=\sqrt{4-x^2}$ de $(2,0)$ a $(-2,0)$.

⚠ **Duda de enunciado:** uso el texto impreso en la primera página de `resueltos/2026-02-10_resuelto-sylvina.pdf`. En `examenes/INDICE.md` este ítem figura con otra matriz, $((g,h),(3x,x))$, y con la curva $y=4-x^2$; con esa lectura $P'_y$ sería la desconocida $h$ y el ejercicio no se podría resolver. La versión impresa es la coherente.

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — leo la jacobiana.** $P'_y=3x$ (fila 1, columna 2) y $Q'_x=y$ (fila 2, columna 1). Las desconocidas $g$ y $h$ están en la diagonal: no se usan.

$$
Q'_x-P'_y=y-3x
$$

**Paso 2 — cierro.** $C$: semicircunferencia $x^2+y^2=4$, $y\ge0$, de $A=(2,0)$ a $B=(-2,0)$ (antihoraria). $L$: segmento de $B$ a $A$ por el eje $x$. $C\cup L$ cerrada y positiva; $D$ = semidisco de radio $2$.

**Paso 3 — el dato, con el sentido de $L$.** Me dan la integral por el eje **de $(2,0)$ a $(-2,0)$**: $-\tfrac13$. Mi $L$ va al revés:

$$
\int_L\vec f\cdot d\vec s=+\frac13
$$

**Paso 4 — Green.** En polares, $\theta\in[0,\pi]$, $\rho\in[0,2]$:

$$
\iint_D(y-3x)\,dx\,dy=\int_0^\pi\!\!\int_0^2\rho^2(\operatorname{sen}\theta-3\cos\theta)\,d\rho\,d\theta=\frac83\Big[-\cos\theta-3\operatorname{sen}\theta\Big]_0^\pi=\frac83\cdot2=\frac{16}{3}
$$

**Paso 5 — despejo.**

$$
\int_C\vec f\cdot d\vec s=\frac{16}{3}-\frac13=5
$$

**Respuesta:** $5$. Coincide con la resolución de `resueltos/2026-02-10_resuelto-sylvina.pdf`. (Verificado con un campo concreto que cumple los datos: $\vec f=(3xy+\tfrac{x^2}{16},\ xy)$.)

</details>

</details>

---

## 8. Stokes: circulación por una curva en el espacio

### 8.1 La idea en criollo

El teorema de Stokes (o del rotor) es Green en tres dimensiones: la circulación por una curva cerrada del espacio es igual al **flujo del rotor** a través de **cualquier superficie que tenga a esa curva como borde**:

$$
\oint_{C}\vec f\cdot d\vec s=\iint_S\operatorname{rot}\vec f\cdot\check n\,d\sigma,\qquad\operatorname{rot}\vec f=\big(R'_y-Q'_z,\ \ P'_z-R'_x,\ \ Q'_x-P'_y\big)
$$

Como la superficie la elegís vos, elegís la más cómoda: una **plana**, porque su normal es constante. En **todos** los finales del dataset la curva es plana (está contenida en un plano), aunque venga disfrazada de "intersección de un cono con una esfera".

### 8.2 Receta

1. **Encontrá la curva.** Igualá las dos superficies. Salen dos cosas: en qué **plano** vive la curva y cuál es su **proyección** $D$ sobre el plano $xy$ (una circunferencia o una elipse; completá cuadrados).
   - Una de las dos es un plano → la curva vive en ese plano.
   - Las dos son curvas (cono ∩ esfera, cono ∩ paraboloide, paraboloide ∩ plano horizontal) → al igualar sale $z=z_0$ constante: la curva es una circunferencia horizontal.
2. **Elegí $S$**: el trozo de ese plano encerrado por la curva.
3. **Calculá $\operatorname{rot}\vec f$** (§8.3 si te dan $D\vec f$; si te dan $\operatorname{rot}\vec f$, ya está).
4. **Normal y producto escalar**, según el plano:

| $S$ está en… | Normal (sin normalizar) | Lo que se integra sobre $D$ |
|---|---|---|
| plano horizontal $z=z_0$ | $(0,0,1)$ | la **tercera componente** del rotor, $Q'_x-P'_y$, evaluada en $z=z_0$ |
| plano $z=ax+by+c$ (o $Ax+By+Cz=d$ con $C\gt0$) | $(-a,-b,1)$ (o $(A,B,C)/C$) | $\operatorname{rot}\vec f\cdot N$, reemplazando $z$ por $ax+by+c$ |
| plano vertical $y=k$ | $(0,1,0)$ | la **segunda componente**, $P'_z-R'_x$, evaluada en $y=k$ (sobre la proyección en $xz$) |

5. **Integrá sobre $D$.** Casi siempre el integrando es constante (→ constante por área de $D$) o constante más términos lineales (→ $\iint_Dx=\bar x\cdot\text{área}$, $\iint_Dy=\bar y\cdot\text{área}$, con $(\bar x,\bar y)$ el centro del disco o de la elipse).
6. **Indicá la orientación** (§8.4).

Detalle que simplifica: para una superficie $z=g(x,y)$, $\check n\,d\sigma=N\,dx\,dy$ con $N=(-g'_x,-g'_y,1)$. **No hay que normalizar** ni calcular $d\sigma$ aparte.

### 8.3 Leer el rotor de la matriz jacobiana

Si en vez de $\vec f$ te dan $D\vec f$ (o no te dan nada más), no intentes reconstruir el campo. Las filas son $P$, $Q$, $R$ y las columnas $x$, $y$, $z$:

$$
D\vec f=\begin{pmatrix}P'_x&P'_y&P'_z\\ Q'_x&Q'_y&Q'_z\\ R'_x&R'_y&R'_z\end{pmatrix}=\begin{pmatrix}a_{11}&a_{12}&a_{13}\\ a_{21}&a_{22}&a_{23}\\ a_{31}&a_{32}&a_{33}\end{pmatrix}\quad\Longrightarrow\quad\operatorname{rot}\vec f=\big(a_{32}-a_{23},\ \ a_{13}-a_{31},\ \ a_{21}-a_{12}\big)
$$

La **diagonal no se usa**: por eso en `2026-07-14 T1b` vienen $P'_x$, $Q'_y$, $R'_z$ sin dato.

### 8.4 Orientación (mano derecha)

El pulgar es la normal $\check n$ de $S$; los otros dedos dan el sentido de $C$. En la práctica: **si elegís la normal hacia arriba (tercera componente positiva), la curva se recorre en sentido antihorario mirada desde arriba** (desde $z^+$). Si el enunciado fija el otro sentido, cambia el signo.

La frase que usa la resolución corregida de `2025-07-29` (con "B"): *"Con orientación como se indica en el gráfico, con normal apuntando a los $z$ positivos"*, más el dibujo de la curva con sus flechas y el vector normal.

![A la izquierda la circunferencia horizontal de 2026-12-01 P2 con el disco y la normal hacia arriba; a la derecha la curva plano ∩ cilindro de 2025-12-02 P2 con su proyección](../img/02-fig3-stokes.png)

### 8.5 Errores que cuestan el ítem

- **Parametrizar la curva y calcular por definición** cuando el campo trae $\operatorname{sen}(x^2)$ o $z^6$: se puede, pero es largo y se cometen errores. Stokes con el disco son cuatro líneas.
- **No reemplazar $z$** por su valor en el plano dentro del rotor (queda una $z$ suelta en una integral en $x,y$).
- Usar como $D$ el disco centrado cuando la proyección está **corrida** ($x^2+y^2=y$).
- Signos del rotor: la segunda componente es $P'_z-R'_x$ (al revés que las otras dos).
- **No indicar la orientación**: el enunciado lo pide con todas las letras en casi todos estos ítems.

### 8.6 Qué dejar escrito en la hoja

1. El bloque "**Intersección:**" con la cuenta que da el plano y la proyección.
2. "$C$ es una curva cerrada contenida en el plano …; $S$: el trozo de ese plano limitado por $C$; $\vec f\in C^1$ ⇒ **teorema de Stokes**", con la fórmula.
3. El rotor completo (o las componentes que usás, aclarando que las otras se multiplican por $0$).
4. La normal elegida, el gráfico con la flecha y la frase de orientación.
5. La integral sobre $D$ y el resultado recuadrado.

### Ejemplo guiado 12 — `2026-12-01 P2`

> Circulación de $\vec f=\big(yz,\ 2xz,\ x^5-yz^6\big)$ a lo largo de la curva intersección de $x^2+y^2+z=9$ y $z=3$; indicar la orientación elegida.

**Paso 1 — intersección.** Con $z=3$: $x^2+y^2=6$. $C$ es la circunferencia de radio $\sqrt6$ en el plano $z=3$ (panel izquierdo de la figura).

**Paso 2 — superficie.** $S$: el disco $x^2+y^2\le6$ en el plano $z=3$. Normal $\check n=(0,0,1)$. $\vec f\in C^1(\mathbb R^3)$ (polinómico): vale Stokes.

**Paso 3 — rotor.**

$$
\operatorname{rot}\vec f=\big(R'_y-Q'_z,\ P'_z-R'_x,\ Q'_x-P'_y\big)=\big(-z^6-2x,\ \ y-5x^4,\ \ 2z-z\big)=\big(-z^6-2x,\ \ y-5x^4,\ \ z\big)
$$

**Paso 4 — producto escalar.** $\operatorname{rot}\vec f\cdot(0,0,1)=z$, y sobre $S$ es $z=3$. Las dos primeras componentes, que son las feas, se multiplican por $0$.

**Paso 5 — integral.**

$$
\oint_C\vec f\cdot d\vec s=\iint_{x^2+y^2\le6}3\,dx\,dy=3\cdot\pi\cdot6=18\pi
$$

**Orientación elegida:** normal hacia $z^+$, o sea $C$ recorrida en sentido **antihorario vista desde arriba**: $\vec\lambda(t)=(\sqrt6\cos t,\ \sqrt6\operatorname{sen}t,\ 3)$, $t\in[0,2\pi]$. Con la otra daría $-18\pi$. (Verificado por definición con esa parametrización.)

### Ejemplo guiado 13 — `2025-12-02 P2` (jacobiana dada, plano inclinado, disco corrido)

> Circulación de $\vec f$ a lo largo de $C:\ x+y+z=2\ \cap\ x^2+y^2=y$, con $D\vec f=\begin{pmatrix}y&x&-2\\ z&0&x\\ y&x&0\end{pmatrix}$; indicar el sentido.

**Paso 1 — intersección.** La curva vive en el plano $x+y+z=2$. Su proyección sobre $xy$ es $x^2+y^2=y\iff x^2+(y-\tfrac12)^2=\tfrac14$: circunferencia de centro $(0,\tfrac12)$ y radio $\tfrac12$ (panel derecho de la figura). $D$: ese disco, de área $\tfrac{\pi}{4}$.

**Paso 2 — superficie y normal.** $S$: el trozo del plano $z=2-x-y$ sobre $D$. $N=(-z'_x,-z'_y,1)=(1,1,1)$, hacia arriba.

**Paso 3 — rotor desde la jacobiana.** $a_{32}-a_{23}=x-x=0$; $a_{13}-a_{31}=-2-y$; $a_{21}-a_{12}=z-x$:

$$
\operatorname{rot}\vec f=(0,\ -2-y,\ z-x)
$$

**Paso 4 — producto escalar, reemplazando $z=2-x-y$.**

$$
\operatorname{rot}\vec f\cdot N=-2-y+z-x=-2-y+(2-x-y)-x=-2x-2y
$$

**Paso 5 — integral.** Sobre el disco de centro $(0,\tfrac12)$: $\iint_Dx=\bar x\cdot\text{área}=0$ e $\iint_Dy=\bar y\cdot\text{área}=\tfrac12\cdot\tfrac{\pi}{4}=\tfrac{\pi}{8}$.

$$
\oint_C\vec f\cdot d\vec s=\iint_D(-2x-2y)\,dx\,dy=-2\cdot0-2\cdot\frac{\pi}{8}=-\frac{\pi}{4}
$$

**Sentido:** el que corresponde a la normal $(1,1,1)$: **antihorario visto desde arriba**. En el otro sentido, $+\tfrac{\pi}{4}$.

### Tu turno 8

<details>
<summary>🔴 <strong>8.A (2026-07-14 T1b)</strong> — Circulación de f a lo largo de C: x² + y² = 4 ∩ z = y + 3, con Df = ((P′x, 1, 1), (3, Q′y, z), (2, 0, R′z)); indicar la orientación.</summary>

**Enunciado en limpio:** $D\vec f=\begin{pmatrix}P'_x&1&1\\ 3&Q'_y&z\\ 2&0&R'_z\end{pmatrix}$. (El inciso a) pedía enunciar Stokes: §9.2.)

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — rotor.** $a_{32}-a_{23}=0-z$; $a_{13}-a_{31}=1-2$; $a_{21}-a_{12}=3-1$: $\ \operatorname{rot}\vec f=(-z,\ -1,\ 2)$. La diagonal no se usó.

**Paso 2 — curva y superficie.** $C$ vive en el plano $z=y+3$ y se proyecta sobre $x^2+y^2=4$. $S$: el trozo del plano sobre el disco $D:\ x^2+y^2\le4$. $N=(-z'_x,-z'_y,1)=(0,-1,1)$.

**Paso 3.** $\operatorname{rot}\vec f\cdot N=0+1+2=3$ (la componente $-z$ se multiplica por $0$).

**Paso 4.**

$$
\oint_C\vec f\cdot d\vec s=\iint_D3\,dx\,dy=3\cdot4\pi=12\pi
$$

**Orientación:** normal con tercera componente positiva; $C$ antihoraria vista desde arriba. (Verificado por definición con un campo concreto con esa jacobiana, $\vec f=(y+z,\ 3x+\tfrac{z^2}{2},\ 2x)$.)

</details>

</details>

<details>
<summary>🔴 <strong>8.B (2026-05-19 P1)</strong> — Circulación de g = (yz + sen(x²), 2xz² + cos(y²), sen(z²)) a lo largo de la curva intersección de z = √(x²+y²) y z = 6 − x² − y²; indicar claramente la orientación elegida.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — intersección.** Del cono, $x^2+y^2=z^2$ con $z\ge0$. En el paraboloide: $z=6-z^2\Rightarrow z^2+z-6=0\Rightarrow z=2$ (la otra raíz, $-3$, se descarta). $C:\ x^2+y^2=4,\ z=2$.

**Paso 2 — superficie.** $S$: disco $x^2+y^2\le4$ en $z=2$, $\check n=(0,0,1)$. $\vec g\in C^1(\mathbb R^3)$.

**Paso 3 — rotor.** $\operatorname{rot}\vec g=\big(0-4xz,\ \ y-0,\ \ 2z^2-z\big)$. Los $\operatorname{sen}(x^2)$, $\cos(y^2)$, $\operatorname{sen}(z^2)$ murieron: cada uno depende solo de "su" variable.

**Paso 4.** $\operatorname{rot}\vec g\cdot(0,0,1)=2z^2-z=8-2=6$ en $z=2$.

$$
\oint_C\vec g\cdot d\vec s=6\cdot\pi\cdot2^2=24\pi
$$

**Orientación:** normal hacia $z^+$, $C$ antihoraria vista desde arriba. Coincide con `resueltos/2026-05-19_resuelto-sylvina.pdf`.

</details>

</details>

<details>
<summary>🔴 <strong>8.C (2025-07-15 P1, reciclado en 2025-12-02 P2)</strong> — Circulación de F ∈ C¹(R³) a lo largo de γ: x + y + z = 2 ∩ x² + y² = y, con DF = ((y, x, −2), (2x, y³, 1), (x², 0, z²)); indicar el sentido.</summary>

**Enunciado en limpio:** $D\vec F=\begin{pmatrix}y&x&-2\\ 2x&y^3&1\\ x^2&0&z^2\end{pmatrix}$. Misma curva y consigna que el ejemplo guiado 13; cambia la jacobiana.

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — rotor.** $a_{32}-a_{23}=0-1$; $a_{13}-a_{31}=-2-x^2$; $a_{21}-a_{12}=2x-x$: $\ \operatorname{rot}\vec F=(-1,\ -2-x^2,\ x)$.

**Paso 2.** $S$: trozo del plano $z=2-x-y$ sobre $D:\ x^2+(y-\tfrac12)^2\le\tfrac14$; $N=(1,1,1)$.

**Paso 3.** $\operatorname{rot}\vec F\cdot N=-1-2-x^2+x=-3+x-x^2$.

**Paso 4.** Área de $D=\tfrac{\pi}{4}$; $\iint_Dx=0$ (centro en $x=0$); $\iint_Dx^2=\displaystyle\int_0^{2\pi}\!\!\int_0^{1/2}\rho^3\cos^2\theta\,d\rho\,d\theta=\pi\cdot\frac{(1/2)^4}{4}=\frac{\pi}{64}$ (el corrimiento es en $y$, no afecta a $x$).

$$
\oint_\gamma\vec F\cdot d\vec s=-3\cdot\frac{\pi}{4}+0-\frac{\pi}{64}=-\frac{49\pi}{64}
$$

**Sentido:** antihorario visto desde arriba (normal $(1,1,1)$).

</details>

</details>

<details>
<summary>🟠 <strong>8.D (2025-09-25 P4)</strong> — Circulación de f = (x² + z², x², 3yz) a lo largo de C: x² + y² = 9 ∩ x + z = 3; indicar gráficamente la orientación.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — rotor.** $\operatorname{rot}\vec f=\big(3z-0,\ \ 2z-0,\ \ 2x-0\big)=(3z,\ 2z,\ 2x)$.

**Paso 2.** $S$: trozo del plano $z=3-x$ sobre $D:\ x^2+y^2\le9$; $N=(1,0,1)$.

**Paso 3.** $\operatorname{rot}\vec f\cdot N=3z+2x=3(3-x)+2x=9-x$.

**Paso 4.** $\displaystyle\iint_D(9-x)\,dx\,dy=9\cdot9\pi-0=81\pi$.

**Respuesta:** $81\pi$, con $C$ antihoraria vista desde arriba. (Verificado por definición con $\vec\lambda=(3\cos t,3\operatorname{sen}t,3-3\cos t)$.)

</details>

</details>

<details>
<summary>🟠 <strong>8.E (2025-07-29 P1)</strong> — F ∈ C¹(R³) con rot F = (α(x), β(y), 3z): circulación a lo largo de C: x² + y² + z² = 8 ∩ z = √(x²+y²); indicar en el gráfico la orientación.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — intersección.** $x^2+y^2=z^2\Rightarrow2z^2=8\Rightarrow z=2$. $C:\ x^2+y^2=4,\ z=2$.

**Paso 2.** $S$: disco de radio $2$ en $z=2$, $\check n=(0,0,1)$.

**Paso 3.** $\operatorname{rot}\vec F\cdot(0,0,1)=3z=6$. Las desconocidas $\alpha$ y $\beta$ se multiplican por $0$.

**Paso 4.** $\displaystyle\oint_C\vec F\cdot d\vec s=6\cdot4\pi=24\pi$.

**Orientación:** normal hacia los $z$ positivos; $C$ antihoraria vista desde arriba. Coincide con `resueltos/2025-07-29_resuelto.pdf` (corregido por la cátedra: "B").

</details>

</details>

<details>
<summary>🟠 <strong>8.F (2025-12-16 P2)</strong> — Circulación de f = (2xy, yz, xz + 5y) a lo largo de γ: x + y + z = 5 ∩ x²/4 + y² = 2y; indicar la orientación.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — proyección.** $\tfrac{x^2}{4}+y^2=2y\iff\tfrac{x^2}{4}+(y-1)^2=1$: elipse de centro $(0,1)$, semiejes $2$ y $1$.

**Paso 2 — rotor.** $\operatorname{rot}\vec f=\big(5-y,\ \ 0-z,\ \ 0-2x\big)=(5-y,\ -z,\ -2x)$.

**Paso 3.** $S$: trozo del plano $z=5-x-y$ sobre la elipse; $N=(1,1,1)$.

$$
\operatorname{rot}\vec f\cdot N=5-y-z-2x=5-y-(5-x-y)-2x=-x
$$

**Paso 4.** $\displaystyle\iint_D-x\,dx\,dy=-\bar x\cdot\text{área}=0$, porque la elipse está centrada en $x=0$.

**Respuesta:** la circulación es $0$ (en cualquiera de los dos sentidos; igual hay que indicar uno: antihorario visto desde arriba). No es que el campo sea conservativo (el rotor no es nulo): da cero por la simetría de esta curva. (Verificado por definición.)

</details>

</details>

<details>
<summary>🟠 <strong>8.G (2024-12-10 P3)</strong> — Trabajo de f ∈ C¹ a lo largo de C: x + z = 3 ∩ x² + y² = 1, sabiendo que rot f = (z, y, x); indicar el sentido.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** $S$: trozo del plano $z=3-x$ sobre $D:\ x^2+y^2\le1$; $N=(1,0,1)$.

**Paso 2.** $\operatorname{rot}\vec f\cdot N=z+x=(3-x)+x=3$.

**Paso 3.** $\displaystyle\oint_C\vec f\cdot d\vec s=3\cdot\pi\cdot1^2=3\pi$.

**Sentido:** antihorario visto desde arriba (normal con tercera componente positiva).

*Detalle fino (no hace falta escribirlo):* el rotor de un campo $C^2$ siempre tiene divergencia nula y $(z,y,x)$ tiene divergencia $1$, así que el dato no es del todo consistente (o es un desliz del enunciado o de la transcripción del índice). Lo que se espera es exactamente esto: Stokes con el trozo de plano.

</details>

</details>

<details>
<summary>🟠 <strong>8.H (2024-07-23 P3)</strong> — F = (yz + 2, g(x,y,z), z), g ∈ C²(R³). Si la circulación de F a lo largo de r(t) = (cos t, sen t, sen t), t ∈ [0,π], es 1, calcular el flujo de rot F a través de la porción del plano y = z con x² + y² ≤ 1, y ≥ 0, normal con componente z positiva.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Es Stokes **al revés**: piden el flujo del rotor y dan (casi) la circulación.

**Paso 1 — el borde de $S$.** $S$ es medio disco inclinado. Su borde tiene dos tramos: el arco $C_1$, que es justo $r(t)$ (va de $(1,0,0)$ a $(-1,0,0)$ pasando por $(0,1,1)$), y el segmento $C_2$ donde $y=0$ (y entonces $z=0$): el eje $x$ entre $-1$ y $1$.

**Paso 2 — orientación.** Normal con componente $z$ positiva ⇒ borde antihorario visto desde arriba: $C_1$ tal como viene ($t$ de $0$ a $\pi$) y $C_2$ de $(-1,0,0)$ a $(1,0,0)$.

**Paso 3 — Stokes.** $\vec F\in C^1$:

$$
\iint_S\operatorname{rot}\vec F\cdot\check n\,d\sigma=\int_{C_1}\vec F\cdot d\vec s+\int_{C_2}\vec F\cdot d\vec s=1+\int_{C_2}\vec F\cdot d\vec s
$$

**Paso 4 — el segmento.** $C_2:\ (t,0,0)$, $t\in[-1,1]$, derivada $(1,0,0)$. $\vec F(t,0,0)=(0+2,\ g,\ 0)$, y solo cuenta la primera componente: $\displaystyle\int_{-1}^12\,dt=4$. La desconocida $g$ se multiplica por $0$.

**Respuesta:** flujo $=1+4=5$. Coincide con las **respuestas oficiales de cátedra** (`resueltos/2024-07-23_respuestas-oficiales.pdf`: "$1+2\cdot2=\Phi\Rightarrow\Phi=5$").

</details>

</details>

<details>
<summary>🟠 <strong>8.I (2025-02-25 T1b)</strong> — Demostrar que la circulación de f = (2z, g(x,y,z), 2x), g ∈ C¹(R³), sobre cualquier curva cerrada contenida en un plano y = k es nula.</summary>

<details>
<summary><strong>Resolución</strong></summary>

El inciso a) pedía enunciar Stokes (§9.2): se usa acá.

**Paso 1.** Sea $C$ una curva cerrada contenida en el plano $y=k$ y $S$ la porción de ese plano que encierra. $\vec f\in C^1(\mathbb R^3)$ porque $g\in C^1$. Por Stokes, $\oint_C\vec f\cdot d\vec s=\iint_S\operatorname{rot}\vec f\cdot\check n\,d\sigma$.

**Paso 2.** $\operatorname{rot}\vec f=\big(R'_y-Q'_z,\ P'_z-R'_x,\ Q'_x-P'_y\big)=\big(-g'_z,\ \ 2-2,\ \ g'_x\big)=\big(-g'_z,\ 0,\ g'_x\big)$.

**Paso 3.** La normal al plano $y=k$ es $\check n=(0,\pm1,0)$. Entonces $\operatorname{rot}\vec f\cdot\check n=\pm(P'_z-R'_x)=0$ en todo punto de $S$.

**Paso 4.** $\displaystyle\oint_C\vec f\cdot d\vec s=\iint_S0\,d\sigma=0$, para cualquier curva cerrada del plano y cualquiera de los dos sentidos. ∎

</details>

</details>

<details>
<summary>🟠 <strong>8.J (2025-05-20 T2b)</strong> — V/F: con g &gt; 0, g ∈ C¹, la circulación de f = (y·g(x), y², z²) a lo largo del borde de S: x + y + z = 4 (primer octante), orientado (4,0,0) → (0,0,4) → (0,4,0), es positiva.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — rotor.** $\operatorname{rot}\vec f=\big(0-0,\ 0-0,\ 0-g(x)\big)=(0,\ 0,\ -g(x))$.

**Paso 2 — qué normal corresponde a ese sentido.** Con $A=(4,0,0)$, $B=(0,0,4)$, $C=(0,4,0)$: $(B-A)\times(C-B)=(-4,0,4)\times(0,4,-4)=(-16,-16,-16)$. La normal inducida es $\propto(-1,-1,-1)$: apunta **hacia abajo** (hacia el origen). Otra forma de verlo: mirado desde arriba, el recorrido $(4,0)\to(0,0)\to(0,4)$ en el plano $xy$ es horario.

**Paso 3.** Con $N=(-1,-1,-1)$ sobre la proyección $D$ (triángulo $x\ge0$, $y\ge0$, $x+y\le4$): $\operatorname{rot}\vec f\cdot N=g(x)$.

**Paso 4.** $\displaystyle\oint\vec f\cdot d\vec s=\iint_Dg(x)\,dx\,dy\gt0$ porque $g\gt0$.

**Verdadero.** (Verificado con $g=1+x^2$: por definición y por Stokes da $\tfrac{88}{3}$.)

</details>

</details>

<details>
<summary>🟠 <strong>8.K (2026-07-28 T2b)</strong> — V/F: la circulación de f = (x², 1, z) a lo largo del triángulo de vértices A = (0,0,0), B = (1,1,0), C = (0,0,1), recorrido A → B → C → A, es nula.</summary>

<details>
<summary><strong>Resolución</strong></summary>

El inciso a) pedía enunciar Stokes.

**Camino 1 (Stokes).** $\vec f\in C^1(\mathbb R^3)$ y $\operatorname{rot}\vec f=(0-0,\ 0-0,\ 0-0)=\vec0$. El triángulo es el borde de una superficie plana $S$: $\oint\vec f\cdot d\vec s=\iint_S\vec0\cdot\check n\,d\sigma=0$.

**Camino 2 (conservativo).** $\vec f=\nabla\varphi$ con $\varphi=\tfrac{x^3}{3}+y+\tfrac{z^2}{2}$; curva cerrada ⇒ $0$.

**Verdadero.** Con cualquiera de las dos justificaciones alcanza; no hace falta parametrizar los tres lados.

</details>

</details>

<details>
<summary>⚪ <strong>8.L (2024-12-17 P2)</strong> — Expresar como integral doble la integral curvilínea de f = (g, ½y², x² − z³), con g′y = z + 6x − y, a lo largo de C: z = 8 − 6x ∩ z = 8 − x² − y².</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — intersección.** $8-6x=8-x^2-y^2\Rightarrow x^2+y^2=6x\iff(x-3)^2+y^2=9$. $D$: disco de centro $(3,0)$ y radio $3$. La curva vive en el plano $z=8-6x$.

**Paso 2 — rotor.** $\operatorname{rot}\vec f=\big(0-0,\ \ g'_z-2x,\ \ 0-g'_y\big)=\big(0,\ g'_z-2x,\ -(z+6x-y)\big)$. No conozco $g'_z$, pero no va a hacer falta.

**Paso 3.** $S$: trozo del plano $z=8-6x$ sobre $D$; $N=(6,0,1)$. La segunda componente de $N$ es $0$, así que $g'_z$ no interviene:

$$
\operatorname{rot}\vec f\cdot N=0-(z+6x-y)=-(8-6x+6x-y)=y-8
$$

**Respuesta (lo que piden):**

$$
\oint_C\vec f\cdot d\vec s=\iint_D(y-8)\,dx\,dy,\qquad D:\ (x-3)^2+y^2\le9
$$

con $C$ antihoraria vista desde arriba. Si además hubiera que calcularla: $\iint_Dy=0$ y queda $-8\cdot9\pi=-72\pi$ (verificado por definición con una $g$ concreta).

</details>

</details>

<details>
<summary>⚪ <strong>8.M (2024-03-05 P4)</strong> — Circulación de F = (yz + g(x), xz + g(y), y² + g(z)), F ∈ C¹(R³), a lo largo de la curva y + x² + z² = 0 ∩ y = −1; indicar gráficamente la orientación.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — intersección.** Con $y=-1$: $x^2+z^2=1$. Circunferencia de radio $1$ en el plano **vertical** $y=-1$.

**Paso 2 — rotor.** $\operatorname{rot}\vec F=\big(2y-x,\ \ y-0,\ \ z-z\big)=(2y-x,\ y,\ 0)$. Las $g$ murieron.

**Paso 3.** $S$: disco $x^2+z^2\le1$ en $y=-1$. La normal es $(0,\pm1,0)$: solo importa la segunda componente, $y=-1$.

**Paso 4.** Con $\check n=(0,-1,0)$: $\operatorname{rot}\vec F\cdot\check n=-y=1$, y la circulación es $1\cdot\pi=\pi$. Con $\check n=(0,1,0)$: $-\pi$.

**Respuesta:** $\pi$ con normal $(0,-1,0)$, que corresponde a recorrer $\vec\lambda(t)=(\cos t,\ -1,\ \operatorname{sen}t)$ con $t$ creciente; $-\pi$ con el otro sentido. Coincide con `resueltos/2024-03-05_resuelto.pdf` ($\pi$ con $\check n=(0,-1,0)$). (Verificado por definición en los dos sentidos.)

</details>

</details>

---

## 9. Los teóricos pegados al tema (versión corta)

Acá van **como hay que escribirlos en la hoja**, cortos. El desarrollo, las variantes y los demás teóricos del final están en la **guía 07**. Cada uno está plegado: escribilo de memoria y después compará.

En 2026 el teórico de este tema fue "enuncie Green" o "enuncie Stokes" en 5 de 8 finales, siempre con un inciso b) de cálculo corto o V/F (resueltos en §5, §7 y §8). **Sin el inciso b) el teórico está a medias.**

<details>
<summary>🔴 <strong>9.1 Enunciar el teorema de Green y deducir una fórmula de área plana</strong> — 2026-03-03 T1a · 2026-05-19 T1a (solo enunciar) · 2024-12-03 T2a (deducir el área, con hipótesis) · 2026-02-10 T2a (dos ejemplos de campos que permitan calcular un área por circulación; qué teorema usó y cómo los construyó).</summary>

<details>
<summary><strong>Respuesta modelo</strong></summary>

**Teorema de Green.** Sean $D\subset\mathbb R^2$ un recinto compacto cuya frontera $C$ es una curva cerrada, simple, suave a trozos, **orientada positivamente** (sentido antihorario, $C^+$), y $\vec f=(P,Q)$ un campo vectorial de clase $C^1$ en un abierto que contiene a $D$. Entonces

$$
\oint_{C^+}\vec f\cdot d\vec s=\iint_D\big(Q'_x-P'_y\big)\,dx\,dy
$$

(Así lo enuncia la resolución de `resueltos/2026-05-19_resuelto-sylvina.pdf`: "$D$ un recinto compacto; $C$ curva frontera de $D$, suave a trozos y cerrada, orientada positivamente; $\vec f=(P,Q)\in C^1$".)

**Deducción de la fórmula del área.** El área de $D$ es $\iint_D1\,dx\,dy$. Si elijo un campo $\vec f=(P,Q)\in C^1$ con $Q'_x-P'_y=1$ en todo punto, Green da

$$
\oint_{C^+}\vec f\cdot d\vec s=\iint_D1\,dx\,dy=\text{área}(D)
$$

**Cómo se construyen los campos (el "proceso creativo" de `2026-02-10 T2a`):** busco $P$ y $Q$ con $Q'_x-P'_y=1$.

- Opción 1: $Q'_x=1$ y $P'_y=0$ → $\vec f=(0,\ x)$ → $\text{área}(D)=\oint_{C^+}x\,dy$.
- Opción 2: $Q'_x=0$ y $P'_y=-1$ → $\vec f=(-y,\ 0)$ → $\text{área}(D)=-\oint_{C^+}y\,dx$.
- Promediando las dos: $\vec f=\tfrac12(-y,\ x)$ → $\text{área}(D)=\tfrac12\oint_{C^+}(x\,dy-y\,dx)$.

Los dos primeros son exactamente los dos ejemplos que da la resolución de `resueltos/2026-02-10_resuelto-sylvina.pdf`.

**Chequeo rápido (agregado mío):** elipse $(a\cos t,\ b\operatorname{sen}t)$ con $\vec f=\tfrac12(-y,x)$: $\tfrac12\int_0^{2\pi}(ab\cos^2t+ab\operatorname{sen}^2t)\,dt=\pi ab$ ✓.

</details>

</details>

<details>
<summary>🔴 <strong>9.2 Enunciar el teorema de Stokes (del rotor)</strong> — 2025-02-25 T1a (con hipótesis) · 2026-07-14 T1a · 2026-07-28 T2a.</summary>

<details>
<summary><strong>Respuesta modelo</strong></summary>

**Teorema de Stokes (o del rotor).** Sean $S\subset\mathbb R^3$ una superficie simple (suave a trozos) y **orientable**, con campo de versores normales $\check n$, cuyo borde $C=\partial S$ es una curva cerrada, simple, regular a trozos, **orientada en correspondencia con $\check n$** (regla de la mano derecha: con el pulgar en la dirección de $\check n$, los dedos indican el sentido de $C$; o bien: caminando por $C$ con la cabeza hacia $\check n$, la superficie queda a la izquierda). Sea $\vec f=(P,Q,R)$ un campo vectorial de clase $C^1$ en un abierto que contiene a $S$. Entonces

$$
\oint_{C}\vec f\cdot d\vec s=\iint_S\operatorname{rot}\vec f\cdot\check n\,d\sigma,\qquad\operatorname{rot}\vec f=\nabla\times\vec f=\big(R'_y-Q'_z,\ P'_z-R'_x,\ Q'_x-P'_y\big)
$$

En palabras: la circulación de $\vec f$ a lo largo del borde de $S$ es igual al flujo del rotor de $\vec f$ a través de $S$.

**Tres hipótesis que no pueden faltar:** $\vec f\in C^1$; $S$ orientable con borde $C$; **orientaciones compatibles**. (Green es el caso particular en que $S$ es una región del plano $xy$ con $\check n=(0,0,1)$.)

</details>

</details>

<details>
<summary>🟠 <strong>9.3 Demostrar la independencia de la trayectoria: ∫_C ∇φ·ds = φ(Q) − φ(P)</strong> — 2024-03-05 T2a · 2024-12-10 T2a (además: definir campo de gradiente) · 2025-09-25 T1a · 2025-12-02 T1a.</summary>

<details>
<summary><strong>Respuesta modelo</strong></summary>

**Campo de gradiente (o conservativo):** $\vec f:A\subseteq\mathbb R^n\to\mathbb R^n$ es un campo de gradiente si existe un campo escalar $\varphi:A\to\mathbb R$, de clase $C^1$, tal que $\vec f=\nabla\varphi$ en $A$.

**Enunciado.** Sea $\varphi:S\subseteq\mathbb R^3\to\mathbb R$ de clase $C^1(S)$ (es decir, $\vec f=\nabla\varphi$ continuo y conservativo con potencial $\varphi$) y $C\subset S$ una curva regular a trozos que une $P$ con $Q$. Entonces

$$
\int_C\nabla\varphi\cdot d\vec s=\varphi(Q)-\varphi(P)
$$

**Demostración.** Supongo primero $C$ regular, parametrizada por $\vec\lambda:[a,b]\to S$ con $\vec\lambda(a)=P$ y $\vec\lambda(b)=Q$.

**Paso 1.** Por definición de integral de línea:

$$
\int_C\nabla\varphi\cdot d\vec s=\int_a^b\nabla\varphi\big(\vec\lambda(t)\big)\cdot\vec\lambda'(t)\,dt
$$

**Paso 2.** Defino $u(t)=\varphi\big(\vec\lambda(t)\big)=(\varphi\circ\vec\lambda)(t)$. Como $\varphi\in C^1$ (diferenciable) y $\vec\lambda$ es derivable, por la **regla de la cadena**:

$$
u'(t)=\nabla\varphi\big(\vec\lambda(t)\big)\cdot\vec\lambda'(t)
$$

que es exactamente el integrando.

**Paso 3.** Por la **regla de Barrow** ($u'$ es continua):

$$
\int_a^bu'(t)\,dt=u(b)-u(a)=\varphi\big(\vec\lambda(b)\big)-\varphi\big(\vec\lambda(a)\big)=\varphi(Q)-\varphi(P)
$$

**Paso 4 (regular a trozos).** Si $C=C_1\cup\dots\cup C_k$ con $C_i$ regular de $P_{i-1}$ a $P_i$ ($P_0=P$, $P_k=Q$), aplico lo anterior a cada tramo y sumo: $\sum_i\big[\varphi(P_i)-\varphi(P_{i-1})\big]=\varphi(Q)-\varphi(P)$ (los valores intermedios se cancelan). ∎

**Consecuencias:** el resultado no depende de la curva, solo de los extremos (**independencia de la trayectoria**); y si $C$ es cerrada, $P=Q$ y la circulación es $0$.

Dos cosas que las resoluciones de alumnos de `resueltos/` omiten y conviene escribir: **nombrar** la regla de la cadena y la regla de Barrow, y el paso de "regular a trozos".

</details>

</details>

<details>
<summary>🟠 <strong>9.4 Enunciar y demostrar la condición necesaria para que un campo sea conservativo; proponer un ejemplo con potencial y calcular su circulación por una curva cerrada</strong> — 2024-05-10 T1.</summary>

<details>
<summary><strong>Respuesta modelo</strong></summary>

**Enunciado.** Sea $\vec f=(P,Q):A\subseteq\mathbb R^2\to\mathbb R^2$ de clase $C^1$ en el abierto $A$. **Si $\vec f$ es conservativo, entonces** $P'_y=Q'_x$ en $A$ (la matriz jacobiana de $\vec f$ es simétrica). En $\mathbb R^3$: $P'_y=Q'_x$, $P'_z=R'_x$, $Q'_z=R'_y$, es decir $\operatorname{rot}\vec f=\vec0$.

**Demostración.** Si $\vec f$ es conservativo existe $\varphi$ con $\nabla\varphi=\vec f$:

$$
\varphi'_x=P,\qquad\varphi'_y=Q
$$

Derivo la primera respecto de $y$ y la segunda respecto de $x$: $\varphi''_{xy}=P'_y$ y $\varphi''_{yx}=Q'_x$. Como $\vec f\in C^1$, $\varphi\in C^2$, y por el **teorema de Schwarz** las derivadas cruzadas coinciden: $\varphi''_{xy}=\varphi''_{yx}$. Luego $P'_y=Q'_x$. ∎

**Es necesaria, no suficiente:** $\frac{(-y,x)}{x^2+y^2}$ la cumple en $\mathbb R^2-\{(0,0)\}$ y no es conservativo ahí. Pasa a ser suficiente si además el dominio es simplemente conexo.

**Ejemplo.** $\vec f(x,y)=(2x,\ 2y)$, con potencial $\varphi(x,y)=x^2+y^2$ ($\nabla\varphi=\vec f$, y $P'_y=0=Q'_x$).

**Circulación por la curva cerrada $C$ del gráfico:** como $\vec f$ es conservativo, por la independencia de la trayectoria $\oint_C\vec f\cdot d\vec s=\varphi(B)-\varphi(A)$ con $A=B$: vale **$0$**, cualquiera sea la curva cerrada y el sentido. (También por Green: $\iint_D(Q'_x-P'_y)\,dx\,dy=\iint_D0=0$.) La figura del examen es un óvalo cerrado en el primer cuadrante, sin datos: no hay nada que parametrizar.

(La resolución `resueltos/2024-05-10_resuelto-b.pdf`, corregida por la cátedra con "B", usa justamente $\varphi=x^2+y^2$, Schwarz y Green.)

</details>

</details>

<details>
<summary>🟠 <strong>9.5 Definir función potencial de un campo vectorial</strong> — 2025-07-15 T2a · 2025-12-09 T2a (para f: R² → R²).</summary>

<details>
<summary><strong>Respuesta modelo</strong></summary>

Sea $\vec f:A\subseteq\mathbb R^2\to\mathbb R^2$, $\vec f=(P,Q)$, un campo vectorial continuo en el abierto $A$. Se llama **función potencial** de $\vec f$ a un campo escalar $\varphi:A\to\mathbb R$, diferenciable (de clase $C^1$), tal que

$$
\nabla\varphi(x,y)=\vec f(x,y)\quad\text{para todo }(x,y)\in A,\qquad\text{es decir}\quad\varphi'_x=P,\ \ \varphi'_y=Q
$$

Si $\vec f$ admite función potencial se dice que es un **campo conservativo** (o campo de gradientes). El potencial no es único: queda determinado salvo una constante aditiva. (Para $\vec f:A\subseteq\mathbb R^n\to\mathbb R^n$ es igual, con $\nabla\varphi=\vec f$ en $A$.)

Los incisos b) que acompañaron a esta definición son equipotenciales: tu turno 3.C y ejemplo guiado 3.

</details>

</details>

<details>
<summary>⚪ <strong>9.6 Definir líneas de campo de un campo conservativo F: A ⊆ R² → R² e indicar su relación con las líneas equipotenciales</strong> — 2024-07-30 T2a.</summary>

<details>
<summary><strong>Respuesta modelo</strong></summary>

**Líneas de campo:** son las curvas contenidas en $A$ que en cada uno de sus puntos son **tangentes al campo**: una curva $\vec g(t)$ es línea de campo si $\vec g'(t)$ es paralelo a $\vec F(\vec g(t))$. Con $\vec F=(P,Q)$ cumplen la ecuación diferencial $y'=\dfrac{Q(x,y)}{P(x,y)}$.

**Líneas equipotenciales:** si $\vec F=\nabla\varphi$, son las curvas de nivel del potencial, $\varphi(x,y)=k$.

**Relación:** son **familias ortogonales**. Justificación: el gradiente de $\varphi$ es perpendicular a las curvas de nivel de $\varphi$ en cada punto; como $\vec F=\nabla\varphi$ es tangente a las líneas de campo, estas cortan perpendicularmente a las equipotenciales. En términos de pendientes: líneas de campo $y'=\tfrac{Q}{P}$, equipotenciales $y'=-\tfrac{P}{Q}$.

**Ejemplo:** $\vec F=(2x,2y)$, $\varphi=x^2+y^2$. Líneas de campo: $y'=y/x\Rightarrow y=Ax$ (rectas por el origen). Equipotenciales: $x^2+y^2=k$ (circunferencias). Perpendiculares ✓.

El inciso b) (`2024-07-30 T2b`, líneas de campo de $(-x,\ 2y-4x^2)$) es una EDO lineal: está en la **guía 03**.

</details>

</details>

---

## Resumen en una página

**Definición.** $\displaystyle\int_C\vec f\cdot d\vec s=\int_a^b\vec f(\vec\lambda(t))\cdot\vec\lambda'(t)\,dt$. Invertir el sentido cambia el signo.

**El árbol.** ① ¿Conservativo? → $\varphi(B)-\varphi(A)$ (cerrada: $0$). ② ¿Plana cerrada? → Green. ②b ¿Plana abierta con campo feo? → cerrar con un segmento. ③ ¿En el espacio, o dan $D\vec f$ / $\operatorname{rot}\vec f$? → Stokes. ④ Si no, por definición.

| Herramienta | Fórmula | Lo que no se puede olvidar |
|---|---|---|
| **Conservativo** | $P'_y=Q'_x$ (en $\mathbb R^3$: $\operatorname{rot}\vec f=\vec0$) + dominio sin agujeros ⇒ $\vec f=\nabla\varphi$ | con agujero, las cruzadas no alcanzan: exhibir $\varphi$ o circular alrededor del agujero |
| **Potencial** | $\varphi=\int P\,dx+c(y,z)$; ajustar con $Q$ y $R$ | verificar $\nabla\varphi=\vec f$; $\varphi(\text{final})-\varphi(\text{inicial})$ |
| **Equipotencial por $P_0$** | $\varphi(x,y)=\varphi(P_0)$ | decir qué curva es, recortada al dominio |
| **Hallar $g$** | $P'_y=Q'_x$ → EDO de 2º orden; $\vec f(0,1)$ da $g(0)$ y $g'(0)$ | mirar resonancia antes de proponer $g_p$ |
| **Green** | $\displaystyle\oint_{C^+}\vec f\cdot d\vec s=\iint_D(Q'_x-P'_y)\,dx\,dy$ | antihorario; si piden negativo, signo $-$; si da constante $k$: $k\cdot\text{área}(D)$ |
| **Green, curva abierta** | $\displaystyle\int_C=\iint_D(Q'_x-P'_y)-\int_L$, con $\displaystyle\int_L=\int P(x,0)\,dx$ | sentido de $L$; $C\cup L$ antihoraria |
| **Área por Green** | $\text{área}=\oint x\,dy=-\oint y\,dx=\tfrac12\oint(x\,dy-y\,dx)$ | campos $(0,x)$, $(-y,0)$: $Q'_x-P'_y=1$ |
| **Stokes** | $\displaystyle\oint_C\vec f\cdot d\vec s=\iint_S\operatorname{rot}\vec f\cdot\check n\,d\sigma$, $S$ plana | $\operatorname{rot}\vec f=(R'_y-Q'_z,\ P'_z-R'_x,\ Q'_x-P'_y)$; reemplazar $z$; indicar orientación |
| **Rotor desde $D\vec f$** | $(a_{32}-a_{23},\ a_{13}-a_{31},\ a_{21}-a_{12})$ | la diagonal no se usa |

**Normales para Stokes.** Disco en $z=z_0$: $(0,0,1)$ → se integra la 3ª componente del rotor. Plano $z=ax+by+c$: $N=(-a,-b,1)$ sobre la proyección $D$. Plano $y=k$: $(0,1,0)$ → 2ª componente. Normal hacia arriba ⇔ curva antihoraria vista desde arriba.

**Áreas.** Disco $\pi R^2$ · elipse $\pi ab$ · triángulo $\tfrac12bh$ · $\iint_Dx=\bar x\cdot\text{área}$ (centro del disco o la elipse).

**Completar cuadrados.** $x^2+y^2=2x\to(x-1)^2+y^2=1$ · $x^2+y^2=y\to x^2+(y-\tfrac12)^2=\tfrac14$ · $\tfrac{x^2}{4}+y^2=2y\to\tfrac{x^2}{4}+(y-1)^2=1$.

**Frases para la hoja.**

- "$\vec f\in C^1(\mathbb R^2)$ y $C$ es la frontera, cerrada y suave a trozos, del recinto compacto $D$, orientada positivamente ⇒ por el teorema de Green…"
- "$C$ es abierta: agrego el segmento $L$; $C_F=C\cup L$ es cerrada y queda orientada positivamente."
- "$C$ es una curva cerrada contenida en el plano …; tomo $S$ = porción de ese plano limitada por $C$, con normal hacia los $z$ positivos; $C$ queda recorrida en sentido antihorario vista desde arriba ⇒ por el teorema de Stokes…"
- "$\vec f\in C^1$ en $\mathbb R^3$ (simplemente conexo) y la matriz jacobiana es simétrica ⇒ $\vec f$ es conservativo; la integral no depende de la trayectoria."

**Resultados para autocorregirte** (todos verificados con sympy):

| Ítem | Resultado | Ítem | Resultado |
|---|---|---|---|
| `2026-12-01 P2` | $18\pi$ | `2026-12-01 P4` | $3\sqrt2\,\pi$ |
| `2026-09-29 P4` | $\tfrac92$ | `2026-09-29 T2b` | V ($\varphi=\sqrt{2x^2+y^2}$) |
| `2026-07-28 P2` | $\tfrac{3\pi}{4}+\tfrac25$ | `2026-07-28 T2b` | V |
| `2026-07-14 P3` | $\tfrac{64}{5}$ | `2026-07-14 T1b` | $12\pi$ |
| `2026-07-14 P4` | $g=3e^{2x}-2x$ | `2026-05-19 P1` | $24\pi$ |
| `2026-05-19 T1b` | $6\pi-\tfrac{16}{3}$ | `2026-03-03 T1b` | $-64$ |
| `2026-02-24 P2` | $h=4x-2+2e^{-x}$ | `2026-02-24 P3` | $-4$ |
| `2026-02-10 P3` | $5$ | `2026-02-10 T2b` | F ($\mp9\pi$) |
| `2025-12-16 P2` | $0$ | `2025-12-16 T1b` | V |
| `2025-12-09 P3` | $\tfrac{2\sqrt2}{3}-\pi$ | `2025-12-09 T2b` | $y=x$, $y\gt0$ |
| `2025-12-02 P2` | $-\tfrac{\pi}{4}$ | `2025-12-02 T1b` | $7$ |
| `2025-09-25 P4` | $81\pi$ | `2025-09-25 T1b` | $0$ |
| `2025-07-29 P1` | $24\pi$ | `2025-07-15 P1` | $-\tfrac{49\pi}{64}$ |
| `2025-07-15 T2b` | $x^2+y^2=1$ | `2025-05-20 T2b` | V |
| `2025-02-25 P1` | $\pi+\tfrac43$ | `2025-02-18 P2` | $-80$ |
| `2024-12-17 P1` | $g=x\operatorname{sen}x$ | `2024-12-17 P2` | $\iint_D(y-8)\,dx\,dy=-72\pi$ |
| `2024-12-10 P3` | $3\pi$ | `2024-12-03 T2b` | $-\tfrac{27}{2}$ |
| `2024-07-30 P4` | $0$ | `2024-07-23 P3` | $5$ |
| `2024-05-10 P1` | $-4$ | `2024-03-05 P4` | $\pi$ con $\check n=(0,-1,0)$ |
| `2024-03-05 T1a` | F (da $0$) | `2025-02-25 P4` / `2025-12-16 P3` | $16\pi$ / $0$ |

Los de circulación van con sentido antihorario (visto desde arriba, en Stokes) salvo que el enunciado fije otro.

---

## Errores típicos

1. **Arrancar a parametrizar** sin pasar por el árbol. Con $e^{x^2}$, $\operatorname{sen}(x^2)$, una $g$ desconocida o $D\vec f$ en el enunciado, la integral por definición no sale: es Green o Stokes.
2. **$P'_y-Q'_x$ en lugar de $Q'_x-P'_y$.** Cambia el signo de todo.
3. **No indicar la orientación** (o no dibujar la flecha). El enunciado lo pide explícitamente y es parte de la respuesta.
4. **Olvidar el signo** cuando piden sentido negativo/horario.
5. **Curva abierta: no restar el segmento**, o restarlo recorrido al revés.
6. **Región equivocada:** disco entero en vez de medio o un cuarto; disco centrado en vez de corrido; radio mal leído ($x^2+y^2=4$ es radio $2$).
7. **Paso previo mal resuelto** en los Green "dos temas": condiciones iniciales aplicadas a la homogénea sola; no eliminar la constante antes de invertir la pendiente en la trayectoria ortogonal.
8. **Stokes: dejar una $z$ suelta** en la integral sobre $D$ sin reemplazarla por la ecuación del plano.
9. **Stokes: reconstruir $\vec f$** a partir de $D\vec f$. No hace falta y casi nunca se puede.
10. **Signo de la segunda componente del rotor:** es $P'_z-R'_x$.
11. **"Las cruzadas son iguales ⇒ conservativo"** sin mirar si el dominio tiene agujeros.
12. **Potencial con "$+C$" en vez de "$+c(y,z)$"**, y no verificar el gradiente.
13. **$\varphi(A)-\varphi(B)$**: va final menos inicial.
14. **Resultado sin justificación.** "Todas las respuestas deben ser justificadas": el nombre del teorema y la hipótesis $\vec f\in C^1$ van siempre.

---

## Checkpoint

Mini-examen **armado** (no es una hoja real): los cuatro ítems son **variantes** de ítems reales, con otros números, para que no los tengas vistos. Formato de final reducido al tema. **Reloj: 50 minutos.** Sin apuntes. Elegí como en el final: **el teórico y dos de los tres prácticos**.

**T1.** a) Enuncie el teorema de Stokes (o del rotor). b) Indique si es verdadera o falsa, justificando: *la circulación de $\vec f(x,y,z)=\big(y+z^2,\ h(y),\ 2xz+x\big)$, con $h\in C^1(\mathbb R)$, a lo largo de toda curva cerrada contenida en un plano $x=k$ es nula.* (Variante de `2025-02-25 T1b`.)

**P1.** Sea $h\in C^1(\mathbb R)$ y $\vec f(x,y)=\big(3x^2+xy,\ h(y)+2x\big)$. Calcule la circulación de $\vec f$ a lo largo de la curva $C:\ y=1-x^2$, $y\ge0$, desde $(1,0)$ hasta $(-1,0)$. (Variante de `2026-07-14 P3`.)

**P2.** Sea $\vec f\in C^1(\mathbb R^3)$ con matriz jacobiana $D\vec f=\begin{pmatrix}P'_x&2y&x\\ 2z&Q'_y&2x\\ y&x&R'_z\end{pmatrix}$. Calcule la circulación de $\vec f$ a lo largo de la curva $C:\ x^2+y^2=2x\ \cap\ x+z=4$. Indique la orientación elegida. (Variante de `2026-07-14 T1b` con la curva corrida de `2025-12-02 P2`.)

**P3.** Calcule la integral de línea de $\vec f(x,y)=\big(2x\cos y+3,\ -x^2\operatorname{sen}y+2y\big)$ desde $(0,0)$ hasta $(1,\pi)$ a lo largo de la curva $y=\pi x^2$. (Variante de `2025-12-02 T1b`.)

<details>
<summary><strong>Resolución del Checkpoint y criterio de puntaje</strong></summary>

**T1 a)** Enunciado de §9.2: $\vec f\in C^1$; $S$ superficie orientable con normal $\check n$ y borde $C$ cerrado, orientado en correspondencia con $\check n$ (mano derecha); tesis $\oint_C\vec f\cdot d\vec s=\iint_S\operatorname{rot}\vec f\cdot\check n\,d\sigma$.

**T1 b)** $\vec f\in C^1(\mathbb R^3)$ porque $h\in C^1$.

$$
\operatorname{rot}\vec f=\big(R'_y-Q'_z,\ P'_z-R'_x,\ Q'_x-P'_y\big)=\big(0-0,\ \ 2z-(2z+1),\ \ 0-1\big)=(0,\ -1,\ -1)
$$

Una curva cerrada del plano $x=k$ es el borde de una porción $S$ de ese plano, con normal $\check n=(\pm1,0,0)$. $\operatorname{rot}\vec f\cdot\check n=0$, así que por Stokes la circulación es $\iint_S0\,d\sigma=0$. **Verdadero.** (Yapa: en un plano $z=k$ no sería nula: $\operatorname{rot}\vec f\cdot(0,0,1)=-1$ y la circulación vale $-\text{área}$.)

**P1.** La curva es abierta y $h$ es desconocida: cierro con $L$, el segmento del eje $x$ de $(-1,0)$ a $(1,0)$. $C\cup L$ es cerrada y antihoraria; $D:\ -1\le x\le1,\ 0\le y\le1-x^2$. $\vec f\in C^1$, Green: $Q'_x-P'_y=2-x$.

$$
\iint_D(2-x)\,dx\,dy=2\cdot\text{área}(D)-0=2\int_{-1}^1(1-x^2)\,dx=2\cdot\frac43=\frac83
$$

(el término $x$ integra $0$ por simetría). Segmento: $y=0$, $dy=0$, $\displaystyle\int_L=\int_{-1}^13x^2\,dx=2$.

$$
\int_C\vec f\cdot d\vec s=\frac83-2=\frac23
$$

**P2.** Rotor desde la jacobiana: $\big(a_{32}-a_{23},\ a_{13}-a_{31},\ a_{21}-a_{12}\big)=\big(x-2x,\ x-y,\ 2z-2y\big)=(-x,\ x-y,\ 2z-2y)$. La curva vive en el plano $z=4-x$ y se proyecta sobre $x^2+y^2=2x\iff(x-1)^2+y^2=1$: $D$ disco de centro $(1,0)$, radio $1$, área $\pi$. $S$: trozo del plano sobre $D$, $N=(1,0,1)$.

$$
\operatorname{rot}\vec f\cdot N=-x+2z-2y=-x+2(4-x)-2y=8-3x-2y
$$

$$
\oint_C\vec f\cdot d\vec s=8\pi-3\cdot\bar x\cdot\pi-2\cdot\bar y\cdot\pi=8\pi-3\pi-0=5\pi
$$

**Orientación:** normal con tercera componente positiva; $C$ antihoraria vista desde arriba. (Verificado por definición con $\vec f=(y^2+xz,\ 2xz+y^2,\ xy+z^2)$, que tiene esa jacobiana.)

**P3.** $P'_y=-2x\operatorname{sen}y=Q'_x$, $\vec f\in C^1(\mathbb R^2)$: conservativo. $\varphi=\int(2x\cos y+3)\,dx=x^2\cos y+3x+c(y)$; $\varphi'_y=-x^2\operatorname{sen}y+c'(y)=Q\Rightarrow c'=2y$, $c=y^2$.

$$
\varphi=x^2\cos y+3x+y^2,\qquad\varphi(1,\pi)-\varphi(0,0)=(-1+3+\pi^2)-0=2+\pi^2
$$

**Criterio de puntaje.** En el final cada ejercicio cuenta como "correctamente resuelto" o no; no hay medio punto asegurado. Marcá cada ítem como **bien** solo si cumple todo:

| Ítem | Para que cuente |
|---|---|
| T1 | a) las tres hipótesis ($C^1$, superficie orientable con borde, orientaciones compatibles) y la fórmula; b) rotor bien calculado, normal del plano $x=k$, conclusión "Verdadero" justificada por Stokes |
| P1 | dice que cierra la curva y con qué segmento; $Q'_x-P'_y=2-x$; integral doble $\tfrac83$; segmento $2$ con el sentido correcto; resultado $\tfrac23$ |
| P2 | rotor leído de la jacobiana; plano y proyección (disco corrido); $8-3x-2y$; resultado $5\pi$; **orientación indicada** |
| P3 | cruzadas iguales + dominio; potencial verificado; $2+\pi^2$ |

**Lectura:** T1 bien + 2 prácticos bien = el tema está para el final. Si falló un práctico, rehacé los 🔴 de esa familia (P1 → 7.A y ejemplo guiado 10; P2 → 8.A, 8.C; P3 → 3.A, 3.B). Si falló el T1 b), repasá 8.I y 8.K.

</details>

---

*Generado el 2026-12-07 para el final del 2026-12-16. Fuentes: `examenes/INDICE.md` (26 finales; `2026-02-24 P2` según la corrección del índice del 2026-12-07), resoluciones de `examenes/resueltos/` (2024-03-05, 2024-05-10 ×2, 2024-07-23 respuestas oficiales, 2024-07-30, 2025-02-18, 2025-07-29, 2026-02-10, 2026-05-19), `repaso/machete.md`, `repaso/practica-edo1.md`, `repaso/patrones-por-mesa.md`, `estrategia.md` y los apuntes 08, 09, 10, 11 y 16 de `segundo-parcial/apuntes/md/`. Figuras: `../img/02-figuras.py`. Todos los resultados verificados con sympy (y, donde fue posible, con la integral directa sobre la curva). Discrepancias marcadas con ⚠: `2026-05-19 T1b` (la resolución de `resueltos/` usa radio 3), `2026-02-10 P3` (el índice difiere del enunciado impreso) y `2026-02-24 P2` (`practica-edo1.md` usa la transcripción vieja).*
