# Ecuaciones diferenciales desde cero — para el final

> Fuentes: `examenes/INDICE.md` (los 31 ítems de los 26 finales, 2024-03-05 → 2026-12-01, con tags `#EDO`, `#EDOPrimerOrden`, `#EDOSegundoOrden`, `#TrayectoriasOrtogonales` y `#LineasCampo`); resoluciones de `examenes/resueltos/`: `2024-07-23_respuestas-oficiales.pdf` (P4, respuesta oficial de cátedra), `2024-03-05_resuelto.pdf` (P2), `2024-05-10_resuelto.pdf` (P1), `2024-07-30_resuelto.pdf` (T2), `2025-02-11_resuelto.pdf` (P3), `2025-02-18_resuelto.pdf` (P1), `2026-02-10_resuelto-sylvina.pdf` (P1) y `2026-05-19_resuelto-sylvina.pdf` (T2b); `repaso/machete.md` (§2.5, §3 y §9), `repaso/practica-edo1.md`, `repaso/patrones-por-mesa.md`; apuntes `segundo-parcial/apuntes/md/17`, `18` y `19`; `primer-parcial/repaso/machete.md` (§4 y §11). Todos los resultados verificados con sympy. Generado 2026-12-07.
>
> **Cómo usarla:** leé de arriba abajo. Los **Ejemplos guiados** son ítems reales de final resueltos a la vista: leelos con lápiz y rehacé cada cuenta. Los **Tu turno** se hacen en papel y **sin mirar**; el enunciado va en texto plano en el título desplegable (ahí no se renderizan fórmulas) y la corrección está plegada adentro. Prioridades: 🔴 hacelo sí o sí · 🟠 hacelo si te queda tiempo · ⚪ leé la resolución y listo. Entre guiados y "tu turno" están **los 31 ítems** del tema: no queda ninguno afuera.
>
> **Qué sale de los finales y qué es mío:** los enunciados salen del `INDICE.md`; la forma de presentar (marcar la **SG** y la **SP**, escribir "$y$ es función de $x$", indicar el sentido en un gráfico) está copiada de las respuestas oficiales del 2024-07-23 y de las resoluciones de `resueltos/`. Las recetas son las del machete §3 y de los apuntes 17–19. Son agregados míos: las explicaciones "en criollo", las cuentas intermedias, las verificaciones, los gráficos, la tabla de "las 14 EDO de 2º orden" y el **Checkpoint** (armado con variantes declaradas de ítems reales). En los ítems que mezclan dos temas resuelvo **completa la parte de EDO** y dejo el resto planteado con el resultado final verificado; el detalle del otro tema está en las guías `01` (flujo), `02` (circulación), `04` (varias variables), `05` (extremos) y `06` (integrales múltiples y área de superficie).

---

## 0. Qué te toman

Ecuaciones diferenciales cae en **24 de los 26 finales** (faltó solo en 2025-09-25 y 2025-12-02). Son 31 ítems, y se agrupan en seis familias:

| Familia | Veces | Fechas · ítems | Sección |
|---|---|---|---|
| **A. 2º orden a coeficientes constantes, completa**, con condiciones iniciales / recta tangente / límite / máximo y mínimo | 6 | 2024-10-09 P4 · 2025-05-20 P4 · 2025-07-15 P2 · 2025-07-29 P2 · 2025-12-09 P4 · 2026-07-28 P3 | §7, §8, §9 |
| **B. 1er orden lineal** con un punto | 2 | 2024-07-23 P4 · 2025-12-16 P4 | §3, §4 |
| **C. V/F en el teórico:** "¿es solución?", "¿es la ecuación diferencial de la familia?", "¿es solución singular?" | 3 | 2024-12-10 T1a · 2026-02-24 T1b · **2026-12-01 T2a** | §1, §5 |
| **D. Trayectorias ortogonales** solas: curva por un punto, parámetro para que dos familias sean ortogonales, V/F | 3 | 2025-02-11 P3 · 2026-03-03 P3 · 2026-05-19 T2b | §5 |
| **E. Líneas de campo** y líneas equipotenciales | 5 | 2024-03-05 P2 · 2024-07-30 T2a, T2b · 2025-07-15 T2b · 2025-12-09 T2b | §6 |
| **F. La EDO escondida** dentro de otro ejercicio | **12** | ver abajo | §10 |

La familia F, que es la más grande, tiene tres disfraces:

| Disfraz | Veces | Fechas · ítems |
|---|---|---|
| **F1.** El **borde de una región de Green** es la curva solución de una EDO (o una trayectoria ortogonal) | 3 | 2024-05-10 P1 · **2026-09-29 P4** · **2026-12-01 P4** |
| **F2.** "**Hallar $g$** (o $h$) para que…" el campo sea conservativo, la circulación valga $k\cdot$área, el gradiente sea constante | 4 | 2024-12-17 P1 · 2025-02-25 P3 · 2026-02-24 P2 · 2026-07-14 P4 |
| **F3.** La solución de la EDO es un **ingrediente** de otra cosa: una curva en el espacio, una superficie, una aproximación lineal, otra familia de curvas | 5 | 2024-12-03 P4 · 2024-12-10 P4 · 2025-02-18 P1 · 2025-02-25 P2 · 2026-02-10 P1 |

**Qué cambió en 2026.** En los 8 finales de 2026 hubo EDO **en los 8**, pero una sola vez como ejercicio "puro" (2026-07-28 P3). Lo demás: tres V/F en el teórico (2026-02-24 T1b, 2026-05-19 T2b, 2026-12-01 T2a), una de trayectorias ortogonales (2026-03-03 P3) y **cinco escondidas** (2026-02-10 P1, 2026-02-24 P2, 2026-07-14 P4, 2026-09-29 P4, 2026-12-01 P4). La cuenta de la EDO es corta; lo que se evalúa es que la reconozcas, la resuelvas sin errores y sigas con el otro tema.

Ojo con una lectura apurada de eso: "en 2026 casi no hay 2º orden" es falso. La técnica de 2º orden hizo falta en **4 de los 8** finales de 2026, porque tres de las escondidas terminan en una ecuación con $g''$ (2026-02-24 P2, 2026-07-14 P4, 2026-09-29 P4).

**Las dos últimas mesas:**

- **2026-09-29 P4** (la que rendiste): circulación por Green, y el borde de la región es $y=\varphi(x)$, solución de $y''+y'-2y=-2x+1$ con $\varphi(0)=0$, $\varphi'(0)=1$. Sale $\varphi(x)=x$, la región es un triángulo y la circulación vale $\tfrac92$. Está resuelto en el ejemplo guiado 10.
- **2026-12-01 T2a**: V/F, "la ecuación diferencial de la familia $y=ke^{x^2}-1$ es $y'-2xy-2x=0$" (verdadero, ejemplo guiado 3). **2026-12-01 P4**: Green otra vez, y el borde es la curva del haz ortogonal a $y^2=Cx^4$ que pasa por $(1,1)$: la elipse $x^2+2y^2=3$. Circulación $3\sqrt2\,\pi$ (ejemplo guiado 11).

Las dos mesas repitieron el molde "Green sobre una región cuyo borde sale de una EDO". Es el ejercicio a blindar.

> **🧭 Ruta corta (90 minutos para todo el tema)**
>
> - **Leé (50 min):** §0 → §1 y §2 (10 min) → §4 con el ejemplo guiado 2 (5 min) → §5 con los ejemplos guiados 3, 4 y 5 (10 min) → §7, §8 y §9 con los ejemplos guiados 7 y 8 (15 min) → §10 con los ejemplos guiados 10 y 11 (10 min).
> - **Hacé en papel (40 min), en este orden:** 🔴 **5.A** (V/F de ortogonales, 3 min) → 🔴 **9.A** (2º orden con resonancia, 8 min) → 🔴 **9.B** (2º orden + máximo y mínimo, 10 min) → 🔴 **10.A** (Green con borde de EDO, 10 min) → 🔴 **10.B** (hallar $g$ para conservativo, con resonancia, 9 min).
> - **Salteá:** §3 (es una línea), la homogénea de §4, §6 entero salvo la definición del ejemplo guiado 6, y todos los ⚪.
> - **Si solo te llevás tres cosas:** (1) la tabla de candidatos de §8 con la regla "si mi candidato ya está en $y_H$, lo multiplico por $x$"; (2) trayectorias ortogonales = sacar $y'$ de la familia **sin la constante** y después cambiar $y'$ por $-1/y'$; (3) en los ejercicios combinados, resolvé y **verificá** la EDO antes de tocar el otro tema.
> - En el final no se permite ningún material: todo esto va de memoria. El "Resumen en una página" es lo que tenés que poder escribir sin mirar.

## 1. La idea en criollo: qué es una EDO y qué es "resolverla"

En una ecuación común la incógnita es un número. En una **ecuación diferencial ordinaria** (EDO) la incógnita es una **función** $y(x)$, y la ecuación la relaciona con sus derivadas. Resolverla es encontrar **todas** las funciones que la cumplen.

El ejemplo más simple cayó en un final (2026-02-10 P1): $y'=2x$. ¿Qué funciones tienen derivada $2x$? Todas las de la forma $y=x^2+C$. No hay una solución: hay una **familia** de soluciones, una por cada valor de $C$. Si además te dicen $y(1)=4$, queda una sola: $4=1+C$, $C=3$, $y=x^2+3$.

Vocabulario (las respuestas oficiales de cátedra lo usan con estas siglas):

