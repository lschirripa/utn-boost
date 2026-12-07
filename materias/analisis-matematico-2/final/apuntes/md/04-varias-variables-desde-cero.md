# Varias variables desde cero: gradiente, derivada direccional, cadena, implícita y plano tangente — para el final

> Fuentes: `examenes/INDICE.md` (los 26 finales, 2024-03-05 → 2026-12-01: todos los enunciados salen de ahí), resoluciones de `examenes/resueltos/` leídas para ver cómo se presenta y para contrastar resultados (`2024-07-23_respuestas-oficiales.pdf`, que es la clave oficial de cátedra, y las resoluciones manuscritas de `2024-03-05`, `2024-05-10`, `2024-07-30`, `2024-10-09`, `2025-02-11`, `2025-02-18` y `2025-07-29`), `repaso/machete.md` (§4, §5, §8, §9), `repaso/formulario.md` (§1, §2), `simulacros/2026-09-28-simulacro-03.md` (T2 y P4), `../primer-parcial/repaso/machete.md` y `../primer-parcial/examenes/resueltos/AMII 1P 2022-10-05 resuelto.pdf` (pizarrones de cátedra). Todos los resultados verificados con sympy. Generado 2026-12-07.
>
> **Cómo usarla:** leé de arriba abajo. Cada sección trae la idea, la receta, cómo reconocer el ejercicio, los errores que cuestan el ítem y **qué dejar escrito en la hoja**. Los **Ejemplos guiados** son ítems reales de final resueltos a la vista: leelos con lápiz. Los **Tu turno** son el resto de los ítems reales del tema: hacelos en papel y sin mirar; la corrección está plegada (el enunciado va en texto plano en el título desplegable porque ahí no se renderizan fórmulas, y se repite en limpio adentro cuando hace falta). Prioridades: 🔴 hacelo sí o sí · 🟠 si te queda tiempo · ⚪ se toma poco.
>
> **Qué sale de los finales y qué es agregado mío:** los enunciados, la notación ($f'_x$, $f'(X_0,\check u)$, $\dfrac{\partial f}{\partial\check v}$, $Df$, versor con ˇ) y la forma de presentar salen de los finales y de las resoluciones. **No hay apuntes de clase de estos temas en el repo**, así que la teoría (definiciones, enunciados de teoremas y demostraciones) es la estándar de Análisis II, escrita por mí con las palabras de los enunciados de final: es agregado propio. También son agregados las explicaciones "en criollo", las cuentas intermedias, las figuras, el "atajo por grados" de §7 y el **Checkpoint** (tres variantes armadas sobre ítems reales, declaradas como tales).

---

## 0. Qué te toman

Este es el bloque "primer parcial" del final. **En los 26 finales hay al menos un ítem de estos temas**, en 20 de los 26 hay un **práctico** y en 2026 lo hubo en 7 de las 8 mesas. Los ítems están agrupados por familia, que es como conviene estudiarlos:

| Familia | Qué te piden | Veces | Fechas · ítems | Sección |
|---|---|---|---|---|
| **Implícita** $F(x,y,z)=0\Rightarrow z=f(x,y)$ | verificar hipótesis, $\nabla f$, y algo armado encima (recta normal, direccional máxima o nula, plano tangente) | **15** | 2024-03-05 T1b · 2024-05-10 P2 · 2024-10-09 P3 · 2024-12-03 P2 · 2024-12-10 T1b · 2024-12-17 P3 · 2025-02-18 T2b · 2025-05-20 P1 · 2025-07-29 T1a · 2025-12-09 P1 · 2026-02-10 P4 · 2026-03-03 P2 · 2026-07-28 P4 · **2026-12-01 T1a, T1b** | §4 |
| **Plano tangente y recta normal** a una superficie | ecuación del plano; "paralelo al plano…", "paralelo al $xy$", recta normal y dónde corta | **12** | 2024-07-23 T1b · 2024-10-09 P1 · 2024-12-10 P2 · 2025-02-11 T1b · 2025-05-20 T1b · 2025-12-02 P3 · 2025-12-09 P1 · 2026-05-19 T2a · 2026-07-14 P1 · **2026-09-29 T2a, P1** · **2026-12-01 P1** (+ los de implícita) | §3 |
| **Gradiente y derivada direccional** ($f$ diferenciable) | máxima, mínima ("máximo decrecimiento"), nula; recta normal a una curva de nivel | **13** | 2024-07-30 P3 · 2024-10-09 P3 · 2024-12-17 P3 · 2025-02-18 T2b · 2025-02-25 P3 · 2025-05-20 P1 · 2025-07-15 T1a · 2025-09-25 P1 · 2025-12-09 T1b · 2026-02-24 P4 · 2026-07-28 P4 · **2026-09-29 P1** · **2026-12-01 T1b** | §2 |
| **Regla de la cadena** | $h=f\circ g$ con jacobiana dada, con $f$ implícita o con un plano tangente como dato | **8** | 2024-07-30 P3 · 2024-12-03 T1a, T1b · 2024-12-17 P3 · 2025-05-20 P1 · 2025-07-15 T1a · 2025-12-09 T1a · 2026-02-10 P4 · **2026-09-29 P1** | §5 |
| **Curvas en el espacio y superficies parametrizadas** | recta tangente, plano normal, punto regular, plano ⟂ recta | **10** | 2024-05-10 T2, P4 · 2024-10-09 T1 · 2025-02-11 T1 · 2025-02-18 P1 · 2025-02-25 P2 · 2025-05-20 T2a · 2026-02-24 P1 · 2026-05-19 T2a · **2026-12-01 P1** | §6 |
| **Función partida en el origen** | direccionales por definición, continuidad, "¿diferenciable? ¿admite plano tangente?" | **9** | 2024-03-05 T2b · 2024-07-23 P1 · 2024-10-09 T2a · 2025-07-29 T2b · 2025-12-02 T2b · 2025-12-16 T2b · 2026-02-24 T1a · 2026-07-28 T1b · **2026-09-29 T1b** | §7 |
| **Teóricos del bloque** | definir derivada direccional, demostrar $f'(X_0,\check u)=\nabla f(X_0)\cdot\check u$, gradiente ⟂ nivel, función implícita, cadena matricial, definir continuo / diferenciable / punto regular | **12** | 2024-05-10 T2 · 2024-10-09 T1a · 2024-12-03 T1a · 2025-02-11 T1a · 2025-02-18 T2a · 2025-07-29 T2a · 2025-12-02 T2a · 2025-12-09 T1a · 2025-12-16 T2a · 2026-07-28 T1a · **2026-09-29 T1a** · **2026-12-01 T1a** | §8 |

Un mismo ítem puede estar en dos familias (la implícita casi nunca viene sola).

**Qué cambió en 2026.**