- **Orden:** el de la derivada más alta que aparece. $y'+\tfrac2x y=4x$ es de primer orden; $y''+4y=8$ es de segundo.
- **Solución:** una función que, derivada y reemplazada en la ecuación, la convierte en una identidad (vale para todo $x$ del intervalo).
- **Solución general (SG):** la familia de soluciones con **tantas constantes arbitrarias como el orden**. Una constante en primer orden, dos en segundo.
- **Solución particular (SP):** la que sale de la SG al fijar las constantes con las condiciones del enunciado (un punto, una pendiente).
- **Solución singular (SS):** una solución que **no** sale de la SG para ningún valor de la constante. Ejemplo del apunte 17: la familia de circunferencias $(x-c)^2+y^2=4$ es la SG de $y^2(y')^2+y^2=4$, y las rectas $y=2$ e $y=-2$ también cumplen la ecuación sin ser ninguna de las circunferencias.

Geométricamente, la SG es una familia de curvas y la condición inicial elige la que pasa por el punto dado:

![Solución general y solución particular de y' + (2/x) y = 4x: la familia y = x² + C/x² y la curva que pasa por (1,1)](../img/03-fig1-familia-solucion.png)

**Cómo vienen escritas las condiciones en los finales** (todas significan "fijá las constantes"):

| El enunciado dice | Significa |
|---|---|
| "la solución que pasa por $(1,1)$" | $y(1)=1$ |
| "$y_p$ solución de … con $y(\pi)=0$" | $y_p$ es la solución particular (la SP), no el "$y_p$" de coeficientes indeterminados de §8 |
| "cuya recta tangente en $(0,y_0)$ es $y=7x+3$" | **dos** datos: $y(0)=3$ (la recta pasa por el punto) e $y'(0)=7$ (la pendiente) |
| "pasa por el origen con pendiente 2" | $y(0)=0$, $y'(0)=2$ |
| "$y_G$, la solución general" | no hay que fijar constantes |
| "$\varphi(x)$ solución de …" | $\varphi$ es el nombre de la SP; después se usa en otra cosa |

**Receta para el V/F "¿$y=\dots$ es solución de la ecuación … que pasa por el punto …?"**

1. Derivá la función propuesta.
2. Reemplazá $y$ e $y'$ en la ecuación. Tiene que quedar una **identidad** (lo mismo de los dos lados para todo $x$).
3. Comprobá el punto.
4. Hacen falta las dos cosas. Si falla una, es falso, y decís cuál falla.

**Qué dejar escrito:** la derivada, el reemplazo con el resultado a la vista ("queda $x^2\neq x^3$") y la conclusión en palabras. "Falso" sin la cuenta vale cero.

### Ejemplo guiado 1 — `2026-02-24 T1b` (V/F)

*V/F: la ecuación $x\,y'-y=x^3$ tiene por solución particular $y=x^2+3x$, que pasa por $(1,3)$.*

**Paso 1:** $y=x^2+3x\ \Rightarrow\ y'=2x+3$.

**Paso 2:** reemplazo en el lado izquierdo.

$$
x\,y'-y=x(2x+3)-(x^2+3x)=2x^2+3x-x^2-3x=x^2
$$

Tendría que dar $x^3$ y da $x^2$. No es una identidad.

**Paso 3:** el punto. $y(1)=1^2+3\cdot1=4\neq3$: tampoco pasa por $(1,3)$.

**Respuesta: Falso.** $y=x^2+3x$ no verifica la ecuación ($x\,y'-y$ da $x^2$, no $x^3$) y además $y(1)=4\neq3$.

**Yapa (para saber cuál era la verdadera):** dividiendo por $x$, $y'-\tfrac1x y=x^2$ es lineal (§4) con $\mu=\tfrac1x$: $\left(\tfrac yx\right)'=x$, $y=\tfrac{x^3}{2}+Cx$. Con $y(1)=3$: $C=\tfrac52$. La solución por $(1,3)$ es $y=\tfrac{x^3}{2}+\tfrac52x$.

> ⚠ `repaso/practica-edo1.md` y `machete.md` §9 dicen que $y=x^2+3x$ "sí pasa por $(1,3)$". Es un error de cuenta: $y(1)=4$. El veredicto (Falso) no cambia.

### Tu turno 1

<details>
<summary>⚪ <strong>1.A (2024-12-10 T1a, V/F)</strong> — V/F: x = 0 es solución singular de x·y' = 4x².</summary>

<details>
<summary><strong>Resolución</strong></summary>

⚠ **Enunciado ambiguo.** No hay resolución de cátedra de esta fecha y el `machete.md` lo deja sin veredicto. La respuesta depende de si se aceptan como "soluciones" curvas que no son gráfico de una función $y(x)$. Te dejo las dos lecturas y la que yo escribiría.

**Paso 1 — la solución general.** Para $x\neq0$ divido por $x$: $y'=4x$, y entonces

$$
y=2x^2+C\qquad\text{(SG)}
$$

**Paso 2 — ¿$x=0$ cumple la ecuación?** La recta vertical $x=0$ no es de la forma $y=f(x)$, así que hay que mirar la ecuación en forma diferencial, como la escribe la cátedra en otros finales ($M\,dx+N\,dy=0$):

$$
x\,dy=4x^2\,dx\quad\Longleftrightarrow\quad x\,(dy-4x\,dx)=0
$$

Sobre la recta $x=0$ es $x=0$ y $dx=0$: queda $0=0$. La cumple. Es la solución que se "pierde" al dividir por $x$ en el paso 1.

**Paso 3 — ¿sale de la SG?** No: ninguna parábola $y=2x^2+C$ es la recta $x=0$, para ningún $C$.

**Respuesta (lectura más razonable): Verdadero.** $x=0$ verifica la ecuación escrita en forma diferencial y no se obtiene de la SG $y=2x^2+C$ para ningún valor de $C$: por definición es solución singular.

**La otra lectura:** si se exige que una solución sea una función $y=f(x)$ derivable en un intervalo, $x=0$ no es función de $x$ y no puede ser solución de nada, y la respuesta sería "Falso". Si en el examen te toca algo así, escribí explícitamente qué definición usás: en un V/F lo que se corrige es la justificación.

</details>

</details>

## 2. Reconocer el tipo en 20 segundos

Antes de hacer una sola cuenta, clasificá. Esta tabla cubre los 31 ítems:

| Lo que ves | Qué es | Cómo sale | Sección |
|---|---|---|---|
| $y''+a\,y'+b\,y=h(x)$ con $a$, $b$ **números** | lineal de 2º orden a coeficientes constantes | $y=y_H+y_p$ | §7, §8, §9 |
| $y''=h(x)$ (no aparecen $y$ ni $y'$) | integración directa | integrar dos veces | §7 |
| $y'=A(x)\cdot B(y)$: se puede poner todo lo de $y$ de un lado y todo lo de $x$ del otro | variables separables | separar e integrar | §3 |
| $y'+P(x)\,y=Q(x)$: $y$ e $y'$ solas, a la primera potencia, sin multiplicarse entre sí | lineal de 1er orden | factor integrante $\mu=e^{\int P\,dx}$ | §4 |
| $M(x,y)\,dx+N(x,y)\,dy=0$ | primer orden "en forma diferencial" | dividí por $dx$, despejá $y'$ y mirá de nuevo esta tabla | §4 |
| $y'=F\!\left(\tfrac yx\right)$, por ejemplo $y'=\dfrac{x+y}{x-y}$ | homogénea | $y=u\,x$ | §4 (plegado) |
| "la ecuación diferencial de la familia de curvas…" | problema inverso | derivar y **eliminar la constante** | §5 |
| "ortogonal", "haz ortogonal", "trayectoria ortogonal" | trayectorias ortogonales | pendiente de la familia sin la constante; $y'\to-\dfrac1{y'}$ | §5 |
| "líneas de campo de $F=(P,Q)$" | EDO de 1er orden | $\dfrac{dy}{dx}=\dfrac QP$ | §6 |
| "hallar $g$ para que…", "siendo $\varphi$ la solución de…", "la curva solución de…" adentro de otro ejercicio | EDO escondida | primero la EDO, después lo demás | §10 |

Para las de primer orden, el orden de las preguntas es: **¿se separa? → ¿es lineal? → ¿es homogénea?** En los finales, toda trayectoria ortogonal terminó en separable y toda "lineal pura" se resolvió con factor integrante. La homogénea cayó una sola vez.

**Lo que no entra:** el **principio de superposición** y el método de **variación de parámetros** están en el apunte 19, pero no cayeron en ninguno de los 26 finales. En todos, el lado derecho fue un polinomio, una exponencial o un seno/coseno, y alcanzó con coeficientes indeterminados (§8).

## 3. Primer orden I: variables separables

**La idea.** Si $y'=A(x)\cdot B(y)$, escribís $y'=\dfrac{dy}{dx}$ y tratás a $dy$ y $dx$ como si fueran factores: todo lo que tiene $y$ va con $dy$, todo lo que tiene $x$ va con $dx$, e integrás cada lado por separado.

**Receta.**

1. Escribí $\dfrac{dy}{dx}=A(x)\,B(y)$.
2. Separá: $\dfrac{dy}{B(y)}=A(x)\,dx$.
3. Integrá los dos lados. **Una sola constante**, del lado de la $x$.
4. Si se puede, despejá $y$. Si no, dejá la solución en forma implícita (es válido: $y^2-x^2=C$ es una respuesta completa).
5. Con el punto dado, calculá $C$.

**Mini ejemplo** (es la cuenta del final de 2025-02-11 P3): $y'=\dfrac xy$.

$$
y\,dy=x\,dx\ \Rightarrow\ \frac{y^2}{2}=\frac{x^2}{2}+C\ \Rightarrow\ y^2-x^2=K
$$

**Errores que cuestan el ítem.** Olvidar la constante (sin $C$ no hay SG y no podés ajustar el punto). Poner la constante después de despejar: de $\ln\lvert y\rvert=x+C$ sale $y=Ke^{x}$, **no** $y=e^{x}+C$. Al dividir por $B(y)$ perdés las soluciones con $B(y)=0$ (por ejemplo $y\equiv0$): revisá si alguna cumple la condición del enunciado.

**Qué dejar escrito:** la ecuación separada, las dos integrales, la SG marcada "(SG)", el reemplazo del punto y la SP marcada "(SP)".

## 4. Primer orden II: lineal (factor integrante)

**La idea.** En $y'+P(x)\,y=Q(x)$ el lado izquierdo "casi" es la derivada de un producto. Si multiplicás toda la ecuación por $\mu(x)=e^{\int P\,dx}$, el lado izquierdo se convierte exactamente en $(\mu\,y)'$, y entonces alcanza con integrar una vez.

**Receta.**

1. **Forma normal:** llevá la ecuación a $y'+P(x)\,y=Q(x)$, con el coeficiente de $y'$ igual a 1. Si viene como $M\,dx+N\,dy=0$, dividí por $dx$ y por lo que acompañe a $y'$. Identificá $P$ y $Q$ **con su signo**.
2. **Factor integrante:** $\mu=e^{\int P(x)\,dx}$ (sin constante de integración).
3. **Solución general:**

$$
(\mu\,y)'=\mu\,Q\quad\Longrightarrow\quad y=\frac{1}{\mu}\left(\int \mu\,Q\,dx+C\right)\qquad\text{(SG)}
$$

4. **Solución particular:** reemplazá el punto, despejá $C$.
5. **Verificá** derivando y reemplazando en la ecuación original (30 segundos).

**Atajo:** si el lado izquierdo ya es la derivada de un producto, no hace falta calcular $\mu$. Por ejemplo $x\,y'+y=(x\,y)'$.

**Si en la cursada lo hiciste con $y=u\cdot v$** (así está en el apunte 17): se reemplaza $y=uv$, $y'=u'v+uv'$, se elige $v$ para que $v'+Pv=0$ y queda $u'v=Q$. Da lo mismo. Las respuestas oficiales del 2024-07-23 usan la fórmula del paso 3, así que es la que conviene escribir.

**Errores que cuestan el ítem.** No normalizar (calcular $\mu$ con un $P$ que todavía tiene un factor adelante de $y'$). Olvidar que la constante queda **dividida por $\mu$**: en $y=x^2+\dfrac{C}{x^2}$ el término $\dfrac{C}{x^2}$ no es una constante. Equivocar el signo de $P$ cuando la ecuación trae $-y$.

**Qué dejar escrito:** la forma normal, $\mu$ con su cuenta, la SG, el punto reemplazado y la SP recuadrada. Así está la respuesta oficial del ejemplo que sigue.

### Ejemplo guiado 2 — `2024-07-23 P4` (con respuesta oficial de cátedra)

*Hallar la solución de $(2y-4x^2)\,dx+x\,dy=0$ que pasa por $(1,1)$.*

**Paso 1 — forma normal.** Divido por $dx$: $2y-4x^2+x\,y'=0$, o sea $x\,y'+2y=4x^2$. Divido por $x$ (el punto tiene $x=1\neq0$):

$$
y'+\frac{2}{x}\,y=4x\qquad\Rightarrow\qquad P(x)=\frac2x,\quad Q(x)=4x
$$

**Paso 2 — factor integrante.**

$$
\mu=e^{\int \frac2x\,dx}=e^{2\ln x}=x^2
$$

**Paso 3 — solución general.**

$$
y=\frac{\displaystyle\int x^2\cdot4x\,dx+C}{x^2}=\frac{x^4+C}{x^2}=x^2+\frac{C}{x^2}\qquad\text{(SG)}
$$

**Paso 4 — el punto $(1,1)$.** $1=1+C\ \Rightarrow\ C=0$.

$$
\boxed{\;y=x^2\;}\qquad\text{(SP)}
$$

**Paso 5 — verificación.** $y'=2x$: $(2x^2-4x^2)+x\cdot2x=0$ ✓, y $y(1)=1$ ✓.

La respuesta oficial tiene exactamente estos renglones: forma normal, $u=e^{\int\frac2x dx}=x^2$, la fórmula con la integral, "(SG)", $1=1+C$, "$y=x^2$ (SP)". Es la figura de §1: de toda la familia, la curva roja.

### Tu turno 4

<details>
<summary>🟠 <strong>4.A (2025-12-16 P4)</strong> — Sea y_p la solución de dy/dx = (2·sec²(2x) − y)/x con y(π) = 0. Mostrar que el límite de y_p cuando x → 0 es el extremo relativo (y global) de g(x,y) = x²y² + 2.</summary>

**Enunciado en limpio:** $\dfrac{dy}{dx}=\dfrac{2\sec^2(2x)-y}{x}$, $y(\pi)=0$; $g(x,y)=x^2y^2+2$.

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — forma normal.** Multiplico por $x$: $x\,y'=2\sec^2(2x)-y$, es decir

$$
x\,y'+y=2\sec^2(2x)
$$

Es lineal ($y'+\tfrac1x y=\tfrac{2\sec^2(2x)}{x}$, con $\mu=e^{\int\frac1x dx}=x$), y el lado izquierdo ya es $(x\,y)'$.

**Paso 2 — integro.** Como $\big(\tan(2x)\big)'=2\sec^2(2x)$:

$$
(x\,y)'=2\sec^2(2x)\ \Rightarrow\ x\,y=\tan(2x)+C\ \Rightarrow\ y=\frac{\tan(2x)+C}{x}\qquad\text{(SG)}
$$

**Paso 3 — condición $y(\pi)=0$.** $0=\dfrac{\tan(2\pi)+C}{\pi}=\dfrac{C}{\pi}\ \Rightarrow\ C=0$.

$$
y_p=\frac{\tan(2x)}{x}\qquad\text{(SP)}
$$

**Paso 4 — el límite.**

$$
\lim_{x\to0}\frac{\tan(2x)}{x}=\lim_{x\to0}2\cdot\frac{\tan(2x)}{2x}=2
$$

**Paso 5 — el extremo de $g$** (detalle en la guía `05`). $g(x,y)=x^2y^2+2\geq2$ para todo $(x,y)$, y vale $2$ exactamente cuando $xy=0$ (sobre los ejes). Entonces el **mínimo global** de $g$ es $2$. Los puntos críticos ($g'_x=2xy^2=0$, $g'_y=2x^2y=0$) son justamente los de los ejes; ahí el Hessiano vale $0$ y no decide, por eso se justifica con la desigualdad $g\geq2$.

**Respuesta:** $\displaystyle\lim_{x\to0}y_p=2=\min g$. Es un mínimo relativo y global, no estricto (se alcanza en todos los puntos de los ejes).

</details>

</details>

<details>
<summary>⚪ <strong>Se tomó una sola vez: la homogénea y' = F(y/x)</strong></summary>

**Cómo se reconoce.** En $y'=g(x,y)$, si cambiás $x$ por $\lambda x$ e $y$ por $\lambda y$ y la función no cambia, $g(\lambda x,\lambda y)=g(x,y)$, la ecuación es **homogénea**. A ojo: numerador y denominador son polinomios donde todos los términos tienen el mismo grado, como $\dfrac{x+y}{x-y}$ o $\dfrac{x^2+y^2}{xy}$.

**Receta.**

1. Sustituí $y=u\,x$ (con $u$ función de $x$). Entonces $y'=u+x\,u'$.
2. Reemplazá: las $x$ del lado derecho se cancelan y queda $u+x\,u'=F(u)$.
3. Es separable en $u$: $\dfrac{du}{F(u)-u}=\dfrac{dx}{x}$. Integrá.
4. Volvé a $u=\dfrac yx$.

El único ítem de final con esta técnica es el 6.B (`2024-03-05 P2`, líneas de campo), resuelto completo en §6.

</details>

## 5. De la familia a su ecuación diferencial, y trayectorias ortogonales

### 5.1 La ecuación diferencial de una familia de curvas

**La idea.** Es el problema al revés: te dan la SG (una familia con una constante) y te piden la ecuación diferencial que la tiene por solución. La ecuación diferencial es lo que cumplen **todas** las curvas de la familia a la vez, así que **no puede tener la constante**.

**Receta.**

1. Derivá la ecuación de la familia respecto de $x$, recordando que **$y$ es función de $x$** (derivación implícita si hace falta).
2. Despejá la constante de la ecuación original y reemplazala en la derivada (o al revés). Tiene que desaparecer.
3. Lo que queda, sin constante, es la ecuación diferencial de la familia.

Si la familia tuviera dos constantes, se deriva dos veces y se eliminan las dos (queda de 2º orden). En los finales siempre fue una.

### Ejemplo guiado 3 — `2026-12-01 T2a` (V/F, el más reciente)

*V/F: la ecuación diferencial de la familia de curvas $y=k\,e^{x^2}-1$ es $y'-2xy-2x=0$.*

**Paso 1 — derivo.** $y'=k\,e^{x^2}\cdot2x$.

**Paso 2 — elimino $k$.** De la familia: $k\,e^{x^2}=y+1$. Reemplazo:

$$
y'=2x\,(y+1)=2xy+2x
$$

**Paso 3 — comparo.** $y'-2xy-2x=0$. Es la ecuación del enunciado.

**Respuesta: Verdadero.** Derivando la familia y eliminando la constante $k$ se obtiene $y'=2x(y+1)$, que es $y'-2xy-2x=0$. La familia tiene una constante arbitraria y la ecuación es de primer orden, así que es su solución general.

**Otra justificación igual de válida:** verificar que $y=ke^{x^2}-1$ cumple la ecuación para todo $k$: $2xke^{x^2}-2x(ke^{x^2}-1)-2x=0$ ✓.

### 5.2 Trayectorias ortogonales

**La idea.** Dos curvas se cortan a 90° cuando sus rectas tangentes en el punto de cruce son perpendiculares, es decir, cuando el **producto de sus pendientes es $-1$**. Dos **familias** son ortogonales cuando eso pasa en todos los cruces de cualquier curva de una con cualquier curva de la otra. Como la pendiente de una curva es $y'$, y la ecuación diferencial de una familia te da $y'$ en cada punto sin importar qué curva sea, el problema se reduce a cambiar $y'$ por $-\dfrac{1}{y'}$.

![Izquierda: las hipérbolas xy = k y las circunferencias no se cortan a 90°. Derecha: las hipérbolas xy = K y su familia ortogonal y² − x² = C; en rojo la que pasa por (5,3)](../img/03-fig2-ortogonales.png)

**Receta.**

1. **Ecuación diferencial de la familia dada** (§5.1): derivar y eliminar la constante. Queda $y'=f(x,y)$.
2. **Ecuación diferencial de la familia ortogonal:** $y'=-\dfrac{1}{f(x,y)}$.
3. **Resolvela** (en todos los finales quedó separable). Su SG es la familia ortogonal.
4. Si piden "la curva que pasa por…", ajustá la constante con el punto.

**Los tres formatos en que cae:**

| Formato | Qué hacés | Ítems |
|---|---|---|
| "la curva ortogonal a la familia … que pasa por $(x_0,y_0)$" | receta completa, pasos 1 a 4 | 2025-02-11 P3 · 2025-02-25 P2 · 2026-12-01 P4 |
| "hallar $a$ para que las familias … y … sean ortogonales" | no se resuelve nada: pendiente de cada familia (sin su constante), producto $=-1$, despejar $a$ | 2024-12-03 P4 · 2026-03-03 P3 |
| V/F "la familia … es ortogonal a la familia …" | igual que el anterior: si el producto de pendientes no es $-1$, falso | 2026-05-19 T2b |

**Errores que cuestan el ítem.** Invertir la pendiente **antes** de eliminar la constante (te queda una ecuación con $k$ que no es de ninguna familia). Olvidar el signo: es $-\dfrac1{y'}$, no $\dfrac1{y'}$. Usar la misma letra para la constante de las dos familias.

**Qué dejar escrito** (así lo hace la resolución del 2026-05-19): "$y$ es función de $x$", la derivada implícita, $y'$ despejada sin constante, la línea $y'_\perp=-\dfrac{1}{y'}$, la ecuación separada, la integral y la conclusión.

### Ejemplo guiado 4 — `2026-03-03 P3` (parámetro para que sean ortogonales)

*Hallar $a$ para que las familias $y=kx^3$ y $x^2+ay^2=C$ sean ortogonales.*

**Paso 1 — pendiente de la primera familia, sin $k$.** $y'=3kx^2$. De la familia, $k=\dfrac{y}{x^3}$:

$$
y'_1=3\,\frac{y}{x^3}\,x^2=\frac{3y}{x}
$$

**Paso 2 — pendiente de la segunda, sin $C$.** Derivo implícitamente ($C$ desaparece sola):

$$
2x+2a\,y\,y'=0\ \Rightarrow\ y'_2=-\frac{x}{a\,y}
$$

**Paso 3 — producto igual a $-1$.**

$$
y'_1\cdot y'_2=\frac{3y}{x}\cdot\left(-\frac{x}{a\,y}\right)=-\frac{3}{a}=-1\ \Rightarrow\ \boxed{\;a=3\;}
$$

**Verificación:** con $a=3$, la ortogonal de $y=kx^3$ sale de $y'=-\dfrac{x}{3y}$: $3y\,dy=-x\,dx$, $x^2+3y^2=C$ ✓.

**Regla general (para autocorregirte, no para citar):** $y=kx^n$ es ortogonal a $x^2+n\,y^2=C$. Sale igual: $y'_1=\dfrac{ny}{x}$, $y'_2=-\dfrac{x}{ay}$, producto $-\dfrac na$.

**Pares que ya cayeron** (finales y primeros parciales), con la familia ortogonal verificada:

| Familia | Su pendiente | Familia ortogonal |
|---|---|---|
| $y=kx^n$ (incluye $y^2=Cx^4$, que es $n=2$) | $\dfrac{ny}{x}$ | $x^2+n\,y^2=K$ |
| $xy=k$ | $-\dfrac yx$ | $x^2-y^2=K$ |
| $y=Ce^{ax}$ | $a\,y$ | $y^2=-\dfrac{2x}{a}+K$ |
| $xy^2=C$ | $-\dfrac{y}{2x}$ | $y^2-2x^2=K$ |
| $Kx=e^{-2y}$ | $-\dfrac{1}{2x}$ | $y=x^2+C$ |

### Ejemplo guiado 5 — `2025-02-11 P3` (curva ortogonal por un punto)

*Obtener la curva ortogonal a la familia $xy=K$ que pasa por $(5,3)$ y elaborar una parametrización de esa curva para $x$ e $y$ positivos.*

**Paso 1 — ecuación diferencial de la familia.** $y$ es función de $x$; derivo $xy=K$:

$$
y+x\,y'=0\ \Rightarrow\ y'=-\frac{y}{x}
$$

**Paso 2 — familia ortogonal.**

$$
y'_\perp=-\frac{1}{y'}=\frac{x}{y}
$$

**Paso 3 — resuelvo (separable).**

$$
y\,dy=x\,dx\ \Rightarrow\ \frac{y^2}{2}=\frac{x^2}{2}+C\qquad\text{(SG)}
$$

**Paso 4 — el punto $(5,3)$.** $\dfrac92=\dfrac{25}{2}+C\ \Rightarrow\ C=-8$.

$$
\frac{y^2}{2}=\frac{x^2}{2}-8\quad\Longleftrightarrow\quad\boxed{\;x^2-y^2=16\;}\qquad\text{(SP)}
$$

**Paso 5 — parametrización para $x>0$, $y>0$.** Despejo $x=\sqrt{y^2+16}$ y uso $y=t$:

$$
\vec r(t)=\left(\sqrt{t^2+16},\ t\right),\qquad t>0
$$

Es la que da la resolución de `resueltos/2025-02-11_resuelto.pdf`. También vale $\vec r(t)=(4\cosh t,\ 4\operatorname{senh}t)$, $t>0$.

**Verificación:** $25-9=16$ ✓; en $(5,3)$ la hipérbola $xy=15$ tiene pendiente $-\tfrac35$ y la curva hallada $\tfrac53$: producto $-1$ ✓. Es la curva roja del panel derecho de la figura.

### Tu turno 5

<details>
<summary>🔴 <strong>5.A (2026-05-19 T2b, V/F)</strong> — V/F: la familia xy = k es ortogonal a la familia x² + y² = R².</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** $y$ es función de $x$. De $xy=k$: $y+x\,y'=0\ \Rightarrow\ y'_1=-\dfrac yx$.

**Paso 2.** De $x^2+y^2=R^2$: $2x+2y\,y'=0\ \Rightarrow\ y'_2=-\dfrac xy$.

**Paso 3.** Producto de pendientes:

$$
y'_1\cdot y'_2=\left(-\frac yx\right)\left(-\frac xy\right)=1\neq-1
$$

**Respuesta: Falso.** El producto de las pendientes es $+1$ y debería ser $-1$.

**Forma alternativa (la de la resolución de `resueltos/2026-05-19_resuelto-sylvina.pdf`):** hallar la familia ortogonal a $xy=k$. $y'_\perp=\dfrac xy$, $x\,dx=y\,dy$, $x^2-y^2=C$. Son hipérbolas, no las circunferencias $x^2+y^2=R^2$ ⇒ Falso. Es el panel izquierdo de la figura de §5.2: se ve que no se cortan a 90°.

</details>

</details>

## 6. Líneas de campo (y líneas equipotenciales)

**La idea.** Una **línea de campo** de $F=(P,Q)$ es una curva que en cada uno de sus puntos es **tangente al vector del campo** en ese punto. Si pensás a $F$ como la velocidad de un fluido, son los caminos que sigue una partícula. La pendiente de la curva tiene que ser la pendiente del vector $(P,Q)$:

$$
\frac{dy}{dx}=\frac{Q(x,y)}{P(x,y)}
$$

Eso es una EDO de primer orden. Su SG son las líneas de campo, y el punto dado elige una.

**Receta.**

1. Escribí $y'=\dfrac QP$ (la segunda componente arriba).
2. Clasificá con la tabla de §2 y resolvé (§3 o §4).
3. Si piden "la que pasa por…", ajustá la constante.
4. Mirá aparte dónde $P=0$: ahí el campo es vertical y puede haber una línea de campo recta $x=\text{cte}$ que la fórmula no ve.

**Relación con las equipotenciales (se tomó como teórico).** Si $F$ es conservativo, $F=\nabla\varphi$. Las **líneas equipotenciales** son las curvas de nivel del potencial, $\varphi(x,y)=c$. Como el gradiente es perpendicular a las curvas de nivel, y las líneas de campo son tangentes al gradiente, **las líneas de campo son ortogonales a las líneas equipotenciales en todo punto**. Dicho con el lenguaje de §5: son familias de trayectorias ortogonales.

**Línea equipotencial por un punto:** hallás el potencial $\varphi$ (guía `02`), calculás $\varphi(x_0,y_0)$ y la curva es $\varphi(x,y)=\varphi(x_0,y_0)$. No hay que resolver ninguna EDO.

**Errores que cuestan el ítem.** Escribir $P/Q$ en lugar de $Q/P$. Confundir línea de campo con línea equipotencial (son perpendiculares entre sí). Olvidarse de la constante y dar una sola curva cuando piden "las líneas".

**Qué dejar escrito:** la definición en una frase ("curvas tangentes al campo en cada punto"), la ecuación $y'=Q/P$, el tipo de EDO, la SG y, si corresponde, la SP.

### Ejemplo guiado 6 — `2024-07-30 T2a` y `T2b` (teórico completo)

*a) Definir líneas de campo de un campo conservativo $F:A\subseteq\mathbb R^2\to\mathbb R^2$ e indicar su relación con las líneas equipotenciales. b) Determinar las líneas de campo de $F(x,y)=(-x,\ 2y-4x^2)$.*

**a)** Las líneas de campo de $F$ son las curvas $\vec r(t)$ contenidas en $A$ cuya recta tangente en cada punto tiene la dirección del campo en ese punto: $\vec r'(t)=F(\vec r(t))$ (o un múltiplo). En $\mathbb R^2$, con $F=(P,Q)$, cumplen $\dfrac{dy}{dx}=\dfrac QP$.

Si $F$ es conservativo, existe $\varphi$ con $F=\nabla\varphi$, y las líneas equipotenciales son las curvas de nivel $\varphi(x,y)=c$. Como $\nabla\varphi$ es perpendicular a las curvas de nivel de $\varphi$, las líneas de campo son **ortogonales** a las líneas equipotenciales en todo punto.

Ejemplo corto para acompañar (es el que usa la resolución de `resueltos/2024-07-30_resuelto.pdf`): $F=(2x,2y)=\nabla(x^2+y^2)$. Líneas de campo: $y'=\dfrac yx$, $\ln\lvert y\rvert=\ln\lvert x\rvert+C$, $y=Ax$ (rectas por el origen). Equipotenciales: $x^2+y^2=c$ (circunferencias). Rectas por el centro y circunferencias: perpendiculares ✓.

**b) Paso 1.** $P=-x$, $Q=2y-4x^2$:

$$
y'=\frac{2y-4x^2}{-x}=-\frac{2y}{x}+4x\qquad\Longrightarrow\qquad y'+\frac2x\,y=4x
$$

**Paso 2.** Es **la misma ecuación** del ejemplo guiado 2 (cayó una semana antes, el 2024-07-23). Lineal con $\mu=x^2$:

$$
y=x^2+\frac{C}{x^2}\qquad\text{(SG)}
$$

**Paso 3 — donde $P=0$.** En $x=0$ el campo vale $(0,2y)$: es vertical. El eje $y$ también es línea de campo.

**Respuesta:** las líneas de campo son las curvas $y=x^2+\dfrac{C}{x^2}$, con $C\in\mathbb R$ (para $C=0$, la parábola $y=x^2$), y el eje $x=0$. En forma implícita, todas juntas: $x^2\,(y-x^2)=C$.

![Izquierda: líneas de campo de F = (−x, 2y − 4x²). Derecha: líneas de campo de F = (x − y, x + y), espirales; en rojo la que pasa por (1, −1)](../img/03-fig3-lineas-de-campo.png)

### Tu turno 6

<details>
<summary>🟠 <strong>6.A (2025-07-15 T2b)</strong> — Comprobar que F(x,y) = (2x, 2y)/(x² + y²) admite función potencial φ en R² − {(0,0)}. Si φ(1,0) = 3, hallar la línea equipotencial que pasa por (1,0).</summary>

**Enunciado en limpio:** $F(x,y)=\left(\dfrac{2x}{x^2+y^2},\ \dfrac{2y}{x^2+y^2}\right)$.

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — potencial.** Busco $\varphi$ con $\varphi'_x=\dfrac{2x}{x^2+y^2}$. Integrando respecto de $x$: $\varphi=\ln(x^2+y^2)+h(y)$. Derivo respecto de $y$: $\varphi'_y=\dfrac{2y}{x^2+y^2}+h'(y)$, que tiene que ser $Q=\dfrac{2y}{x^2+y^2}$ ⇒ $h'(y)=0$.

$$
\varphi(x,y)=\ln(x^2+y^2)+C
$$

Está definida y es $C^1$ en todo $\mathbb R^2-\{(0,0)\}$ y $\nabla\varphi=F$: el campo admite potencial ahí ✓.

**Paso 2 — la constante.** $\varphi(1,0)=\ln1+C=C=3$.

**Paso 3 — equipotencial por $(1,0)$.** $\varphi(x,y)=3\ \Rightarrow\ \ln(x^2+y^2)=0$:

$$
\boxed{\;x^2+y^2=1\;}
$$