- **El T1 entero fue de este bloque en las tres últimas mesas:** 2026-07-28 (demostrar $f'(X_0,\check u)=\nabla f\cdot\check u$ + V/F de diferenciabilidad), 2026-09-29 (definir derivada direccional + calcularla por definición) y 2026-12-01 (condiciones del teorema de la función implícita + verificarlas + direccional máxima). Si llegás con §4, §7 y §8 sabidos, **el teórico que necesitás para aprobar sale de acá**.
- **Los prácticos ya no dan el gradiente servido:** lo esconden adentro de un objeto geométrico. En 2026-09-29 P1 el $\nabla f$ hay que leerlo de un plano tangente dado; en 2026-12-01 P1 el plano tangente sale de ser perpendicular a la recta tangente a una curva. Hasta 2025 era más común "con matriz jacobiana $Dg=\dots$".
- **Nuevo en el dataset:** enunciar las condiciones suficientes del teorema de la función implícita (2026-12-01 T1a). Antes solo se usaba, nunca se había pedido.

**Las dos últimas mesas.** 2026-09-29: T1a/T1b (definir direccional y calcularla por definición en $x^3/(x^2+y^2)$), T2a (V/F plano tangente paralelo al $xy$) y P1 (composición + plano tangente dado + dirección de máxima). 2026-12-01: T1a/T1b (función implícita + direccional máxima) y P1 (plano tangente perpendicular a la recta tangente a una curva paramétrica). Los cinco están resueltos como **ejemplos guiados** (11, 4, 7, 5 y 9).

> **🧭 Ruta corta (90 minutos para todo el tema)**
>
> - **Leé (35 min):** §1 entera → §2.1 (la tabla máxima/mínima/nula) → §3.1 (la tabla de normales) y §3.3 → §4.1–§4.2 → §5.1 → §7.2 y §7.4 → §8.1, §8.2 y §8.5.
> - **Hacé estos 6, en este orden (55 min):** ejemplo guiado 5 (2026-12-01 T1: implícita + direccional máxima) → ejemplo guiado 6 (la implícita más reciclada del dataset) → ejemplo guiado 7 (2026-09-29 P1: cadena con plano tangente como dato) → ejemplo guiado 9 (2026-12-01 P1) → ejemplo guiado 11 (2026-09-29 T1: direccional por definición) → tu turno 🔴 4.A (2026-07-28 P4, máximo decrecimiento). Tapá la resolución y hacelos en papel.
> - **Salteá:** §6.3 (superficies parametrizadas: cayó 2 veces, la última en 2025-02-11), los ⚪ y el Checkpoint.
> - **Para sumar un práctico alcanza con…** la receta de §4.2 (hallar $z_0$, verificar las tres hipótesis, $\nabla f=-\dfrac{(F'_x,F'_y)}{F'_z}$) más la tabla de §2.1. **Para sumar el teórico alcanza con…** §8.1 (definición), §8.2 (demostración de cinco líneas), §8.5 (función implícita) y saber hacer una direccional por definición (§7.2).
> - No se permite ningún material en el examen: las tablas del "Resumen en una página" van de memoria.

## 1. El idioma del bloque (lo mínimo para arrancar de cero)

Un **campo escalar** $f:A\subseteq\mathbb R^2\to\mathbb R$ le asigna un número a cada punto $(x,y)$. Tres dibujos distintos del mismo campo, que los enunciados mezclan todo el tiempo:

- **Gráfica:** la superficie $z=f(x,y)$ en $\mathbb R^3$.
- **Conjunto de nivel $c$:** los puntos donde $f$ vale $c$. Para $f(x,y)$ es una **curva de nivel** en el plano; para $F(x,y,z)$ es una **superficie de nivel** en el espacio. Toda superficie escrita como $F(x,y,z)=0$ es la superficie de nivel $0$ de $F$.
- **Derivadas parciales:** $f'_x$ es derivar respecto de $x$ con $y$ fija (pendiente de la gráfica caminando paralelo al eje $x$); $f'_y$ igual con $y$. El **gradiente** es el vector que las junta: $\nabla f=(f'_x,\,f'_y)$.

Palabras que usan los enunciados:

| Dicen | Quiere decir |
|---|---|
| $f\in C^1$ | las derivadas parciales existen y son continuas. **$C^1\Rightarrow$ diferenciable**, y con eso vale todo lo de §2 a §6 |
| $f$ diferenciable en $X_0$ | cerca de $X_0$ la gráfica se confunde con un plano (el plano tangente). Definición formal en §7.4 |
| versor $\check u$ | vector de norma $1$. De un vector cualquiera se saca dividiendo por su norma: $\check u=\dfrac{\bar v}{\lVert\bar v\rVert}$ |
| $f'(X_0,\check u)$, $\dfrac{\partial f}{\partial\check u}(X_0)$ | derivada direccional de $f$ en $X_0$ según $\check u$ (las dos notaciones aparecen en finales) |
| $Df$, "matriz jacobiana" | la matriz de todas las derivadas parciales: una fila por componente, una columna por variable. Para un campo escalar es el gradiente escrito como fila |
| recta normal / plano tangente (a una **superficie**) | la recta que sale perpendicular / el plano que la toca |
| recta tangente / plano normal (a una **curva**) | la recta que la toca / el plano perpendicular a ella |

**Hay dos mundos y lo primero es saber en cuál estás:**

- **Mundo A — la función es "linda"** (polinomios, exponenciales, logaritmos y senos donde están definidos, composiciones de eso, o te dicen "$f\in C^1$", "diferenciable"). Todo se hace con el **gradiente**: §2 a §6. En la hoja alcanza con escribir "$f$ es $C^1$ en un entorno del punto, luego es diferenciable".
- **Mundo B — la función viene con llave**, con un renglón para $(x,y)\neq(0,0)$ y otro para el origen. Ahí **no se puede usar el gradiente**: todo se hace **por definición**, con límites (§7). Confundir los mundos es el error más caro del bloque.

## 2. Gradiente y derivada direccional (mundo A)

### 2.1 La idea

Parate en $X_0$ y caminá en línea recta en la dirección del versor $\check u$. La **derivada direccional** $f'(X_0,\check u)$ es la pendiente con la que sube (o baja) $f$ en ese paseo. Las parciales son dos casos particulares: $f'_x$ es caminar con $\check u=(1,0)$ y $f'_y$ con $\check u=(0,1)$.

Si $f$ es diferenciable en $X_0$, no hace falta ningún límite:

$$
f'(X_0,\check u)=\nabla f(X_0)\cdot\check u=\lVert\nabla f(X_0)\rVert\cos\theta
$$

donde $\theta$ es el ángulo entre $\check u$ y el gradiente. Como $\cos\theta$ va de $-1$ a $1$, todo lo que te pueden preguntar sale de mirar ese ángulo:

| Piden | Dirección (versor) | Valor de la derivada |
|---|---|---|
| derivada direccional **máxima** / "crecimiento más rápido" | $\check u=\dfrac{\nabla f(X_0)}{\lVert\nabla f(X_0)\rVert}$ | $\lVert\nabla f(X_0)\rVert$ |
| **mínima** / "**máximo decrecimiento**" | $\check u=-\dfrac{\nabla f(X_0)}{\lVert\nabla f(X_0)\rVert}$ | $-\lVert\nabla f(X_0)\rVert$ |
| derivada direccional **nula** | las dos perpendiculares al gradiente: si $\nabla f=(p,q)$, $\check u=\pm\dfrac{(-q,\,p)}{\lVert\nabla f\rVert}$ | $0$ |

![Curvas de nivel de f, el gradiente en un punto y las direcciones de derivada máxima, mínima y nula](../img/04-fig1-gradiente-y-nivel.png)

### 2.2 El gradiente es perpendicular al conjunto de nivel

Si caminás **sobre** una curva de nivel, $f$ no cambia: la derivada en esa dirección es $0$. Por la tabla, esa dirección es perpendicular al gradiente. Conclusión que se usa todo el tiempo:

- En el plano: $\nabla f(P)$ es **normal a la curva de nivel** que pasa por $P$. Recta normal a la curva de nivel: $X=P+t\,\nabla f(P)$. Recta tangente: $\nabla f(P)\cdot(X-P)=0$.
- En el espacio: $\nabla F(P)$ es **normal a la superficie de nivel** $F=c$ que pasa por $P$. De acá sale todo §3.

(La demostración, que cayó dos veces como teórico, está en §8.4.)

### 2.3 Receta

1. **Justificá que $f$ es diferenciable** en el punto ("es $C^1$ por ser polinómica", o "el enunciado dice diferenciable").
2. Calculá $\nabla f$ y **evaluá en el punto**.
3. Si te dan la dirección, armá el **versor**:
   - "en la dirección del vector $\bar v$" → $\check u=\bar v/\lVert\bar v\rVert$;
   - "desde $A$ hacia el punto $B$" → $\bar v=B-A$ y normalizás;
   - "normal a la superficie $G=0$ en $X_0$" → $\check u=\pm\nabla G(X_0)/\lVert\nabla G(X_0)\rVert$; el signo lo decide la frase ("orientado hacia el origen": el que tenga producto escalar positivo con $O-X_0$).
4. Producto escalar $\nabla f(X_0)\cdot\check u$, o la fila de la tabla que corresponda.
5. Respondé **lo que piden**: "la dirección" es un versor; "la derivada direccional máxima" es un número; "dirección y sentido" es el versor con su signo.

**Cómo reconocerlo:** "derivada direccional", "dirección de máximo crecimiento / decrecimiento", "direcciones de derivada nula", "recta normal (o perpendicular) a la curva de nivel".

**Errores que cuestan el ítem:**

- No normalizar. La definición es con **versor**; si el enunciado da $(1,1,-1)$, se usa $(1,1,-1)/\sqrt3$. Así lo hace la resolución del 2024-07-30 P3, que termina en $-2/\sqrt3$. Escribí "tomo $\check u=\bar v/\lVert\bar v\rVert$".
- Dar el gradiente cuando piden la **dirección** (falta dividir por la norma), o dar una sola de las dos direcciones nulas.
- "Máximo decrecimiento" es $-\nabla f$, no $\nabla f$.
- Usar $\nabla f\cdot\check u$ con una función partida en el origen (mundo B).

**Qué dejar escrito en la hoja:** (1) "$f$ es diferenciable en $X_0$ porque …, entonces $f'(X_0,\check u)=\nabla f(X_0)\cdot\check u$"; (2) el gradiente evaluado; (3) el versor con su norma a la vista; (4) la respuesta en un recuadro, con una frase ("la derivada es máxima en la dirección y sentido del gradiente").

### Ejemplo guiado 1 — 2025-09-25 P1: direccional con versor normal a una esfera

> $f(x,y,z)=3x^2-5y+2z$. Calcular $f'(X_0,\check u)$ con $\check u$ orientado hacia el origen y normal a la superficie $x^2+y^2+z^2=6$ en $X_0=(2,1,1)$.

**Paso 1:** $f$ es polinómica, luego $C^1$ y diferenciable en todo $\mathbb R^3$: vale $f'(X_0,\check u)=\nabla f(X_0)\cdot\check u$.

**Paso 2:** $\nabla f=(6x,\,-5,\,2)$, así que $\nabla f(2,1,1)=(12,\,-5,\,2)$.

**Paso 3 — el versor.** $X_0$ está en la esfera ($4+1+1=6$). La esfera es la superficie de nivel $6$ de $G=x^2+y^2+z^2$ y su normal es $\nabla G(X_0)=(2x,2y,2z)=(4,2,2)$, paralela a $(2,1,1)$. Ese vector apunta hacia **afuera** (se aleja del origen). Hacia el origen es el opuesto:

$$
\check u=-\frac{(2,1,1)}{\sqrt{4+1+1}}=-\frac{(2,1,1)}{\sqrt6}
$$

**Paso 4:**

$$
f'(X_0,\check u)=(12,-5,2)\cdot\left(-\frac{(2,1,1)}{\sqrt6}\right)=-\frac{24-5+2}{\sqrt6}=-\frac{21}{\sqrt6}=-\frac{7\sqrt6}{2}\approx-8{,}57
$$

**Respuesta:** $f'(X_0,\check u)=-\dfrac{21}{\sqrt6}$. Es negativa: caminando hacia el origen $f$ decrece.

### Ejemplo guiado 2 — 2026-02-24 P4: recta normal a una curva de nivel

> $f(x,y)=x+y\,g(x,y)$ con $g$ diferenciable, $g(1,-2)=0$ y $\nabla g(1,-2)=(2,5)$. Hallar la recta normal a la curva de nivel $1$ de $f$ que pasa por $(1,-2)$.

**Paso 1 — el punto está en la curva de nivel 1:** $f(1,-2)=1+(-2)\cdot g(1,-2)=1+0=1$ ✓.

**Paso 2 — gradiente de $f$.** $f$ es suma y producto de funciones diferenciables, así que es diferenciable. El término $y\,g$ es un **producto** (no una composición): se deriva con la regla del producto.

$$
f'_x=1+y\,g'_x,\qquad f'_y=g+y\,g'_y
$$

En $(1,-2)$: $f'_x=1+(-2)(2)=-3$ y $f'_y=0+(-2)(5)=-10$. Entonces $\nabla f(1,-2)=(-3,-10)$.

**Paso 3:** el gradiente es normal a la curva de nivel (§2.2), y no es nulo. La recta normal pasa por $(1,-2)$ con esa dirección:

$$
(x,y)=(1,-2)+t\,(3,10),\quad t\in\mathbb R\qquad\Longleftrightarrow\qquad 10x-3y=16
$$

(Usé $(3,10)$ en vez de $(-3,-10)$: es la misma recta.)

### Tu turno 2

<details>
<summary>🟠 <strong>2.A (2025-02-25 P3)</strong> — Hallar g(x) para que ∇F ≡ (0,1) en todo ℝ², con F(x,y) = g′(x) − g(x) + x² + y, g′(0) = −2 y g(0) = 0.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — escribir el gradiente.** $F'_x=g''(x)-g'(x)+2x$ y $F'_y=1$. La segunda componente ya vale $1$. Falta pedir que la primera sea $0$ para todo $x$:

$$
g''-g'=-2x,\qquad g(0)=0,\ g'(0)=-2
$$

Es una EDO lineal de segundo orden (el método completo está en la guía 03).

**Paso 2 — homogénea.** $r^2-r=0\Rightarrow r=0,\ r=1$: $g_H=C_1+C_2e^{x}$.

**Paso 3 — particular.** El segundo miembro es un polinomio de grado 1, pero $r=0$ es raíz (las constantes ya están en $g_H$): hay **resonancia** y el candidato se multiplica por $x$: $g_p=x(Ax+B)=Ax^2+Bx$. Entonces $g_p''-g_p'=2A-2Ax-B=-2x$, de donde $A=1$ y $B=2A=2$.

**Paso 4 — condiciones** sobre $g=C_1+C_2e^{x}+x^2+2x$: $g(0)=C_1+C_2=0$ y $g'(0)=C_2+2=-2$. Sale $C_2=-4$, $C_1=4$.

**Respuesta:**

$$
g(x)=4-4e^{x}+x^2+2x
$$

**Verificación:** $F=g'-g+x^2+y=(-4e^x+2x+2)-(4-4e^x+x^2+2x)+x^2+y=y-2$, y $\nabla(y-2)=(0,1)$ ✓.

</details>

</details>

<details>
<summary>🟠 <strong>2.B (2025-12-09 T1b)</strong> — Comprobar que la dirección de crecimiento más rápido de F = 3x²y − 3yz es ortogonal a la tangente a γ(u) = (u, −u², u²) en (2, −4, 4). (El T1a pide demostrarlo en general: está en §8.4.)</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — $F$ es constante sobre la curva.** $F(\gamma(u))=3u^2(-u^2)-3(-u^2)(u^2)=-3u^4+3u^4=0$ para todo $u$: la curva está contenida en la superficie de nivel $0$ de $F$. Es la hipótesis del T1a.

**Paso 2 — el punto.** $\gamma(u)=(2,-4,4)$ para $u=2$.

**Paso 3 — dirección de crecimiento más rápido:** es la del gradiente ($F$ es polinómica, diferenciable). $\nabla F=(6xy,\ 3x^2-3z,\ -3y)$, y en $(2,-4,4)$: $\nabla F=(-48,\ 0,\ 12)$.

**Paso 4 — tangente a la curva:** $\gamma'(u)=(1,-2u,2u)$, $\gamma'(2)=(1,-4,4)$.

**Paso 5:** $\nabla F\cdot\gamma'(2)=-48+0+48=0$. Son ortogonales ✓.

</details>

</details>

## 3. Plano tangente y recta normal a una superficie

### 3.1 La idea: todo es encontrar el vector normal

Un plano queda determinado por un punto $P$ y un vector normal $\bar N$: $\bar N\cdot(X-P)=0$. La recta normal es la que pasa por $P$ con dirección $\bar N$. Entonces el problema es siempre el mismo: **¿quién es $\bar N$?** Depende de cómo te den la superficie:

| Cómo viene la superficie | Normal $\bar N$ en $P$ | Plano tangente |
|---|---|---|
| de nivel / implícita: $F(x,y,z)=c$ | $\nabla F(P)=(F'_x,F'_y,F'_z)$ | $\nabla F(P)\cdot(X-P)=0$ |
| gráfica: $z=f(x,y)$ | $(f'_x,\ f'_y,\ -1)$ | $z=f(x_0,y_0)+f'_x\,(x-x_0)+f'_y\,(y-y_0)$ |
| paramétrica: $X=\sigma(u,v)$ | $\sigma'_u\times\sigma'_v$ (§6.3) | $(\sigma'_u\times\sigma'_v)\cdot(X-P)=0$ |

La segunda fila es un caso de la primera: $z=f(x,y)$ es la superficie de nivel $0$ de $F(x,y,z)=f(x,y)-z$, y $\nabla F=(f'_x,f'_y,-1)$. No son dos fórmulas: es una.

### 3.2 Receta

1. **Completá el punto.** Si te dan $(x_0,y_0,z_0)$ con $z_0$ sin dato, reemplazá en la ecuación y despejalo. Si te lo dan completo, **verificá que pertenece a la superficie** (una línea).
2. **Normal:** la fila de la tabla que corresponda, evaluada en $P$.
3. **Plano tangente:** $\bar N\cdot(X-P)=0$. Desarrollado queda $ax+by+cz=d$ con $(a,b,c)=\bar N$ y $d=\bar N\cdot P$. **Recta normal:** $X=P+t\,\bar N$.
4. Lo que el enunciado arma encima (§3.3).
5. Control: reemplazá $P$ en la ecuación del plano; tiene que cumplirla.

### 3.3 Las preguntas que se arman encima

| El enunciado dice | Condición que hay que plantear |
|---|---|
| "puntos donde el plano tangente es **paralelo** al plano $ax+by+cz=d$" | normales proporcionales: $\nabla F(X_0)=\lambda\,(a,b,c)$, **junto con** $X_0\in S$. Es un sistema con $\lambda$ como incógnita extra |
| "plano tangente **paralelo al plano $xy$**" / "horizontal" | la normal es paralela a $(0,0,1)$: $F'_x(P)=F'_y(P)=0$. Para una gráfica: $\nabla f=(0,0)$ (punto crítico, guía 05) |
| "plano tangente **perpendicular a la recta** de dirección $\bar d$" | la normal del plano es paralela a la recta: $\bar N\parallel\bar d$ |
| "la recta normal es **paralela a la recta** $r$" | $\bar N\parallel\bar d_r$ |
| "¿la recta normal **corta** a la superficie $G=0$?" | meté $X(t)=P+t\bar N$ en $G=0$ y resolvé en $t$; cada solución es un punto |
| te **dan** el plano tangente a $z=f(u,v)$ en $(u_0,v_0,z_0)$: $au+bv+cz=d$ | despejá $z$: los coeficientes de $u$ y $v$ son $f'_u=-\dfrac ac$ y $f'_v=-\dfrac bc$, y $f(u_0,v_0)=z_0$. Es un dato disfrazado (2026-09-29 P1) |
| "¿admite plano tangente en el origen?" (función partida) | es preguntar si es **diferenciable**: §7.4 |

**Cómo reconocerlo:** "plano tangente", "recta normal", "paralelo al plano", "perpendicular a".

**Errores que cuestan el ítem:**

- Paralelo y perpendicular cruzados. Dos **planos** son paralelos si sus normales son paralelas. Un plano y una **recta** son perpendiculares si la normal del plano es paralela a la dirección de la recta.
- Leer mal la normal de un plano dado: en $2y-\dfrac z2=8$ la normal es $(0,2,-\tfrac12)$, no $(0,2,-1)$.
- En "paralelo a…", olvidarse de que el punto tiene que estar **en** la superficie (es la ecuación que fija $\lambda$) o quedarse con un solo signo de $\lambda$.
- En una gráfica, escribir la normal $(f'_x,f'_y,1)$: el tercer componente es $-1$ (o cambiás los tres signos: $(-f'_x,-f'_y,1)$).

**Qué dejar escrito en la hoja:** el punto verificado, "$F\in C^1$ y $\nabla F(P)\neq\bar0$, luego $\nabla F(P)$ es normal a $S$ en $P$", la ecuación del plano simplificada, y la conclusión con palabras si es V/F.

### Ejemplo guiado 3 — 2026-07-14 P1: plano tangente paralelo a un plano dado

> Hallar todos los puntos $X_0$ de $S:\ 2x^2+2y^2+z^2=10$ donde el plano tangente es paralelo a $4x+4y+2z=25$.

**Paso 1:** $S$ es la superficie de nivel $10$ de $F=2x^2+2y^2+z^2$, que es $C^1$. Normal en un punto cualquiera: $\nabla F=(4x,\,4y,\,2z)$. Normal del plano dado: $(4,4,2)$.

**Paso 2 — planos paralelos ⇔ normales proporcionales:**

$$
(4x,\ 4y,\ 2z)=\lambda\,(4,\ 4,\ 2)\quad\Longrightarrow\quad x=\lambda,\ y=\lambda,\ z=\lambda
$$

**Paso 3 — el punto tiene que estar en $S$:** $2\lambda^2+2\lambda^2+\lambda^2=10\Rightarrow5\lambda^2=10\Rightarrow\lambda=\pm\sqrt2$.

**Respuesta:** dos puntos, $X_0=(\sqrt2,\sqrt2,\sqrt2)$ y $X_0=(-\sqrt2,-\sqrt2,-\sqrt2)$.

**Control:** en $(\sqrt2,\sqrt2,\sqrt2)$ el plano tangente es $4\sqrt2(x-\sqrt2)+4\sqrt2(y-\sqrt2)+2\sqrt2(z-\sqrt2)=0$, o sea $4x+4y+2z=10\sqrt2$: mismos coeficientes que el dado ✓.

![Elipsoide con los dos planos tangentes paralelos al plano dado](../img/04-fig2-plano-tangente-paralelo.png)

### Ejemplo guiado 4 — 2026-09-29 T2a: V/F, plano tangente paralelo al plano $xy$

> V/F: la superficie $x^2+y^2+z+\operatorname{sen}(xz)-1=0$ tiene plano tangente paralelo al plano $xy$ en el punto $(0,1,z_0)$.

**Paso 1 — completar el punto:** con $x=0$, $y=1$: $0+1+z_0+\operatorname{sen}(0)-1=0\Rightarrow z_0=0$. El punto es $P=(0,1,0)$.

**Paso 2 — normal:** $F=x^2+y^2+z+\operatorname{sen}(xz)-1$ es $C^1$.

$$
\nabla F=\big(2x+z\cos(xz),\ \ 2y,\ \ 1+x\cos(xz)\big),\qquad\nabla F(0,1,0)=(0,\ 2,\ 1)
$$

**Paso 3:** el plano $xy$ ($z=0$) tiene normal $(0,0,1)$. Para que el plano tangente sea paralelo a él hace falta $\nabla F(P)\parallel(0,0,1)$, es decir $F'_x(P)=F'_y(P)=0$. Pero $F'_y(P)=2\neq0$.

**Respuesta: Falso.** El plano tangente en $(0,1,0)$ es $2(y-1)+z=0$, o sea $2y+z=2$, que no es horizontal.

### Tu turno 3

<details>
<summary>🔴 <strong>3.A (2025-12-02 P3)</strong> — f(x,y) = x²y + y² + 2y. Hallar todos los (x₀,y₀) para los cuales el plano tangente al gráfico de f es paralelo al plano 2y − z/2 = 8.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — normal del plano dado.** $2y-\dfrac z2=8$ tiene normal $(0,\,2,\,-\tfrac12)$, paralela a $(0,4,-1)$. (Despejando: $z=4y-16$, un plano de pendientes $0$ en $x$ y $4$ en $y$.)

**Paso 2 — normal del gráfico:** $(f'_x,\,f'_y,\,-1)$ con $f'_x=2xy$ y $f'_y=x^2+2y+2$ ($f$ polinómica, diferenciable).

**Paso 3 — paralelos:** $(f'_x,f'_y,-1)=\lambda(0,4,-1)$. La tercera componente da $\lambda=1$, y queda

$$
2xy=0,\qquad x^2+2y+2=4
$$

**Paso 4:** de la primera, $x=0$ o $y=0$.

- $x=0$: $2y+2=4\Rightarrow y=1$.
- $y=0$: $x^2=2\Rightarrow x=\pm\sqrt2$.

**Respuesta:** $(x_0,y_0)\in\{(0,1),\ (\sqrt2,0),\ (-\sqrt2,0)\}$. Los puntos de tangencia son $(0,1,3)$ y $(\pm\sqrt2,0,0)$, y los planos, $z=4y-1$ y $z=4y$.

</details>

</details>

<details>
<summary>🟠 <strong>3.B (2024-07-23 T1b, con respuesta oficial)</strong> — V/F: el plano tangente a z = f(x,y) + x² en (1,2,4) es z = 2x + 2, sabiendo que f ∈ C²(ℝ²) admite un máximo local 3 en (1,2).</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — qué dice el dato.** "Máximo local $3$ en $(1,2)$" son dos datos: $f(1,2)=3$ y, como $f$ es diferenciable, $\nabla f(1,2)=(0,0)$ (condición necesaria de extremo, guía 05).

**Paso 2:** sea $g(x,y)=f(x,y)+x^2$. $g(1,2)=3+1=4$: el punto $(1,2,4)$ está en el gráfico ✓.

$$
g'_x=f'_x+2x=0+2=2,\qquad g'_y=f'_y=0
$$

**Paso 3:** $z=4+2(x-1)+0\,(y-2)=2x+2$.

**Respuesta: Verdadero** (coincide con la respuesta oficial de cátedra, que lo resuelve en esas mismas cuatro líneas).

</details>

</details>

<details>
<summary>🟠 <strong>3.C (2024-10-09 P1, la parte de plano tangente)</strong> — Π = plano tangente a x² + y³ + z³ − z = 2 en (1,1,0). Hallar Π. (Después pide el flujo de f = (y,0,0) por la porción de Π con 4x² + y² ≤ 4, y ≥ 0, normal de tercera componente positiva.)</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1:** el punto está en la superficie: $1+1+0-0=2$ ✓.

**Paso 2:** $F=x^2+y^3+z^3-z-2$, $\nabla F=(2x,\ 3y^2,\ 3z^2-1)$, $\nabla F(1,1,0)=(2,\,3,\,-1)$.

**Paso 3:** $2(x-1)+3(y-1)-(z-0)=0$, o sea

$$
\Pi:\quad 2x+3y-z=5\qquad(z=2x+3y-5)
$$

**Lo que sigue es flujo (guía 01).** Resultado de referencia: la normal con tercera componente **positiva** es $(-2,-3,1)$, $f\cdot\bar N=-2y$ y $\displaystyle\iint_D-2y\,dA=-\dfrac{16}{3}$ sobre la media elipse $4x^2+y^2\le4$, $y\ge0$.

⚠ La resolución manuscrita de `resueltos/2024-10-09_resuelto.pdf` llega a $+\dfrac{16}{3}$ porque usa la normal $(2,3,-1)$, que tiene tercera componente **negativa**. Con la orientación que pide el enunciado el signo es $-$.

</details>

</details>

<details>
<summary>🟠 <strong>3.D (2025-12-09 P1, la parte de plano tangente)</strong> — β₀ = plano tangente a xyz + ln(xyz) − z = 0 en (1,1,1). Hallar β₀. (Después pide el flujo de f = (−xy + z, xy/2, xy − 2z + 4) por la porción de β₀ en el primer octante.)</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1:** el punto verifica la ecuación: $1+\ln1-1=0$ ✓.

**Paso 2:** $F=xyz+\ln(xyz)-z$ es $C^1$ cerca de $(1,1,1)$ (ahí $xyz>0$).

$$
F'_x=yz+\frac1x,\qquad F'_y=xz+\frac1y,\qquad F'_z=xy+\frac1z-1
$$

(porque $\ln(xyz)=\ln x+\ln y+\ln z$). En $(1,1,1)$: $\nabla F=(2,\,2,\,1)$.

**Paso 3:** $2(x-1)+2(y-1)+(z-1)=0$:

$$
\beta_0:\quad 2x+2y+z=5
$$

**Lo que sigue es flujo (guía 01).** Resultado de referencia: con $\bar N=(2,2,1)$ (hacia arriba) y $z=5-2x-2y$, queda $f\cdot\bar N=4$ constante; la proyección es el triángulo $x\ge0$, $y\ge0$, $x+y\le\tfrac52$, de área $\tfrac{25}{8}$; flujo $=4\cdot\tfrac{25}{8}=\tfrac{25}{2}$.

</details>

</details>

<details>
<summary>🟠 <strong>3.E (2024-12-10 P2, mezcla con Taylor)</strong> — f ∈ C³ y P(x,y) = 2 − x − 3y + 3x² + ½y² es su polinomio de Taylor de grado 2 en (1,1). Hallar a y b de g = f − 3ax + by para que el plano tangente al gráfico de g en A = (1,1,g(1,1)) sea 20x − 10y + 2z = D.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — leer $f$ del polinomio** (la lectura de un Taylor se explica en la guía 05). El polinomio de Taylor en $(1,1)$ coincide con $f$ en valor y en derivadas primeras **en ese punto**:

$$
f(1,1)=P(1,1)=2-1-3+3+\tfrac12=\tfrac32,\qquad\nabla f(1,1)=\nabla P(1,1)=(-1+6x,\ -3+y)\Big|_{(1,1)}=(5,\,-2)
$$

Ojo: $P$ está escrito en potencias de $x$ e $y$, no de $(x-1)$ e $(y-1)$; por eso se **deriva y evalúa**, no se leen los coeficientes directamente.

**Paso 2 — gradiente de $g$:** $g'_x=f'_x-3a=5-3a$, $g'_y=f'_y+b=-2+b$.

**Paso 3 — leer el plano dado:** $20x-10y+2z=D\Rightarrow z=\tfrac D2-10x+5y$. Sus pendientes son $g'_x=-10$ y $g'_y=5$.

**Paso 4:** $5-3a=-10\Rightarrow a=5$ y $-2+b=5\Rightarrow b=7$.

**Respuesta:** $a=5$, $b=7$. (De paso: $g(1,1)=\tfrac32-15+7=-\tfrac{13}{2}$ y $D=20-10+2\cdot(-\tfrac{13}{2})=-3$.)

</details>

</details>

<details>
<summary>⚪ <strong>3.F (2025-05-20 T1b, mezcla con extremos)</strong> — Hallar a tal que f(x,y) = (1 + y²)(x³ − 2ax² + 10) tenga plano tangente horizontal en (2, 0, f(2,0)); clasificar el extremo.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — plano tangente horizontal ⇔ $\nabla f(2,0)=(0,0)$** (§3.3).

$$
f'_x=(1+y^2)(3x^2-4ax),\qquad f'_y=2y\,(x^3-2ax^2+10)
$$

En $(2,0)$: $f'_y=0$ siempre, y $f'_x=12-8a=0\Rightarrow a=\tfrac32$.

**Paso 2 — clasificar** (criterio del Hessiano, guía 05). Con $a=\tfrac32$: $f=(1+y^2)(x^3-3x^2+10)$.

$$
f''_{xx}=(1+y^2)(6x-6)=6,\qquad f''_{xy}=2y(3x^2-6x)=0,\qquad f''_{yy}=2(x^3-3x^2+10)=12
$$

$\det H=6\cdot12-0=72>0$ y $f''_{xx}>0$: **mínimo local**, de valor $f(2,0)=6$. El plano tangente es $z=6$.

</details>

</details>

## 4. Derivación implícita: $F(x,y,z)=0$ define $z=f(x,y)$

Es la familia más tomada del bloque (15 ítems) y la que trae el ejercicio más reciclado del dataset.

### 4.1 La idea

Te dan una ecuación con $x$, $y$, $z$ mezcladas, por ejemplo $xz+z+y+\ln(z-xy)=10$. No se puede despejar $z$. Pero la ecuación describe una superficie, y **cerca de un punto donde esa superficie no se pone vertical** es la gráfica de una función $z=f(x,y)$, aunque no tengas la fórmula. El teorema de la función implícita dice cuándo pasa eso y cuánto valen las derivadas de $f$.

> **Teorema de la función implícita** (el enunciado que pide 2026-12-01 T1a). Sea $F:A\subseteq\mathbb R^3\to\mathbb R$ y $P=(x_0,y_0,z_0)$ interior a $A$. Si
>
> 1. $F(x_0,y_0,z_0)=0$ (el punto verifica la ecuación),
> 2. $F\in C^1$ en un entorno de $P$,
> 3. $F'_z(x_0,y_0,z_0)\neq0$,
>
> entonces la ecuación $F(x,y,z)=0$ define implícitamente una única función $z=f(x,y)$ de clase $C^1$ en un entorno de $(x_0,y_0)$, con $f(x_0,y_0)=z_0$, y sus derivadas (evaluadas en $P$) son $f'_x=-\dfrac{F'_x}{F'_z}$ y $f'_y=-\dfrac{F'_y}{F'_z}$.

De dónde salen las fórmulas (por si te las olvidás): como $F(x,y,f(x,y))=0$ para todo $(x,y)$ del entorno, derivando respecto de $x$ con la regla de la cadena queda $F'_x+F'_z\,f'_x=0$. Despejás $f'_x$. Se divide por $F'_z$: por eso la hipótesis 3.

### 4.2 Receta

1. **Pasá todo a un miembro:** $F(x,y,z)=\dots=0$.
2. **Hallá $z_0$.** Reemplazá $(x_0,y_0)$ y resolvé en $z$. Estas ecuaciones están armadas para que $z_0$ sea un entero que anula el logaritmo ($\ln1=0$) o el exponente ($e^0=1$): probá $z_0$ tal que el argumento del $\ln$ sea $1$. Si el enunciado ya da el punto completo, verificá que cumple la ecuación.
3. **Verificá las tres hipótesis por escrito:** $F(P)=0$; $F\in C^1$ en un entorno de $P$ (decí por qué: "suma, producto y composición de funciones $C^1$, con $z-xy>0$ cerca de $P$"); $F'_z(P)\neq0$ (con el número).
4. **Derivá $F$** como si $x,y,z$ fueran independientes y evaluá las tres parciales en $P$.
5. $\nabla f(x_0,y_0)=-\dfrac{\big(F'_x(P),\,F'_y(P)\big)}{F'_z(P)}$.
6. Seguí con lo que pidan:

| Piden | Cómo sigue |
|---|---|
| derivada direccional máxima / nula / máximo decrecimiento de $f$ | tabla de §2.1 con $\nabla f(x_0,y_0)$ |
| plano tangente o **recta normal al gráfico** de $f$ en $P$ | el gráfico de $f$ **es** la superficie $F=0$ cerca de $P$: la normal es directamente $\nabla F(P)$. No hace falta dividir |
| recta normal a la **curva de nivel** de $f$ por $(x_0,y_0)$ | dirección $\nabla f(x_0,y_0)$, en el plano (§2.2) |
| aproximación lineal | $f(x,y)\approx z_0+f'_x\,(x-x_0)+f'_y\,(y-y_0)$ (guía 05) |
| $g(x,y)=x\cdot f(x,y)$ | producto: $\nabla g=(f+x\,f'_x,\ x\,f'_y)$ |
| $h=f\circ g$ con $f$ implícita | regla de la cadena, §5 |
| V/F "verifica $z'_x=\dots z'_y$" | escribí $z'_x$ y $z'_y$ con las fórmulas y reemplazá |

**Cómo reconocerlo:** "define implícitamente", "$z=f(x,y)$ definida por la ecuación…", "en un entorno del punto". Si la letra de la función definida no es $z$ (por ejemplo $w=f(u,v)$ dada por $G(u,v,w)=0$), es lo mismo: se divide por la derivada respecto de la variable **despejada**.

**Errores que cuestan el ítem:**

- Derivar sin haber hallado $z_0$, o evaluar las parciales en $(x_0,y_0)$ olvidando el valor de $z$.
- El **signo menos** de las fórmulas.
- No escribir las hipótesis. En 2026-12-01 fueron el inciso a) entero.
- Derivar mal el logaritmo: $\dfrac{\partial}{\partial x}\ln(z-xy)=\dfrac{-y}{z-xy}$ (regla de la cadena).
- Confundir el gradiente de $F$ (tres componentes, normal a la superficie) con el de $f$ (dos componentes, vive en el plano $xy$).

**Qué dejar escrito en la hoja:** $F$ y el punto; las tres hipótesis con sus cuentas; "por el teorema de la función implícita existe $z=f(x,y)\in C^1$ en un entorno de $(x_0,y_0)$"; las parciales evaluadas; $\nabla f$; la respuesta.

### Ejemplo guiado 5 — 2026-12-01 T1 (el más reciente): condiciones + verificar + direccional máxima

> **a)** Sea $G:\mathbb R^3\to\mathbb R$. Indicar condiciones suficientes para que la ecuación $G(x,y,z)=0$ defina implícitamente una función $z=g(x,y)$ en un entorno de $(x_0,y_0)$ que verifica $z_0=g(x_0,y_0)$.
>
> **b)** Verificar que $2x+y+z+\operatorname{sen}(xyz)=0$ define implícitamente $z=g(x,y)$ en un entorno de $(0,0,0)$ con $g(0,0)=0$, y calcular la derivada direccional máxima de $g$ en $(0,0)$.

**a)** Es el teorema de §4.1 con las letras del enunciado. Condiciones suficientes:

1. $G(x_0,y_0,z_0)=0$;
2. $G\in C^1$ en un entorno de $(x_0,y_0,z_0)$;
3. $G'_z(x_0,y_0,z_0)\neq0$.

Entonces existe un entorno de $(x_0,y_0)$ y una única $z=g(x,y)$ de clase $C^1$ allí, con $g(x_0,y_0)=z_0$, $G(x,y,g(x,y))=0$, y $g'_x=-\dfrac{G'_x}{G'_z}$, $g'_y=-\dfrac{G'_y}{G'_z}$.

**b) Paso 1 — verificar las tres condiciones** con $G(x,y,z)=2x+y+z+\operatorname{sen}(xyz)$ y $P=(0,0,0)$:

1. $G(0,0,0)=0+0+0+\operatorname{sen}0=0$ ✓
2. $G\in C^1(\mathbb R^3)$: suma de un polinomio y de la composición del seno con un polinomio ✓
3. $G'_z=1+xy\cos(xyz)$, y $G'_z(0,0,0)=1\neq0$ ✓

Por el teorema, existe $z=g(x,y)$, $C^1$ en un entorno de $(0,0)$, con $g(0,0)=0$.

**Paso 2 — gradiente de $g$.**

$$
G'_x=2+yz\cos(xyz),\qquad G'_y=1+xz\cos(xyz)
$$

En $(0,0,0)$: $G'_x=2$, $G'_y=1$, $G'_z=1$.

$$
g'_x(0,0)=-\frac21=-2,\qquad g'_y(0,0)=-\frac11=-1,\qquad\nabla g(0,0)=(-2,\,-1)
$$

**Paso 3 — direccional máxima.** $g$ es $C^1$, luego diferenciable, y $g'(X_0,\check u)=\nabla g\cdot\check u$ es máxima en la dirección del gradiente y vale su norma:

$$
g'_{\text{máx}}=\lVert\nabla g(0,0)\rVert=\sqrt{4+1}=\sqrt5,\qquad\text{en la dirección }\check u=\frac{(-2,-1)}{\sqrt5}
$$

### Ejemplo guiado 6 — la implícita más reciclada: 2026-03-03 P2 ≡ 2024-05-10 P2 ≡ 2025-07-29 T1a

> $z=f(x,y)$ definida implícitamente por $xz+z+y+\ln(z-xy)=10$ en un entorno de $(2,1)$. **(a)** Fórmula de aproximación lineal (2026-03-03). **(b)** Recta normal al gráfico en $(2,1,f(2,1))$; ¿corta a la superficie $x+y^2=7$? (2024-05-10 y 2026-03-03). **(c)** V/F: esa recta normal es paralela a $r:\ \{-2x-y+8=0,\ z=3\}$ (2025-07-29 T1a).

Cayó tres veces en dos años. Los pasos 1 a 3 son comunes a las tres consignas.

**Paso 1 — $z_0$.** Con $x=2$, $y=1$: $2z+z+1+\ln(z-2)=10\Rightarrow3z+\ln(z-2)=9$. Pruebo el $z$ que anula el logaritmo, $z-2=1$: $z=3$ y $9+0=9$ ✓. Es el único, porque $3z+\ln(z-2)$ es creciente para $z>2$. Punto: $P=(2,1,3)$.

**Paso 2 — hipótesis.** $F(x,y,z)=xz+z+y+\ln(z-xy)-10$. $F(P)=0$ ✓. $F$ es $C^1$ donde $z-xy>0$, y en $P$ vale $3-2=1>0$ ✓.

$$
F'_x=z-\frac{y}{z-xy},\qquad F'_y=1-\frac{x}{z-xy},\qquad F'_z=x+1+\frac{1}{z-xy}
$$

En $P$ (donde $z-xy=1$): $F'_x=3-1=2$, $F'_y=1-2=-1$, $F'_z=2+1+1=4\neq0$ ✓. Por el teorema de la función implícita existe $z=f(x,y)\in C^1$ en un entorno de $(2,1)$ con $f(2,1)=3$.

**Paso 3 — gradiente de $f$:**

$$
f'_x(2,1)=-\frac24=-\frac12,\qquad f'_y(2,1)=-\frac{-1}{4}=\frac14
$$

**(a) Aproximación lineal:**

$$
f(x,y)\approx3-\frac12\,(x-2)+\frac14\,(y-1)
$$

**(b) Recta normal al gráfico.** El gráfico es la superficie $F=0$, así que su normal en $P$ es $\nabla F(P)=(2,-1,4)$ (es $-4$ veces $(f'_x,f'_y,-1)$: la misma dirección).

$$
X(t)=(2,1,3)+t\,(2,-1,4)=(2+2t,\ 1-t,\ 3+4t)
$$

Intersección con $x+y^2=7$: $(2+2t)+(1-t)^2=7\Rightarrow t^2+3=7\Rightarrow t=\pm2$. **Sí la corta, en dos puntos:** $t=2\to(6,-1,11)$ y $t=-2\to(-2,3,-5)$. (Control: $6+1=7$ ✓, $-2+9=7$ ✓.)

**(c) V/F.** Dirección de $r$: sobre ella $y=8-2x$ y $z=3$; parametrizando con $x=s$ queda $(s,\ 8-2s,\ 3)$, de dirección $(1,-2,0)$. La recta normal tiene dirección $(2,-1,4)$. No son proporcionales (la tercera componente es $4$ en una y $0$ en la otra). **Falso.**

### Tu turno 4

<details>
<summary>🔴 <strong>4.A (2026-07-28 P4)</strong> — Hallar la dirección y el sentido de máximo decrecimiento de z = g(x,y) en (0,0), si −2x² + 2y³ + z³ − xy − 2y = 1 define a g en un entorno de (0,0,z₀).</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — $z_0$:** con $x=y=0$ queda $z^3=1\Rightarrow z_0=1$. $P=(0,0,1)$.

**Paso 2 — hipótesis:** $F=-2x^2+2y^3+z^3-xy-2y-1$ es polinómica ($C^1$), $F(P)=0$ ✓, y

$$
F'_x=-4x-y,\qquad F'_y=6y^2-x-2,\qquad F'_z=3z^2
$$

En $P$: $F'_x=0$, $F'_y=-2$, $F'_z=3\neq0$ ✓. Existe $z=g(x,y)\in C^1$ cerca de $(0,0)$ con $g(0,0)=1$.

**Paso 3:** $g'_x=-\dfrac03=0$, $g'_y=-\dfrac{-2}{3}=\dfrac23$. $\nabla g(0,0)=\left(0,\tfrac23\right)$.

**Paso 4 — máximo decrecimiento:** sentido **opuesto** al gradiente.

$$
\check u=-\frac{\nabla g}{\lVert\nabla g\rVert}=(0,\,-1),\qquad g'\big((0,0),\check u\big)=-\lVert\nabla g\rVert=-\frac23
$$

**Respuesta:** la dirección del eje $y$, en el sentido de las $y$ negativas: $\check u=(0,-1)$.

</details>

</details>

<details>
<summary>🔴 <strong>4.B (2024-10-09 P3)</strong> — Hallar las direcciones de derivada direccional nula en x₀ = (4,2) de g(x,y) = x·f(x,y), donde z = f(x,y) está definida implícitamente por xy + z·e^(z−1) = 9 en un entorno de (4,2,1).</summary>

**Enunciado en limpio:** $g(x,y)=x\,f(x,y)$, con $f$ definida por $xy+z\,e^{z-1}=9$ cerca de $(4,2,1)$.

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — hipótesis.** $F=xy+z\,e^{z-1}-9$ es $C^1$; $F(4,2,1)=8+1\cdot e^{0}-9=0$ ✓.

$$
F'_x=y,\qquad F'_y=x,\qquad F'_z=e^{z-1}+z\,e^{z-1}=(1+z)\,e^{z-1}
$$

En $(4,2,1)$: $F'_x=2$, $F'_y=4$, $F'_z=2\neq0$ ✓.

**Paso 2:** $f'_x(4,2)=-\dfrac22=-1$, $f'_y(4,2)=-\dfrac42=-2$, y $f(4,2)=1$.

**Paso 3 — gradiente de $g$** (es un **producto**, no una composición):

$$
g'_x=f+x\,f'_x=1+4(-1)=-3,\qquad g'_y=x\,f'_y=4(-2)=-8
$$

$\nabla g(4,2)=(-3,-8)$, de norma $\sqrt{73}$.

**Paso 4 — direcciones nulas:** las perpendiculares al gradiente.

$$
\check u=\pm\frac{(8,\,-3)}{\sqrt{73}}
$$

Control: $(-3,-8)\cdot(8,-3)=-24+24=0$ ✓.

</details>

</details>

<details>
<summary>🟠 <strong>4.C (2025-02-18 T2b)</strong> — Hallar la recta en ℝ² perpendicular a la curva de nivel 1 de z = f(x,y) en (0,0), con f definida implícitamente por z³ + y + e^(xz) − 2 = 0. (El T2a pide definir curva de nivel y decir cuándo ∇f es perpendicular a ella: §8.4.)</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — el punto.** "Curva de nivel $1$ en $(0,0)$" significa $f(0,0)=1$, o sea $z_0=1$. Verifico: $1+0+e^{0}-2=0$ ✓. $P=(0,0,1)$.