**Conexión con este tema:** las líneas de campo salen de $y'=\dfrac QP=\dfrac yx$, o sea $y=Ax$: rectas por el origen, perpendiculares a la circunferencia ✓. El detalle del potencial está en la guía `02`.

</details>

</details>

<details>
<summary>⚪ <strong>6.B (2024-03-05 P2)</strong> — Determinar las líneas del campo F(x,y) = (x − y, x + y) y obtener la que pasa por (1, −1). (Es la única homogénea de los 26 finales.)</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — la EDO.**

$$
y'=\frac QP=\frac{x+y}{x-y}
$$

No se separa y no es lineal. Es **homogénea**: cambiando $(x,y)$ por $(\lambda x,\lambda y)$ el cociente no cambia.

**Paso 2 — sustitución $y=u\,x$, $y'=u+x\,u'$.**

$$
u+x\,u'=\frac{x+ux}{x-ux}=\frac{1+u}{1-u}\ \Rightarrow\ x\,u'=\frac{1+u}{1-u}-u=\frac{1+u^2}{1-u}
$$

**Paso 3 — separo.**

$$
\frac{1-u}{1+u^2}\,du=\frac{dx}{x}\ \Rightarrow\ \int\frac{du}{1+u^2}-\int\frac{u\,du}{1+u^2}=\int\frac{dx}{x}
$$

$$
\arctan u-\frac12\ln(1+u^2)=\ln\lvert x\rvert+C
$$

**Paso 4 — vuelvo a $u=\dfrac yx$.**

$$
\arctan\frac yx-\frac12\ln\left(\frac{y^2}{x^2}+1\right)=\ln\lvert x\rvert+C\qquad\text{(SG)}
$$

Como $\tfrac12\ln\left(\tfrac{y^2}{x^2}+1\right)+\ln\lvert x\rvert=\tfrac12\ln(x^2+y^2)$, queda más prolija: $\arctan\dfrac yx-\dfrac12\ln(x^2+y^2)=C$.

**Paso 5 — el punto $(1,-1)$.** $\arctan(-1)-\tfrac12\ln2=-\dfrac\pi4-\dfrac12\ln2=C$.

$$
\boxed{\;\arctan\frac yx-\frac12\ln(x^2+y^2)=-\frac\pi4-\frac12\ln2\;}\qquad\text{(SP)}
$$

Coincide con la resolución de `resueltos/2024-03-05_resuelto.pdf`, que la deja en la forma del paso 4 con $C=-\tfrac\pi4-\tfrac12\ln2$.

**Para entender qué curva es:** en polares $\arctan\frac yx=\theta$ y $\tfrac12\ln(x^2+y^2)=\ln r$, así que la SG es $\theta-\ln r=C$, o sea $r=A\,e^{\theta}$: espirales. La que pasa por $(1,-1)$ es $r=\sqrt2\,e^{\theta+\pi/4}$ (panel derecho de la figura de arriba).

</details>

</details>

<details>
<summary>⚪ <strong>6.C (2025-12-09 T2b)</strong> — Sabiendo que f = (−y/(x² + y²), x/(x² + y²)) admite función potencial φ en A: y > 0, con φ(1,1) = π/4, determinar la línea equipotencial que pasa por (1,1).</summary>

**Enunciado en limpio:** $f(x,y)=\left(\dfrac{-y}{x^2+y^2},\ \dfrac{x}{x^2+y^2}\right)$ en $A=\{y>0\}$.

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — potencial.** $\varphi'_x=\dfrac{-y}{x^2+y^2}$. Integrando respecto de $x$ (con $y>0$ fijo): $\varphi=-\arctan\dfrac xy+h(y)$. Derivo respecto de $y$:

$$
\varphi'_y=-\frac{1}{1+\frac{x^2}{y^2}}\cdot\left(-\frac{x}{y^2}\right)+h'(y)=\frac{x}{x^2+y^2}+h'(y)
$$

Tiene que ser $Q=\dfrac{x}{x^2+y^2}$ ⇒ $h'(y)=0$. Entonces $\varphi=-\arctan\dfrac xy+C$.

**Paso 2 — la constante.** $\varphi(1,1)=-\dfrac\pi4+C=\dfrac\pi4\ \Rightarrow\ C=\dfrac\pi2$.

$$
\varphi(x,y)=\frac\pi2-\arctan\frac xy
$$

Es el ángulo polar $\theta$ del punto, entre $0$ y $\pi$.

**Paso 3 — equipotencial por $(1,1)$.** $\varphi=\dfrac\pi4\ \Rightarrow\ \arctan\dfrac xy=\dfrac\pi4\ \Rightarrow\ \dfrac xy=1$.

$$
\boxed{\;y=x,\ \text{con }y>0\ \text{(una semirrecta)}\;}
$$

**Conexión con este tema:** las líneas de campo cumplen $y'=\dfrac QP=-\dfrac xy$, o sea $x^2+y^2=K$: circunferencias, perpendiculares a las semirrectas por el origen ✓.

</details>

</details>

## 7. Segundo orden I: la homogénea $y''+a\,y'+b\,y=0$

**La idea.** Buscás funciones que, combinadas con sus derivadas con coeficientes fijos, den cero. La exponencial es la candidata natural porque al derivarla vuelve a aparecer ella misma: si probás $y=e^{rx}$, entonces $y'=re^{rx}$, $y''=r^2e^{rx}$ y la ecuación queda

$$
e^{rx}\,(r^2+a\,r+b)=0\quad\Longrightarrow\quad r^2+a\,r+b=0
$$

Esa cuadrática es la **ecuación característica**. Resolverla te da $y_H$, la solución general de la homogénea, que siempre tiene **dos constantes**.

**Receta.**

1. Escribí la característica **mirando solo el lado izquierdo**: $y''\to r^2$, $y'\to r$, $y\to1$.
2. Resolvela y leé $y_H$ de esta tabla:

| Raíces | $y_H$ | Ejemplo de final |
|---|---|---|
| reales distintas $r_1\neq r_2$ | $C_1e^{r_1x}+C_2e^{r_2x}$ | $y''-y'-2y=0$: $r=2,\ -1$ ⇒ $C_1e^{2x}+C_2e^{-x}$ |
| real doble $r$ | $(C_1+C_2\,x)\,e^{rx}$ | $y''+2y'+y=0$: $r=-1$ doble ⇒ $(C_1+C_2x)e^{-x}$ |
| complejas $\alpha\pm\beta i$ | $e^{\alpha x}\left(C_1\cos\beta x+C_2\operatorname{sen}\beta x\right)$ | $y''+4y=0$: $r=\pm2i$ ⇒ $C_1\cos2x+C_2\operatorname{sen}2x$ |

**Tres casos que confunden:**

- **Falta el término en $y$** ($b=0$), como en $y''-y'=0$: la característica es $r^2-r=0$, $r=0$ y $r=1$. La raíz $r=0$ da $e^{0x}=1$: $y_H=C_1+C_2e^{x}$. Una constante suelta es parte de $y_H$ (esto importa en §8).
- **Falta el término en $y'$** ($a=0$): $y''-y=0$ da $r=\pm1$ (exponenciales); $y''+y=0$ da $r=\pm i$ (seno y coseno). El signo decide.
- **$y''=h(x)$** (no hay $y$ ni $y'$): no hace falta nada de esto. Integrás dos veces. Con $y''=6x$: $y'=3x^2+C_1$, $y=x^3+C_1x+C_2$.

**Errores que cuestan el ítem.** Copiar mal un signo al armar la característica. En raíces complejas, poner $\beta i$ adentro del coseno (va $\beta$ solo). En raíz doble, olvidar la $x$ que multiplica a $C_2$.

## 8. Segundo orden II: la particular $y_p$ por coeficientes indeterminados (y la resonancia)

**La idea.** La solución general de la ecuación completa $y''+a\,y'+b\,y=h(x)$ es

$$
y=y_H+y_p
$$

donde $y_p$ es **una** solución cualquiera de la completa. Para encontrarla se propone una función "con la misma forma que $h(x)$" con coeficientes desconocidos, se la reemplaza en la ecuación y se ajustan los coeficientes.

**Receta.**

1. Mirá $h(x)$ y elegí el candidato:

| $h(x)$ | Candidato $y_p$ |
|---|---|
| polinomio de grado $n$ | polinomio **completo** de grado $n$: para $-2x-1$ va $ax+b$; para $x^2+2$ va $ax^2+bx+c$ (aunque falten términos en $h$) |
| $k\,e^{mx}$ | $A\,e^{mx}$ |
| $k\cos\omega x$ o $k\operatorname{sen}\omega x$ | $A\cos\omega x+B\operatorname{sen}\omega x$ (**siempre los dos**, aunque $h$ tenga uno solo) |

2. **Chequeo de resonancia, antes de derivar:** ¿tu candidato (o un pedazo) **ya está en $y_H$**? Si sí, multiplicalo por $x$. Si la raíz es doble, por $x^2$.
3. Derivá el candidato dos veces, reemplazá en la ecuación y **compará coeficientes** término a término.
4. Escribí $y=y_H+y_p$. Esa es la SG.

**Por qué existe la resonancia.** Si tu candidato ya es solución de la homogénea, al reemplazarlo en el lado izquierdo da **cero**, y no hay forma de que dé $h(x)$. Multiplicar por $x$ lo saca de $y_H$.

**Cómo detectarla sin pensar:** la resonancia ocurre cuando el "número" de $h$ es raíz de la característica.

| $h(x)$ | Hay resonancia si… | Candidato corregido |
|---|---|---|
| $k\,e^{mx}$ | $r=m$ es raíz | simple: $A\,x\,e^{mx}$ · doble: $A\,x^2e^{mx}$ |
| polinomio | $r=0$ es raíz (falta el término en $y$) | $x\cdot$(polinomio completo) |
| $\cos\omega x$, $\operatorname{sen}\omega x$ | $r=\pm\omega i$ son raíces | $x\,(A\cos\omega x+B\operatorname{sen}\omega x)$ |

**Las 14 EDO de 2º orden que cayeron**, con su candidato. Siete tienen resonancia (marcadas con ⚡). Si sabés armar esta tabla, sabés el tema:

| Ítem | Ecuación | Raíces | Candidato | $y_p$ |
|---|---|---|---|---|
| 2024-10-09 P4 | $y''-y'-2y=-2x-1$ | $2,\ -1$ | $ax+b$ | $x$ |
| 2026-09-29 P4 | $y''+y'-2y=-2x+1$ | $1,\ -2$ | $ax+b$ | $x$ |
| 2024-12-10 P4 | $y''-y=-3x$ | $\pm1$ | $ax+b$ | $3x$ |
| 2026-07-14 P4 | $g''-4g=8x$ | $\pm2$ | $ax+b$ | $-2x$ |
| 2025-07-29 P2 | $y''+4y=8$ | $\pm2i$ | $A$ | $2$ |
| 2026-07-28 P3 | $y''-4y'+4y=25\operatorname{sen}x$ | $2$ doble | $A\cos x+B\operatorname{sen}x$ | $4\cos x+3\operatorname{sen}x$ |
| 2024-12-03 P4 ⚡ | $y''-y'=2-2x$ | $0,\ 1$ | $x(ax+b)$ | $x^2$ |
| 2025-02-25 P3 ⚡ | $g''-g'=-2x$ | $0,\ 1$ | $x(ax+b)$ | $x^2+2x$ |
| 2026-02-24 P2 ⚡ | $h''+h'=4$ | $0,\ -1$ | $A\,x$ | $4x$ |
| 2025-05-20 P4 ⚡ | $y''+y'-2y=9e^{x}$ | $1,\ -2$ | $A\,x\,e^{x}$ | $3xe^{x}$ |
| 2025-07-15 P2 ⚡ | $y''-y=4e^{x}$ | $\pm1$ | $A\,x\,e^{x}$ | $2xe^{x}$ |
| 2025-12-09 P4 ⚡ | $y''+2y'+y=2e^{-x}$ | $-1$ doble | $A\,x^2e^{-x}$ | $x^2e^{-x}$ |
| 2024-12-17 P1 ⚡ | $g''+g=2\cos x$ | $\pm i$ | $x(A\cos x+B\operatorname{sen}x)$ | $x\operatorname{sen}x$ |
| 2025-02-18 P1 | $y''=6x$ | (integrar dos veces) | — | $x^3$ |

**Errores que cuestan el ítem.** No chequear la resonancia y encontrarse con "$0=9e^{x}$". Proponer $ax$ para un polinomio de grado 1 (falta $b$). Proponer solo $A\operatorname{sen}x$ cuando $h=25\operatorname{sen}x$ (falta el coseno, y casi siempre $A\neq0$). Equivocar la derivada de un producto en $y_p=Axe^{x}$.

**Qué dejar escrito:** la característica y sus raíces, $y_H$, el candidato **con una frase que lo justifique** ("como $e^{x}$ ya es solución de la homogénea, propongo $y_p=Axe^{x}$"), las derivadas, el reemplazo, el sistema de coeficientes y la SG $y=y_H+y_p$ marcada.

## 9. Segundo orden III: las condiciones (y qué más te piden después)

Con la SG tenés dos constantes. El enunciado te da cómo fijarlas, o te pide otra cosa que no las necesita:

| El enunciado pide | Qué hacés |
|---|---|
| $y(0)=\alpha$, $y'(0)=\beta$ | derivás la SG y armás un sistema $2\times2$ en $C_1$, $C_2$ |
| "recta tangente en $(0,y_0)$: $y=mx+c$" | es lo mismo: $y(0)=c$ e $y'(0)=m$ |
| "pasa por el origen con pendiente $m$" | $y(0)=0$, $y'(0)=m$ |
| "la solución general" | terminás en $y=y_H+y_p$ |
| "$\lim_{x\to+\infty}y_G$" | no fijás nada: mirás qué términos sobreviven ($e^{-x}\to0$, $x^2e^{-x}\to0$, $e^{2x}\to\infty$) |
| "valores máximo y mínimo de la solución en $[0,\pi]$" | hallás la SP y después es un problema de una variable: $f'(x)=0$ y comparar con los bordes |

**La regla que no se negocia:** las condiciones se aplican a la solución **completa** $y=y_H+y_p$, nunca a $y_H$ sola. Y para usar $y'(0)$ hay que derivar la completa, con $y_p$ incluida.

![Izquierda: "recta tangente y = 7x + 3 en (0, y₀)" equivale a y(0) = 3 e y'(0) = 7. Derecha: máximo y mínimo de f(x) = 3 sen(2x) + 2 en [0, π]](../img/03-fig4-segundo-orden.png)

**Verificación de un minuto** (hacela siempre): derivá tu respuesta final dos veces, reemplazá en la ecuación y comprobá las dos condiciones.

### Ejemplo guiado 7 — `2024-10-09 P4` (polinomio + recta tangente)

*Hallar la solución de $y''-y'-2y=-2x-1$ cuya recta tangente en $(0,y_0)$ es $y=7x+3$.*

**Paso 1 — homogénea.** $r^2-r-2=0\ \Rightarrow\ r=\dfrac{1\pm\sqrt{1+8}}{2}=\dfrac{1\pm3}{2}$: $r_1=2$, $r_2=-1$.

$$
y_H=C_1e^{2x}+C_2e^{-x}
$$

**Paso 2 — particular.** $h(x)=-2x-1$ es un polinomio de grado 1 y $r=0$ no es raíz: no hay resonancia. Propongo $y_p=ax+b$, con $y_p'=a$, $y_p''=0$. Reemplazo:

$$
0-a-2(ax+b)=-2x-1\ \Rightarrow\ -2a\,x+(-a-2b)=-2x-1
$$

Coeficiente de $x$: $-2a=-2\Rightarrow a=1$. Término independiente: $-1-2b=-1\Rightarrow b=0$. Entonces $y_p=x$.

**Paso 3 — solución general.**

$$
y=C_1e^{2x}+C_2e^{-x}+x\qquad\text{(SG)}
$$

**Paso 4 — condiciones.** Recta tangente $y=7x+3$ en $x=0$ ⇒ $y(0)=3$ e $y'(0)=7$. Derivo: $y'=2C_1e^{2x}-C_2e^{-x}+1$.

$$
\begin{cases}C_1+C_2=3\\2C_1-C_2+1=7\end{cases}\ \Rightarrow\ \begin{cases}C_1+C_2=3\\2C_1-C_2=6\end{cases}\ \Rightarrow\ 3C_1=9,\quad C_1=3,\quad C_2=0
$$

$$
\boxed{\;y=3e^{2x}+x\;}\qquad\text{(SP)}
$$

**Verificación:** $y'=6e^{2x}+1$, $y''=12e^{2x}$. $12e^{2x}-(6e^{2x}+1)-2(3e^{2x}+x)=-1-2x$ ✓. $y(0)=3$ ✓, $y'(0)=7$ ✓. Es el panel izquierdo de la figura.

### Ejemplo guiado 8 — `2025-05-20 P4` (exponencial con resonancia + condiciones iniciales)

*Hallar la solución de $y''+y'-2y=9e^{x}$ con $y(0)=0$, $y'(0)=3$.*

**Paso 1 — homogénea.** $r^2+r-2=0\ \Rightarrow\ (r-1)(r+2)=0$: $r_1=1$, $r_2=-2$.

$$
y_H=C_1e^{x}+C_2e^{-2x}
$$

**Paso 2 — particular, con resonancia.** $h(x)=9e^{x}$. El candidato natural sería $Ae^{x}$, pero $e^{x}$ **ya está en $y_H$** ($r=1$ es raíz simple). Propongo $y_p=A\,x\,e^{x}$:

$$
y_p'=A(1+x)e^{x},\qquad y_p''=A(2+x)e^{x}
$$

Reemplazo:

$$
A(2+x)e^{x}+A(1+x)e^{x}-2Axe^{x}=A\,e^{x}\,(2+x+1+x-2x)=3A\,e^{x}=9e^{x}\ \Rightarrow\ A=3
$$

Fijate que los términos con $xe^{x}$ se cancelan solos: es la señal de que la resonancia estaba bien detectada. $y_p=3xe^{x}$.

**Paso 3 — solución general.**

$$
y=C_1e^{x}+C_2e^{-2x}+3xe^{x}\qquad\text{(SG)}
$$

**Paso 4 — condiciones.** $y'=C_1e^{x}-2C_2e^{-2x}+3(1+x)e^{x}$.

$$
\begin{cases}y(0)=C_1+C_2=0\\y'(0)=C_1-2C_2+3=3\end{cases}\ \Rightarrow\ C_1=2C_2\ \text{ y }\ C_1=-C_2\ \Rightarrow\ C_1=C_2=0
$$

$$
\boxed{\;y=3x\,e^{x}\;}\qquad\text{(SP)}
$$

**Verificación:** $y'=3(1+x)e^{x}$, $y''=3(2+x)e^{x}$; $3e^{x}(2+x+1+x-2x)=9e^{x}$ ✓; $y(0)=0$ ✓, $y'(0)=3$ ✓.

### Ejemplo guiado 9 — `2026-07-28 P3` (raíz doble + seno; el único "puro" de 2026)

*Hallar la solución general de $y''-4y'+4y=25\operatorname{sen}(x)$.*

**Paso 1 — homogénea.** $r^2-4r+4=(r-2)^2=0$: $r=2$ doble.

$$
y_H=(C_1+C_2\,x)\,e^{2x}
$$

**Paso 2 — particular.** $h=25\operatorname{sen}x$ ⇒ candidato $y_p=A\cos x+B\operatorname{sen}x$ (los dos). Las raíces son $2$, no $\pm i$: no hay resonancia.

$$
y_p'=-A\operatorname{sen}x+B\cos x,\qquad y_p''=-A\cos x-B\operatorname{sen}x
$$

Reemplazo y agrupo cosenos y senos:

$$
\underbrace{(-A-4B+4A)}_{3A-4B}\cos x+\underbrace{(-B+4A+4B)}_{4A+3B}\operatorname{sen}x=25\operatorname{sen}x
$$

$$
\begin{cases}3A-4B=0\\4A+3B=25\end{cases}\ \Rightarrow\ A=\tfrac43B,\quad \tfrac{16}{3}B+3B=25,\quad B=3,\quad A=4
$$

**Paso 3 — solución general.**

$$
\boxed{\;y=(C_1+C_2\,x)\,e^{2x}+4\cos x+3\operatorname{sen}x\;}\qquad\text{(SG)}
$$

Piden la solución general: se termina acá, con las dos constantes sin fijar. **Verificación:** con $y_p=4\cos x+3\operatorname{sen}x$: $y_p''-4y_p'+4y_p=(-4\cos x-3\operatorname{sen}x)-4(-4\operatorname{sen}x+3\cos x)+4(4\cos x+3\operatorname{sen}x)=25\operatorname{sen}x$ ✓.

### Tu turno 9

<details>
<summary>🔴 <strong>9.A (2025-07-15 P2)</strong> — Hallar la ecuación cartesiana de la curva solución de y'' − y = 4eˣ que pasa por el origen de coordenadas con pendiente igual a 2.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — homogénea.** $r^2-1=0$: $r=\pm1$. $y_H=C_1e^{x}+C_2e^{-x}$.

**Paso 2 — particular, con resonancia.** $h=4e^{x}$ y $e^{x}$ ya está en $y_H$ ($r=1$ raíz simple) ⇒ $y_p=A\,x\,e^{x}$, $y_p''=A(2+x)e^{x}$.

$$
A(2+x)e^{x}-Axe^{x}=2A\,e^{x}=4e^{x}\ \Rightarrow\ A=2
$$

**Paso 3 — SG.** $y=C_1e^{x}+C_2e^{-x}+2xe^{x}$.

**Paso 4 — condiciones.** "Pasa por el origen con pendiente 2": $y(0)=0$, $y'(0)=2$. $y'=C_1e^{x}-C_2e^{-x}+2(1+x)e^{x}$.

$$
\begin{cases}C_1+C_2=0\\C_1-C_2+2=2\end{cases}\ \Rightarrow\ C_1=C_2=0
$$

$$
\boxed{\;y=2x\,e^{x}\;}
$$

**Verificación:** $y''=2(2+x)e^{x}$; $y''-y=4e^{x}$ ✓; $y(0)=0$ ✓; $y'(0)=2$ ✓.

</details>

</details>

<details>
<summary>🔴 <strong>9.B (2025-07-29 P2)</strong> — Si y = f(x) es la solución particular de y'' + 4y = 8 que tiene recta tangente de ecuación y = 6x + 2 en el punto (0, y₀), determinar los valores máximo y mínimo de f en el intervalo [0, π].</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — homogénea.** $r^2+4=0$: $r=\pm2i$ ($\alpha=0$, $\beta=2$). $y_H=C_1\cos2x+C_2\operatorname{sen}2x$.

**Paso 2 — particular.** $h=8$ es constante y $r=0$ no es raíz ⇒ $y_p=A$: $0+4A=8$, $A=2$.

**Paso 3 — SG.** $y=C_1\cos2x+C_2\operatorname{sen}2x+2$.

**Paso 4 — condiciones.** Recta tangente $y=6x+2$ en $x=0$ ⇒ $y(0)=2$, $y'(0)=6$. $y'=-2C_1\operatorname{sen}2x+2C_2\cos2x$.

$$
y(0)=C_1+2=2\Rightarrow C_1=0,\qquad y'(0)=2C_2=6\Rightarrow C_2=3
$$

$$
f(x)=3\operatorname{sen}(2x)+2\qquad\text{(SP)}
$$

**Paso 5 — extremos en $[0,\pi]$.** $f'(x)=6\cos(2x)=0\ \Rightarrow\ 2x=\dfrac\pi2$ o $\dfrac{3\pi}{2}$, es decir $x=\dfrac\pi4$ y $x=\dfrac{3\pi}{4}$ (los dos adentro del intervalo). Comparo con los bordes:

| $x$ | $0$ | $\dfrac\pi4$ | $\dfrac{3\pi}{4}$ | $\pi$ |
|---|---|---|---|---|
| $f(x)$ | $2$ | $3+2=5$ | $-3+2=-1$ | $2$ |

$$
\boxed{\;\text{máximo }5\text{ en }x=\tfrac\pi4,\qquad\text{mínimo }-1\text{ en }x=\tfrac{3\pi}{4}\;}
$$

Sin cuentas: $\operatorname{sen}(2x)$ recorre todo $[-1,1]$ cuando $x\in[0,\pi]$, así que $f$ va de $-1$ a $5$. Es el panel derecho de la figura de §9. (La resolución de `resueltos/2025-07-29_resuelto.pdf` dejó este ítem sin hacer.)

</details>

</details>

<details>
<summary>🟠 <strong>9.C (2025-12-09 P4)</strong> — Calcular el límite, cuando x → +∞, de y_G, siendo y_G la solución general de y'' + 2y' + y = 2e⁻ˣ.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — homogénea.** $r^2+2r+1=(r+1)^2=0$: $r=-1$ doble. $y_H=(C_1+C_2x)e^{-x}$.

**Paso 2 — particular, resonancia doble.** $h=2e^{-x}$. Ni $Ae^{-x}$ ni $Axe^{-x}$ sirven: los dos están en $y_H$. Propongo $y_p=A\,x^2e^{-x}$:

$$
y_p'=A(2x-x^2)e^{-x},\qquad y_p''=A(2-4x+x^2)e^{-x}
$$

$$
y_p''+2y_p'+y_p=A\,e^{-x}\left[(2-4x+x^2)+(4x-2x^2)+x^2\right]=2A\,e^{-x}=2e^{-x}\ \Rightarrow\ A=1
$$

**Paso 3 — SG.**

$$
y_G=(C_1+C_2\,x)\,e^{-x}+x^2e^{-x}=\frac{C_1+C_2\,x+x^2}{e^{x}}
$$

**Paso 4 — el límite.** Es un polinomio sobre una exponencial: la exponencial gana (L'Hôpital dos veces: $\dfrac{x^2}{e^x}\to\dfrac{2x}{e^x}\to\dfrac{2}{e^x}\to0$).

$$
\boxed{\;\lim_{x\to+\infty}y_G=0\ \text{ para cualquier valor de }C_1\text{ y }C_2\;}
$$

Por eso el enunciado puede pedir el límite de la solución **general**: no depende de las constantes.

</details>

</details>

## 10. La EDO escondida: el formato de 2026

**La idea.** El enunciado es de otro tema (circulación, conservativo, plano tangente, aproximación lineal) pero le falta un dato, y ese dato es la solución de una ecuación diferencial. Son dos ejercicios cortos encadenados. Si la EDO sale mal, todo lo que sigue está mal, aunque el otro tema lo sepas perfecto.

**Cómo se reconoce:**

| El enunciado dice… | La EDO que esconde | Después |
|---|---|---|
| "…y el gráfico de $y=\varphi(x)$, **solución de** [una EDO con condiciones]" como borde de una región | la que te dan, ya escrita | dibujás la región con $\varphi$ y aplicás Green (guía `02`) |
| "la curva del **haz ortogonal** a la familia … que pasa por…" como borde | trayectoria ortogonal (§5.2) | ídem |
| "hallar $g$ para que $f$ sea **conservativo**" / "el trabajo por toda curva cerrada sea nulo" | $P'_y=Q'_x$, que es una ecuación en $g$ | las constantes salen del dato $f(x_0,y_0)=(\dots)$ |
| "…para que la circulación por la frontera de $D$ sea $k\cdot$área$(D)$" | $Q'_x-P'_y\equiv k$ | ídem |
| "hallar $g$ para que $\nabla F\equiv(0,1)$" | $F'_x=0$ | ídem |
| "hallar $g$ para que $f$ sea **solenoidal**" / "flujo $=k\cdot$volumen" | $\operatorname{div}f=0$ / $\operatorname{div}f\equiv k$ | mismo esquema (está en el machete §2.5; en los 26 finales no llegó a caer con EDO) |
| "siendo $\varphi$ (o $y_p$) la solución de…" adentro de una curva, una superficie o una función | la que te dan | reemplazás $\varphi$ y seguís con el otro tema |

**Receta.**

1. **Aislá la EDO.** Escribila aparte, con sus condiciones. Si es de "hallar $g$", planteá primero la condición del otro tema (por ejemplo $P'_y=Q'_x$) derivando con cuidado: la derivada de $g'(x)$ respecto de $x$ es $g''(x)$, y por eso casi siempre queda de **2º orden**.
2. **Traducí los datos a condiciones iniciales.** "$f(0,1)=(13,4)$" quiere decir $P(0,1)=13$ y $Q(0,1)=4$: reemplazás $x=0$, $y=1$ en cada componente y te quedan $g(0)$ y $g'(0)$.
3. **Resolvé completa** (SG → condiciones → SP) con §4, §5 o §7–§9.
4. **Verificá la EDO** antes de seguir. Es medio minuto y protege todo el ejercicio.
5. **Seguí con el otro tema**, enunciando las hipótesis del teorema que uses e indicando la orientación.

**Errores que cuestan el ítem.** Resolver bien la EDO y no decir qué teorema se usa después ni con qué orientación. En "hallar $g$", olvidar que $g$ depende solo de $x$: $\dfrac{\partial}{\partial y}\big[y\,g(x)\big]=g(x)$ y $\dfrac{\partial}{\partial x}\big[g(y)\big]=0$. Tomar mal la región porque no se graficó la curva solución.

**Qué dejar escrito:** la EDO aislada con sus condiciones, su resolución con "(SG)" y "(SP)", un **gráfico** de la región con el sentido de recorrido marcado (lo pide el enunciado: "indique la orientación elegida"), las hipótesis del teorema ("$f\in C^1$, $D$ región compacta con frontera cerrada simple suave a trozos, orientada en sentido positivo ⇒ vale Green") y el resultado recuadrado.

![Izquierda: región del 2026-09-29 P4, triángulo bajo y = x hasta x = 3. Derecha: región del 2026-12-01 P4, la elipse x² + 2y² = 3 del haz ortogonal a y² = Cx⁴](../img/03-fig5-green-con-edo.png)

### Ejemplo guiado 10 — `2026-09-29 P4` (el que rendiste: Green + EDO de 2º orden)

*Calcular la circulación de $f(x,y)=\left(y^2+\operatorname{sen}(x^2),\ 2xy+x+e^{y^2}\right)$ a lo largo de la frontera de $D$ recorrida en sentido antihorario, siendo $D$ la región acotada del primer cuadrante delimitada por el eje $x$, la recta $x=3$ y el gráfico de $y=\varphi(x)$, solución de $y''+y'-2y=-2x+1$ con $\varphi(0)=0$, $\varphi'(0)=1$.*

**Paso 1 — homogénea.** $r^2+r-2=(r-1)(r+2)=0$: $r_1=1$, $r_2=-2$. $y_H=C_1e^{x}+C_2e^{-2x}$.

**Paso 2 — particular.** $h=-2x+1$, polinomio de grado 1, y $r=0$ no es raíz ⇒ $y_p=ax+b$, $y_p'=a$, $y_p''=0$:

$$
0+a-2(ax+b)=-2x+1\ \Rightarrow\ -2a=-2,\quad a-2b=1\ \Rightarrow\ a=1,\quad b=0
$$

**Paso 3 — SG y condiciones.** $y=C_1e^{x}+C_2e^{-2x}+x$, $y'=C_1e^{x}-2C_2e^{-2x}+1$.

$$
\begin{cases}\varphi(0)=C_1+C_2=0\\\varphi'(0)=C_1-2C_2+1=1\end{cases}\ \Rightarrow\ C_1=C_2=0\ \Rightarrow\ \boxed{\;\varphi(x)=x\;}
$$

**Verificación de la EDO:** $\varphi''+\varphi'-2\varphi=0+1-2x$ ✓; $\varphi(0)=0$ ✓; $\varphi'(0)=1$ ✓.

**Paso 4 — la región.** Eje $x$, recta $x=3$ y recta $y=x$: $D$ es el **triángulo** de vértices $(0,0)$, $(3,0)$ y $(3,3)$ (panel izquierdo de la figura).

$$
\text{área}(D)=\frac{3\cdot3}{2}=\frac92
$$

**Paso 5 — Green** (detalle en la guía `02`). $f\in C^1(\mathbb R^2)$; $D$ es una región compacta cuya frontera es una curva cerrada simple, suave a trozos, recorrida en sentido antihorario (positivo). Vale el teorema de Green:

$$
Q'_x-P'_y=(2y+1)-2y=1\qquad\Longrightarrow\qquad\oint_{\partial D^+}f\cdot d\vec s=\iint_D 1\,dA=\text{área}(D)
$$

$$
\boxed{\;\oint_{\partial D^+}f\cdot d\vec s=\frac92\;}
$$

Los términos $\operatorname{sen}(x^2)$ y $e^{y^2}$ no tienen primitiva elemental: están puestos para que no se pueda integrar directo y haya que usar Green, donde desaparecen al derivar. (Verificado además integrando numéricamente por los tres lados: $4{,}5$.)

### Ejemplo guiado 11 — `2026-12-01 P4` (la última mesa: Green + trayectoria ortogonal)

*Calcular la circulación de $f(x,y)=(3y,\ 5x+g(y))$, con $g\in C^1$, a lo largo de la frontera del recinto $D$ encerrado por la curva del haz ortogonal a la familia $y^2=Cx^4$ que pasa por $(1,1)$. Indicar la orientación elegida.*

**Paso 1 — ecuación diferencial de la familia.** $y$ es función de $x$. Derivo $y^2=Cx^4$: $2y\,y'=4Cx^3$. De la familia, $C=\dfrac{y^2}{x^4}$:

$$
2y\,y'=4\,\frac{y^2}{x^4}\,x^3=\frac{4y^2}{x}\ \Rightarrow\ y'=\frac{2y}{x}
$$

**Paso 2 — haz ortogonal.**

$$
y'_\perp=-\frac{1}{y'}=-\frac{x}{2y}
$$

**Paso 3 — resuelvo (separable).**

$$
2y\,dy=-x\,dx\ \Rightarrow\ y^2=-\frac{x^2}{2}+K\ \Rightarrow\ x^2+2y^2=K\qquad\text{(SG: elipses)}
$$

**Paso 4 — la que pasa por $(1,1)$.** $1+2=3$:

$$
\boxed{\;x^2+2y^2=3\;}\quad\Longleftrightarrow\quad\frac{x^2}{3}+\frac{y^2}{3/2}=1,\qquad a=\sqrt3,\quad b=\sqrt{\tfrac32}
$$

**Verificación:** en $(1,1)$ la curva de la familia ($C=1$, $y=x^2$) tiene pendiente $2$ y la elipse $-\tfrac12$: producto $-1$ ✓.

**Paso 5 — Green** (detalle en la guía `02`). $g\in C^1$ ⇒ $f\in C^1(\mathbb R^2)$. $D$ es la región encerrada por la elipse, que es una curva cerrada simple y suave. **Elijo recorrerla en sentido antihorario** (positivo), como en el panel derecho de la figura.

$$
Q'_x-P'_y=\frac{\partial}{\partial x}\big[5x+g(y)\big]-\frac{\partial}{\partial y}\big[3y\big]=5-3=2
$$

El término $g(y)$ no depende de $x$ y desaparece al derivar. El área de una elipse es $\pi ab$:

$$
\oint_{\partial D^+}f\cdot d\vec s=\iint_D2\,dA=2\,\pi\,\sqrt3\,\sqrt{\tfrac32}=2\pi\cdot\frac{3}{\sqrt2}
$$

$$
\boxed{\;\oint_{\partial D^+}f\cdot d\vec s=3\sqrt2\,\pi\approx13{,}33\quad\text{(sentido antihorario; en sentido horario, }-3\sqrt2\,\pi\text{)}\;}
$$

### Ejemplo guiado 12 — `2026-07-14 P4` (hallar $g$ para que el campo sea conservativo)

*Hallar $g$ tal que $f(x,y)=\left(y^2+4y\,g(x),\ 2xy-4x^2+g'(x)\right)$ sea conservativo y $f(0,1)=(13,4)$.*

**Paso 1 — la condición.** Con $g\in C^2$ el campo es $C^1$ en todo $\mathbb R^2$, que es simplemente conexo: ahí, conservativo equivale a $P'_y=Q'_x$.

$$
P'_y=2y+4g(x),\qquad Q'_x=2y-8x+g''(x)
$$

$$
2y+4g=2y-8x+g''\quad\Longrightarrow\quad g''-4g=8x
$$

**Paso 2 — los datos.** $P(0,1)=1+4g(0)=13\Rightarrow g(0)=3$. $Q(0,1)=0-0+g'(0)=4\Rightarrow g'(0)=4$.

**Paso 3 — la EDO.** Homogénea: $r^2-4=0$, $r=\pm2$, $g_H=C_1e^{2x}+C_2e^{-2x}$. Particular: $h=8x$, sin resonancia, $g_p=ax+b$: $0-4(ax+b)=8x\Rightarrow a=-2$, $b=0$.

$$
g=C_1e^{2x}+C_2e^{-2x}-2x\qquad\text{(SG)}
$$

**Paso 4 — constantes.** $g'=2C_1e^{2x}-2C_2e^{-2x}-2$.

$$
\begin{cases}g(0)=C_1+C_2=3\\g'(0)=2C_1-2C_2-2=4\end{cases}\ \Rightarrow\ \begin{cases}C_1+C_2=3\\C_1-C_2=3\end{cases}\ \Rightarrow\ C_1=3,\quad C_2=0
$$

$$
\boxed{\;g(x)=3e^{2x}-2x\;}
$$

**Verificación:** $g''=12e^{2x}$; $g''-4g=12e^{2x}-12e^{2x}+8x=8x$ ✓. Con esa $g$: $P=y^2+12ye^{2x}-8xy$, $Q=2xy-4x^2+6e^{2x}-2$, $P'_y=2y+12e^{2x}-8x=Q'_x$ ✓, $f(0,1)=(1+12,\ 6-2)=(13,4)$ ✓.

**Yapa (por si piden el potencial; método en la guía `02`):** $\varphi(x,y)=xy^2+6ye^{2x}-4x^2y-2y+C$.

La ecuación que queda es de **2º orden** (así está etiquetado en el `INDICE.md`). Pasa siempre que en el campo aparece $g'(x)$.

### Tu turno 10

![Izquierda: región del 2024-05-10 P1, entre la recta y = 2x + 1 y la parábola y = x² + 1. Derecha: proyección del 2024-12-10 P4, entre y = 3x e y = 4 − x²](../img/03-fig6-regiones-con-edo.png)

<details>
<summary>🔴 <strong>10.A (2024-05-10 P1)</strong> — Calcular la circulación de F(x,y) = (x + 2y, g(y) − x), con g ∈ C¹, a lo largo de la curva frontera del recinto limitado por y = 2x + 1 y la curva solución de 2xy dx − y dy = 0 cuya recta tangente en el punto (1, y₀) es y = 2x. En un gráfico, indicar el sentido considerado.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — la EDO.** Saco factor común: $y\,(2x\,dx-dy)=0$. O $y\equiv0$, o

$$
dy=2x\,dx\ \Rightarrow\ y=x^2+C\qquad\text{(SG)}
$$

**Paso 2 — la condición.** La recta tangente en $x=1$ es $y=2x$: pasa por $(1,2)$, así que $y_0=2$ y la curva pasa por $(1,2)$: $2=1+C$, $C=1$. (La pendiente es $y'(1)=2$ para cualquier $C$, coincide con la de la recta ✓. La solución $y\equiv0$ se descarta: tiene pendiente $0$.)

$$
y=x^2+1\qquad\text{(SP)}
$$

**Paso 3 — la región.** Intersecciones de $y=2x+1$ con $y=x^2+1$: $x^2=2x$, $x=0$ y $x=2$. Entre $0$ y $2$ la recta va por arriba (panel izquierdo de la figura).

$$
\text{área}(D)=\int_0^2\big[(2x+1)-(x^2+1)\big]\,dx=\int_0^2(2x-x^2)\,dx=4-\frac83=\frac43
$$

**Paso 4 — Green** (guía `02`). $g\in C^1$ ⇒ $F\in C^1(\mathbb R^2)$; frontera cerrada simple suave a trozos; elijo sentido **antihorario**.

$$
Q'_x-P'_y=\frac{\partial}{\partial x}\big[g(y)-x\big]-\frac{\partial}{\partial y}\big[x+2y\big]=-1-2=-3
$$

$$
\boxed{\;\oint_{C_F^+}F\cdot d\vec r=-3\cdot\frac43=-4\quad\text{(sentido antihorario)}\;}
$$

Coincide con la resolución de `resueltos/2024-05-10_resuelto.pdf`. Es el antepasado directo de los P4 de 2026-09-29 y 2026-12-01.

</details>

</details>

<details>
<summary>🔴 <strong>10.B (2024-12-17 P1)</strong> — Sea f(x,y) = (3 − g(x)·y, g'(x) − 2 sen x). Hallar g ∈ C²(R) para que el trabajo de f a lo largo de toda curva simple cerrada suave sea nulo, sabiendo que f(0,1) = (3,0).</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — la condición.** Trabajo nulo por toda curva cerrada ⇔ $f$ conservativo. Con $g\in C^2$, $f\in C^1(\mathbb R^2)$ y $\mathbb R^2$ es simplemente conexo: equivale a $P'_y=Q'_x$.

$$
P'_y=-g(x),\qquad Q'_x=g''(x)-2\cos x\quad\Longrightarrow\quad g''+g=2\cos x
$$

**Paso 2 — los datos.** $P(0,1)=3-g(0)=3\Rightarrow g(0)=0$. $Q(0,1)=g'(0)-0=0\Rightarrow g'(0)=0$.

**Paso 3 — homogénea.** $r^2+1=0$, $r=\pm i$: $g_H=C_1\cos x+C_2\operatorname{sen}x$.

**Paso 4 — particular, con resonancia.** $h=2\cos x$ y $\cos x$ **ya está en $g_H$** ⇒ propongo $g_p=x\,(A\cos x+B\operatorname{sen}x)$.

$$
g_p'=(A\cos x+B\operatorname{sen}x)+x\,(-A\operatorname{sen}x+B\cos x)
$$

$$
g_p''=2\,(-A\operatorname{sen}x+B\cos x)+x\,(-A\cos x-B\operatorname{sen}x)
$$

Al sumar $g_p''+g_p$ los términos con $x$ adelante se cancelan:

$$
g_p''+g_p=-2A\operatorname{sen}x+2B\cos x=2\cos x\ \Rightarrow\ A=0,\quad B=1\ \Rightarrow\ g_p=x\operatorname{sen}x
$$

**Paso 5 — SG y constantes.** $g=C_1\cos x+C_2\operatorname{sen}x+x\operatorname{sen}x$; $g'=-C_1\operatorname{sen}x+C_2\cos x+\operatorname{sen}x+x\cos x$. $g(0)=C_1=0$; $g'(0)=C_2=0$.

$$
\boxed{\;g(x)=x\operatorname{sen}x\;}
$$

**Verificación:** $P=3-xy\operatorname{sen}x$, $Q=(\operatorname{sen}x+x\cos x)-2\operatorname{sen}x=x\cos x-\operatorname{sen}x$. $P'_y=-x\operatorname{sen}x$; $Q'_x=\cos x-x\operatorname{sen}x-\cos x=-x\operatorname{sen}x$ ✓. $f(0,1)=(3,0)$ ✓.

</details>

</details>

<details>
<summary>🟠 <strong>10.C (2026-02-24 P2)</strong> — Sea f(x,y) = (y·h'(x), h'(x) + 2h(x)) con f(0,1) = (2,2). Determinar h(x), usando el teorema de Green, para que la circulación en sentido positivo por la frontera de D sea 4·área(D).</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — la condición.** Por Green, $\oint_{\partial D^+}f\cdot d\vec s=\iint_D(Q'_x-P'_y)\,dA$. Para que dé $4\cdot$área$(D)$ para toda $D$ hace falta $Q'_x-P'_y\equiv4$:

$$
Q'_x=h''+2h',\qquad P'_y=h'\quad\Longrightarrow\quad h''+2h'-h'=4\quad\Longrightarrow\quad h''+h'=4
$$

**Paso 2 — los datos.** $P(0,1)=1\cdot h'(0)=2\Rightarrow h'(0)=2$. $Q(0,1)=h'(0)+2h(0)=2\Rightarrow 2+2h(0)=2\Rightarrow h(0)=0$.

**Paso 3 — homogénea.** $r^2+r=0$: $r=0$ y $r=-1$. $h_H=C_1+C_2e^{-x}$.

**Paso 4 — particular, con resonancia escondida.** El lado derecho es la constante $4$ y **$r=0$ es raíz** (las constantes ya están en $h_H$) ⇒ el candidato $A$ se multiplica por $x$: $h_p=Ax$, $h_p'=A$, $h_p''=0$.

$$
0+A=4\ \Rightarrow\ A=4\ \Rightarrow\ h_p=4x
$$

**Paso 5 — SG y constantes.** $h=C_1+C_2e^{-x}+4x$, $h'=-C_2e^{-x}+4$. $h'(0)=-C_2+4=2\Rightarrow C_2=2$. $h(0)=C_1+C_2=0\Rightarrow C_1=-2$.

$$
\boxed{\;h(x)=4x-2+2e^{-x}\;}
$$

**Verificación:** $h'=4-2e^{-x}$, $h''=2e^{-x}$; $h''+h'=4$ ✓; $h(0)=0$ ✓; $h'(0)=2$ ✓. Con esa $h$: $f(0,1)=(h'(0),\ h'(0)+2h(0))=(2,2)$ ✓ y $Q'_x-P'_y=4$ ✓.

</details>

</details>

<details>
<summary>🟠 <strong>10.D (2025-02-25 P3)</strong> — Hallar g(x) para que ∇F ≡ (0,1) en todo R², siendo F(x,y) = g'(x) − g(x) + x² + y, con g'(0) = −2 y g(0) = 0.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — la condición.** $\nabla F=(F'_x,F'_y)=\big(g''(x)-g'(x)+2x,\ 1\big)$. La segunda componente ya es $1$. Para la primera:

$$
g''-g'+2x=0\quad\Longrightarrow\quad g''-g'=-2x
$$

**Paso 2 — homogénea.** $r^2-r=0$: $r=0$ y $r=1$. $g_H=C_1+C_2e^{x}$.

**Paso 3 — particular, con resonancia escondida.** $h=-2x$ es un polinomio y **$r=0$ es raíz** (las constantes ya están en $g_H$) ⇒ el candidato $ax+b$ se multiplica por $x$: $g_p=ax^2+bx$, $g_p'=2ax+b$, $g_p''=2a$.

$$
2a-(2ax+b)=-2x\ \Rightarrow\ -2a=-2,\quad 2a-b=0\ \Rightarrow\ a=1,\quad b=2
$$

**Paso 4 — SG y constantes.** $g=C_1+C_2e^{x}+x^2+2x$, $g'=C_2e^{x}+2x+2$. $g'(0)=C_2+2=-2\Rightarrow C_2=-4$. $g(0)=C_1+C_2=0\Rightarrow C_1=4$.

$$
\boxed{\;g(x)=4-4e^{x}+x^2+2x\;}
$$

**Verificación:** $g'=-4e^{x}+2x+2$, $g''=-4e^{x}+2$; $g''-g'=-2x$ ✓; $g(0)=0$ ✓; $g'(0)=-2$ ✓.

</details>

</details>

<details>
<summary>🟠 <strong>10.E (2026-02-10 P1)</strong> — Sea y_p la solución de y' = 2x con y(1) = 4. Si F: R² → R de clase C¹ tiene ∇F(1,0) = (1, −1), siendo F(1,0) = 0,5, y G(x,y) = y_p − 4F(x,y), calcular mediante una aproximación lineal conveniente G(1,01; 0,02).</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Nota de enunciado:** en el `INDICE.md` el punto figura como $(1{,}01;\ 2{,}02)$; en la hoja del examen que acompaña la resolución de `resueltos/2026-02-10_resuelto-sylvina.pdf` es $(1{,}01;\ 0{,}02)$, que es lo coherente con los datos en $(1,0)$.

**Paso 1 — la EDO.** $y'=2x\Rightarrow y=x^2+C$ (SG). $y(1)=4\Rightarrow4=1+C$, $C=3$.

$$
y_p(x)=x^2+3\qquad\text{(SP)}
$$

**Paso 2 — armar $G$** (aproximación lineal: guía `04`). $G(x,y)=x^2+3-4F(x,y)$.

$$
G(1,0)=1+3-4\cdot0{,}5=2,\qquad G'_x=2x-4F'_x,\qquad G'_y=-4F'_y
$$

$$
G'_x(1,0)=2-4\cdot1=-2,\qquad G'_y(1,0)=-4\cdot(-1)=4
$$

**Paso 3 — aproximación lineal en $(1,0)$.**

$$
G(x,y)\approx2-2\,(x-1)+4\,(y-0)
$$

$$
G(1{,}01;\ 0{,}02)\approx2-2\cdot0{,}01+4\cdot0{,}02=2-0{,}02+0{,}08
$$

$$
\boxed{\;G(1{,}01;\ 0{,}02)\approx2{,}06\;}
$$

Coincide con la resolución ($\tfrac{103}{50}$).

</details>

</details>

<details>
<summary>🟠 <strong>10.F (2024-12-03 P4)</strong> — Dadas las familias y = k·x⁴ y φ(x) + b·y² = C, hallar b para que sean ortogonales, siendo φ la solución de y'' − y' = 2 − 2x que pasa por el origen con y'(0) = 0.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — la EDO.** $r^2-r=0$: $r=0$, $r=1$. $y_H=C_1+C_2e^{x}$.

Particular: $h=2-2x$ es un polinomio de grado 1 y **$r=0$ es raíz** ⇒ resonancia: $y_p=x(ax+b)=ax^2+bx$ (acá $a$, $b$ son los coeficientes del candidato, no el $b$ del enunciado). $y_p'=2ax+b$, $y_p''=2a$:

$$
2a-2ax-b=2-2x\ \Rightarrow\ a=1,\quad 2-b=2\ \Rightarrow\ b=0\ \Rightarrow\ y_p=x^2
$$

SG: $y=C_1+C_2e^{x}+x^2$, $y'=C_2e^{x}+2x$. $y'(0)=C_2=0$; $y(0)=C_1+C_2=0\Rightarrow C_1=0$.

$$
\varphi(x)=x^2
$$

**Verificación:** $\varphi''-\varphi'=2-2x$ ✓.

**Paso 2 — ortogonalidad** (igual que el ejemplo guiado 4). La segunda familia es $x^2+b\,y^2=C$.

$$
y=kx^4\Rightarrow y'_1=4kx^3=\frac{4y}{x},\qquad 2x+2b\,y\,y'=0\Rightarrow y'_2=-\frac{x}{b\,y}
$$

$$
y'_1\cdot y'_2=-\frac4b=-1\ \Rightarrow\ \boxed{\;b=4\;}
$$

Es el mismo ejercicio que `2026-03-03 P3` (ahí $y=kx^3$ y sale $a=3$), con una EDO de 2º orden adelante.

</details>

</details>

<details>
<summary>⚪ <strong>10.G (2025-02-18 P1)</strong> — Obtener el plano normal α₀ a la curva C en (1,0,1), sabiendo que C queda definida por la intersección de z = φ(x) − y con z = x + y, siendo φ(x) la solución de y'' = 6x con y(0) = y'(0) = 0.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — la EDO.** No hay $y$ ni $y'$: integro dos veces. $y'=3x^2+C_1$; $y'(0)=0\Rightarrow C_1=0$. $y=x^3+C_2$; $y(0)=0\Rightarrow C_2=0$.

$$
\varphi(x)=x^3
$$

**Paso 2 — la curva** (curvas en el espacio: guía `04`). $C:\ z=x^3-y\ \cap\ z=x+y$. El punto $(1,0,1)$ pertenece a las dos: $1-0=1$ ✓, $1+0=1$ ✓.

Con $G_1=x^3-y-z$ y $G_2=x+y-z$: $\nabla G_1=(3x^2,-1,-1)$, $\nabla G_2=(1,1,-1)$. En $(1,0,1)$: $(3,-1,-1)$ y $(1,1,-1)$. Vector tangente:

$$
(3,-1,-1)\times(1,1,-1)=\big((-1)(-1)-(-1)(1),\ (-1)(1)-(3)(-1),\ (3)(1)-(-1)(1)\big)=(2,2,4)
$$

**Paso 3 — plano normal.** Pasa por $(1,0,1)$ con normal $(2,2,4)$:

$$
2(x-1)+2y+4(z-1)=0\quad\Longleftrightarrow\quad\boxed{\;x+y+2z=3\;}
$$

Coincide con la resolución de `resueltos/2025-02-18_resuelto.pdf` ($2x+2y+4z=6$). Chequeo por otro camino: igualando, $y=\tfrac{x^3-x}{2}$, $z=\tfrac{x^3+x}{2}$; derivando en $x=1$ da $(1,1,2)$ ✓.

</details>

</details>

<details>
<summary>⚪ <strong>10.H (2025-02-25 P2)</strong> — Sea φ(x) la trayectoria ortogonal a la familia K·x = e^(−2y) que pasa por (0,0). Hallar la recta tangente y el plano normal en (−1, 0, −1) a la curva C: y + z + x·φ(x) = −2 ∩ z − 4y = −1.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — ecuación diferencial de la familia.** $y$ es función de $x$. Derivo $Kx=e^{-2y}$: $K=-2y'e^{-2y}$. De la familia, $K=\dfrac{e^{-2y}}{x}$:

$$
\frac{e^{-2y}}{x}=-2y'\,e^{-2y}\ \Rightarrow\ y'=-\frac{1}{2x}
$$

**Paso 2 — ortogonal.** $y'_\perp=-\dfrac{1}{y'}=2x\ \Rightarrow\ y=x^2+C$ (SG). Por $(0,0)$: $C=0$.

$$
\varphi(x)=x^2
$$

**Paso 3 — la curva** (guía `04`). $C:\ y+z+x^3=-2\ \cap\ z-4y=-1$. El punto $(-1,0,-1)$: $0-1-1=-2$ ✓; $-1-0=-1$ ✓.

$\nabla G_1=(3x^2,1,1)=(3,1,1)$ en el punto; $\nabla G_2=(0,-4,1)$. Vector tangente:

$$
(3,1,1)\times(0,-4,1)=\big(1\cdot1-1\cdot(-4),\ 1\cdot0-3\cdot1,\ 3\cdot(-4)-1\cdot0\big)=(5,-3,-12)
$$

$$
\boxed{\;\text{recta tangente: }(x,y,z)=(-1,0,-1)+t\,(5,-3,-12)\qquad\text{plano normal: }5x-3y-12z=7\;}
$$

**Verificación:** $5(-1)-0-12(-1)=7$ ✓. Por otro camino: $z=4y-1\Rightarrow y=-\tfrac{1+x^3}{5}$; derivando en $x=-1$: $\left(1,-\tfrac35,-\tfrac{12}{5}\right)\parallel(5,-3,-12)$ ✓.

</details>

</details>

<details>
<summary>⚪ <strong>10.I (2024-12-10 P4)</strong> — Plantear (sin calcular) el área de la porción de la superficie z = y³ con 4 − x² ≥ y, y ≥ y_p, en el primer octante, hallando antes y_p, solución de y'' − y = −3x con y(0) = 0, y'(0) = 3.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — la EDO.** $r^2-1=0$, $r=\pm1$: $y_H=C_1e^{x}+C_2e^{-x}$. Particular: $y_p=ax+b$, $0-(ax+b)=-3x\Rightarrow a=3$, $b=0$.

SG: $y=C_1e^{x}+C_2e^{-x}+3x$, $y'=C_1e^{x}-C_2e^{-x}+3$. $y(0)=C_1+C_2=0$; $y'(0)=C_1-C_2+3=3\Rightarrow C_1=C_2$. Entonces $C_1=C_2=0$.

$$
y_p(x)=3x
$$

**Paso 2 — la proyección sobre el plano $xy$.** $3x\leq y\leq4-x^2$, con $x\geq0$. Se cortan en $3x=4-x^2\Rightarrow x^2+3x-4=0\Rightarrow x=1$ (la otra raíz, $-4$, no está en el primer cuadrante). Panel derecho de la figura. En el primer octante $z=y^3\geq0$ se cumple sola porque $y\geq0$.

**Paso 3 — el área** (área de superficie: guía `06`). Para $z=y^3$: $z'_x=0$, $z'_y=3y^2$, $dS=\sqrt{1+9y^4}\,dA$.

$$
\boxed{\;A=\int_0^1\int_{3x}^{4-x^2}\sqrt{1+9y^4}\;dy\,dx\;}
$$

Solo se plantea (esa raíz no tiene primitiva elemental).

</details>

</details>

## Resumen en una página

**Vocabulario.** Orden = derivada más alta. SG = familia con tantas constantes como el orden. SP = la SG con las constantes fijadas por las condiciones. SS = solución que no sale de la SG. Verificar = derivar, reemplazar, identidad.

**Primer orden.**

| Tipo | Forma | Método |
|---|---|---|
| separable | $y'=A(x)B(y)$ | $\int\dfrac{dy}{B(y)}=\int A(x)\,dx+C$ |
| lineal | $y'+P(x)\,y=Q(x)$ | $\mu=e^{\int P\,dx}$, $\ y=\dfrac1\mu\left(\int\mu\,Q\,dx+C\right)$ |
| homogénea | $y'=F(y/x)$ | $y=ux$, $y'=u+xu'$ |
| $M\,dx+N\,dy=0$ | — | dividir por $dx$, despejar $y'$ y clasificar |

**Familias de curvas.** Ecuación diferencial de la familia = derivar y **eliminar la constante**. Trayectorias ortogonales: $y'=f(x,y)$ de la familia → $y'=-\dfrac{1}{f(x,y)}$ → resolver. Dos familias son ortogonales ⇔ producto de pendientes $=-1$. $y=kx^n\perp x^2+ny^2=C$; $xy=k\perp x^2-y^2=C$.

**Líneas de campo** de $F=(P,Q)$: $\dfrac{dy}{dx}=\dfrac QP$. Si $F=\nabla\varphi$, son ortogonales a las equipotenciales $\varphi=c$.

**Segundo orden** $y''+ay'+by=h(x)$: $y=y_H+y_p$.

| Raíces de $r^2+ar+b=0$ | $y_H$ |
|---|---|
| $r_1\neq r_2$ reales | $C_1e^{r_1x}+C_2e^{r_2x}$ |
| $r$ doble | $(C_1+C_2x)e^{rx}$ |
| $\alpha\pm\beta i$ | $e^{\alpha x}(C_1\cos\beta x+C_2\operatorname{sen}\beta x)$ |

| $h(x)$ | Candidato | Si ya está en $y_H$ (resonancia) |
|---|---|---|
| polinomio grado $n$ | polinomio completo grado $n$ | $\times x$ (pasa cuando $r=0$ es raíz) |
| $ke^{mx}$ | $Ae^{mx}$ | $\times x$; si $m$ es raíz doble, $\times x^2$ |
| $\cos\omega x$, $\operatorname{sen}\omega x$ | $A\cos\omega x+B\operatorname{sen}\omega x$ | $\times x$ (pasa cuando $r=\pm\omega i$) |

**Condiciones:** sobre $y_H+y_p$ completa. "Recta tangente $y=mx+c$ en $(0,y_0)$" ⇒ $y(0)=c$, $y'(0)=m$.

**EDO escondida:** conservativo ⇒ $P'_y=Q'_x$; circulación $=k\cdot$área ⇒ $Q'_x-P'_y\equiv k$; solenoidal ⇒ $\operatorname{div}f=0$. "$f(0,1)=(13,4)$" ⇒ $g(0)$ y $g'(0)$. Resolver → **verificar** → seguir con el otro tema → hipótesis + orientación.

**Resultados para autocorregirte:** $3e^{2x}+x$ (2024-10-09) · $3xe^{x}$ (2025-05-20) · $2xe^{x}$ (2025-07-15) · $3\operatorname{sen}2x+2$, máx $5$, mín $-1$ (2025-07-29) · límite $0$ (2025-12-09) · $(C_1+C_2x)e^{2x}+4\cos x+3\operatorname{sen}x$ (2026-07-28) · $y=x^2$ (2024-07-23) · $x^2-y^2=16$ (2025-02-11) · $a=3$, $b=4$ (2026-03-03, 2024-12-03) · $\varphi=x$, circulación $\tfrac92$ (2026-09-29) · $x^2+2y^2=3$, circulación $3\sqrt2\,\pi$ (2026-12-01) · $g=3e^{2x}-2x$ (2026-07-14) · $g=x\operatorname{sen}x$ (2024-12-17).

## Errores típicos

1. **No chequear la resonancia antes de derivar.** Si el candidato ya está en $y_H$, da $0$ al reemplazar. Siete de las 14 EDO de 2º orden de los finales la tienen.
2. **Resonancia escondida con $r=0$:** si falta el término en $y$, una constante o un polinomio "resuenan" y el candidato se multiplica por $x$ (2024-12-03 P4, 2025-02-25 P3, 2026-02-24 P2).
3. **Candidato incompleto:** $ax$ en vez de $ax+b$; solo seno cuando hacen falta seno y coseno.
4. **Aplicar las condiciones a $y_H$ sola.** Van sobre $y_H+y_p$, y la derivada también incluye $y_p'$.
5. **Leer "recta tangente $y=7x+3$" como un solo dato.** Son dos: $y(0)=3$ e $y'(0)=7$.
6. **Trayectorias ortogonales: invertir la pendiente antes de eliminar la constante**, u olvidar el signo menos.
7. **Lineal sin normalizar:** calcular $\mu$ sin haber dejado $y'$ con coeficiente 1; o equivocar el signo de $P$.
8. **Perder la constante** al integrar, o ponerla en el lugar equivocado ($y=x^2+\tfrac{C}{x^2}$, no $y=x^2+C$).
9. **Líneas de campo: escribir $P/Q$.** Es $y'=Q/P$.
10. **V/F sin cuenta.** "Falso" solo, sin el reemplazo que lo muestra, vale cero.
11. **En los combinados: no verificar la EDO** y arrastrar el error a Green; o resolver todo bien y no escribir las hipótesis ni la orientación.
12. **En "hallar $g$": derivar mal.** $g$ depende solo de $x$; al derivar $g'(x)$ respecto de $x$ aparece $g''$.
13. **Confundir los dos "$y_p$":** en los enunciados es la solución particular (la SP); en el método de §8 es la particular de coeficientes indeterminados, que todavía no cumple las condiciones.

## Checkpoint (60 minutos, con reloj)

Mini-examen con formato de final, **armado**: los cuatro ítems son **variantes** de ítems reales (se indica de cuál), con los números cambiados. Sin apuntes ni calculadora. Como en el final: está aprobado con **T1 + dos de los tres P** correctamente resueltos y justificados. Leé los cuatro enunciados, elegí y recién después abrí las resoluciones.

<details>
<summary>🔴 <strong>T1</strong> — a) Definir solución general, solución particular y solución singular de una ecuación diferencial ordinaria de primer orden. b) V/F: la ecuación diferencial de la familia de curvas y = k·x² + 1 es x·y' − 2y = 2. (Variante de 2026-12-01 T2a.)</summary>

<details>
<summary><strong>Resolución y criterio</strong></summary>

**a)** Una **solución** de una EDO es una función que, reemplazada junto con sus derivadas en la ecuación, la convierte en una identidad. La **solución general** de una EDO de primer orden es la familia de soluciones que depende de **una** constante arbitraria (tantas como el orden). Una **solución particular** es la que se obtiene de la general asignándole un valor a la constante, por ejemplo con la condición $y(x_0)=y_0$. Una **solución singular** es una solución que no se obtiene de la general para ningún valor de la constante.

**b) Paso 1.** $y=kx^2+1\Rightarrow y'=2kx$.

**Paso 2.** De la familia, $k=\dfrac{y-1}{x^2}$:

$$
y'=2\,\frac{y-1}{x^2}\,x=\frac{2(y-1)}{x}\ \Rightarrow\ x\,y'=2y-2\ \Rightarrow\ x\,y'-2y=-2
$$

**Respuesta: Falso.** La ecuación diferencial de la familia es $x\,y'-2y=-2$, no $=2$. (Chequeo directo: $x\cdot2kx-2(kx^2+1)=-2$.)

*Criterio:* a) cuenta si las tres definiciones distinguen bien "depende de una constante" / "se fija la constante" / "no sale de la general". b) cuenta solo con la derivada, la eliminación de $k$ y la comparación escritas. Para dar por bueno el T hacen falta los dos incisos.