**Paso 2 — hipótesis y parciales.** $F=z^3+y+e^{xz}-2$ es $C^1$.

$$
F'_x=z\,e^{xz},\qquad F'_y=1,\qquad F'_z=3z^2+x\,e^{xz}
$$

En $P$: $F'_x=1$, $F'_y=1$, $F'_z=3\neq0$ ✓.

**Paso 3:** $\nabla f(0,0)=\left(-\tfrac13,\,-\tfrac13\right)\neq\bar0$.

**Paso 4:** el gradiente es perpendicular a la curva de nivel, así que la recta pedida pasa por $(0,0)$ con dirección $(-\tfrac13,-\tfrac13)$, paralela a $(1,1)$:

$$
(x,y)=t\,(1,1)\qquad\Longleftrightarrow\qquad y=x
$$

(Coincide con la resolución manuscrita del 2025-02-18.) Dato extra para controlar: la curva de nivel $1$ es $1+y+e^{x}-2=0$, o sea $y=1-e^{x}$, que en $x=0$ tiene pendiente $-1$: perpendicular a $y=x$ ✓.

</details>

</details>

<details>
<summary>🟠 <strong>4.D (2024-12-03 P2)</strong> — S: 1 − x² − 3xz + y² − ln z = 2. Hallar los puntos donde el plano tangente a S en (0,1,z₀) corta a la curva C: y = x² ∩ z = 1 − 3x.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — $z_0$:** con $x=0$, $y=1$: $1+1-\ln z_0=2\Rightarrow\ln z_0=0\Rightarrow z_0=1$. $P=(0,1,1)$.

**Paso 2 — normal.** $F=1-x^2-3xz+y^2-\ln z-2$, $C^1$ para $z>0$.

$$
\nabla F=\left(-2x-3z,\ \ 2y,\ \ -3x-\frac1z\right),\qquad\nabla F(0,1,1)=(-3,\,2,\,-1)
$$

**Paso 3 — plano tangente:** $-3x+2(y-1)-(z-1)=0$, es decir

$$
3x-2y+z=-1
$$

**Paso 4 — intersección con $C$.** Los puntos de $C$ son $(x,\ x^2,\ 1-3x)$. Reemplazo: $3x-2x^2+1-3x=-1\Rightarrow x^2=1\Rightarrow x=\pm1$.

**Respuesta:** $(1,\,1,\,-2)$ y $(-1,\,1,\,4)$. Control: $3-2-2=-1$ ✓ y $-3-2+4=-1$ ✓.

</details>

</details>

<details>
<summary>🟠 <strong>4.E (2024-12-10 T1b)</strong> — V/F: z = f(x,y) definida implícitamente por zx + ln(z + y) = 0 verifica z′ₓ = z(y + z)·z′ᵧ.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Con $F(x,y,z)=zx+\ln(z+y)$:

$$
F'_x=z,\qquad F'_y=\frac{1}{z+y},\qquad F'_z=x+\frac{1}{z+y}
$$

Donde $F'_z\neq0$, por el teorema de la función implícita:

$$
z'_x=-\frac{z}{F'_z},\qquad z'_y=-\frac{1}{(z+y)\,F'_z}
$$

Entonces $z\,(y+z)\,z'_y=-\dfrac{z\,(y+z)}{(z+y)\,F'_z}=-\dfrac{z}{F'_z}=z'_x$.

**Respuesta: Verdadero.** (No hace falta ningún punto: la igualdad vale en todo punto donde la ecuación define a $z$.)

</details>

</details>

<details>
<summary>⚪ <strong>4.F (2024-03-05 T1b, mezcla con extremos)</strong> — V/F: 2z² + xyz − xy² − x³ = 0 define z = f(x,y) de clase C∞ en un entorno de (x₀,y₀,z₀) = (−12, 12√3, 24√3). Si la matriz Hessiana es Hf(x₀,y₀) = diag(√3/2, √3/2), entonces f alcanza un extremo local en (x₀,y₀).</summary>

<details>
<summary><strong>Resolución</strong></summary>

El Hessiano solo no alcanza: para que haya extremo primero tiene que ser **punto crítico**. Eso es lo que hay que verificar, y sale por implícita.

**Paso 1:** $F=2z^2+xyz-xy^2-x^3$. En $P=(-12,\,12\sqrt3,\,24\sqrt3)$: $2z^2=3456$, $xyz=-10368$, $-xy^2=5184$, $-x^3=1728$; suma $0$ ✓.

**Paso 2 — parciales en $P$:**

$$
F'_x=yz-y^2-3x^2=864-432-432=0
$$

$$
F'_y=xz-2xy=-288\sqrt3+288\sqrt3=0
$$

$$
F'_z=4z+xy=96\sqrt3-144\sqrt3=-48\sqrt3\neq0
$$

**Paso 3:** $\nabla f(x_0,y_0)=-\dfrac{(0,0)}{-48\sqrt3}=(0,0)$: es punto crítico.

**Paso 4** (criterio del Hessiano, guía 05): $\det Hf=\tfrac{\sqrt3}{2}\cdot\tfrac{\sqrt3}{2}=\tfrac34>0$ y $f''_{xx}=\tfrac{\sqrt3}{2}>0$: **mínimo local**.

**Respuesta: Verdadero.**

⚠ `machete.md §9` deja este V/F sin veredicto ("falta verificar $\nabla f=0$"): con la cuenta de arriba se puede decidir, y es Verdadero. La resolución manuscrita del 2024-03-05 también responde Verdadero, pero solo mira el Hessiano; lo que justifica el ítem es el paso 3. Nota: derivando dos veces la ecuación sale $f''_{yy}=\tfrac{\sqrt3}{6}$ y no $\tfrac{\sqrt3}{2}$ como dice el enunciado; no cambia la conclusión (sigue siendo definida positiva).

</details>

</details>

## 5. Regla de la cadena: $h=f\circ g$

### 5.1 La idea

Una composición es una función metida adentro de otra: primero $g$ lleva $(x,y)$ a un punto $(u,v)$, después $f$ le asigna un número a ese $(u,v)$. Escribir $h(x,y)=f(x^2-y^2,\,2xy)$ es lo mismo que decir $h=f\circ g$ con $g(x,y)=(x^2-y^2,\,2xy)$.

La regla de la cadena dice que las derivadas se **multiplican**, y con matrices queda en una línea:

$$
\nabla h(A)=\nabla f\big(g(A)\big)\cdot Dg(A)
$$

donde $Dg(A)$ es la matriz jacobiana de $g$ (fila 1: derivadas de la primera componente; fila 2: derivadas de la segunda) y $\nabla f$ va como fila. Componente a componente es lo mismo que

$$
h'_x=f'_u\,u'_x+f'_v\,v'_x,\qquad h'_y=f'_u\,u'_y+f'_v\,v'_y
$$

**La trampa del tema:** $Dg$ se evalúa en $A$, pero **$\nabla f$ se evalúa en el punto imagen $g(A)$**.

![Esquema de la composición: de A al punto imagen g(A) y de ahí a h(A)](../img/04-fig3-cadena-punto-imagen.png)

### 5.2 Las formas en que viene el dato

| El enunciado trae | Qué hacés |
|---|---|
| $h(x,y)=f(\text{expr}_1,\ \text{expr}_2)$ | la de adentro es $g=(\text{expr}_1,\text{expr}_2)$; calculás $Dg$ derivando |
| "con matriz jacobiana $Dg(A)=\dots$" | ya está: se usa tal cual |
| "el plano tangente al gráfico de $z=f(u,v)$ en $(u_0,v_0,\cdot)$ es…" | de ahí se **lee** $\nabla f(u_0,v_0)$ (§3.3). Controlá que $(u_0,v_0)=g(A)$ |
| $f$ definida implícitamente por $G(u,v,z)=0$ | $\nabla f$ por §4, **en el punto imagen** (hallando antes $z_0$) |
| $F=\varphi(\text{expresión})$ con $\varphi\in C^1$ genérica, "demostrar que…" | $F'_x=\varphi'(\cdot)\cdot\dfrac{\partial(\text{expresión})}{\partial x}$, ídem $y$, $z$; reemplazás en la igualdad pedida y $\varphi'$ sale de factor común |
| $g(x,y)=x\cdot f(x,y)$, $f+x^2$, $y\,g(x,y)$ | **no es composición**: regla del producto o de la suma (ejemplo guiado 2, tu turno 4.B) |

### 5.3 Receta

1. Identificá la función de **adentro** $g$ (de $(x,y)$ a $(u,v)$) y la de **afuera** $f$.
2. Calculá el **punto imagen** $g(A)$.
3. Conseguí $\nabla f$ **en $g(A)$** (fórmula, dato, plano tangente o implícita).
4. Armá $Dg(A)$.
5. Multiplicá fila por matriz: $\nabla h(A)=\nabla f(g(A))\cdot Dg(A)$.
6. Con $\nabla h(A)$ en la mano, seguí con §2 (máxima, nula) o §3 (plano tangente, recta normal a una superficie de nivel).

**Errores que cuestan el ítem:** evaluar $\nabla f$ en $A$; multiplicar en el otro orden o con la matriz traspuesta (control: fila de 2 por matriz de $2\times2$ da fila de 2); tratar un producto como composición.

**Qué dejar escrito en la hoja:** "$g$ es diferenciable en $A$ y $f$ es diferenciable en $g(A)$, entonces $h=f\circ g$ es diferenciable en $A$ y $\nabla h(A)=\nabla f(g(A))\cdot Dg(A)$", el punto imagen, las dos matrices y el producto.

### Ejemplo guiado 7 — 2026-09-29 P1: composición con el plano tangente como dato

> $h(x,y)=f(x^2-y^2,\,2xy)$ con $f:\mathbb R^2\to\mathbb R$ de clase $C^1$. Hallar la **dirección** de derivada direccional máxima de $h$ en $(x_0,y_0)=(2,1)$, sabiendo que el plano tangente al gráfico de $z=f(u,v)$ en $(3,4,f(3,4))$ es $4u-2v+2z=8$.

**Paso 1 — adentro y afuera.** $g(x,y)=(x^2-y^2,\ 2xy)$ y $h=f\circ g$. Punto imagen: $g(2,1)=(4-1,\ 4)=(3,4)$. Es justo el punto donde te dan el plano tangente: el dato está puesto para eso.

**Paso 2 — leer $\nabla f(3,4)$ del plano.** Despejo $z$: $2z=8-4u+2v\Rightarrow z=4-2u+v$. Los coeficientes de $u$ y $v$ son las derivadas parciales:

$$
f'_u(3,4)=-2,\qquad f'_v(3,4)=1
$$

**Paso 3 — jacobiana de $g$:**

$$
Dg(x,y)=\begin{pmatrix}2x&-2y\\ 2y&2x\end{pmatrix},\qquad Dg(2,1)=\begin{pmatrix}4&-2\\ 2&4\end{pmatrix}
$$

**Paso 4 — cadena.** $g$ es polinómica y $f\in C^1$: ambas diferenciables.

$$
\nabla h(2,1)=(-2,\ 1)\begin{pmatrix}4&-2\\ 2&4\end{pmatrix}=(-8+2,\ \ 4+4)=(-6,\ 8)
$$

**Paso 5 — dirección de máxima:** la del gradiente, hecha versor. $\lVert(-6,8)\rVert=10$.

$$
\check u=\frac{(-6,8)}{10}=\left(-\frac35,\ \frac45\right)
$$

**Respuesta:** $\check u=\left(-\tfrac35,\tfrac45\right)$. (La derivada máxima vale $10$; no la piden, pero es una línea más.)

### Ejemplo guiado 8 — 2024-12-17 P3: composición con $f$ implícita

> Hallar las direcciones de derivada direccional nula y máxima de $h=f\circ g$ en $(1,1)$, con $g(x,y)=(x^2y,\ x-y^2)$ y $z=f(u,v)$ definida por $z-u^2+v^2+\ln(v+z)=0$.

**Paso 1 — punto imagen:** $g(1,1)=(1,\,0)$, o sea $(u_0,v_0)=(1,0)$.

**Paso 2 — $z_0$:** en la ecuación, con $u=1$, $v=0$: $z-1+\ln z=0\Rightarrow z_0=1$ (y es única: $z+\ln z$ es creciente).

**Paso 3 — $\nabla f(1,0)$ por implícita.** $G(u,v,z)=z-u^2+v^2+\ln(v+z)$, $C^1$ donde $v+z>0$; $G(1,0,1)=0$ ✓.

$$
G'_u=-2u,\qquad G'_v=2v+\frac{1}{v+z},\qquad G'_z=1+\frac{1}{v+z}
$$

En $(1,0,1)$: $G'_u=-2$, $G'_v=1$, $G'_z=2\neq0$ ✓.

$$
f'_u=-\frac{-2}{2}=1,\qquad f'_v=-\frac12,\qquad\nabla f(1,0)=\left(1,\ -\tfrac12\right)
$$

**Paso 4 — jacobiana de $g$:**

$$
Dg=\begin{pmatrix}2xy&x^2\\ 1&-2y\end{pmatrix},\qquad Dg(1,1)=\begin{pmatrix}2&1\\ 1&-2\end{pmatrix}
$$

**Paso 5:**

$$
\nabla h(1,1)=\left(1,\ -\tfrac12\right)\begin{pmatrix}2&1\\ 1&-2\end{pmatrix}=\left(2-\tfrac12,\ \ 1+1\right)=\left(\tfrac32,\ 2\right)
$$

**Paso 6:** $\lVert\nabla h\rVert=\sqrt{\tfrac94+4}=\tfrac52$.

- **Máxima:** $\check u=\dfrac{(3/2,\,2)}{5/2}=\left(\tfrac35,\tfrac45\right)$, y vale $\tfrac52$.
- **Nulas:** $\check u=\pm\left(\tfrac45,\,-\tfrac35\right)$.

(Es la misma función implícita que la cátedra recicló cinco veces en primeros parciales, con otra $g$: no memorices el resultado, memorizá el camino.)

### Tu turno 5

<details>
<summary>🔴 <strong>5.A (2026-02-10 P4)</strong> — w = u²·ln(2x − 1), con u = f(x,y) definida implícitamente por u·y + e^(u−x) = 2. Hallar el plano tangente a la gráfica de w = h(x,y) en (1,1,w₀).</summary>

**Enunciado en limpio:** $w=u^2\ln(2x-1)$ con $u=f(x,y)$ dada por $uy+e^{u-x}=2$; plano tangente a $w=h(x,y)$ en $(1,1,w_0)$.

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — el punto.** En $(x,y)=(1,1)$: $u+e^{u-1}=2$; con $u=1$: $1+e^0=2$ ✓ (única: el miembro izquierdo es creciente). Entonces $u_0=1$ y $w_0=1^2\cdot\ln1=0$. Punto $(1,1,0)$.

**Paso 2 — derivadas de $u$ por implícita.** $G(x,y,u)=uy+e^{u-x}-2$, $C^1$:

$$
G'_x=-e^{u-x},\qquad G'_y=u,\qquad G'_u=y+e^{u-x}
$$

En $(1,1,1)$: $G'_x=-1$, $G'_y=1$, $G'_u=2\neq0$ ✓ (existe $u=f(x,y)\in C^1$).

$$
u'_x=\frac12,\qquad u'_y=-\frac12
$$

**Paso 3 — derivadas de $w$** (producto y cadena; ojo que $x$ aparece dos veces: adentro de $u$ y en el logaritmo):

$$
h'_x=2u\,u'_x\,\ln(2x-1)+u^2\cdot\frac{2}{2x-1},\qquad h'_y=2u\,u'_y\,\ln(2x-1)
$$

En $(1,1)$, con $\ln1=0$: $h'_x=0+1\cdot2=2$ y $h'_y=0$.

**Paso 4:** $w=0+2(x-1)+0\,(y-1)$.

**Respuesta:** $w=2x-2$.

(Los términos con $u'_x$, $u'_y$ mueren porque multiplican a $\ln1=0$; igual hay que calcularlos para justificar que existen.)

</details>

</details>

<details>
<summary>🟠 <strong>5.B (2025-05-20 P1)</strong> — Hallar la recta normal a la superficie de nivel 2 de h en x₀ = (1,3,4), con h = f∘g, w = f(u,v) definida implícitamente por 2v + u·e^(w−2) − w = −1 en un entorno de (−1, 1, w₀), y g de clase C¹ con g(1,3,4) = (−1,1) y Dg(1,3,4) = [(2,2,4); (−1,2,0)].</summary>

**Enunciado en limpio:** $w=f(u,v)$ dada por $2v+u\,e^{w-2}-w=-1$ en un entorno de $(-1,1,w_0)$; $g(1,3,4)=(-1,1)$; $Dg(1,3,4)=\begin{pmatrix}2&2&4\\-1&2&0\end{pmatrix}$.

<details>
<summary><strong>Resolución</strong></summary>

Acá $g:\mathbb R^3\to\mathbb R^2$ y $h:\mathbb R^3\to\mathbb R$; la normal a la superficie de nivel de $h$ es $\nabla h(x_0)$.

**Paso 1 — qué dice "nivel 2".** $x_0$ está en la superficie de nivel $2$: $h(x_0)=f(g(x_0))=2$, o sea $w_0=2$ en el punto imagen $(u_0,v_0)=g(x_0)$. Reemplazando $w=2$ en la ecuación: $2v_0+u_0-2=-1$.

**Paso 2 — $\nabla f$ por implícita.** $G(u,v,w)=2v+u\,e^{w-2}-w+1$:

$$
G'_u=e^{w-2},\qquad G'_v=2,\qquad G'_w=u\,e^{w-2}-1
$$

Con $w=2$: $G'_u=1$, $G'_v=2$, $G'_w=u_0-1$ (tiene que ser $\neq0$ para que la ecuación defina a $f$).

$$
\nabla f(u_0,v_0)=-\frac{(1,\ 2)}{u_0-1}
$$

**Paso 3 — cadena:**

$$
\nabla h(x_0)=-\frac{1}{u_0-1}\,(1,\ 2)\begin{pmatrix}2&2&4\\-1&2&0\end{pmatrix}=-\frac{1}{u_0-1}\,(2-2,\ \ 2+4,\ \ 4+0)=-\frac{(0,\ 6,\ 4)}{u_0-1}
$$

**Paso 4:** para la recta solo importa la **dirección**, y es $(0,6,4)\parallel(0,3,2)$ cualquiera sea $u_0\neq1$.

**Respuesta:** $X=(1,3,4)+t\,(0,3,2)$, $t\in\mathbb R$.

**Control con el dato del enunciado:** $g(1,3,4)=(-1,1)$, o sea $u_0=-1$, $v_0=1$. Cierra con el Paso 1 ($2\cdot1+(-1)-2=-1$ ✓), $G'_w=u_0-1=-2\neq0$ ✓, $\nabla f(-1,1)=\left(\tfrac12,\ 1\right)$ y $\nabla h(x_0)=(0,\ 3,\ 2)$.

</details>

</details>

<details>
<summary>🟠 <strong>5.C (2024-07-30 P3)</strong> — g(x,y,z) = (x + y + z − 1, xy + z² − 1) y h(u,v) = cos u + e^v. Hallar la derivada direccional de f = h∘g en (0,0,1) según el vector (1,1,−1).</summary>

<details>
<summary><strong>Resolución</strong></summary>

Ojo con los nombres: acá la de adentro es $g$ y la de afuera es $h$.

**Paso 1 — punto imagen:** $g(0,0,1)=(0+0+1-1,\ 0+1-1)=(0,0)$.

**Paso 2 — $\nabla h$ en el punto imagen:** $\nabla h=(-\operatorname{sen}u,\ e^{v})$, $\nabla h(0,0)=(0,\,1)$.

**Paso 3 — jacobiana de $g$:**

$$
Dg=\begin{pmatrix}1&1&1\\ y&x&2z\end{pmatrix},\qquad Dg(0,0,1)=\begin{pmatrix}1&1&1\\ 0&0&2\end{pmatrix}
$$

**Paso 4:** $\nabla f(0,0,1)=(0,\ 1)\begin{pmatrix}1&1&1\\0&0&2\end{pmatrix}=(0,\ 0,\ 2)$.

**Paso 5 — versor:** $\check u=\dfrac{(1,1,-1)}{\sqrt3}$. Todas las funciones son $C^1$, vale la fórmula:

$$
f'\big((0,0,1),\check u\big)=(0,0,2)\cdot\frac{(1,1,-1)}{\sqrt3}=-\frac{2}{\sqrt3}
$$

**Respuesta:** $-\dfrac{2}{\sqrt3}$ (coincide con la resolución manuscrita del 2024-07-30, que también normaliza el vector).

</details>

</details>

<details>
<summary>🟠 <strong>5.D (2024-12-03 T1)</strong> — a) Enunciar la regla de la cadena en forma matricial, con hipótesis. b) Sea F(x,y,z) = φ(z/(xy)) con φ ∈ C¹ y xy ≠ 0. Demostrar que x·F′ₓ + y·F′ᵧ + 2z·F′_z = 0.</summary>