</details>

</details>

<details>
<summary>🔴 <strong>P1</strong> — Calcular la circulación de f(x,y) = (y² + cos(x³), 2xy + 3x + ln(1 + y²)) a lo largo de la frontera de D recorrida en sentido antihorario, siendo D la región acotada del primer cuadrante delimitada por el eje x, la recta x = 2 y el gráfico de y = φ(x), solución de y'' + y = x² + 2 con φ(0) = 0, φ'(0) = 0. (Variante de 2026-09-29 P4.)</summary>

<details>
<summary><strong>Resolución y criterio</strong></summary>

**Paso 1 — homogénea.** $r^2+1=0$, $r=\pm i$: $y_H=C_1\cos x+C_2\operatorname{sen}x$.

**Paso 2 — particular.** $h=x^2+2$, polinomio de grado 2, sin resonancia ⇒ candidato **completo** $y_p=ax^2+bx+c$, $y_p''=2a$:

$$
2a+ax^2+bx+c=x^2+2\ \Rightarrow\ a=1,\quad b=0,\quad 2a+c=2\Rightarrow c=0\ \Rightarrow\ y_p=x^2
$$

**Paso 3 — SG y condiciones.** $y=C_1\cos x+C_2\operatorname{sen}x+x^2$, $y'=-C_1\operatorname{sen}x+C_2\cos x+2x$. $\varphi(0)=C_1=0$; $\varphi'(0)=C_2=0$.

$$
\varphi(x)=x^2
$$

**Paso 4 — región.** Entre el eje $x$, la parábola $y=x^2$ y la recta $x=2$: $\text{área}(D)=\displaystyle\int_0^2x^2\,dx=\frac83$.

**Paso 5 — Green.** $f\in C^1(\mathbb R^2)$, frontera cerrada simple suave a trozos, sentido positivo. $Q'_x-P'_y=(2y+3)-2y=3$.

$$
\boxed{\;\oint_{\partial D^+}f\cdot d\vec s=3\cdot\frac83=8\;}
$$

*Criterio:* la EDO resuelta con SG y SP (si $\varphi$ está mal, el ítem no cuenta aunque Green esté bien planteado); región identificada (gráfico); hipótesis de Green y orientación escritas; resultado $8$.

</details>

</details>

<details>
<summary>🔴 <strong>P2</strong> — Hallar la solución de y'' − 2y' − 3y = 8e³ˣ cuya recta tangente en el punto (0, y₀) es y = 5x + 1. (Variante de 2024-10-09 P4 con la resonancia de 2025-05-20 P4.)</summary>

<details>
<summary><strong>Resolución y criterio</strong></summary>

**Paso 1 — homogénea.** $r^2-2r-3=(r-3)(r+1)=0$: $r_1=3$, $r_2=-1$. $y_H=C_1e^{3x}+C_2e^{-x}$.