**Enunciado en limpio (b):** $F(x,y,z)=\varphi\!\left(\dfrac{z}{xy}\right)$; demostrar $x\,F'_x+y\,F'_y+2z\,F'_z=0$.

<details>
<summary><strong>Resolución</strong></summary>

**a)** Sean $g:A\subseteq\mathbb R^n\to\mathbb R^m$ diferenciable en $X_0$ (interior a $A$) y $f:B\subseteq\mathbb R^m\to\mathbb R^p$ diferenciable en $Y_0=g(X_0)$ (interior a $B$), con $g(A)\subseteq B$. Entonces $h=f\circ g$ es diferenciable en $X_0$ y

$$
Dh(X_0)=Df\big(g(X_0)\big)\cdot Dg(X_0)
$$

(producto de matrices jacobianas: la de $f$, de $p\times m$, evaluada en $g(X_0)$, por la de $g$, de $m\times n$, evaluada en $X_0$).

**b)** Llamo $t=\dfrac{z}{xy}$; $F=\varphi(t)$ es composición de funciones $C^1$ (para $xy\neq0$). Por la regla de la cadena:

$$
F'_x=\varphi'(t)\cdot\left(-\frac{z}{x^2y}\right),\qquad F'_y=\varphi'(t)\cdot\left(-\frac{z}{xy^2}\right),\qquad F'_z=\varphi'(t)\cdot\frac{1}{xy}
$$

Reemplazo:

$$
x\,F'_x+y\,F'_y+2z\,F'_z=\varphi'(t)\left(-\frac{z}{xy}-\frac{z}{xy}+\frac{2z}{xy}\right)=\varphi'(t)\cdot0=0\qquad\blacksquare
$$

</details>

</details>

<details>
<summary>⚪ <strong>5.E (2025-07-15 T1a)</strong> — V/F: la derivada direccional de h(x,y) = f(xy, x − y) en (1,2) en la dirección hacia el punto (3,5), con matriz jacobiana Df(u,v) = (2u + v, u), es −11/5.</summary>

<details>
<summary><strong>Resolución</strong></summary>

La matriz jacobiana de un campo escalar es una fila: $Df(u,v)=\nabla f(u,v)=(2u+v,\ u)$. (El índice la tenía mal transcripta como una matriz de $2\times2$ y por eso `machete.md §9` lo dejaba sin veredicto; se corrigió contra el PDF el 2026-12-07.)

**Paso 1:** $g(x,y)=(xy,\ x-y)$, $g(1,2)=(2,\,-1)$.

**Paso 2:** $\nabla f(2,-1)=(2\cdot2-1,\ 2)=(3,\,2)$.

**Paso 3:** $Dg=\begin{pmatrix}y&x\\1&-1\end{pmatrix}$, $Dg(1,2)=\begin{pmatrix}2&1\\1&-1\end{pmatrix}$.

**Paso 4:** $\nabla h(1,2)=(3,\ 2)\begin{pmatrix}2&1\\1&-1\end{pmatrix}=(8,\ 1)$.

**Paso 5 — versor "hacia $(3,5)$":** $\bar v=(3,5)-(1,2)=(2,3)$, $\check u=\dfrac{(2,3)}{\sqrt{13}}$.

$$
h'\big((1,2),\check u\big)=\frac{16+3}{\sqrt{13}}=\frac{19}{\sqrt{13}}\approx5{,}27
$$

**Respuesta: Falso** ($\tfrac{19}{\sqrt{13}}\neq-\tfrac{11}{5}$). El método es el que importa: punto imagen → $\nabla f$ ahí → $Dg$ → producto → versor.

</details>

</details>

## 6. Curvas en el espacio y superficies parametrizadas

### 6.1 Curva dada por una parametrización $\lambda(t)$

Una curva paramétrica es la trayectoria de un punto que se mueve: $\lambda(t)=(x(t),y(t),z(t))$. Su derivada $\lambda'(t_0)$ es el **vector velocidad**: tangente a la curva en $\lambda(t_0)$.

- **Recta tangente** en $P=\lambda(t_0)$: $X=P+s\,\lambda'(t_0)$.
- **Plano normal** en $P$: el plano perpendicular a la curva, $\lambda'(t_0)\cdot(X-P)=0$.
- **Punto regular:** $P=\lambda(t_0)$ es regular si existe $\lambda'(t_0)$ y $\lambda'(t_0)\neq\bar0$ (hay recta tangente). Si $\lambda'(t_0)=\bar0$, no.
- **Punto simple:** la curva pasa por él una sola vez (hay un único $t$ del intervalo con $\lambda(t)=P$).

Receta: (1) **hallá $t_0$** resolviendo $\lambda(t)=P$; usá la componente más fácil y **verificá con las otras dos** (puede haber valores de $t$ que cumplen una y no las demás); (2) derivá componente a componente y evaluá en $t_0$; (3) armá la recta o el plano.

### 6.2 Curva dada como intersección de dos superficies

Si $C=\{F_1=0\}\cap\{F_2=0\}$, la tangente a $C$ en $P$ es perpendicular a las dos normales, así que es su producto vectorial:

$$
\bar T=\nabla F_1(P)\times\nabla F_2(P)=\begin{vmatrix}\check\imath&\check\jmath&\check k\\ a_1&a_2&a_3\\ b_1&b_2&b_3\end{vmatrix}=\big(a_2b_3-a_3b_2,\ \ a_3b_1-a_1b_3,\ \ a_1b_2-a_2b_1\big)
$$

Con $\bar T$ se arman la recta tangente y el plano normal igual que en §6.1. Control obligatorio: $\bar T\cdot\nabla F_1=0$ y $\bar T\cdot\nabla F_2=0$. Alternativa: si de las dos ecuaciones podés despejar dos variables en función de la tercera, parametrizás y usás §6.1.

Si la curva depende de una función que hay que hallar antes ("$\varphi$ solución de $y''=6x$…", "$\varphi$ trayectoria ortogonal a…"), primero se resuelve la EDO (guía 03) y después es esto.

### 6.3 Superficie parametrizada y punto regular

Una **superficie parametrizada** es la imagen de una función continua $\sigma:D\subseteq\mathbb R^2\to\mathbb R^3$, $\sigma(u,v)=(x(u,v),y(u,v),z(u,v))$. Los vectores $\sigma'_u$ y $\sigma'_v$ son tangentes a la superficie, y su producto vectorial es normal:

$$
\bar N=\sigma'_u(u_0,v_0)\times\sigma'_v(u_0,v_0)
$$

$P=\sigma(u_0,v_0)$ es **punto regular** si $\sigma$ es diferenciable en $(u_0,v_0)$ y $\bar N\neq\bar0$: ahí hay plano tangente, $\bar N\cdot(X-P)=0$, y recta normal, $X=P+t\bar N$. Receta: (1) hallá $(u_0,v_0)$ resolviendo $\sigma(u,v)=P$ (tres ecuaciones, dos incógnitas: verificá la tercera); (2) $\sigma'_u$, $\sigma'_v$ evaluadas; (3) producto vectorial.

### 6.4 Cruces entre curvas y superficies

| Dicen | Condición |
|---|---|
| "el plano tangente a $S$ es **perpendicular** a la recta tangente a $C$" | la normal del plano es paralela a la tangente: $\nabla F(P)\parallel\lambda'(t_0)$ |
| "hallar el plano tangente sabiendo que es perpendicular a la recta tangente a $C$ en $Q$" | la normal del plano **es** $\lambda'(t_0)$; el plano pasa por el punto de la superficie, **no** por $Q$ |
| "¿en qué puntos el plano corta a la curva?" | meté la parametrización de la curva en la ecuación del plano |
| "plano normal a $C$" vs "plano tangente a $S$" | el primero tiene por normal a la **tangente de la curva**; el segundo, al **gradiente de la superficie** |

**Errores que cuestan el ítem:** quedarse con un $t_0$ que no cumple las tres componentes; signo de la componente del medio en el producto vectorial; hacer pasar el plano por el punto equivocado; dar un vector cuando piden una recta (falta el punto).

**Qué dejar escrito en la hoja:** el $t_0$ con la verificación, "$\lambda'(t_0)\neq\bar0$, luego $P$ es punto regular y $\lambda'(t_0)$ dirige la recta tangente", y la ecuación final.

### Ejemplo guiado 9 — 2026-12-01 P1 (el más reciente): plano tangente perpendicular a una recta tangente

> $f:\mathbb R^2\to\mathbb R$ diferenciable. Hallar la ecuación del plano tangente a $z=f(x,y)$ en $(2,1,3)$, sabiendo que ese plano es perpendicular a la recta tangente a la curva $(x,y,z)=(t^3-2t^2,\ t^2-2,\ e^{t-2})$ en $(0,2,1)$.

**Paso 1 — $t_0$.** De la segunda componente: $t^2-2=2\Rightarrow t=\pm2$. Verifico con la primera: $t=2$ da $8-8=0$ ✓; $t=-2$ da $-8-8=-16$ ✗. Tercera con $t=2$: $e^0=1$ ✓. Entonces $t_0=2$.

**Paso 2 — vector tangente:**

$$
\lambda'(t)=\big(3t^2-4t,\ \ 2t,\ \ e^{t-2}\big),\qquad\lambda'(2)=(4,\ 4,\ 1)\neq\bar0
$$

**Paso 3 — la condición.** Un plano es perpendicular a una recta cuando su normal es paralela a la dirección de la recta. Entonces la normal del plano tangente es $\bar N=(4,4,1)$.

**Paso 4 — el plano pasa por $(2,1,3)$** (el punto de la superficie, no el de la curva):

$$
4(x-2)+4(y-1)+1\,(z-3)=0\qquad\Longrightarrow\qquad 4x+4y+z=15
$$

**Respuesta:** $4x+4y+z=15$. Control: $8+4+3=15$ ✓. (De paso, despejando $z=15-4x-4y$ se lee $f'_x(2,1)=f'_y(2,1)=-4$.)

![La curva del 2026-12-01 P1 con su recta tangente y su plano normal en (0,2,1)](../img/04-fig4-curva-tangente-plano-normal.png)

El plano verde de la figura es el plano normal a la curva en $(0,2,1)$, $4x+4y+z=9$. El plano tangente pedido es **paralelo** a ese (misma normal), pero pasa por $(2,1,3)$.

### Ejemplo guiado 10 — 2025-02-18 P1: plano normal a una curva intersección (con una EDO adentro)

> Hallar el plano normal $\alpha_0$ a $C$ en $(1,0,1)$, con $C:\ z=\varphi(x)-y\ \cap\ z=x+y$ y $\varphi$ la solución de $y''=6x$ con $y(0)=y'(0)=0$.

**Paso 1 — la EDO** (se integra dos veces): $y'=3x^2+C_1$, con $y'(0)=0\Rightarrow C_1=0$; $y=x^3+C_2$, con $y(0)=0\Rightarrow C_2=0$. Entonces $\varphi(x)=x^3$.

**Paso 2 — la curva:** $F_1=x^3-y-z=0$ y $F_2=x+y-z=0$. El punto $(1,0,1)$ cumple las dos: $1-0-1=0$ ✓, $1+0-1=0$ ✓.

**Paso 3 — gradientes en $P$:** $\nabla F_1=(3x^2,-1,-1)=(3,-1,-1)$ y $\nabla F_2=(1,1,-1)$.

**Paso 4 — producto vectorial:**

$$
\bar T=(3,-1,-1)\times(1,1,-1)=\big((-1)(-1)-(-1)(1),\ \ (-1)(1)-(3)(-1),\ \ (3)(1)-(-1)(1)\big)=(2,\ 2,\ 4)
$$

Control: $(2,2,4)\cdot(3,-1,-1)=6-2-4=0$ ✓ y $(2,2,4)\cdot(1,1,-1)=2+2-4=0$ ✓.

**Paso 5 — plano normal:** $2(x-1)+2(y-0)+4(z-1)=0$.

**Respuesta:** $\alpha_0:\ x+y+2z=3$ (la resolución manuscrita del 2025-02-18 lo deja como $2x+2y+4z=6$: es el mismo plano).

### Tu turno 6

<details>
<summary>🔴 <strong>6.A (2026-05-19 T2a)</strong> — V/F: el plano tangente a S: x³z + xy − xz² = −3 en (1,−1,2) y la recta tangente a C: (t², 2t + 1, 2t²) en ese mismo punto son perpendiculares.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — el punto está en $S$:** $1\cdot2+(1)(-1)-1\cdot4=-3$ ✓.

**Paso 2 — normal del plano tangente:** $F=x^3z+xy-xz^2+3$.

$$
\nabla F=\big(3x^2z+y-z^2,\ \ x,\ \ x^3-2xz\big),\qquad\nabla F(1,-1,2)=(6-1-4,\ 1,\ 1-4)=(1,\ 1,\ -3)
$$

**Paso 3 — tangente a la curva:** $2t+1=-1\Rightarrow t=-1$; verifico $t^2=1$ ✓ y $2t^2=2$ ✓. $\lambda'(t)=(2t,\,2,\,4t)$, $\lambda'(-1)=(-2,\,2,\,-4)$.

**Paso 4:** plano y recta son perpendiculares ⇔ $\nabla F(P)\parallel\lambda'(t_0)$. Pero $(1,1,-3)$ y $(-2,2,-4)$ no son proporcionales: $\tfrac{-2}{1}\neq\tfrac21$.

**Respuesta: Falso.** (Tampoco la recta está contenida en el plano: $(1,1,-3)\cdot(-2,2,-4)=12\neq0$.)

</details>

</details>

<details>
<summary>🟠 <strong>6.B (2025-02-25 P2)</strong> — φ(x) = trayectoria ortogonal a la familia Kx = e^(−2y) que pasa por (0,0). Hallar la recta tangente y el plano normal en (−1,0,−1) a C: y + z + x·φ(x) = −2 ∩ z − 4y = −1.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — la trayectoria ortogonal** (método en la guía 03). Derivo la familia $Kx=e^{-2y}$ respecto de $x$: $K=-2y'e^{-2y}$. Elimino $K$ con $K=\dfrac{e^{-2y}}{x}$: $\dfrac{e^{-2y}}{x}=-2y'e^{-2y}\Rightarrow y'=-\dfrac{1}{2x}$. La familia ortogonal tiene la pendiente opuesta e inversa: $y'=2x\Rightarrow y=x^2+C$. Por $(0,0)$: $C=0$. Entonces $\varphi(x)=x^2$.

**Paso 2 — la curva:** $F_1=y+z+x^3+2=0$ y $F_2=z-4y+1=0$. El punto $(-1,0,-1)$: $0-1-1+2=0$ ✓ y $-1-0+1=0$ ✓.

**Paso 3:** $\nabla F_1=(3x^2,1,1)=(3,1,1)$ y $\nabla F_2=(0,-4,1)$.

**Paso 4:**

$$
\bar T=(3,1,1)\times(0,-4,1)=\big(1\cdot1-1\cdot(-4),\ \ 1\cdot0-3\cdot1,\ \ 3\cdot(-4)-1\cdot0\big)=(5,\ -3,\ -12)
$$

Control: $(5,-3,-12)\cdot(3,1,1)=15-3-12=0$ ✓; $(5,-3,-12)\cdot(0,-4,1)=12-12=0$ ✓.

**Respuesta.** Recta tangente: $X=(-1,0,-1)+t\,(5,-3,-12)$. Plano normal: $5(x+1)-3y-12(z+1)=0$, o sea $5x-3y-12z=7$.

</details>

</details>

<details>
<summary>🟠 <strong>6.C (2024-10-09 T1)</strong> — a) Definir punto regular de una curva en ℝ³. b) ¿Es P₀ = (4,−4,3) punto regular de la curva imagen de f(t) = (t³ + 3t², t² + 4t, 3)?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**a)** Sea $C\subset\mathbb R^3$ la curva imagen de una función vectorial continua $\bar f:[a,b]\to\mathbb R^3$. $P_0=\bar f(t_0)$ es **punto regular** de $C$ si existe $\bar f'(t_0)$ y $\bar f'(t_0)\neq\bar0$. En ese caso la curva admite recta tangente en $P_0$, dirigida por $\bar f'(t_0)$.

**b) Paso 1 — $t_0$:** $t^2+4t=-4\Rightarrow(t+2)^2=0\Rightarrow t=-2$. Verifico: $t^3+3t^2=-8+12=4$ ✓, tercera componente $3$ ✓.

**Paso 2:** $\bar f'(t)=(3t^2+6t,\ 2t+4,\ 0)$ y $\bar f'(-2)=(12-12,\ -4+4,\ 0)=(0,0,0)$.

**Respuesta:** la derivada se anula en $t_0=-2$: **$P_0$ no es punto regular** con esta parametrización (la curva hace un pico ahí). Coincide con la resolución manuscrita del 2024-10-09.

</details>

</details>

<details>
<summary>🟠 <strong>6.D (2025-05-20 T2a)</strong> — V/F: (3,0,0) es punto regular y simple de C: (x,y,z) = (2t + 1, t² − t, t² − 1), −4 &lt; t &lt; 4.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Simple:** $2t+1=3\Rightarrow t=1$, único valor posible (la primera componente es inyectiva). Verifico: $t^2-t=0$ ✓, $t^2-1=0$ ✓, y $t=1\in(-4,4)$. La curva pasa por $(3,0,0)$ una sola vez.

**Regular:** $\lambda'(t)=(2,\ 2t-1,\ 2t)$, $\lambda'(1)=(2,1,2)\neq\bar0$.

**Respuesta: Verdadero.**

</details>

</details>

<details>
<summary>🟠 <strong>6.E (2026-02-24 P1)</strong> — Parametrizar x² + (y − 1)² = 9 y obtener la recta tangente en (−3,1), justificando.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — parametrización.** Es la circunferencia de centro $(0,1)$ y radio $3$:

$$
\lambda(t)=(3\cos t,\ 1+3\operatorname{sen}t),\qquad t\in[0,2\pi]
$$

(verifica la ecuación: $9\cos^2t+9\operatorname{sen}^2t=9$ ✓).

**Paso 2 — $t_0$:** $3\cos t=-3$ y $1+3\operatorname{sen}t=1\Rightarrow t_0=\pi$.

**Paso 3:** $\lambda'(t)=(-3\operatorname{sen}t,\ 3\cos t)$, $\lambda'(\pi)=(0,\,-3)\neq\bar0$. El punto es regular, así que existe la recta tangente y su dirección es $\lambda'(\pi)$ (esa es la justificación).

**Respuesta:** $X=(-3,1)+s\,(0,-3)$, es decir la recta vertical $x=-3$.

Otro camino: la circunferencia es la curva de nivel $9$ de $F=x^2+(y-1)^2$; $\nabla F(-3,1)=(-6,0)$ es normal, y la tangente es $-6(x+3)+0\,(y-1)=0\Rightarrow x=-3$ ✓.

</details>

</details>

<details>
<summary>🟠 <strong>6.F (2025-02-11 T1)</strong> — a) Definir superficie parametrizada y punto regular de una superficie. b) R₀ = recta normal en A = (2,1,3) a S: X = (2u², v − u, v + u). ¿Corta al plano x + y = z + 5? Hallar el punto.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**a)** Una **superficie parametrizada** es la imagen $S$ de una función vectorial continua $\sigma:D\subseteq\mathbb R^2\to\mathbb R^3$, $\sigma(u,v)=(x(u,v),y(u,v),z(u,v))$, con $D$ conexo. $P_0=\sigma(u_0,v_0)$ es **punto regular** de $S$ si $\sigma$ es diferenciable en $(u_0,v_0)$ y $\sigma'_u(u_0,v_0)\times\sigma'_v(u_0,v_0)\neq\bar0$. Ese producto vectorial es normal a $S$ en $P_0$, y la superficie admite plano tangente y recta normal allí.

**b) Paso 1 — parámetros del punto:** $2u^2=2$, $v-u=1$, $v+u=3$. De las dos últimas: $v=2$, $u=1$; la primera se cumple ($2\cdot1=2$ ✓).

**Paso 2:** $X'_u=(4u,-1,1)=(4,-1,1)$ y $X'_v=(0,1,1)$.

**Paso 3:**

$$
\bar N=(4,-1,1)\times(0,1,1)=\big((-1)(1)-(1)(1),\ \ (1)(0)-(4)(1),\ \ (4)(1)-(-1)(0)\big)=(-2,\ -4,\ 4)\neq\bar0
$$

$A$ es punto regular.

**Paso 4 — recta normal:** $R_0:\ X=(2,1,3)+t\,(-2,-4,4)=(2-2t,\ 1-4t,\ 3+4t)$.

**Paso 5 — corte con $x+y=z+5$:** $(2-2t)+(1-4t)=(3+4t)+5\Rightarrow3-6t=8+4t\Rightarrow t=-\tfrac12$.

**Respuesta:** sí, la corta en $(3,\,3,\,1)$. Control: $3+3=1+5$ ✓. (La resolución manuscrita del 2025-02-11 llega a la misma normal y al mismo $t$.)

</details>

</details>

<details>
<summary>⚪ <strong>6.G (2024-05-10 T2)</strong> — Definir superficie parametrizada y punto regular. Siendo F(u,v) = (u − v, u + v, 2u² + 2v²) la parametrización de Σ, analizar si (1,1,2) es punto regular de Σ.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Definiciones:** las de 6.F a).

**Paso 1 — parámetros:** $u-v=1$, $u+v=1\Rightarrow u=1$, $v=0$; tercera: $2\cdot1+0=2$ ✓.

**Paso 2:** $F'_u=(1,1,4u)=(1,1,4)$ y $F'_v=(-1,1,4v)=(-1,1,0)$.

**Paso 3:**

$$
F'_u\times F'_v=(1,1,4)\times(-1,1,0)=\big(1\cdot0-4\cdot1,\ \ 4\cdot(-1)-1\cdot0,\ \ 1\cdot1-1\cdot(-1)\big)=(-4,\ -4,\ 2)\neq\bar0
$$

**Respuesta:** $F$ es polinómica (diferenciable) y el producto vectorial no se anula: **$(1,1,2)$ es punto regular**. (Coincide con la resolución manuscrita del 2024-05-10.)

</details>

</details>

<details>
<summary>⚪ <strong>6.H (2024-05-10 P4, la parte de curvas)</strong> — Hallar el plano normal a C en (3,3,6), con C: y = 3 ∩ x + 1 = (z − 4)². (El ítem sigue: plantear el volumen del cuerpo limitado por z = 0, x ≤ y² y ese plano.)</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — el punto:** $y=3$ ✓ y $3+1=(6-4)^2=4$ ✓.

**Paso 2 — parametrizo con $z=t$:** $\lambda(t)=\big((t-4)^2-1,\ 3,\ t\big)$, y el punto corresponde a $t_0=6$.

**Paso 3:** $\lambda'(t)=(2(t-4),\ 0,\ 1)$, $\lambda'(6)=(4,\,0,\,1)$.

**Paso 4 — plano normal:** $4(x-3)+0\,(y-3)+(z-6)=0$.

**Respuesta:** $4x+z=18$ (coincide con la resolución manuscrita del 2024-05-10). El planteo del volumen con ese plano como techo es de integrales múltiples y queda para esa guía.

</details>

</details>

## 7. Función partida en el origen (mundo B): todo por definición

Es el formato del T1 del 2026-09-29, del T1b del 2026-07-28 y de siete ítems más. La función viene así:

$$
f(x,y)=\begin{cases}\text{un cociente}&\text{si }(x,y)\neq(0,0)\\[2pt] 0&\text{si }(x,y)=(0,0)\end{cases}
$$

y te preguntan por lo que pasa **en el origen**: derivadas direccionales, continuidad, diferenciabilidad, plano tangente.

### 7.1 Por qué acá no sirve el gradiente

La fórmula $f'(X_0,\check u)=\nabla f(X_0)\cdot\check u$ vale **solo si $f$ es diferenciable en $X_0$**, y en el origen de una función partida eso es justamente lo que está en duda. Derivar el cociente con las reglas de siempre tampoco sirve: esa fórmula vale para $(x,y)\neq(0,0)$ y en el origen da $\tfrac00$. Todo se calcula con el límite de la definición.

### 7.2 Derivada direccional por definición

$$
f'\big((0,0),(a,b)\big)=\lim_{h\to0}\frac{f(ha,\,hb)-f(0,0)}{h},\qquad a^2+b^2=1
$$

1. Escribí el versor: el que te dan, o uno genérico $\check u=(a,b)$ con $a^2+b^2=1$ si piden "analizar la existencia de las derivadas direccionales".
2. Reemplazá $x=ha$, $y=hb$ en el renglón de arriba de la llave y simplificá. Dos ayudas: $h^2a^2+h^2b^2=h^2$ y $\sqrt{h^2}=\lvert h\rvert$ (**no** $h$).
3. Restá $f(0,0)$, dividí por $h$ y tomá límite con $h\to0$.
4. Concluí: el límite puede existir para todo versor (y dar una expresión en $a$, $b$), solo para algunos, o para ninguno. Si queda $\lvert h\rvert$ o la función cambia de renglón según el signo de $h$, calculá los **límites laterales** $h\to0^+$ y $h\to0^-$: tienen que coincidir.
5. Las parciales son casos particulares: $f'_x(0,0)$ con $(a,b)=(1,0)$ y $f'_y(0,0)$ con $(a,b)=(0,1)$.

### 7.3 Continuidad en el origen

$f$ es continua en $(0,0)$ si $\displaystyle\lim_{(x,y)\to(0,0)}f(x,y)$ existe y es igual a $f(0,0)$.

- **Para afirmar** que el límite es $0$: acotá. Las cotas que alcanzan para todos los finales: $\dfrac{x^2}{x^2+y^2}\le1$, $\dfrac{y^2}{x^2+y^2}\le1$, $\dfrac{\lvert x\rvert}{\sqrt{x^2+y^2}}\le1$. Queda $\lvert f\rvert\le$ (algo que tiende a $0$) y se concluye por "acotada por infinitésimo".
- **Para negar:** dos caminos con límites distintos. Los de siempre: los ejes ($y=0$, $x=0$) y las rectas $y=mx$ (si el resultado depende de $m$, no hay límite).
- Que el límite por todas las rectas dé lo mismo **no prueba** que exista. Y los límites iterados tampoco.

### 7.4 Diferenciabilidad ("¿admite plano tangente?")

**Definición.** $f:A\subseteq\mathbb R^2\to\mathbb R$ es diferenciable en $(x_0,y_0)$, interior a $A$, si existen $f'_x(x_0,y_0)$ y $f'_y(x_0,y_0)$ y

$$
\lim_{(h,k)\to(0,0)}\frac{f(x_0+h,\,y_0+k)-f(x_0,y_0)-f'_x(x_0,y_0)\,h-f'_y(x_0,y_0)\,k}{\sqrt{h^2+k^2}}=0
$$

En criollo: lo que le erra el plano tangente es mucho más chico que la distancia al punto. "Admite plano tangente en el origen" y "es diferenciable en el origen" son la misma pregunta.

**Receta en el origen:**

1. Parciales por definición: $f'_x(0,0)=\lim\limits_{h\to0}\dfrac{f(h,0)-f(0,0)}{h}$ y $f'_y(0,0)=\lim\limits_{k\to0}\dfrac{f(0,k)-f(0,0)}{k}$. Si alguna no existe, no es diferenciable y terminaste.
2. Armá el cociente $q(h,k)=\dfrac{f(h,k)-f(0,0)-f'_x\,h-f'_y\,k}{\sqrt{h^2+k^2}}$.
3. Probá el camino $k=h$ (con $h>0$). Si da una constante distinta de $0$, el límite no es $0$: **no es diferenciable**. Si sospechás que sí lo es, acotá $\lvert q\rvert$ como en §7.3.

**Las implicaciones que hay que tener claras** (y sus atajos):

$$
C^1\ \Rightarrow\ \text{diferenciable}\ \Rightarrow\ \begin{cases}\text{continua}\\ \text{existen todas las direccionales y valen }\nabla f\cdot\check u\\ \text{admite plano tangente}\end{cases}
$$

Ninguna flecha vuelve. Leídas al revés dan tres atajos para **negar** la diferenciabilidad, y cualquiera alcanza como justificación:

- no es continua ⇒ no es diferenciable;
- alguna derivada direccional no existe ⇒ no es diferenciable;
- existen todas pero alguna **no** vale $\nabla f(0,0)\cdot\check u$ ⇒ no es diferenciable.

**Atajo por grados (agregado mío, para saber a dónde vas a llegar; no reemplaza la justificación).** Si arriba hay un polinomio homogéneo de grado $p$ y abajo algo homogéneo de grado $q$ (como $x^2+y^2$, grado 2, o $\sqrt{x^2+y^2}$, grado 1), entonces $f(ha,hb)=h^{\,p-q}\cdot c(a,b)$:

| $p-q$ | Qué pasa en el origen | Casos de final |
|---|---|---|
| $0$ | no es continua; las direccionales no existen salvo donde $c(a,b)=0$ | $\dfrac{y}{\sqrt{x^2+y^2}}$ (2025-07-29) |
| $1$ | continua, existen **todas** las direccionales y valen $c(a,b)$; pero $c$ no es lineal en $(a,b)$: **no diferenciable** | $\dfrac{x^3}{x^2+y^2}$, $\dfrac{xy^2}{x^2+y^2}$, $\dfrac{2x^2y}{x^2+y^2}$, $\dfrac{x\lvert y\rvert}{\sqrt{x^2+y^2}}$ |
| $\ge2$ | continua y diferenciable, con gradiente nulo | $\dfrac{x^2y^3}{x^2+y^2}$ fuera del valor que le ponen en el origen (2024-10-09) |

**Errores que cuestan el ítem:** usar $\nabla f\cdot\check u$; escribir $\sqrt{h^2}=h$; decir "tiene derivadas parciales, luego es diferenciable"; concluir continuidad mirando solo rectas; olvidarse de restar $f(0,0)$ cuando no vale $0$.

**Qué dejar escrito en la hoja:** la definición con el límite; el reemplazo; el límite resuelto (con laterales si hay $\lvert h\rvert$); una frase de conclusión para cada cosa que preguntan ("existe solo para…", "no es continua porque por $y=0$… y por $x=0$…").

### Ejemplo guiado 11 — 2026-09-29 T1: definir la derivada direccional y calcularla por definición

> **a)** Definir derivada direccional de un campo escalar $f:\mathbb R^2\to\mathbb R$ en $x_0$ respecto a $\check v$. Indicar qué relación tiene esta derivada con el gradiente de $f$, si la función es diferenciable en $x_0$.
>
> **b)** $f(x,y)=\dfrac{x^3}{x^2+y^2}$ si $(x,y)\neq(0,0)$, $f(0,0)=0$; $x_0=(0,0)$, $\check v=\left(\tfrac12,\tfrac{\sqrt3}{2}\right)$. Calcular $\dfrac{\partial f}{\partial\check v}(x_0)$.

**a)** Sean $f:\mathbb R^2\to\mathbb R$, $x_0\in\mathbb R^2$ y $\check v$ un versor ($\lVert\check v\rVert=1$). La **derivada direccional** de $f$ en $x_0$ respecto de $\check v$ es

$$
\frac{\partial f}{\partial\check v}(x_0)=f'(x_0,\check v)=\lim_{h\to0}\frac{f(x_0+h\,\check v)-f(x_0)}{h}
$$

si ese límite existe y es finito. **Relación con el gradiente:** si $f$ es diferenciable en $x_0$, la derivada direccional existe para todo versor y es $f'(x_0,\check v)=\nabla f(x_0)\cdot\check v$ (producto escalar). En particular es máxima en la dirección del gradiente y vale $\lVert\nabla f(x_0)\rVert$.

**b) Paso 1:** $\check v$ es versor: $\tfrac14+\tfrac34=1$ ✓. Es una función partida: voy por definición.

**Paso 2 — reemplazo** $x=\tfrac h2$, $y=\tfrac{\sqrt3}{2}h$ (para $h\neq0$):

$$
f\!\left(\tfrac h2,\ \tfrac{\sqrt3}{2}h\right)=\frac{\dfrac{h^3}{8}}{\dfrac{h^2}{4}+\dfrac{3h^2}{4}}=\frac{h^3/8}{h^2}=\frac h8
$$

**Paso 3:**

$$
\frac{\partial f}{\partial\check v}(0,0)=\lim_{h\to0}\frac{\dfrac h8-0}{h}=\frac18
$$

**Respuesta:** $\dfrac{\partial f}{\partial\check v}(0,0)=\dfrac18$.

**La trampa del ítem.** El inciso a) te acaba de hacer escribir $f'=\nabla f\cdot\check v$, y es tentador usarlo en b). Las parciales en el origen son $f'_x(0,0)=\lim\frac{f(h,0)}{h}=\lim\frac{h}{h}=1$ y $f'_y(0,0)=\lim\frac{f(0,h)}{h}=0$, así que $\nabla f(0,0)\cdot\check v=(1,0)\cdot\left(\tfrac12,\tfrac{\sqrt3}{2}\right)=\tfrac12\neq\tfrac18$. **El resultado correcto es $\tfrac18$**: esta $f$ no es diferenciable en el origen (justamente porque la fórmula falla) y la relación del inciso a) no se le puede aplicar. En general, para $\check v=(a,b)$ da $a^3$, que no es lineal en $(a,b)$.