**Paso 2 — particular, con resonancia.** $h=8e^{3x}$ y $e^{3x}$ ya está en $y_H$ ⇒ $y_p=A\,x\,e^{3x}$.

$$
y_p'=A(1+3x)e^{3x},\qquad y_p''=A(6+9x)e^{3x}
$$

$$
A\,e^{3x}\left[(6+9x)-2(1+3x)-3x\right]=4A\,e^{3x}=8e^{3x}\ \Rightarrow\ A=2
$$

**Paso 3 — SG.** $y=C_1e^{3x}+C_2e^{-x}+2xe^{3x}$.

**Paso 4 — condiciones.** Recta tangente $y=5x+1$ ⇒ $y(0)=1$, $y'(0)=5$. $y'=3C_1e^{3x}-C_2e^{-x}+2(1+3x)e^{3x}$.

$$
\begin{cases}C_1+C_2=1\\3C_1-C_2+2=5\end{cases}\ \Rightarrow\ 4C_1=4,\quad C_1=1,\quad C_2=0
$$

$$
\boxed{\;y=e^{3x}+2x\,e^{3x}=(1+2x)\,e^{3x}\;}
$$

*Criterio:* característica y $y_H$; candidato con la $x$ de la resonancia justificada; $A=2$; las **dos** condiciones leídas de la recta tangente y aplicadas a la solución completa; resultado final.

</details>

</details>

<details>
<summary>🔴 <strong>P3</strong> — Dadas las familias y² = k·x³ y 2x² + a·y² = C: a) hallar a para que sean ortogonales; b) con ese valor de a, hallar la curva de la segunda familia que pasa por (1,2). (Variante de 2026-03-03 P3 y 2025-02-11 P3.)</summary>

<details>
<summary><strong>Resolución y criterio</strong></summary>

**a) Paso 1.** $y$ es función de $x$. De $y^2=kx^3$: $2y\,y'=3kx^2$, y con $k=\dfrac{y^2}{x^3}$:

$$
2y\,y'=\frac{3y^2}{x}\ \Rightarrow\ y'_1=\frac{3y}{2x}
$$

**Paso 2.** De $2x^2+a\,y^2=C$: $4x+2a\,y\,y'=0\Rightarrow y'_2=-\dfrac{2x}{a\,y}$.

**Paso 3.**

$$
y'_1\cdot y'_2=\frac{3y}{2x}\cdot\left(-\frac{2x}{a\,y}\right)=-\frac3a=-1\ \Rightarrow\ \boxed{\;a=3\;}
$$

**b)** $2x^2+3y^2=C$ por $(1,2)$: $2+12=14$.

$$
\boxed{\;2x^2+3y^2=14\;}
$$

*Criterio:* las dos pendientes **sin constante**, el producto igualado a $-1$, $a=3$ y la curva por el punto.

</details>

</details>

---

*Guía generada el 2026-12-07. Fuentes: `examenes/INDICE.md` (26 finales; los 31 ítems con `#EDO`, `#EDOPrimerOrden`, `#EDOSegundoOrden`, `#TrayectoriasOrtogonales`, `#LineasCampo`), resoluciones de `examenes/resueltos/` (2024-03-05, 2024-05-10, 2024-07-23 respuestas oficiales, 2024-07-30, 2025-02-11, 2025-02-18, 2026-02-10, 2026-05-19), `repaso/machete.md` §2.5, §3 y §9, `repaso/practica-edo1.md`, `repaso/patrones-por-mesa.md`, apuntes `segundo-parcial/apuntes/md/17`–`19` y `primer-parcial/repaso/machete.md` §4 y §11. Resultados verificados con sympy (script en el scratchpad de la sesión); figuras: `apuntes/img/03-figuras.py`. Las explicaciones en criollo, las verificaciones, las tablas de síntesis y el Checkpoint son agregado propio.*