![A la izquierda, las direccionales de x³/(x²+y²) comparadas con lo que daría el gradiente; a la derecha, el salto de y/√(x²+y²) sobre cada recta por el origen](../img/04-fig5-funcion-partida.png)

### Ejemplo guiado 12 — 2026-07-28 T1b: V/F de diferenciabilidad (≡ 2025-12-16 T2b ≡ 2024-03-05 T2b)

> V/F: $f(x,y)=\dfrac{2x^2y}{x^2+y^2}$ si $(x,y)\neq(0,0)$, $f(0,0)=0$, es diferenciable en $(0,0)$.

**Paso 1 — parciales en el origen, por definición:** $f(h,0)=\dfrac{0}{h^2}=0$ y $f(0,k)=\dfrac{0}{k^2}=0$, entonces

$$
f'_x(0,0)=\lim_{h\to0}\frac{0-0}{h}=0,\qquad f'_y(0,0)=\lim_{k\to0}\frac{0-0}{k}=0
$$

**Paso 2 — el cociente de la definición:**

$$
q(h,k)=\frac{f(h,k)-0-0\cdot h-0\cdot k}{\sqrt{h^2+k^2}}=\frac{2h^2k}{(h^2+k^2)^{3/2}}
$$

**Paso 3 — camino $k=h$, $h>0$:**

$$
q(h,h)=\frac{2h^3}{(2h^2)^{3/2}}=\frac{2h^3}{2\sqrt2\,h^3}=\frac{1}{\sqrt2}\neq0
$$

El límite de $q$ no es $0$ (por ese camino vale siempre $\tfrac{1}{\sqrt2}$).

**Respuesta: Falso**, $f$ no es diferenciable en $(0,0)$.

**Otra justificación, igual de válida:** por definición, $f'((0,0),(a,b))=\lim\dfrac{2h^3a^2b/h^2}{h}=2a^2b$. Con $\check u=\left(\tfrac{1}{\sqrt2},\tfrac{1}{\sqrt2}\right)$ da $\tfrac{1}{\sqrt2}$, pero $\nabla f(0,0)\cdot\check u=0$. Si fuera diferenciable tendrían que coincidir.

### Tu turno 7

<details>
<summary>🔴 <strong>7.A (2025-07-29 T2)</strong> — a) Definir derivada direccional de un campo escalar f en un punto X₀ según ǔ. b) Analizar la existencia de las derivadas direccionales de f(x,y) = y/√(x² + y²) (0 en el origen) en (0,0). ¿Es f continua en ese punto?</summary>

**Enunciado en limpio (b):** $f(x,y)=\dfrac{y}{\sqrt{x^2+y^2}}$ si $(x,y)\neq(0,0)$, $f(0,0)=0$.

<details>
<summary><strong>Resolución</strong></summary>

**a)** Sea $f:D\subseteq\mathbb R^n\to\mathbb R$, $X_0$ interior a $D$ y $\check u$ un versor. La derivada direccional de $f$ en $X_0$ según $\check u$ es

$$
f'(X_0,\check u)=\lim_{h\to0}\frac{f(X_0+h\,\check u)-f(X_0)}{h}
$$

si el límite existe (y es finito).

**b) Paso 1:** $\check u=(a,b)$ con $a^2+b^2=1$.

$$
f(ha,hb)=\frac{hb}{\sqrt{h^2a^2+h^2b^2}}=\frac{hb}{\lvert h\rvert}
$$

**Paso 2:**

$$
f'\big((0,0),(a,b)\big)=\lim_{h\to0}\frac{hb/\lvert h\rvert-0}{h}=\lim_{h\to0}\frac{b}{\lvert h\rvert}
$$

**Paso 3:** si $b=0$, el cociente es $0$ para todo $h$ y el límite vale $0$. Si $b\neq0$, $\dfrac{b}{\lvert h\rvert}\to\pm\infty$: no existe.

**Respuesta:** la derivada direccional existe **solo** para $\check u=(1,0)$ y $\check u=(-1,0)$, y vale $0$. En toda otra dirección no existe (en particular no existe $f'_y(0,0)$).

**Continuidad.** Por el eje $x$ ($y=0$): $f(x,0)=0\to0$. Por el eje $y$ con $y>0$ ($x=0$): $f(0,y)=\dfrac{y}{\lvert y\rvert}=1\to1$. Dos caminos con límites distintos: **no existe el límite doble y $f$ no es continua en $(0,0)$.**

La resolución de un alumno en `resueltos/2025-07-29_resuelto.pdf` (T2 calificado "regular") hace bien la parte de las direccionales, pero en la continuidad se queda en "no concluye": lo que cierra el ítem son los dos caminos.

</details>

</details>

<details>
<summary>🔴 <strong>7.B (2025-12-16 T2)</strong> — a) Definir campo escalar diferenciable en un punto para f: A ⊆ ℝ² → ℝ. b) ¿Admite plano tangente en el origen el gráfico de f(x,y) = xy²/(x² + y²) (0 en el origen)?</summary>

**Enunciado en limpio (b):** $f(x,y)=\dfrac{xy^2}{x^2+y^2}$ si $(x,y)\neq(0,0)$, $f(0,0)=0$.

<details>
<summary><strong>Resolución</strong></summary>

**a)** La definición de §7.4 (existencia de las dos parciales + el límite del cociente igual a $0$).

**b)** El gráfico admite plano tangente en el origen ⇔ $f$ es diferenciable en $(0,0)$.

**Paso 1:** $f(h,0)=0$ y $f(0,k)=0$, así que $f'_x(0,0)=f'_y(0,0)=0$.

**Paso 2:**

$$
q(h,k)=\frac{f(h,k)-0}{\sqrt{h^2+k^2}}=\frac{hk^2}{(h^2+k^2)^{3/2}}
$$

**Paso 3 — por $k=h>0$:** $q(h,h)=\dfrac{h^3}{2\sqrt2\,h^3}=\dfrac{1}{2\sqrt2}\neq0$.

**Respuesta:** el límite de $q$ no es $0$: $f$ **no es diferenciable** en el origen y su gráfico **no admite plano tangente** allí. (Sí es continua, porque $\lvert f\rvert\le\lvert x\rvert$, y tiene todas las derivadas direccionales, $ab^2$; nada de eso alcanza.)

</details>

</details>

<details>
<summary>🟠 <strong>7.C (2024-07-23 P1, con respuesta oficial)</strong> — f(x,y) = x·sen(y)/y si y &gt; 0; f(x,y) = xy si y ≤ 0. Para cada versor v̌ ∈ ℝ² determinar la existencia de f′((0,0), v̌).</summary>

**Enunciado en limpio:** $f(x,y)=\dfrac{x\operatorname{sen}y}{y}$ si $y>0$; $f(x,y)=xy$ si $y\le0$.

<details>
<summary><strong>Resolución</strong></summary>

$f(0,0)=0$ (renglón de abajo). Con $\check v=(a,b)$:

$$
f'\big((0,0),(a,b)\big)=\lim_{h\to0}\frac{f(ha,hb)}{h}
$$

Qué renglón se usa depende del **signo de $hb$**.

**Caso $b=0$:** $f(ha,0)=ha\cdot0=0$ para todo $h$. El límite es $0$: existe.

**Caso $b>0$:**

- $h\to0^+$ ($hb>0$, renglón de arriba): $\dfrac{1}{h}\cdot\dfrac{ha\operatorname{sen}(hb)}{hb}=a\,\dfrac{\operatorname{sen}(hb)}{hb}\to a$.
- $h\to0^-$ ($hb<0$, renglón de abajo): $\dfrac{(ha)(hb)}{h}=hab\to0$.

Los laterales coinciden solo si $a=0$.

**Caso $b<0$:** lo mismo con los laterales cruzados ($0$ por derecha, $a$ por izquierda): existe solo si $a=0$.

**Respuesta** (coincide con la oficial: "si $(a,b)$, $b\neq0$: $\nexists f'$; si $(a,0)$: $\exists f'=0$; si $(0,b)$: $\exists f'=0$"): la derivada direccional existe únicamente en las direcciones de los ejes, $\check v=(\pm1,0)$ y $\check v=(0,\pm1)$, y vale $0$. En cualquier otra dirección no existe.

</details>

</details>

<details>
<summary>🟠 <strong>7.D (2026-02-24 T1a)</strong> — V/F, demostrando o con contraejemplo: «Todo campo escalar diferenciable en un punto es derivable en dicho punto».</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Verdadero.** "Derivable en el punto" quiere decir que admite derivada en toda dirección (en particular, las parciales). Si $f$ es diferenciable en $X_0$, entonces para todo versor $\check u$ existe $f'(X_0,\check u)$ y vale $\nabla f(X_0)\cdot\check u$.

**Demostración:** es la de §8.2 (tomar $H=h\check u$ en la definición de diferenciabilidad). Como piden "demostrando", hay que escribirla entera.

**Lo que no vale es la recíproca:** $f=\dfrac{x^3}{x^2+y^2}$ (ejemplo guiado 11) tiene todas las derivadas direccionales en el origen y no es diferenciable ahí.

</details>

</details>

<details>
<summary>🟠 <strong>7.E (2025-12-02 T2)</strong> — a) Definir campo escalar continuo en un punto para f: ℝ² → ℝ. b) ¿Se puede extender f(x,y) = (x − π/2)²·cos x / ((x − π/2)² + y⁴) en (π/2, 0) de modo que resulte continua en ℝ²?</summary>

**Enunciado en limpio (b):** $f(x,y)=\dfrac{\left(x-\frac\pi2\right)^2\cos x}{\left(x-\frac\pi2\right)^2+y^4}$.

<details>
<summary><strong>Resolución</strong></summary>

**a)** $f$ es **continuo** en $(x_0,y_0)$ si (1) existe $f(x_0,y_0)$, (2) existe y es finito $\displaystyle\lim_{(x,y)\to(x_0,y_0)}f(x,y)$, y (3) ese límite es igual a $f(x_0,y_0)$.

**b) Paso 1 — dónde no está definida.** El denominador es suma de dos términos $\ge0$ y se anula solo si $x=\tfrac\pi2$ e $y=0$. En todo otro punto $f$ es cociente de funciones continuas con denominador no nulo: continua.

**Paso 2 — límite en $\left(\tfrac\pi2,0\right)$.** Escribo $f$ como producto:

$$
f(x,y)=\underbrace{\frac{\left(x-\frac\pi2\right)^2}{\left(x-\frac\pi2\right)^2+y^4}}_{\text{entre }0\text{ y }1}\cdot\cos x
$$

El primer factor está acotado y $\cos x\to\cos\tfrac\pi2=0$. Acotada por infinitésimo: $\lvert f(x,y)\rvert\le\lvert\cos x\rvert\to0$. El límite existe y vale $0$.

**Respuesta:** sí. Definiendo $f\left(\tfrac\pi2,0\right)=0$ la función queda continua en todo $\mathbb R^2$ (la discontinuidad era evitable).

</details>

</details>

<details>
<summary>⚪ <strong>7.F (2024-10-09 T2a)</strong> — V/F: si f(x,y) = x²y³/(x² + y²) para (x,y) ≠ (0,0) y f(0,0) = 2, entonces no existe el límite de f cuando (x,y) → (0,0).</summary>

<details>
<summary><strong>Resolución</strong></summary>

El límite no mira el valor en el punto: solo importa el renglón de $(x,y)\neq(0,0)$.

$$
\lvert f(x,y)\rvert=\frac{x^2}{x^2+y^2}\cdot\lvert y\rvert^3\le\lvert y\rvert^3\to0
$$

El límite **existe y vale $0$**.

**Respuesta: Falso.** (Lo que sí pasa es que $f$ no es continua en el origen, porque el límite $0$ no coincide con $f(0,0)=2$. Es la confusión que busca el ítem.)

</details>

</details>

<details>
<summary>⚪ <strong>7.G (2024-03-05 T2b)</strong> — ¿Admite plano tangente en el origen g(x,y) = x·|y|/√(x² + y²) (0 en el origen)? Fundamentar.</summary>

**Enunciado en limpio:** $g(x,y)=\dfrac{x\,\lvert y\rvert}{\sqrt{x^2+y^2}}$ si $(x,y)\neq(0,0)$, $g(0,0)=0$.

<details>
<summary><strong>Resolución</strong></summary>

⚠ El `INDICE.md` transcribe esta función como $\dfrac{xy}{\sqrt{x^2+y^2}}$; en la hoja del examen (dentro de `resueltos/2024-03-05_resuelto.pdf`) se lee $x\lvert y\rvert$. La cuenta y la conclusión son las mismas con las dos.

**Paso 1:** $g(h,0)=0$ y $g(0,k)=0$, así que $g'_x(0,0)=g'_y(0,0)=0$.

**Paso 2:**

$$
q(h,k)=\frac{g(h,k)-0}{\sqrt{h^2+k^2}}=\frac{h\,\lvert k\rvert}{h^2+k^2}
$$

**Paso 3 — por $k=h>0$:** $q(h,h)=\dfrac{h^2}{2h^2}=\dfrac12\neq0$.

**Respuesta:** $g$ no es diferenciable en el origen, así que **no admite plano tangente** allí.

</details>

</details>

## 8. Los teóricos del bloque, listos para escribir

Versiones cortas de lo que piden T1/T2 de estos temas. La guía 07 los desarrolla; acá está lo mínimo para que el ítem cuente. Un teórico de final suele ser **a) definir / enunciar / demostrar + b) un caso concreto**: sin el b) queda a medias, y los b) son los ejercicios de §2 a §7.

<details>
<summary><strong>8.1 Definir derivada direccional y su relación con el gradiente</strong> (2025-07-29 T2a · 2026-09-29 T1a)</summary>

Sea $f:D\subseteq\mathbb R^n\to\mathbb R$, $X_0$ interior a $D$ y $\check u$ un versor de $\mathbb R^n$. La derivada direccional de $f$ en $X_0$ según $\check u$ es

$$
f'(X_0,\check u)=\frac{\partial f}{\partial\check u}(X_0)=\lim_{h\to0}\frac{f(X_0+h\,\check u)-f(X_0)}{h}
$$

si el límite existe y es finito. Con $\check u=(1,0)$ y $(0,1)$ se obtienen las derivadas parciales. **Si $f$ es diferenciable en $X_0$:** existe para todo versor y $f'(X_0,\check u)=\nabla f(X_0)\cdot\check u$.

</details>

<details>
<summary><strong>8.2 Demostrar que si f es diferenciable en X₀ entonces f′(X₀,ǔ) = ∇f(X₀)·ǔ</strong> (2026-07-28 T1a; es también la demostración de 2026-02-24 T1a)</summary>

**Hipótesis:** $f:\mathbb R^2\to\mathbb R$ diferenciable en $X_0$; $\check u$ versor. **Tesis:** existe $f'(X_0,\check u)$ y vale $\nabla f(X_0)\cdot\check u$.

**Paso 1 — definición de diferenciable:** existe $\nabla f(X_0)$ y

$$
\lim_{H\to\bar0}\frac{f(X_0+H)-f(X_0)-\nabla f(X_0)\cdot H}{\lVert H\rVert}=0
$$

**Paso 2:** el límite vale para cualquier forma de acercarse; en particular con $H=h\,\check u$, $h\to0$. Como $\check u$ es versor, $\lVert H\rVert=\lvert h\rvert$, y $\nabla f(X_0)\cdot H=h\,\nabla f(X_0)\cdot\check u$:

$$
\lim_{h\to0}\frac{f(X_0+h\check u)-f(X_0)-h\,\nabla f(X_0)\cdot\check u}{\lvert h\rvert}=0
$$

**Paso 3:** multiplicar por $\dfrac{\lvert h\rvert}{h}=\pm1$ (acotado) no cambia que el límite sea $0$:

$$
\lim_{h\to0}\left[\frac{f(X_0+h\check u)-f(X_0)}{h}-\nabla f(X_0)\cdot\check u\right]=0
$$

**Paso 4:** entonces $\displaystyle\lim_{h\to0}\frac{f(X_0+h\check u)-f(X_0)}{h}=\nabla f(X_0)\cdot\check u$, y el miembro izquierdo es $f'(X_0,\check u)$ por definición. $\blacksquare$

</details>

<details>
<summary><strong>8.3 La derivada direccional máxima vale ‖∇f‖ y se da en la dirección del gradiente</strong> (lo que justifica toda la tabla de §2.1)</summary>

Si $f$ es diferenciable en $X_0$ y $\nabla f(X_0)\neq\bar0$: $f'(X_0,\check u)=\nabla f(X_0)\cdot\check u=\lVert\nabla f(X_0)\rVert\,\lVert\check u\rVert\cos\theta=\lVert\nabla f(X_0)\rVert\cos\theta$, con $\theta$ el ángulo entre los dos vectores. Es máxima cuando $\cos\theta=1$ ($\check u$ con la dirección y el sentido del gradiente) y vale $\lVert\nabla f(X_0)\rVert$; mínima con $\cos\theta=-1$; nula con $\theta=\tfrac\pi2$. $\blacksquare$

</details>

<details>
<summary><strong>8.4 Curva de nivel y gradiente perpendicular al conjunto de nivel</strong> (2025-02-18 T2a · 2025-12-09 T1a)</summary>

**Definición (2025-02-18 T2a).** La curva de nivel $c$ de $f:D\subseteq\mathbb R^2\to\mathbb R$ es $L_c=\{(x,y)\in D:\ f(x,y)=c\}$.

**¿Cuándo se asegura $\nabla f\perp L_c$ en $(x_0,y_0)$?** Cuando $(x_0,y_0)\in L_c$, $f$ es diferenciable en $(x_0,y_0)$ (alcanza con $C^1$) y $\nabla f(x_0,y_0)\neq\bar0$: entonces $L_c$ admite recta tangente en ese punto y el gradiente es perpendicular a ella.

**Demostración (2025-12-09 T1a: "si $F(\gamma(u))$ es constante, la dirección de crecimiento más rápido de $F$ es ortogonal a la tangente a la curva").** Sea $F$ diferenciable y $\gamma$ una curva derivable con $F(\gamma(u))=c$ para todo $u$.

**Paso 1:** defino $\phi(u)=F(\gamma(u))$. Es constante, así que $\phi'(u)=0$.

**Paso 2:** por la regla de la cadena, $\phi'(u)=\nabla F(\gamma(u))\cdot\gamma'(u)$.

**Paso 3:** entonces $\nabla F(\gamma(u))\cdot\gamma'(u)=0$: el gradiente es ortogonal al vector tangente $\gamma'(u)$.

**Paso 4:** la dirección de crecimiento más rápido de $F$ es la de $\nabla F$ (8.3). Luego es ortogonal a la tangente a la curva. $\blacksquare$

(El caso concreto que acompaña está en tu turno 2.B y 4.C.)

</details>

<details>
<summary><strong>8.5 Teorema de la función implícita: condiciones suficientes</strong> (2026-12-01 T1a, nuevo en el dataset)</summary>

Sea $G:A\subseteq\mathbb R^3\to\mathbb R$ y $(x_0,y_0,z_0)$ interior a $A$. Si (1) $G(x_0,y_0,z_0)=0$, (2) $G\in C^1$ en un entorno de $(x_0,y_0,z_0)$ y (3) $G'_z(x_0,y_0,z_0)\neq0$, entonces existe un entorno de $(x_0,y_0)$ y una única función $z=g(x,y)$ de clase $C^1$ definida en él tal que $g(x_0,y_0)=z_0$ y $G(x,y,g(x,y))=0$. Además $g'_x=-\dfrac{G'_x}{G'_z}$ y $g'_y=-\dfrac{G'_y}{G'_z}$.

Son condiciones **suficientes**, no necesarias. El caso concreto es el ejemplo guiado 5.

</details>

<details>
<summary><strong>8.6 Regla de la cadena en forma matricial</strong> (2024-12-03 T1a)</summary>

Sean $g:A\subseteq\mathbb R^n\to\mathbb R^m$ diferenciable en $X_0$ y $f:B\subseteq\mathbb R^m\to\mathbb R^p$ diferenciable en $g(X_0)$, con $g(A)\subseteq B$. Entonces $h=f\circ g$ es diferenciable en $X_0$ y $Dh(X_0)=Df\big(g(X_0)\big)\cdot Dg(X_0)$ (producto de matrices jacobianas). Para $f$ escalar: $\nabla h(X_0)=\nabla f(g(X_0))\cdot Dg(X_0)$. Caso concreto: tu turno 5.D.

</details>

<details>
<summary><strong>8.7 Definiciones que piden textual: continuo, diferenciable, punto regular, superficie parametrizada</strong> (2025-12-02 T2a · 2025-12-16 T2a · 2024-10-09 T1a · 2024-05-10 T2 · 2025-02-11 T1a)</summary>

- **Campo escalar continuo en $(x_0,y_0)$:** existe $f(x_0,y_0)$, existe y es finito $\lim_{(x,y)\to(x_0,y_0)}f(x,y)$, y son iguales.
- **Campo escalar diferenciable en $(x_0,y_0)$:** existen las dos derivadas parciales en el punto y $\displaystyle\lim_{(h,k)\to(0,0)}\frac{f(x_0+h,y_0+k)-f(x_0,y_0)-f'_x\,h-f'_y\,k}{\sqrt{h^2+k^2}}=0$ (con las parciales evaluadas en $(x_0,y_0)$).
- **Punto regular de una curva:** $P_0=\lambda(t_0)$, con $\lambda$ continua, es regular si existe $\lambda'(t_0)\neq\bar0$; la curva tiene recta tangente en $P_0$ con esa dirección.
- **Superficie parametrizada:** imagen de $\sigma:D\subseteq\mathbb R^2\to\mathbb R^3$ continua, $D$ conexo. **Punto regular:** $P_0=\sigma(u_0,v_0)$ con $\sigma$ diferenciable en $(u_0,v_0)$ y $\sigma'_u\times\sigma'_v\neq\bar0$ allí; ese vector es normal a la superficie.

</details>

<details>
<summary><strong>8.8 Diferenciable ⇒ derivable, y diferenciable ⇒ continuo</strong> (2026-02-24 T1a)</summary>

- **Diferenciable ⇒ derivable (en toda dirección):** es 8.2.
- **Diferenciable ⇒ continuo:** de la definición, $f(X_0+H)-f(X_0)=\nabla f(X_0)\cdot H+\lVert H\rVert\,\varepsilon(H)$ con $\varepsilon(H)\to0$. Cuando $H\to\bar0$ los dos términos de la derecha tienden a $0$, así que $f(X_0+H)\to f(X_0)$. $\blacksquare$
- **Las recíprocas son falsas:** $\dfrac{x^3}{x^2+y^2}$ es continua y derivable en toda dirección en el origen, y no es diferenciable.

</details>

## Resumen en una página

**Primero: ¿función linda (mundo A) o partida en el origen (mundo B)?**

| El enunciado dice | Herramienta | Sección |
|---|---|---|
| direccional máxima / mínima / nula, "máximo decrecimiento" | $\nabla f$: máx $\lVert\nabla f\rVert$ en $\nabla f/\lVert\nabla f\rVert$; mín en el opuesto; nulas $\pm(-q,p)/\lVert\nabla f\rVert$ | §2 |
| recta normal a la curva de nivel por $P$ | dirección $\nabla f(P)$ | §2 |
| plano tangente / recta normal a $F=c$ | normal $\nabla F(P)$; plano $\nabla F(P)\cdot(X-P)=0$ | §3 |
| plano tangente al gráfico $z=f(x,y)$ | $z=f(P)+f'_x\,\Delta x+f'_y\,\Delta y$; normal $(f'_x,f'_y,-1)$ | §3 |
| "paralelo al plano $ax+by+cz=d$" | $\nabla F(X_0)=\lambda(a,b,c)$ y $X_0\in S$ | §3 |
| "paralelo al $xy$" / horizontal | $F'_x=F'_y=0$ en el punto | §3 |
| "$z=f(x,y)$ definida implícitamente por…" | $z_0$ → 3 hipótesis → $\nabla f=-(F'_x,F'_y)/F'_z$ | §4 |
| $h=f\circ g$, "con matriz jacobiana", $f(\text{expr},\text{expr})$ | $\nabla h(A)=\nabla f(g(A))\cdot Dg(A)$ | §5 |
| recta tangente / plano normal a una curva | $\lambda'(t_0)$, o $\nabla F_1\times\nabla F_2$ | §6 |
| punto regular | curva: $\lambda'(t_0)\neq\bar0$; superficie: $\sigma'_u\times\sigma'_v\neq\bar0$ | §6 |
| plano ⟂ recta | normal del plano ∥ dirección de la recta | §3, §6 |
| función con llave: direccional | $\lim\limits_{h\to0}\dfrac{f(ha,hb)-f(0,0)}{h}$ | §7 |
| función con llave: continua | acotar (sí) / dos caminos (no) | §7 |
| función con llave: diferenciable / plano tangente | parciales por definición → cociente $q(h,k)$ → camino $k=h$ | §7 |

**Teorema de la función implícita:** $F(P)=0$, $F\in C^1$ en un entorno de $P$, $F'_z(P)\neq0$ ⇒ existe $z=f(x,y)\in C^1$ cerca de $(x_0,y_0)$ con $f(x_0,y_0)=z_0$, $f'_x=-F'_x/F'_z$, $f'_y=-F'_y/F'_z$.

**Cadena de implicaciones:** $C^1\Rightarrow$ diferenciable $\Rightarrow$ continua, con todas las direccionales $=\nabla f\cdot\check u$ y con plano tangente. Ninguna vuelve.

**Resultados para autocorregirte** (todos verificados con sympy):

| Ítem | Resultado |
|---|---|
| 2026-12-01 T1b | $\nabla g(0,0)=(-2,-1)$; máxima $\sqrt5$ |
| 2026-12-01 P1 | $4x+4y+z=15$ |
| 2026-09-29 T1b | $\tfrac18$ (no $\tfrac12$) |
| 2026-09-29 T2a | Falso: $\nabla F(0,1,0)=(0,2,1)$ |
| 2026-09-29 P1 | $\nabla h(2,1)=(-6,8)$; dirección $\left(-\tfrac35,\tfrac45\right)$ |
| 2026-07-28 P4 | $\nabla g(0,0)=\left(0,\tfrac23\right)$; máximo decrecimiento en $(0,-1)$ |
| 2026-07-14 P1 | $\pm(\sqrt2,\sqrt2,\sqrt2)$ |
| implícita reciclada (2024-05-10 P2, 2025-07-29 T1a, 2026-03-03 P2) | $z_0=3$; $\nabla F=(2,-1,4)$; $\nabla f=\left(-\tfrac12,\tfrac14\right)$; corta en $(6,-1,11)$ y $(-2,3,-5)$; V/F Falso |
| 2026-02-10 P4 | $w=2x-2$ |
| 2024-12-17 P3 | $\nabla h(1,1)=\left(\tfrac32,2\right)$; máxima $\left(\tfrac35,\tfrac45\right)$; nulas $\pm\left(\tfrac45,-\tfrac35\right)$ |
| 2024-10-09 P3 | $\nabla g(4,2)=(-3,-8)$; nulas $\pm(8,-3)/\sqrt{73}$ |
| 2025-09-25 P1 | $-21/\sqrt6$ |
| 2025-12-02 P3 | $(0,1)$, $(\pm\sqrt2,0)$ |

## Errores típicos

1. **Usar el gradiente en una función partida.** En el origen, todo por definición. $f'=\nabla f\cdot\check u$ solo vale si $f$ es diferenciable (2026-09-29 T1b: da $\tfrac18$ y no $\tfrac12$).
2. **No normalizar** el vector de la dirección, o responder con el gradiente cuando piden una dirección.
3. **"Máximo decrecimiento" con el signo del gradiente.** Es el opuesto.
4. **Implícita sin $z_0$ y sin hipótesis.** Primero el punto completo, después $F(P)=0$, $F\in C^1$, $F'_z(P)\neq0$ escritas, y recién entonces las derivadas. Y el signo menos.
5. **Cadena con $\nabla f$ evaluado en $A$** en vez de en el punto imagen $g(A)$.
6. **Tratar un producto como composición** ($x\cdot f(x,y)$, $y\cdot g(x,y)$): regla del producto.
7. **Paralelo / perpendicular cruzados.** Planos paralelos: normales paralelas. Plano ⟂ recta: normal ∥ dirección de la recta. Y el plano pasa por el punto de **su** superficie.
8. **Leer mal la normal de un plano dado** ($2y-\tfrac z2=8$ tiene normal $(0,2,-\tfrac12)$) o el signo del $-1$ en $(f'_x,f'_y,-1)$.
9. **Quedarse con un $t_0$ sin verificar** las tres componentes de la curva.
10. **$\sqrt{h^2}=h$.** Es $\lvert h\rvert$, y cambia todo (laterales).
11. **"Tiene parciales, luego es diferenciable"** y **"el límite por rectas da igual, luego es continua"**: las dos son falsas.
12. **V/F sin justificar.** "Falso" solo vale $0$. La justificación es la cuenta.

## Checkpoint

**Mini-examen del bloque, formato final. Reloj: 45 minutos, sin material.** Los tres ítems son **variantes armadas por mí** sobre ítems reales (se indica cuál); no son hojas reales. Vale como aprobado del bloque si sacás bien el T y uno de los dos P.

**T)** a) Definí derivada direccional de un campo escalar $f:\mathbb R^2\to\mathbb R$ en $x_0$ respecto de $\check v$, e indicá su relación con el gradiente si $f$ es diferenciable en $x_0$. b) Para $f(x,y)=\dfrac{x^2y}{x^2+y^2}$ si $(x,y)\neq(0,0)$, $f(0,0)=0$, calculá $\dfrac{\partial f}{\partial\check v}(0,0)$ con $\check v=\left(\tfrac{\sqrt3}{2},\tfrac12\right)$ y decidí, justificando, si $f$ es diferenciable en $(0,0)$. *(Variante de 2026-09-29 T1 + 2026-07-28 T1b.)*

**P1)** Sea $h(x,y)=f(x+y^2,\ xy)$ con $f\in C^1(\mathbb R^2)$. El plano tangente al gráfico de $z=f(u,v)$ en $(2,1,f(2,1))$ es $3u-v+z=7$. Hallá el valor de la derivada direccional máxima de $h$ en $(1,1)$ y las direcciones de derivada direccional nula. *(Variante de 2026-09-29 P1.)*

**P2)** La ecuación $xz+e^{z-1}+y^2=3$ define implícitamente $z=g(x,y)$ en un entorno de $(1,1,1)$. a) Justificalo. b) Hallá el plano tangente al gráfico de $g$ en $(1,1,1)$ y el punto donde la recta normal corta al plano $x+y+z=13$. c) Indicá la dirección y el sentido de máximo decrecimiento de $g$ en $(1,1)$. *(Variante de 2026-12-01 T1b + 2026-07-28 P4 + 2024-05-10 P2.)*

<details>
<summary><strong>Resolución del Checkpoint y criterio de puntaje</strong></summary>

<details>
<summary><strong>T) Resolución</strong> (10 puntos: a) 4 · b) 6)</summary>

**a)** La definición y la relación de §8.1 (o del ejemplo guiado 11.a). *Puntaje: límite bien escrito con versor (3), relación $\nabla f(x_0)\cdot\check v$ con la hipótesis de diferenciabilidad (1).*

**b)** $\check v$ es versor ($\tfrac34+\tfrac14=1$). Por definición:

$$
f\!\left(\tfrac{\sqrt3}{2}h,\ \tfrac h2\right)=\frac{\tfrac34h^2\cdot\tfrac h2}{h^2}=\frac38\,h\qquad\Longrightarrow\qquad\frac{\partial f}{\partial\check v}(0,0)=\lim_{h\to0}\frac{\tfrac38h-0}{h}=\frac38
$$

Parciales en el origen: $f(h,0)=0$ y $f(0,k)=0$, así que $\nabla f(0,0)=(0,0)$ y $\nabla f(0,0)\cdot\check v=0\neq\tfrac38$. Si $f$ fuera diferenciable en $(0,0)$ las dos cuentas tendrían que coincidir: **no es diferenciable**. *Puntaje: reemplazo y límite (3), parciales por definición (1), conclusión justificada (2). Usar $\nabla f\cdot\check v$ para calcular la derivada: 0 en el inciso.*

</details>

<details>
<summary><strong>P1) Resolución</strong> (10 puntos)</summary>

**Paso 1:** $g(x,y)=(x+y^2,\ xy)$; punto imagen $g(1,1)=(2,1)$ ✓ (donde está dado el plano). *(2 puntos)*

**Paso 2:** $z=7-3u+v\Rightarrow f'_u(2,1)=-3$, $f'_v(2,1)=1$. *(2 puntos)*

**Paso 3:** $Dg=\begin{pmatrix}1&2y\\ y&x\end{pmatrix}$, $Dg(1,1)=\begin{pmatrix}1&2\\1&1\end{pmatrix}$. *(2 puntos)*

**Paso 4:** $\nabla h(1,1)=(-3,\ 1)\begin{pmatrix}1&2\\1&1\end{pmatrix}=(-3+1,\ -6+1)=(-2,\,-5)$. *(2 puntos)*

**Paso 5:** máxima $=\lVert\nabla h\rVert=\sqrt{29}$; direcciones nulas $\check u=\pm\dfrac{(5,-2)}{\sqrt{29}}$. *(2 puntos; una sola dirección nula: 1)*

</details>

<details>
<summary><strong>P2) Resolución</strong> (10 puntos: a) 3 · b) 4 · c) 3)</summary>

**a)** $F=xz+e^{z-1}+y^2-3$ es $C^1$ en $\mathbb R^3$; $F(1,1,1)=1+1+1-3=0$ ✓; $F'_z=x+e^{z-1}$, $F'_z(1,1,1)=2\neq0$ ✓. Por el teorema de la función implícita existe $z=g(x,y)\in C^1$ en un entorno de $(1,1)$ con $g(1,1)=1$. *(1 punto por hipótesis)*

**b)** $F'_x=z=1$, $F'_y=2y=2$: $\nabla F(1,1,1)=(1,2,2)$. Plano tangente: $(x-1)+2(y-1)+2(z-1)=0\Rightarrow x+2y+2z=5$. Recta normal: $X=(1+t,\ 1+2t,\ 1+2t)$; en $x+y+z=13$: $3+5t=13\Rightarrow t=2$, punto $(3,5,5)$. *(normal 1, plano 1, recta 1, punto 1)*

**c)** $\nabla g(1,1)=-\dfrac{(1,2)}{2}=\left(-\tfrac12,\,-1\right)$. Máximo decrecimiento: $\check u=-\dfrac{\nabla g}{\lVert\nabla g\rVert}=\dfrac{(1,2)}{\sqrt5}$, y la derivada ahí vale $-\tfrac{\sqrt5}{2}$. *(gradiente 2, versor con el sentido correcto 1)*

</details>

**Lectura del resultado:** T bien + un P bien (cada uno con 6 o más) = bloque aprobado. Si falló el T, repasá §7 y §8.1–§8.2; si falló P1, §5; si falló P2, §4.

</details>

---

*Generado el 2026-12-07. Fuentes: `examenes/INDICE.md` (26 finales), `examenes/resueltos/` (respuestas oficiales del 2024-07-23 y resoluciones manuscritas de 2024-03-05, 2024-05-10, 2024-07-30, 2024-10-09, 2025-02-11, 2025-02-18 y 2025-07-29), `repaso/machete.md`, `repaso/formulario.md`, `simulacros/2026-09-28-simulacro-03.md`, `../primer-parcial/repaso/machete.md` y `../primer-parcial/examenes/resueltos/`. La teoría es la estándar de Análisis Matemático II (no hay apuntes de clase de estos temas en el repo). Todos los resultados verificados con sympy. Figuras: `../img/04-figuras.py`.*
