# Los teóricos del final desde cero: enunciar, definir, demostrar y V/F

> Fuentes: `examenes/INDICE.md` (los 26 finales, 2024-03-05 → 2026-12-01: todos los ítems `T1`/`T2`), resoluciones de `examenes/resueltos/` (respuestas oficiales de cátedra del 2024-07-23; resoluciones de 2024-03-05, 2024-05-10 —incluido un examen **corregido** con nota—, 2024-07-23, 2024-07-30, 2024-10-09, 2025-02-11, 2025-02-18, 2025-07-29, 2026-02-10 y 2026-05-19), `repaso/machete.md` (§8 y §9), `repaso/flashcards.md`, `repaso/patrones-por-mesa.md`, simulacros `2026-09-28-simulacro-02.md` y `-03.md`, `../segundo-parcial/apuntes/md/` (06, 09, 10, 11, 12, 15, 16) y `../primer-parcial/repaso/machete.md` §10. Todas las cuentas verificadas con sympy. Generado 2026-12-07.
>
> **Cómo usarla:** esta guía es transversal: no enseña un tema de cálculo sino **cómo se gana el teórico obligatorio**. Cada sección tiene un **texto modelo** (lo que se copia en la hoja, con todas las hipótesis), el porqué de cada hipótesis, una **versión mínima** por si te quedás en blanco, los errores que lo invalidan y **todos los incisos (b) reales** que acompañaron a ese teórico. Los textos modelo se estudian **escribiéndolos a mano con la guía cerrada**, no leyéndolos. Los "Tu turno" van en papel; la corrección está plegada (el enunciado va en texto plano en el título, porque ahí no se renderizan fórmulas).
>
> **Qué sale de la cátedra y qué es mío:** los enunciados de los ítems, la notación ($f'(X_0,\check u)$, $Q'_x-P'_y$, $\check n$, "regular a trozos", "campo de gradientes") y los veredictos contrastables salen del índice y de las resoluciones. Los **enunciados de teoremas, definiciones y demostraciones** son matemática estándar escrita con las hipótesis que usan los enunciados de final y las resoluciones (agregado propio, declarado: en el repo no hay un teórico oficial de la cátedra). También son míos los "por qué cada hipótesis", las versiones mínimas, los gráficos y el Checkpoint (armado con un ítem real por teórico más variantes declaradas).

---

> **🧭 Ruta corta (si solo hay 90 minutos para los teóricos)**
>
> - **Leé:** §0 (qué te toman) y §1 (cómo se arma un T) — 10 min.
> - **Escribí de memoria, con la guía cerrada** (40 min): la definición de derivada direccional y su relación con el gradiente (§2.1–§2.2), la definición de diferenciable (§3.1), las condiciones del teorema de la función implícita (§4.1), y los enunciados de Green (§5.1), Gauss (§6.1) y Stokes (§7.1). Son 6 textos de 4 a 6 renglones.
> - **Hacé estos 6 incisos (b)** (40 min): 🔴 `2026-09-29 T1b` (ejemplo guiado de §2) · 🔴 `2026-12-01 T1b` (ejemplo guiado de §4) · 🔴 `2026-07-28 T1b` (ejemplo guiado de §3) · 🔴 `2026-05-19 T1b` (ejemplo guiado de §5) · 🔴 los dos V/F de `2026-09-29 T2` y los dos de `2026-12-01 T2` (§14).
> - **Salteá:** §11, §12 y §13 (extremos, punto regular, regla de la cadena): leé solo el recuadro "versión mínima" de cada una.
> - **Leyenda de los "Tu turno":** 🔴 cayó en 2026 o es del menú mínimo · 🟠 cayó en 2025 o completa una familia · ⚪ reserva.
>
> **Con 2–3 h por día** (ruta completa, 4 sesiones): **día 1** §1–§4 (teoría del 1er parcial: es lo que cayó en las tres últimas mesas) · **día 2** §5–§7 (Green, Gauss, Stokes: los tres enunciados juntos, se parecen) · **día 3** §8–§10 (conservativos, gradiente ⊥ nivel, cambio de variables) · **día 4** §14 completo (los 29 V/F) + una pasada de lectura por §11–§13 + el Checkpoint con reloj.

## 0. Qué te toman

**La regla:** para aprobar hace falta **un teórico (T1 o T2) correctamente resuelto**, además de dos prácticos. No es opcional y no se compensa con un tercer práctico. Cada T tiene casi siempre dos incisos.

### 0.1 Los tres formatos de un T

Sobre los 52 teóricos de los 26 finales:

| Formato | Cuántos | Qué exige |
|---|---|---|
| **(a) enunciar / definir / demostrar + (b) aplicación** (un cálculo corto que usa lo del inciso a) | 36 de 52 | tener el texto del (a) **de memoria** y saber hacer la cuenta del (b) |
| **Dos V/F** (a y b independientes) | 13 de 52 | nada de memoria: **calcular y justificar** |
| **(a) enunciar o demostrar + (b) un V/F** | 3 de 52 (los tres en 2026) | las dos cosas |

Dos datos que ordenan todo:

1. **En los 26 finales hay al menos un T con teoría en el inciso (a)**. Nunca fueron los dos T de V/F.
2. En **13 de 26** finales el otro T fue un par de V/F, y en **las dos últimas mesas** (`2026-09-29` y `2026-12-01`) fue exactamente así: `T1` = teoría del 1er parcial + cálculo, `T2` = dos V/F.

O sea: hay **dos caminos** para asegurar el teórico. Uno es tener escrito de memoria el menú de §0.4. El otro es ser sólido en V/F (§14), que no pide memoria. Conviene llegar con los dos.

### 0.2 Qué se pide enunciar, definir o demostrar (los 39 incisos (a) de los 26 finales)

| Teórico | Veces | Fechas (inciso) | Última vez | Sección |
|---|---|---|---|---|
| **Extremos:** definir máximo/mínimo local, absoluto, punto silla; criterio del Hessiano | 5 | 2024-07-23 T2a (silla) · 2024-07-30 T1a (máx. local y mín. global) · 2024-12-17 T1a (mín. absoluto) · 2025-02-25 T2a (máx. relativo) · 2025-05-20 T1a (Hessiano) | 2025-05-20 | §11 |
| **Independencia de la trayectoria** / $\int_C\nabla\varphi\cdot ds=\varphi(Q)-\varphi(P)$ — **demostrar** | 4 | 2024-03-05 T2a · 2024-12-10 T2a (+ definir campo de gradiente) · 2025-09-25 T1a · 2025-12-02 T1a | 2025-12-02 | §8 |
| **Teorema de Green:** enunciar · deducir la fórmula del área · dar dos campos que calculen área | 4 | 2024-12-03 T2a · 2026-02-10 T2a · 2026-03-03 T1a · 2026-05-19 T1a | 2026-05-19 | §5 |
| **Teorema de Gauss** (divergencia): enunciar · ¿aplicable directo? · ejemplo | 3 | 2025-02-18 T1a · 2026-02-10 T1a · 2026-02-24 T2a | 2026-02-24 | §6 |
| **Teorema de Stokes** (rotor): enunciar | 3 | 2025-02-25 T1a · 2026-07-14 T1a · 2026-07-28 T2a | 2026-07-28 | §7 |
| **Derivada direccional:** definir · relación con el gradiente · demostrar $f'(X_0,\check u)=\nabla f(X_0)\cdot\check u$ | 3 | 2025-07-29 T2a · 2026-07-28 T1a (demostración) · **2026-09-29 T1a** | **2026-09-29** | §2 |
| **Diferenciabilidad y continuidad:** definir · "diferenciable ⇒ derivable" | 3 | 2025-12-02 T2a (continuo) · 2025-12-16 T2a (diferenciable) · 2026-02-24 T1a (V/F con demostración) | 2026-02-24 | §3 |
| **Cambio de variables** en integrales dobles: enunciar · polares y su jacobiano | 3 | 2024-12-17 T2a · 2025-09-25 T2a · 2026-03-03 T2a (polares) | 2026-03-03 | §10 |
| **Punto regular** de curva y de superficie; superficie parametrizada: definir | 3 | 2024-05-10 T2 · 2024-10-09 T1a · 2025-02-11 T1a | 2025-02-11 | §12 |
| **Función potencial:** definir | 2 | 2025-07-15 T2a · 2025-12-09 T2a | 2025-12-09 | §8 |
| **Gradiente ⊥ conjunto de nivel:** cuándo vale · demostrar | 2 | 2025-02-18 T2a · 2025-12-09 T1a (demostración) | 2025-12-09 | §9 |
| **Teorema de la función implícita:** condiciones suficientes | 1 | **2026-12-01 T1a** | **2026-12-01** | §4 |
| **Condición necesaria de campo conservativo:** enunciar y demostrar | 1 | 2024-05-10 T1 | 2024-05-10 | §8 |
| **Líneas de campo** y equipotenciales: definir y relacionar | 1 | 2024-07-30 T2a | 2024-07-30 | §8 |
| **Regla de la cadena** en forma matricial: enunciar | 1 | 2024-12-03 T1a | 2024-12-03 | §13 |

> ⚠ **Diferencia con el `INDICE.md`:** su tabla "Qué se pide demostrar / enunciar" da 5 para Green, 5 para Stokes, 4 para Gauss, 5 para conservativo, 4 para cambio de variables, 4 para derivada direccional y 4 para punto regular, pero en cada fila lista una fecha menos. El recuento de arriba sale de recorrer una por una las líneas `T1`/`T2` de los 26 finales (suman 39 incisos de teoría).

**En todo el dataset hay solo 4 demostraciones** (independencia de la trayectoria ×4, condición necesaria ×1, $f'=\nabla f\cdot\check u$ ×1 más un V/F, gradiente ⊥ nivel ×1) y 2 deducciones (área por Green ×3, jacobiano de polares ×1). Cada una ocupa entre 5 y 8 renglones. **Todo lo demás es enunciar o definir.**

### 0.3 La tendencia: qué cambió en 2026 y qué cayó en las dos últimas mesas

| Final | T1 | T2 |
|---|---|---|
| 2026-02-10 | **Gauss** (enunciar + ¿directo?) + flujo por una esfera | **Green** (dos campos para área) + V/F de circulación |
| 2026-02-24 | V/F ×2 (diferenciable ⇒ derivable; EDO) | **Gauss** (enunciar + ejemplo) + inventar un campo |
| 2026-03-03 | **Green** + fórmula del área + circulación | polares + jacobiano + plantear una integral |
| 2026-05-19 | **Green** + circulación por una semicircunferencia | V/F ×2 |
| 2026-07-14 | **Stokes** + circulación con $Df$ dada | V/F ×2 |
| 2026-07-28 | demostrar $f'(X_0,\check u)=\nabla f\cdot\check u$ + V/F de diferenciabilidad | **Stokes** + V/F de circulación |
| **2026-09-29** | **definir derivada direccional** + relación con el gradiente + calcularla por definición | V/F ×2 (plano tangente; campo conservativo) |
| **2026-12-01** | **condiciones suficientes del teorema de la función implícita** + verificarlas + derivada direccional máxima | V/F ×2 (EDO de una familia; signo de un flujo) |

Lectura:

- **Hasta julio de 2026, uno de los dos T pedía enunciar Green, Gauss o Stokes (6 de 6).** En las dos últimas mesas **no**: el inciso (a) fue teoría del **primer parcial** (derivada direccional, función implícita) y el otro T, dos V/F.
- **Derivada direccional y gradiente aparecen en tres mesas seguidas**: `2026-07-28 T1a` (demostración), `2026-09-29 T1a` (definición + relación) y `2026-12-01 T1b` (derivada direccional máxima de una implícita).
- La cátedra **casi nunca repite el mismo inciso (a) en dos fechas seguidas** (la única excepción es Green en `2026-03-03` y `2026-05-19`). Lo que hace más tiempo que no cae como inciso (a): independencia de la trayectoria (2025-12-02), continuidad (2025-12-02), diferenciabilidad (2025-12-16), Gauss (2026-02-24), cambio de variables (2026-03-03).
- El `2026-12-16` es la tercera fecha de la mesa de diciembre. En diciembre de 2025 las tres fechas trajeron: independencia + continuidad · gradiente ⊥ nivel + función potencial · V/F + diferenciabilidad. En diciembre de 2024: regla de la cadena + Green · V/F + independencia · mínimo absoluto + cambio de variables. **No se puede adivinar cuál toca; sí se puede cubrir el menú.**

### 0.4 El menú mínimo, en orden de estudio

| Orden | Texto para tener escrito de memoria | Renglones | Por qué va acá | Sección |
|---|---|---|---|---|
| 1 | Derivada direccional: definición + $f'(X_0,\check u)=\nabla f(X_0)\cdot\check u$ con su demostración | 4 + 6 | 3 mesas seguidas; la demostración sirve también para "diferenciable ⇒ derivable" | §2 |
| 2 | Diferenciable y continuo en un punto + receta de la función partida | 3 + 2 | el inciso (b) más reciclado del dataset (5 veces) | §3 |
| 3 | Teorema de la función implícita: 3 condiciones + fórmulas | 5 | cayó en la última mesa; las fórmulas se usan en 15 ítems | §4 |
| 4 | Green + fórmula del área | 4 + 3 | 4 veces, 3 en 2026 | §5 |
| 5 | Gauss + "no se aplica directo a una superficie abierta" | 4 | 3 veces, 2 en 2026 | §6 |
| 6 | Stokes | 4 | 3 veces, 2 en 2026 | §7 |
| 7 | Independencia de la trayectoria (demostración) + definición de función potencial | 7 + 2 | la demostración más tomada (4) y hace un año que no cae | §8 |
| 8 | Cambio de variables + jacobiano de polares | 4 + 2 | 3 veces | §10 |

Con esos **8 textos** (unos 50 renglones en total) quedan cubiertos 26 de los 39 incisos (a) del dataset, y **en los 14 finales desde julio de 2025 siempre hubo un T cuyo inciso (a) estaba en esta lista**. Sumando los V/F (§14), en 24 de los 26 finales había al menos un T al alcance; los dos que faltan (`2024-05-10`, `2024-07-30`) se cubren con la reserva: condición necesaria y líneas de campo (§8), gradiente ⊥ nivel (§9), extremos (§11), punto regular (§12), regla de la cadena (§13).

## 1. Cómo se arma y cómo se corrige un teórico

### 1.1 La idea en criollo

Un T no es un desarrollo: es **un texto corto y exacto** más **una cuenta corta**. El (a) pide el texto; el (b) te hace usarlo. Lo que distingue un (a) aprobado de uno desaprobado no es la prolijidad sino que estén **las hipótesis**: sobre qué objetos vale el teorema y con qué condiciones.

La consigna de todos los finales dice: *"Todas las respuestas deben ser justificadas adecuadamente para ser tenidas en cuenta."* En un teórico eso significa:

- **Enunciar** = hipótesis + tesis. Sin hipótesis no es un enunciado.
- **Definir** = decir sobre qué objeto se define (dominio, punto, versor) y la condición exacta (un límite, una desigualdad con "para todo…" o "existe…").
- **Demostrar** = hipótesis, tesis, pasos numerados con el nombre de lo que se usa en cada uno (regla de la cadena, Barrow, Schwarz), y cierre.
- **V/F** = veredicto + demostración o cálculo si es verdadero, contraejemplo o cálculo que lo contradice si es falso (§14).

### 1.2 Las tres plantillas

**Plantilla para enunciar un teorema** (Green, Gauss, Stokes, cambio de variables, función implícita, regla de la cadena). Siempre tres casilleros y después la fórmula:

1. **El conjunto** (región, superficie, curva): qué clase de conjunto es y cómo es su frontera o borde.
2. **El campo o la función:** de qué clase ($C^1$, continua, diferenciable) y **dónde** (en un abierto que contiene al conjunto).
3. **La orientación** (si hay): antihoraria, saliente, mano derecha.
4. **"Entonces…"** + la fórmula, y aclarar la notación que aparece ($\operatorname{div}$, $\operatorname{rot}$, $Q'_x-P'_y$).

**Plantilla para definir:** "Sea $f:D\subseteq\mathbb R^2\to\mathbb R$ y $X_0$ un punto interior de $D$. Se dice que … si …" y la condición.

**Plantilla para demostrar:** "Hipótesis: … Tesis: … Demostración: **Paso 1** … **Paso 2** … ∎".

### 1.3 Cómo corrige la cátedra: lo que muestra un examen corregido

En `resueltos/2024-05-10_resuelto-b.pdf` hay un final **corregido** (nota 9, con una calificación por ítem). Sirve para calibrar:

- **T1** ("enuncie y demuestre la condición necesaria para que un campo sea conservativo; proponga un ejemplo y calcule la circulación por la curva cerrada"): el alumno escribió, en 10 renglones, que el rotor debe ser nulo y el campo admitir potencial $C^2$, dio $\varphi=x^2+y^2$, $f=\nabla\varphi=(2x,2y)$, justificó $\varphi''_{xy}=\varphi''_{yx}$ "por el teorema de Schwarz" y concluyó circulación $0$ por Green. Calificación: **B**.
- **T2** ("defina superficie parametrizada y punto regular; analice si $(1,1,2)$ es punto regular"): la definición fue coloquial y floja ("aquel punto donde se puede trazar un plano tangente… puedo trazar un vector normal distinto de $\bar 0$"), pero el inciso (b) estaba completo ($F'_u\times F'_v=(-4,-4,2)\ne\bar0$). Calificación: **B−**.

Conclusión práctica: **la idea correcta + la hipótesis clave + el inciso (b) bien hecho alcanzan**. Por eso cada sección trae una "versión mínima". No dejes un T en blanco porque no te acordás la redacción exacta.

### 1.4 Receta para el día del examen

1. **Minuto 0:** leé T1 y T2 enteros. Elegí el T en el que **el inciso (b) te sale seguro**; el (a) se puede escribir en versión mínima, un (b) mal hecho no se arregla.
2. **Escribí primero el (a)**, con la plantilla. 5 a 8 minutos.
3. **Hacé el (b)** citando lo que enunciaste ("por el teorema de Green, como $f\in C^1$ y…"). 10 a 12 minutos.
4. **Tope: 20 minutos por T.** Si a los 20 no cerró, pasá a los prácticos y volvé al final.
5. Si los dos T te resultan accesibles, hacé los dos: con uno bien alcanza, y el segundo es el seguro.

### 1.5 Errores que cuestan el ítem (valen para todos)

- Escribir la fórmula sin hipótesis ("$\oint f\cdot ds=\iint(Q'_x-P'_y)$" y nada más).
- Olvidar la **orientación** en Green, Gauss y Stokes.
- Decir "$f$ continua" donde hace falta $C^1$ (Green, Gauss, Stokes y la condición necesaria necesitan derivadas parciales continuas).
- En un V/F, poner "Verdadero" o "Falso" sin cuenta ni contraejemplo: vale 0.
- En el (b), usar una fórmula que solo vale con una hipótesis que no se cumple (el clásico: calcular una derivada direccional como $\nabla f\cdot\check u$ en una función que no es diferenciable; ver §2).

---

## 2. Derivada direccional y su relación con el gradiente (3 veces; las tres últimas mesas la rozan)

**La idea en criollo.** Parado en $X_0$, elegís una dirección $\check u$ (un versor: una flecha de largo 1) y caminás un pasito $h$. La derivada direccional es cuánto cambia $f$ por unidad de distancia caminada en esa dirección: un cociente incremental de una variable, igual que en Análisis I, pero a lo largo de la recta $X_0+h\check u$. Si $f$ es diferenciable no hace falta el límite: todas las derivadas direccionales salen del gradiente.

### 2.1 Texto modelo: la definición (`2025-07-29 T2a`, `2026-09-29 T1a`)

> Sea $f:D\subseteq\mathbb R^2\to\mathbb R$ un campo escalar, $X_0=(x_0,y_0)$ un punto interior de $D$ y $\check u=(a,b)$ un versor ($\lVert\check u\rVert=1$). Se llama **derivada direccional de $f$ en $X_0$ según $\check u$** al límite
>
> $$
> f'(X_0,\check u)=\frac{\partial f}{\partial\check u}(X_0)=\lim_{h\to0}\frac{f(X_0+h\,\check u)-f(X_0)}{h}=\lim_{h\to0}\frac{f(x_0+ha,\;y_0+hb)-f(x_0,y_0)}{h}
> $$
>
> siempre que ese límite exista y sea finito. Con $\check u=(1,0)$ y $\check u=(0,1)$ se obtienen las derivadas parciales $f'_x(X_0)$ y $f'_y(X_0)$.

Para $f:\mathbb R^n\to\mathbb R$ es la misma frase con $X_0,\check u\in\mathbb R^n$.

### 2.2 Texto modelo: la relación con el gradiente (`2026-09-29 T1a`)

> Si $f$ es **diferenciable** en $X_0$, entonces existe la derivada direccional en $X_0$ según **todo** versor $\check u$ y vale
>
> $$
> f'(X_0,\check u)=\nabla f(X_0)\cdot\check u=f'_x(X_0)\,a+f'_y(X_0)\,b .
> $$
>
> Consecuencia: $f'(X_0,\check u)=\lVert\nabla f(X_0)\rVert\cos\theta$, con $\theta$ el ángulo entre $\nabla f(X_0)$ y $\check u$. Entonces la derivada direccional es **máxima** y vale $\lVert\nabla f(X_0)\rVert$ en la dirección y sentido del gradiente, es **mínima** ($-\lVert\nabla f(X_0)\rVert$) en el sentido opuesto y es **nula** en las direcciones perpendiculares al gradiente.

![Gradiente perpendicular a la curva de nivel; la derivada direccional es la proyección del gradiente sobre la dirección](../img/07-fig2-gradiente-nivel.png)

### 2.3 Texto modelo: la demostración (`2026-07-28 T1a`)

> **Hipótesis:** $f:\mathbb R^2\to\mathbb R$ diferenciable en $X_0$; $\check u$ versor. **Tesis:** $f'(X_0,\check u)=\nabla f(X_0)\cdot\check u$.
>
> **Paso 1 (definición de diferenciable).** Existe $\nabla f(X_0)$ y, para $H$ en un entorno de $\bar 0$,
>
> $$
> f(X_0+H)=f(X_0)+\nabla f(X_0)\cdot H+\lVert H\rVert\,\varepsilon(H),\qquad\text{con }\lim_{H\to\bar0}\varepsilon(H)=0 .
> $$
>
> **Paso 2 (elijo $H=h\,\check u$).** Como $\lVert h\,\check u\rVert=\lvert h\rvert$:
>
> $$
> f(X_0+h\,\check u)-f(X_0)=h\,\nabla f(X_0)\cdot\check u+\lvert h\rvert\,\varepsilon(h\,\check u).
> $$
>
> **Paso 3 (divido por $h\neq0$).**
>
> $$
> \frac{f(X_0+h\,\check u)-f(X_0)}{h}=\nabla f(X_0)\cdot\check u+\frac{\lvert h\rvert}{h}\,\varepsilon(h\,\check u).
> $$
>
> **Paso 4 (límite).** $\dfrac{\lvert h\rvert}{h}=\pm1$ está acotado y $\varepsilon(h\,\check u)\to0$ cuando $h\to0$, así que el último término tiende a $0$ (acotado por infinitésimo). Queda
>
> $$
> f'(X_0,\check u)=\lim_{h\to0}\frac{f(X_0+h\,\check u)-f(X_0)}{h}=\nabla f(X_0)\cdot\check u.\qquad\blacksquare
> $$

Si en tu cursada "diferenciable" se definió con el cociente (la forma de §3.1), el Paso 1 es esa misma definición despejada: $\varepsilon(H)$ es el cociente, que tiende a $0$.

### 2.4 Por qué cada hipótesis

- **Versor:** con un vector de norma distinta de 1 el cociente mide el cambio por "paso de largo $\lVert\bar v\rVert$", no por unidad de distancia. Si te dan una dirección que no es versor ("hacia el punto $(3,5)$"), **normalizá** y decilo.
- **Punto interior:** hace falta poder moverse un poquito en la dirección $\check u$ y en la opuesta ($h\to0$ por los dos lados).
- **Diferenciable** (para la fórmula con el gradiente): que existan las derivadas parciales **no alcanza**. El `2026-09-29 T1b` es exactamente ese caso: existen $f'_x$ y $f'_y$ pero $\nabla f\cdot\check v$ da un número equivocado.

### 2.5 Versión mínima (si te quedás en blanco)

"$f'(X_0,\check u)=\lim_{h\to0}\dfrac{f(X_0+h\check u)-f(X_0)}{h}$, con $\check u$ versor, si el límite existe. Si $f$ es diferenciable en $X_0$, $f'(X_0,\check u)=\nabla f(X_0)\cdot\check u$; es máxima en la dirección del gradiente y vale $\lVert\nabla f(X_0)\rVert$."

### 2.6 Errores que lo invalidan

- No decir que $\check u$ es versor, o no escribir "si el límite existe".
- Escribir el límite con $h\to0^+$ solamente (eso es una derivada lateral).
- Definir con el gradiente ("$f'(X_0,\check u)=\nabla f\cdot\check u$"): eso es un **teorema** que necesita diferenciabilidad, no la definición.
- En la demostración, cancelar $\lvert h\rvert/h$ como si fuera 1.
- **En el inciso (b):** usar $\nabla f\cdot\check u$ en una función partida sin haber probado que es diferenciable. En el origen de una función partida la derivada direccional **se calcula por definición**.

> ⚠ **Diferencia con `flashcards.md`:** la carta 25 declaraba esta demostración como "hueco del material" y la carta 26, las definiciones de diferenciable, continuo, extremos y punto silla: están completas acá (§2.3, §3.1, §11.1). La carta 21 dice que si el vector dado no es unitario se usa $\nabla f\cdot\bar v$ sin normalizar: en los finales el enunciado pide derivada **direccional** según un versor ($\check u$, $\check v$) o "en la dirección hacia…", así que lo seguro es normalizar y aclararlo.

### Ejemplo guiado: `2026-09-29 T1b` (lo que tomaron en la mesa que rendiste)

**Enunciado.** $f(x,y)=\dfrac{x^3}{x^2+y^2}$ si $(x,y)\ne(0,0)$, $f(0,0)=0$; $x_0=(0,0)$, $\check v=\left(\tfrac12,\tfrac{\sqrt3}{2}\right)$. Calcular $\dfrac{\partial f}{\partial\check v}(x_0)$.

**Paso 1 — es función partida en el punto de corte: va por definición.** Verifico que $\check v$ es versor: $\tfrac14+\tfrac34=1$ ✓.

**Paso 2 — armo el cociente.** $x_0+h\check v=\left(\tfrac h2,\tfrac{\sqrt3\,h}{2}\right)$, y para $h\ne0$:

$$
f\!\left(\tfrac h2,\tfrac{\sqrt3\,h}{2}\right)=\frac{h^3/8}{\tfrac{h^2}{4}+\tfrac{3h^2}{4}}=\frac{h^3/8}{h^2}=\frac h8 .
$$

**Paso 3 — límite.**

$$
\frac{\partial f}{\partial\check v}(0,0)=\lim_{h\to0}\frac{f\!\left(\tfrac h2,\tfrac{\sqrt3 h}{2}\right)-f(0,0)}{h}=\lim_{h\to0}\frac{h/8}{h}=\frac18 .
$$

**Respuesta:** $\dfrac{\partial f}{\partial\check v}(0,0)=\dfrac18$.

**La trampa.** $f'_x(0,0)=\lim\frac{f(h,0)}{h}=\lim\frac{h}{h}=1$ y $f'_y(0,0)=\lim\frac{f(0,h)}{h}=0$, así que $\nabla f(0,0)=(1,0)$ y $\nabla f(0,0)\cdot\check v=\tfrac12\neq\tfrac18$. La fórmula del gradiente da **mal** porque $f$ no es diferenciable en el origen (para un versor $(a,b)$ cualquiera la derivada es $a^3$, que no es lineal en $(a,b)$). Enlaza con el inciso (a): la relación con el gradiente vale *si la función es diferenciable*.

**Qué dejar escrito:** la definición con el límite, que $\check v$ es versor, el cociente simplificado y el valor. Una línea de más que suma: "no uso $\nabla f\cdot\check v$ porque $f$ no es diferenciable en $(0,0)$".

### Tu turno 2

<details>
<summary>🟠 <strong>2.A (2025-07-29 T2b)</strong> — f(x,y) = y/√(x²+y²) si (x,y) ≠ (0,0), f(0,0) = 0. Analizar la existencia de las derivadas direccionales en (0,0). ¿Es f continua en (0,0)?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — por definición**, con $\check u=(a,b)$, $a^2+b^2=1$. Para $h\neq0$:

$$
f(ha,hb)=\frac{hb}{\sqrt{h^2(a^2+b^2)}}=\frac{hb}{\lvert h\rvert}
\qquad\Rightarrow\qquad
\frac{f(ha,hb)-f(0,0)}{h}=\frac{b}{\lvert h\rvert}.
$$

**Paso 2 — el límite.** Si $b\neq0$, $\dfrac{b}{\lvert h\rvert}\to\pm\infty$: **no existe** la derivada direccional. Si $b=0$ (o sea $\check u=(\pm1,0)$), el cociente es $0$ para todo $h$ y el límite es $0$.

**Respuesta:** solo existen las derivadas en las direcciones $\check u=(1,0)$ y $\check u=(-1,0)$, y valen $0$ (en particular $f'_x(0,0)=0$ y no existe $f'_y(0,0)$).

**Paso 3 — continuidad.** Por la recta $y=mx$ con $x\to0^+$: $f(x,mx)=\dfrac{mx}{\lvert x\rvert\sqrt{1+m^2}}\to\dfrac{m}{\sqrt{1+m^2}}$, que depende de $m$ (por $y=0$ da $0$, por $y=x$ da $\tfrac1{\sqrt2}$). No existe $\lim_{(x,y)\to(0,0)}f$, así que $f$ **no es continua** en $(0,0)$.

</details>

</details>

<details>
<summary>🔴 <strong>2.B (2026-02-24 T1a, V/F)</strong> — «Todo campo escalar diferenciable en un punto es derivable en dicho punto.» Demostrar o dar un contraejemplo.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Verdadero.** "Derivable en $X_0$" significa que existe la derivada en $X_0$ según toda dirección.

**Demostración.** Es la de §2.3: si $f$ es diferenciable en $X_0$, entonces $f(X_0+H)=f(X_0)+\nabla f(X_0)\cdot H+\lVert H\rVert\varepsilon(H)$ con $\varepsilon(H)\to0$. Tomando $H=h\check u$ y dividiendo por $h$:

$$
\frac{f(X_0+h\check u)-f(X_0)}{h}=\nabla f(X_0)\cdot\check u+\frac{\lvert h\rvert}{h}\varepsilon(h\check u)\ \xrightarrow[h\to0]{}\ \nabla f(X_0)\cdot\check u .
$$

El límite existe y es finito para todo versor $\check u$: $f$ es derivable en $X_0$. ∎

**Dato que suma:** la recíproca es falsa. $f(x,y)=\dfrac{x^3}{x^2+y^2}$ (con $f(0,0)=0$) es derivable en $(0,0)$ en toda dirección ($f'((0,0),(a,b))=a^3$) y no es diferenciable ahí.

</details>

</details>

`2026-09-29 T1b` y `2025-07-29 T2b` son el mismo formato (definir + calcular por definición en una función partida); el `2024-07-23 P1` lo tomó como práctico. Los ítems que usan $\nabla f\cdot\check u$ dentro de un V/F (`2025-07-15 T1a`) están en §14.

---

## 3. Diferenciabilidad y continuidad en un punto (3 veces como definición; 5 veces como inciso b)

**La idea en criollo.** *Continuo* = cerca de $X_0$ la función vale cerca de $f(X_0)$. *Diferenciable* = cerca de $X_0$ el gráfico se confunde con un plano (el plano tangente): el error de aproximar $f$ por ese plano es mucho más chico que la distancia al punto.

### 3.1 Textos modelo

**Continuidad (`2025-12-02 T2a`).**

> Sea $f:D\subseteq\mathbb R^2\to\mathbb R$ y $(x_0,y_0)\in D$ punto de acumulación de $D$. $f$ es **continuo en $(x_0,y_0)$** si:
> 1. existe $f(x_0,y_0)$;
> 2. existe y es finito $L=\displaystyle\lim_{(x,y)\to(x_0,y_0)}f(x,y)$;
> 3. $L=f(x_0,y_0)$.
>
> En una línea: $\displaystyle\lim_{(x,y)\to(x_0,y_0)}f(x,y)=f(x_0,y_0)$.

**Diferenciabilidad (`2025-12-16 T2a`).**

> Sea $f:A\subseteq\mathbb R^2\to\mathbb R$ y $(x_0,y_0)$ un punto interior de $A$. $f$ es **diferenciable en $(x_0,y_0)$** si existen las derivadas parciales $f'_x(x_0,y_0)$ y $f'_y(x_0,y_0)$ y
>
> $$
> \lim_{(h,k)\to(0,0)}\frac{f(x_0+h,\,y_0+k)-f(x_0,y_0)-f'_x(x_0,y_0)\,h-f'_y(x_0,y_0)\,k}{\sqrt{h^2+k^2}}=0 .
> $$
>
> Equivalentemente: $f(X_0+H)=f(X_0)+\nabla f(X_0)\cdot H+\lVert H\rVert\,\varepsilon(H)$ con $\varepsilon(H)\to0$ cuando $H\to\bar0$. Geométricamente: el gráfico de $f$ admite **plano tangente** (no vertical) en $(x_0,y_0,f(x_0,y_0))$, de ecuación $z=f(x_0,y_0)+f'_x(x_0,y_0)(x-x_0)+f'_y(x_0,y_0)(y-y_0)$.

**Las tres propiedades que se usan en los incisos (b)** (se citan, no se demuestran salvo que lo pidan):

| Propiedad | Para qué sirve al revés |
|---|---|
| diferenciable en $X_0$ ⇒ **continua** en $X_0$ | no continua ⇒ **no** diferenciable |
| diferenciable en $X_0$ ⇒ **derivable en toda dirección**, con $f'(X_0,\check u)=\nabla f(X_0)\cdot\check u$ (§2.3) | falta alguna derivada direccional, o alguna no coincide con $\nabla f\cdot\check u$ ⇒ **no** diferenciable |
| $f\in C^1$ en un entorno de $X_0$ ⇒ diferenciable en $X_0$ (condición **suficiente**) | es lo que se escribe para polinomios, exponenciales, etc.: "es $C^1$, luego diferenciable" |

"Admite plano tangente en el punto" y "es diferenciable en el punto" son, para un gráfico $z=f(x,y)$, la misma pregunta.

### 3.2 Receta: función partida, ¿es diferenciable (admite plano tangente) en el origen?

1. **Derivadas parciales por definición:** $f'_x(0,0)=\lim_{h\to0}\frac{f(h,0)-f(0,0)}{h}$ y lo mismo con $f(0,k)$. Si alguna no existe: **no** es diferenciable, y terminaste.
2. **Atajo:** calculá $f'((0,0),(a,b))$ por definición para un versor genérico. Si no existe para algún versor, o no es igual a $f'_x a+f'_y b$: **no** es diferenciable (segunda fila de la tabla). En los finales esto alcanzó **siempre**.
3. Si el atajo no decide, **el límite de la definición**: reemplazá $(h,k)$ por una recta $k=mh$ (o pasá a polares). Si depende de $m$ o no da $0$: **no**. Para probar que **sí**, acotá en polares.

**Qué dejar escrito:** las dos parciales con su límite, el cociente de la definición (o la derivada direccional que falla) y la frase de cierre: "no es diferenciable en $(0,0)$, por lo tanto su gráfico no admite plano tangente en el origen".

### 3.3 Versión mínima

"$f$ continua en $X_0$: $\lim_{X\to X_0}f(X)=f(X_0)$. $f$ diferenciable en $X_0$: existen $f'_x,f'_y$ en $X_0$ y $\lim_{H\to\bar0}\dfrac{f(X_0+H)-f(X_0)-\nabla f(X_0)\cdot H}{\lVert H\rVert}=0$; equivale a que el gráfico tenga plano tangente."

### 3.4 Errores que lo invalidan

- Definir diferenciable como "existen las derivadas parciales" (falso: `2026-07-28 T1b` las tiene y no es diferenciable).
- Olvidar la raíz $\sqrt{h^2+k^2}$ en el denominador.
- Concluir "es diferenciable" porque el límite por una recta dio $0$: una trayectoria solo sirve para **negar**.
- Confundir la implicación: continua **no** implica diferenciable; derivable en toda dirección **tampoco**.

### Ejemplo guiado: `2026-07-28 T1b` (V/F)

**Enunciado.** V/F: $f(x,y)=\dfrac{2x^2y}{x^2+y^2}$ si $(x,y)\neq(0,0)$, $f(0,0)=0$, es diferenciable en $(0,0)$.

**Paso 1 — parciales.** $f(h,0)=0$ y $f(0,k)=0$, así que $f'_x(0,0)=0$ y $f'_y(0,0)=0$: $\nabla f(0,0)=(0,0)$.

**Paso 2 — atajo.** Para un versor $(a,b)$:

$$
f'\big((0,0),(a,b)\big)=\lim_{h\to0}\frac{f(ha,hb)}{h}=\lim_{h\to0}\frac{2h^3a^2b}{h^2(a^2+b^2)\,h}=2a^2b .
$$

Si fuera diferenciable tendría que dar $\nabla f(0,0)\cdot(a,b)=0$ para todo versor. Con $(a,b)=\left(\tfrac1{\sqrt2},\tfrac1{\sqrt2}\right)$ da $\tfrac1{\sqrt2}\neq0$.

**Paso 3 — lo mismo con la definición** (por si preferís ese camino): con $k=h$,

$$
\frac{f(h,h)-0-0\cdot h-0\cdot h}{\sqrt{h^2+h^2}}=\frac{h}{\sqrt2\,\lvert h\rvert}\ \not\to\ 0 .
$$

**Respuesta: Falso.** $f$ no es diferenciable en $(0,0)$ (aunque es continua ahí, porque $\lvert f\rvert\le2\lvert y\rvert$, y tiene todas las derivadas direccionales).

### Tu turno 3

<details>
<summary>🟠 <strong>3.A (2025-12-16 T2b)</strong> — ¿Admite plano tangente en el origen el gráfico de f(x,y) = xy²/(x²+y²) si (x,y) ≠ (0,0), f(0,0) = 0?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** $f(h,0)=0$, $f(0,k)=0$ ⇒ $f'_x(0,0)=f'_y(0,0)=0$.

**Paso 2.** Para un versor $(a,b)$:

$$
f'\big((0,0),(a,b)\big)=\lim_{h\to0}\frac{h^3ab^2}{h^2\cdot h}=ab^2 ,
$$

que no coincide con $\nabla f(0,0)\cdot(a,b)=0$ (por ejemplo con $a=b=\tfrac1{\sqrt2}$ da $\tfrac{1}{2\sqrt2}$). Por la definición: $\dfrac{f(h,h)}{\sqrt{2h^2}}=\dfrac{h/2}{\sqrt2\lvert h\rvert}\not\to0$.

**Respuesta: no.** $f$ no es diferenciable en $(0,0)$, así que su gráfico no admite plano tangente en el origen. Es el mismo ejercicio que `2026-07-28 T1b` y `2024-03-05 T2b`.

</details>

</details>

<details>
<summary>⚪ <strong>3.B (2024-03-05 T2b)</strong> — Analizar si g(x,y) = x·|y|/√(x²+y²) si (x,y) ≠ (0,0), g(0,0) = 0, admite plano tangente en el origen.</summary>

<details>
<summary><strong>Resolución</strong></summary>

⚠ **Duda de enunciado:** el `INDICE.md` transcribe $g=\dfrac{xy}{\sqrt{x^2+y^2}}$; en la hoja del examen que encabeza `resueltos/2024-03-05_resuelto.pdf` se lee $\dfrac{x\lvert y\rvert}{\sqrt{x^2+y^2}}$. Resuelvo las dos lecturas: la conclusión es la misma.

**Con $x\lvert y\rvert$.** $g(h,0)=0$ y $g(0,k)=0$ ⇒ $\nabla g(0,0)=(0,0)$. Para un versor $(a,b)$, usando $\lvert hb\rvert=\lvert h\rvert\lvert b\rvert$ y $\sqrt{h^2}=\lvert h\rvert$:

$$
g'\big((0,0),(a,b)\big)=\lim_{h\to0}\frac{ha\,\lvert h\rvert\lvert b\rvert}{\lvert h\rvert\,h}=a\lvert b\rvert .
$$

Existen todas las derivadas direccionales, pero $a\lvert b\rvert\neq\nabla g(0,0)\cdot(a,b)=0$ cuando $ab\neq0$: **no es diferenciable**.

**Con $xy$.** $\dfrac{g(ha,hb)}{h}=\dfrac{h^2ab}{\lvert h\rvert h}=ab\,\dfrac{h}{\lvert h\rvert}$, que vale $ab$ por derecha y $-ab$ por izquierda: si $ab\neq0$ **no existe** la derivada direccional, y entonces $g$ no es diferenciable.

**Respuesta: no admite plano tangente en el origen** (no es diferenciable ahí). La resolución manuscrita del repo llega a la misma conclusión, pero con la cuenta de la segunda lectura aplicada a la primera función (⚠ ahí hay un error de cuentas, no de conclusión).

</details>

</details>

<details>
<summary>🟠 <strong>3.C (2025-12-02 T2b)</strong> — ¿Se puede definir f(x,y) = (x−π/2)²·cos x / ((x−π/2)² + y⁴) en (π/2, 0) de modo que resulte continua en R²?</summary>

<details>
<summary><strong>Resolución</strong></summary>

$$
f(x,y)=\frac{\left(x-\frac\pi2\right)^2\cos x}{\left(x-\frac\pi2\right)^2+y^4}
$$

**Paso 1 — dónde está el problema.** El denominador se anula solo si $x=\tfrac\pi2$ e $y=0$. En el resto de $\mathbb R^2$ es cociente de continuas con denominador no nulo: continua.

**Paso 2 — el límite en $(\tfrac\pi2,0)$: acotado por infinitésimo.**

$$
0\le\frac{\left(x-\frac\pi2\right)^2}{\left(x-\frac\pi2\right)^2+y^4}\le1
\qquad\text{y}\qquad
\cos x\to\cos\tfrac\pi2=0 ,
$$

así que $\lvert f(x,y)\rvert\le\lvert\cos x\rvert\to0$ y $\displaystyle\lim_{(x,y)\to(\pi/2,\,0)}f(x,y)=0$.

**Respuesta: sí.** Definiendo $f\left(\tfrac\pi2,0\right)=0$ se cumple la definición de §3.1 (existe el valor, existe el límite y coinciden), y $f$ queda continua en todo $\mathbb R^2$.

</details>

</details>

---

## 4. Teorema de la función implícita (cayó en la última mesa, `2026-12-01 T1a`)

**La idea en criollo.** Una ecuación $G(x,y,z)=0$ es una superficie. La pregunta es si cerca de un punto de esa superficie se puede "despejar $z$", aunque no sepas hacerlo con álgebra. La respuesta es sí cuando la superficie **no es vertical** en ese punto, y eso es exactamente $G'_z\neq0$.

### 4.1 Texto modelo: las condiciones suficientes

> Sea $G:A\subseteq\mathbb R^3\to\mathbb R$, $A$ abierto, y $(x_0,y_0,z_0)\in A$. Si
> 1. $G(x_0,y_0,z_0)=0$ (el punto verifica la ecuación),
> 2. $G\in C^1$ en un entorno de $(x_0,y_0,z_0)$ (derivadas parciales continuas),
> 3. $G'_z(x_0,y_0,z_0)\neq0$,
>
> entonces la ecuación $G(x,y,z)=0$ define implícitamente una **única** función $z=g(x,y)$ en un entorno de $(x_0,y_0)$, que verifica $z_0=g(x_0,y_0)$ y $G\big(x,y,g(x,y)\big)=0$ en ese entorno. Además $g$ es de clase $C^1$ y
>
> $$
> g'_x(x_0,y_0)=-\frac{G'_x(x_0,y_0,z_0)}{G'_z(x_0,y_0,z_0)},\qquad
> g'_y(x_0,y_0)=-\frac{G'_y(x_0,y_0,z_0)}{G'_z(x_0,y_0,z_0)} .
> $$

### 4.2 Por qué cada hipótesis y de dónde salen las fórmulas

- **$G(P_0)=0$:** si el punto no está en la superficie no hay nada que despejar. Es además la cuenta con la que se halla $z_0$ en los prácticos.
- **$C^1$:** garantiza que $G$ es diferenciable (la superficie tiene plano tangente) y que la $g$ que se obtiene también lo es.
- **$G'_z\neq0$:** $\nabla G$ es normal a la superficie; si su tercera componente es $0$ el plano tangente es vertical y sobre un mismo $(x,y)$ puede haber dos valores de $z$ o ninguno (pensá en la esfera $x^2+y^2+z^2=1$ en un punto del ecuador).
- **Las fórmulas** salen de derivar $G\big(x,y,g(x,y)\big)=0$ respecto de $x$ con la regla de la cadena: $G'_x+G'_z\,g'_x=0$, y se despeja porque $G'_z\neq0$. Igual con $y$.
- Son condiciones **suficientes, no necesarias**: $z^3-x=0$ define $z=\sqrt[3]{x}$ cerca del origen aunque ahí $G'_z=0$.
- Para despejar otra variable, la que no se anula es la derivada respecto de **esa** variable ($y=h(x,z)$ pide $G'_y\neq0$).

### 4.3 Versión mínima

"Si $G(P_0)=0$, $G\in C^1$ cerca de $P_0$ y $G'_z(P_0)\neq0$, entonces $G=0$ define $z=g(x,y)$ cerca de $(x_0,y_0)$ con $g(x_0,y_0)=z_0$, y $g'_x=-G'_x/G'_z$, $g'_y=-G'_y/G'_z$."

### 4.4 Errores que lo invalidan

- Olvidar la condición 1 (es la que más se olvida, y en el inciso (b) es "verificar": hay que mostrar que el punto cumple la ecuación).
- Pedir $\nabla G\neq\bar0$ en lugar de $G'_z\neq0$ (eso alcanza para que haya plano tangente, no para despejar **$z$**).
- Perder el signo menos de las fórmulas.
- Evaluar las derivadas de $G$ en $(x_0,y_0)$ en lugar de en $(x_0,y_0,z_0)$.

### Ejemplo guiado: `2026-12-01 T1b`

**Enunciado.** Verificar que $2x+y+z+\operatorname{sen}(xyz)=0$ define implícitamente $z=g(x,y)$ en un entorno de $(0,0,0)$ con $g(0,0)=0$, y calcular la derivada direccional máxima de $g$ en $(0,0)$.

**Paso 1 — las tres condiciones**, con $G(x,y,z)=2x+y+z+\operatorname{sen}(xyz)$:

1. $G(0,0,0)=0+0+0+\operatorname{sen}0=0$ ✓
2. $G\in C^1(\mathbb R^3)$: suma de un polinomio y la composición de seno con un polinomio ✓
3. $G'_z=1+xy\cos(xyz)$ ⇒ $G'_z(0,0,0)=1\neq0$ ✓

Por el teorema de la función implícita, existe $z=g(x,y)$ de clase $C^1$ en un entorno de $(0,0)$ con $g(0,0)=0$.

**Paso 2 — gradiente de $g$.** $G'_x=2+yz\cos(xyz)$ ⇒ $G'_x(0,0,0)=2$. $G'_y=1+xz\cos(xyz)$ ⇒ $G'_y(0,0,0)=1$.

$$
g'_x(0,0)=-\frac21=-2,\qquad g'_y(0,0)=-\frac11=-1,\qquad\nabla g(0,0)=(-2,-1).
$$

**Paso 3 — derivada direccional máxima.** Como $g\in C^1$ es diferenciable, vale $g'(X_0,\check u)=\nabla g(X_0)\cdot\check u$ (§2.2), cuyo máximo es la norma del gradiente:

$$
g'_{\max}(0,0)=\lVert\nabla g(0,0)\rVert=\sqrt{4+1}=\sqrt5,\qquad\text{en la dirección }\check u=\frac{(-2,-1)}{\sqrt5}.
$$

**Qué dejar escrito:** las tres condiciones tildadas con su cuenta, la frase "por el teorema de la función implícita", las dos derivadas con el signo, y la justificación de por qué se puede usar el gradiente ("$g$ es $C^1$, luego diferenciable").

Los demás ítems de T que usan implícita son V/F (`2024-03-05 T1b`, `2024-12-10 T1b`, `2025-07-29 T1a`, en §14) o acompañan a otro teórico (`2025-02-18 T2b`, en §9).

---
## 5. Teorema de Green y la fórmula del área (4 veces; 3 en 2026)

**La idea en criollo.** Green cambia una integral de línea sobre una curva **cerrada del plano** por una integral doble sobre la región que encierra. Sirve cuando la curva es fea pero $Q'_x-P'_y$ es simple (una constante, por ejemplo). Los tres teoremas integrales tienen la misma forma: *integral sobre el borde = integral de una derivada del campo sobre lo de adentro*.

![Qué se orienta en cada teorema: Green (frontera antihoraria), Stokes (borde con la mano derecha) y Gauss (normal saliente)](../img/07-fig1-orientaciones.png)

### 5.1 Texto modelo: el enunciado (`2026-03-03 T1a`, `2026-05-19 T1a`)

> Sea $D\subset\mathbb R^2$ una región compacta (cerrada y acotada) cuya frontera $C=\partial D$ es una curva **cerrada, simple y regular a trozos**, orientada en **sentido positivo** (antihorario: al recorrerla, $D$ queda a la izquierda). Sea $f=(P,Q)$ un campo vectorial de clase **$C^1$** en un abierto que contiene a $D$. Entonces
>
> $$
> \oint_{C^+}f\cdot ds=\oint_{C^+}P\,dx+Q\,dy=\iint_D\big(Q'_x-P'_y\big)\,dx\,dy .
> $$

Es la redacción de la resolución del `2026-05-19` ("$D$ recinto compacto; $C$ curva frontera de $D$, suave a trozos y cerrada, orientada positivamente; $f=(P,Q)\in C^1$").

### 5.2 Texto modelo: deducción de la fórmula del área (`2024-12-03 T2a`, `2026-03-03 T1a`, `2026-02-10 T2a`)

> El área de $D$ es $\iint_D1\,dx\,dy$. Si elijo un campo $f=(P,Q)\in C^1(\mathbb R^2)$ tal que $Q'_x-P'_y=1$, por el teorema de Green (con las hipótesis de §5.1 sobre $D$ y $C$):
>
> $$
> \oint_{C^+}f\cdot ds=\iint_D1\,dx\,dy=\text{área}(D).
> $$
>
> - Con $f=(0,x)$: $Q'_x=1$, $P'_y=0$ ⇒ $\ \text{área}(D)=\displaystyle\oint_{C^+}x\,dy$.
> - Con $f=(-y,0)$: $Q'_x=0$, $P'_y=-1$ ⇒ $\ \text{área}(D)=-\displaystyle\oint_{C^+}y\,dx$.
> - Con $f=\tfrac12(-y,x)$: $Q'_x-P'_y=\tfrac12+\tfrac12=1$ ⇒ $\ \text{área}(D)=\dfrac12\displaystyle\oint_{C^+}x\,dy-y\,dx$.

**"Cómo realizó el proceso creativo"** (`2026-02-10 T2a`): quiero $Q'_x-P'_y=1$. Opción 1: $Q'_x=1$ y $P'_y=0$ ⇒ $Q=x$, $P=0$. Opción 2: $Q'_x=0$ y $P'_y=-1$ ⇒ $P=-y$, $Q=0$. Cualquier otro sale sumándoles un campo con $Q'_x=P'_y$.

### 5.3 Por qué cada hipótesis

- **$C^1$ en un abierto que contiene a $D$:** el integrando de la doble son derivadas parciales; tienen que existir y ser continuas en **toda** la región, no solo sobre la curva. Con $f=\dfrac{(-y,x)}{x^2+y^2}$ y $D$ un disco centrado en el origen, $Q'_x-P'_y=0$ donde está definido, pero la circulación da $2\pi$: falla porque $f$ no es $C^1$ (ni está definido) en el origen, que está dentro de $D$.
- **Curva cerrada:** si no encierra una región no hay sobre qué hacer la doble. Si te dan una curva abierta, **la cerrás** y restás (ejemplo guiado).
- **Simple y regular a trozos:** que no se cruce (para que "adentro" tenga sentido) y que tenga tangente salvo en finitas esquinas (un triángulo sirve).
- **Sentido positivo:** si la recorrés en sentido horario, el resultado cambia de signo.

### 5.4 Versión mínima

"$f=(P,Q)\in C^1$, $D$ región del plano limitada por una curva cerrada simple $C$ recorrida en sentido antihorario ⇒ $\oint_{C^+}f\cdot ds=\iint_D(Q'_x-P'_y)\,dx\,dy$. Con $Q'_x-P'_y=1$ (por ejemplo $f=(0,x)$) la circulación da el área de $D$."

### 5.5 Errores que lo invalidan

- Escribir $P'_y-Q'_x$ (signo al revés) o $P'_x+Q'_y$ (eso es la divergencia).
- No decir la orientación, o no decir que la curva es cerrada.
- En el (b): aplicar Green a una curva **abierta** sin cerrarla, u olvidarse de restar el tramo agregado.
- Leer mal la matriz jacobiana: en $Df=\begin{pmatrix}P'_x&P'_y\\ Q'_x&Q'_y\end{pmatrix}$ las **filas** son las componentes. Para Green se usan los dos elementos de la **antidiagonal**.

### Ejemplo guiado: `2026-05-19 T1b`

**Enunciado.** Calcular la circulación de $f=(P,Q)\in C^1(\mathbb R^2)$ a lo largo de la semicircunferencia $x^2+y^2=4$, $y\ge0$, orientada de $(2,0)$ a $(-2,0)$, sabiendo que $Q'_x-P'_y=3$ y que $f(x,0)=(x^2,6x)$.

**Paso 1 — la curva es abierta: la cierro.** Agrego el segmento $L$ sobre el eje $x$, de $(-2,0)$ a $(2,0)$. $C\cup L$ es la frontera del semidisco $D$ y queda recorrida en sentido **antihorario** ($C$ va de derecha a izquierda por arriba, $L$ vuelve por abajo).

![Los incisos b de Green: cerrar la semicircunferencia, la región entre parábola y recta, y el triángulo](../img/07-fig5-green-incisos-b.png)

**Paso 2 — Green en la curva cerrada** ($f\in C^1$, $D$ compacto, frontera cerrada simple regular a trozos, orientación positiva):

$$
\oint_{C\cup L}f\cdot ds=\iint_D3\,dx\,dy=3\cdot\text{área}(D)=3\cdot\frac{\pi\cdot2^2}{2}=6\pi .
$$

**Paso 3 — el tramo agregado**, con $\beta(t)=(t,0)$, $t\in[-2,2]$, $\beta'(t)=(1,0)$. Ahí uso el dato $f(x,0)=(x^2,6x)$:

$$
\int_Lf\cdot ds=\int_{-2}^{2}(t^2,6t)\cdot(1,0)\,dt=\int_{-2}^{2}t^2\,dt=\frac{16}{3}.
$$

**Paso 4 — despejo.**

$$
\int_Cf\cdot ds=\oint_{C\cup L}f\cdot ds-\int_Lf\cdot ds=6\pi-\frac{16}{3}\approx13{,}52 .
$$

> ⚠ **Diferencia con `resueltos/2026-05-19_resuelto-sylvina.pdf`:** esa resolución sigue exactamente estos pasos pero toma el área del semidisco como $\dfrac{\pi\cdot3^2}{2}$ y llega a $\dfrac{27}{2}\pi-\dfrac{16}{3}$. El radio es $2$ ($x^2+y^2=4$): el área es $2\pi$ y el resultado correcto es $6\pi-\dfrac{16}{3}$ (verificado con sympy).

**Qué dejar escrito:** el dibujo con las dos flechas, "cierro con $L$ para poder aplicar Green", las hipótesis en una línea, y la resta final.

### Tu turno 5

<details>
<summary>🔴 <strong>5.A (2026-03-03 T1b)</strong> — Circulación de F por la frontera de la región y ≥ x² − 2x, y ≤ 2x, sabiendo que DF = ((5y, 5x), (2x, 4y)). Indicar la orientación.</summary>

<details>
<summary><strong>Resolución</strong></summary>

$$
DF=\begin{pmatrix}5y&5x\\ 2x&4y\end{pmatrix}=\begin{pmatrix}P'_x&P'_y\\ Q'_x&Q'_y\end{pmatrix}
$$

**Paso 1.** $Q'_x-P'_y=2x-5x=-3x$. $F\in C^1$ (las entradas de $DF$ son continuas).

**Paso 2 — la región.** $x^2-2x=2x$ ⇒ $x=0$ o $x=4$. $D:\ 0\le x\le4,\ x^2-2x\le y\le2x$ (segundo panel de la figura de arriba).

**Paso 3 — Green**, con la frontera recorrida en sentido **antihorario**:

$$
\oint_{\partial D^+}F\cdot ds=\int_0^4\!\!\int_{x^2-2x}^{2x}(-3x)\,dy\,dx=-3\int_0^4x\,(4x-x^2)\,dx=-3\left[\frac{4x^3}{3}-\frac{x^4}{4}\right]_0^4=-3\left(\frac{256}{3}-64\right)=-64 .
$$

**Respuesta:** $-64$ con orientación antihoraria ($+64$ si se recorre en sentido horario).

</details>

</details>

<details>
<summary>🟠 <strong>5.B (2024-12-03 T2b)</strong> — Con Df = ((6xy+1, 3x²+3), (3x², 2y)), calcular la circulación de f por la frontera del triángulo de vértices (−1,0), (2,0), (0,3) en sentido positivo.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** $P'_y=3x^2+3$, $Q'_x=3x^2$ ⇒ $Q'_x-P'_y=-3$ (constante).

**Paso 2.** Área del triángulo: base $3$ (de $x=-1$ a $x=2$ sobre el eje $x$), altura $3$ ⇒ $\tfrac92$.

**Paso 3 — Green** ($f\in C^1$, frontera cerrada simple regular a trozos, sentido positivo):

$$
\oint_{\partial D^+}f\cdot ds=\iint_D(-3)\,dx\,dy=-3\cdot\frac92=-\frac{27}{2}.
$$

</details>

</details>

<details>
<summary>🔴 <strong>5.C (2026-02-10 T2a)</strong> — Enunciar dos ejemplos de campos vectoriales que permitan, mediante su circulación a lo largo de una curva cerrada, calcular el área del recinto limitado por ella. Decir qué teorema se usó y cómo se construyeron.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Teorema:** Green (enunciarlo como en §5.1).

**Construcción:** el área es $\iint_D1\,dx\,dy$; por Green, $\oint_{C^+}f\cdot ds=\iint_D(Q'_x-P'_y)\,dx\,dy$. Entonces busco campos $C^1$ con $Q'_x-P'_y=1$.

- **Campo 1:** elijo $Q'_x=1$, $P'_y=0$ ⇒ $f_1=(0,x)$, y $\text{área}(D)=\oint_{C^+}x\,dy$.
- **Campo 2:** elijo $Q'_x=0$, $P'_y=-1$ ⇒ $f_2=(-y,0)$, y $\text{área}(D)=-\oint_{C^+}y\,dx$.

**Comprobación (no la piden, pero cierra el ítem):** para el círculo de radio $R$, $C:(R\cos t,R\operatorname{sen}t)$, $t\in[0,2\pi]$:

$$
\oint_{C^+}x\,dy=\int_0^{2\pi}R\cos t\cdot R\cos t\,dt=R^2\pi\ \checkmark
$$

Es lo mismo que hace la resolución del `2026-02-10` ("opción 1: $Q'_x=1$, $P'_y=0$; opción 2: $Q'_x=0$, $P'_y=-1$").

</details>

</details>

El inciso (b) de ese mismo T (`2026-02-10 T2b`, V/F de circulación) está en §14.

---

## 6. Teorema de Gauss o de la divergencia (3 veces; 2 en 2026)

**La idea en criollo.** El flujo saliente por una superficie **cerrada** es la suma de todo lo que "brota" adentro: la integral triple de la divergencia. Sirve cuando la superficie tiene muchas caras o es curva y la divergencia es simple.

### 6.1 Texto modelo (`2025-02-18 T1a`, `2026-02-10 T1a`, `2026-02-24 T2a`)

> Sea $\Omega\subset\mathbb R^3$ un sólido (región compacta) cuya frontera $S=\partial\Omega$ es una superficie **cerrada**, regular a trozos y orientable, orientada con el campo de versores normales $\check n$ **saliente** (hacia el exterior de $\Omega$). Sea $f=(P,Q,R)$ un campo vectorial de clase **$C^1$** en un abierto que contiene a $\Omega$. Entonces
>
> $$
> \iint_Sf\cdot\check n\,d\sigma=\iiint_\Omega\operatorname{div}f\;dx\,dy\,dz,\qquad\operatorname{div}f=P'_x+Q'_y+R'_z .
> $$

(Si querés, el símbolo de la izquierda se escribe con el circulito, $\oiint_S$: indica que la superficie es cerrada.)

**La pregunta que lo acompaña: ¿se aplica en forma directa a una superficie abierta?** **No.** Una superficie abierta (un paraboloide sin tapa, la pared de un cilindro, un casquete) no es la frontera de ningún sólido. Se puede usar **indirectamente**: se la cierra con tapas, se aplica Gauss al sólido que queda encerrado y se resta el flujo por las tapas (con su normal saliente):

$$
\Phi_S=\iiint_\Omega\operatorname{div}f\,dV-\Phi_{\text{tapas}} .
$$

### 6.2 Por qué cada hipótesis

- **Superficie cerrada = frontera de un sólido:** la triple se hace sobre lo encerrado; sin encierro no hay triple.
- **$C^1$ en todo $\Omega$:** la divergencia tiene que existir y ser continua en **todo el interior**. Un campo con un punto donde no está definido dentro del cuerpo (tipo $\dfrac{(x,y,z)}{(x^2+y^2+z^2)^{3/2}}$ con el origen adentro) no cumple.
- **Normal saliente:** el teorema da el flujo hacia afuera; con normal entrante cambia el signo.
- **Regular a trozos y orientable:** admite caras y aristas (un cubo, un cilindro con tapas) y tiene dos lados bien definidos.

### 6.3 Versión mínima

"$f\in C^1$, $\Omega$ sólido limitado por una superficie cerrada $S$ orientada con normal saliente ⇒ $\iint_Sf\cdot\check n\,d\sigma=\iiint_\Omega\operatorname{div}f\,dV$. No vale directo para superficies abiertas: hay que cerrarlas."

### 6.4 Errores que lo invalidan

- No decir "cerrada" ni "saliente".
- Escribir la divergencia como vector (es un escalar: suma de tres derivadas).
- En el (b): responder "sí, se puede" a una superficie abierta; o cerrarla y olvidarse de restar las tapas.
- Confundir "flujo nulo" con "divergencia nula en un punto": el flujo es nulo si la **integral** de la divergencia da $0$.

### Ejemplo guiado: `2026-02-10 T1` (a y b)

**a) Enunciado.** ¿Es posible aplicar Gauss en su forma directa para calcular el flujo de $f=(xy,x^2,z-3)$ a través de la superficie $x^2-2x+y^2=0$ con $-1\le z\le1$?

**Paso 1 — qué superficie es.** Completo cuadrados: $x^2-2x+y^2=0\iff(x-1)^2+y^2=1$. Es un **cilindro** de radio $1$ con eje paralelo al eje $z$ por $(1,0)$; con $-1\le z\le1$ es solo la **pared lateral**, sin tapas.

**Paso 2 — respuesta.** **No.** Es una superficie abierta: no encierra ningún sólido, y Gauss exige que $S$ sea la frontera de una región. (La otra hipótesis sí se cumple: $f\in C^1(\mathbb R^3)$.) Se podría usar cerrando con los discos $z=1$ y $z=-1$ y restando sus flujos.

**b) Enunciado.** ¿Es nulo el flujo de $f=(2x,z^2+y,z-8)$ a través de una esfera de radio $2$?

**Paso 1.** La esfera es cerrada, frontera de la bola $\Omega$ de radio $2$; $f\in C^1(\mathbb R^3)$ (componentes polinómicas). Vale Gauss, con normal saliente.

**Paso 2.** $\operatorname{div}f=2+1+1=4$.

$$
\Phi=\iiint_\Omega4\,dV=4\cdot\frac43\pi\cdot2^3=\frac{128\pi}{3}\neq0 .
$$

**Respuesta: no es nulo**; vale $\dfrac{128\pi}{3}$ con normal saliente ($-\dfrac{128\pi}{3}$ con normal entrante), dondequiera que esté centrada la esfera, porque la divergencia es constante. Coincide con la resolución del `2026-02-10`.

### Tu turno 6

<details>
<summary>🟠 <strong>6.A (2025-02-18 T1b)</strong> — Hallar a ∈ R tal que el flujo de f = (2xy, z − y², 2az) a través de la frontera de V sea 8·vol(V).</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** $f\in C^1(\mathbb R^3)$ y la frontera de $V$ es cerrada: vale Gauss (normal saliente).

**Paso 2.** $\operatorname{div}f=2y-2y+2a=2a$ (constante).

$$
\Phi=\iiint_V2a\,dV=2a\cdot\text{vol}(V)=8\cdot\text{vol}(V)\quad\Rightarrow\quad a=4 .
$$

</details>

</details>

<details>
<summary>🔴 <strong>6.B (2026-02-24 T2a)</strong> — Enunciar el teorema de Gauss con todas sus hipótesis y dar un ejemplo donde se note su practicidad.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Enunciado:** el de §6.1.

**Ejemplo (elegí uno con muchas caras y divergencia constante).** Flujo saliente de $f=(x,y,z)$ a través de la superficie del cubo $[0,1]\times[0,1]\times[0,1]$.

- **Con Gauss:** $f\in C^1$, la superficie del cubo es cerrada y regular a trozos; $\operatorname{div}f=3$ ⇒ $\Phi=3\cdot\text{vol}=3\cdot1=3$. Una línea.
- **Sin Gauss:** seis integrales de superficie, una por cara. En $x=1$: $f\cdot\check n=x=1$ ⇒ flujo $1$; en $x=0$: $f\cdot\check n=-x=0$. Lo mismo en $y$ y en $z$. Total $1+1+1+0+0+0=3$ ✓.

**La practicidad:** cambia seis integrales dobles por una triple que, con divergencia constante, es un volumen conocido.

</details>

</details>

<details>
<summary>🔴 <strong>6.C (2026-02-24 T2b)</strong> — Inventar un campo f(x,y,z) tal que el flujo a través de cualquier superficie cerrada sea 3 veces el volumen del cuerpo encerrado. Justificar.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Busco $f\in C^1(\mathbb R^3)$ con $\operatorname{div}f=3$ en todo punto. El más simple: $f=(x,y,z)$, con $\operatorname{div}f=1+1+1=3$. (Otros: $(3x,0,0)$, $(x+y^2,\ y+z^2,\ z+x^2)$.)

**Justificación:** para cualquier sólido $\Omega$ con frontera $S$ cerrada, regular a trozos y con normal saliente, por el teorema de Gauss

$$
\iint_Sf\cdot\check n\,d\sigma=\iiint_\Omega3\,dV=3\cdot\text{vol}(\Omega).
$$

Aclarar: es el flujo **saliente**; con normal entrante da $-3\,\text{vol}(\Omega)$.

</details>

</details>

El V/F de flujo que se resuelve con Gauss y tapa (`2024-07-23 T1a`) y el de signo de un flujo (`2026-12-01 T2b`) están en §14.

---

## 7. Teorema de Stokes o del rotor (3 veces; 2 en 2026)

**La idea en criollo.** Stokes es Green en el espacio: la circulación por una curva **cerrada** es el flujo del rotor a través de **cualquier** superficie que tenga a esa curva como borde. Se usa cuando el rotor es simple y la curva es el borde de un trozo de plano.

### 7.1 Texto modelo (`2025-02-25 T1a`, `2026-07-14 T1a`, `2026-07-28 T2a`)

> Sea $S\subset\mathbb R^3$ una superficie **orientable**, regular a trozos, cuyo borde $C=\partial S$ es una curva **cerrada, simple y regular a trozos**. Sea $f=(P,Q,R)$ un campo vectorial de clase **$C^1$** en un abierto que contiene a $S$. Si $C$ se recorre en el sentido **inducido por el versor normal $\check n$** elegido para $S$ (regla de la mano derecha: con el pulgar en el sentido de $\check n$, los dedos indican el sentido de recorrido de $C$), entonces
>
> $$
> \oint_Cf\cdot ds=\iint_S\operatorname{rot}f\cdot\check n\,d\sigma,\qquad\operatorname{rot}f=\big(R'_y-Q'_z,\ \ P'_z-R'_x,\ \ Q'_x-P'_y\big).
> $$

Regla para no errarle a la orientación: si $S$ es una gráfica $z=g(x,y)$ con normal de **tercera componente positiva**, $C$ se recorre en sentido **antihorario vista desde $z^+$**.

### 7.2 Por qué cada hipótesis

- **$C$ es el borde de $S$:** la curva tiene que ser cerrada, y la superficie, abierta con ese borde (al revés que en Gauss).
- **$C^1$ en un abierto que contiene a $S$:** el rotor son derivadas parciales, que tienen que ser continuas sobre toda la superficie.
- **Orientable:** hace falta elegir un lado ($\check n$ continuo) para hablar de flujo.
- **Orientaciones compatibles:** si recorrés $C$ al revés de lo que indica $\check n$, cambia el signo.
- El rotor se lee de la matriz jacobiana usando los **seis elementos fuera de la diagonal**; la diagonal ($P'_x$, $Q'_y$, $R'_z$) no interviene. Por eso los finales la dejan sin dar.
- Green es el caso particular: $S=D$ en el plano $z=0$, $\check n=(0,0,1)$, $\operatorname{rot}f\cdot\check n=Q'_x-P'_y$.

### 7.3 Versión mínima

"$f\in C^1$, $S$ superficie orientable con borde $C$ (curva cerrada simple), $C$ orientada según $\check n$ con la regla de la mano derecha ⇒ $\oint_Cf\cdot ds=\iint_S\operatorname{rot}f\cdot\check n\,d\sigma$."

### 7.4 Errores que lo invalidan

- No mencionar que las orientaciones de $C$ y de $S$ tienen que ser compatibles.
- Confundirlo con Gauss: escribir "superficie cerrada" o poner $\operatorname{div}$.
- En el (b): armar el rotor con algún signo cambiado (el del medio es $P'_z-R'_x$), o usar la diagonal de $Df$.
- No indicar la orientación elegida cuando el enunciado dice "indique la orientación".

### Ejemplo guiado: `2026-07-14 T1b`

**Enunciado.** Calcular la circulación de $f=(P,Q,R)\in C^1(\mathbb R^3)$ a lo largo de $C:\ x^2+y^2=4\ \cap\ z=y+3$, sabiendo que

$$
Df=\begin{pmatrix}P'_x&1&1\\ 3&Q'_y&z\\ 2&0&R'_z\end{pmatrix}.
$$

Indicar la orientación.

**Paso 1 — rotor desde $Df$** (fila = componente, columna = variable): $P'_y=1$, $P'_z=1$, $Q'_x=3$, $Q'_z=z$, $R'_x=2$, $R'_y=0$.

$$
\operatorname{rot}f=(R'_y-Q'_z,\ P'_z-R'_x,\ Q'_x-P'_y)=(0-z,\ 1-2,\ 3-1)=(-z,\,-1,\,2).
$$

**Paso 2 — superficie con ese borde.** El trozo del plano $z=y+3$ que queda dentro del cilindro: gráfica de $g(x,y)=y+3$ sobre el disco $D:\ x^2+y^2\le4$. Normal con tercera componente positiva: $N=(-g'_x,-g'_y,1)=(0,-1,1)$. Con esa normal, $C$ se recorre en sentido **antihorario vista desde $z^+$**.

**Paso 3 — Stokes** ($f\in C^1$, $S$ regular y orientable, $C=\partial S$ cerrada simple):

$$
\operatorname{rot}f\cdot N=(-z)\cdot0+(-1)(-1)+2\cdot1=3,
\qquad
\oint_Cf\cdot ds=\iint_D3\,dx\,dy=3\cdot\pi\cdot2^2=12\pi .
$$

**Respuesta:** $12\pi$ con $C$ antihoraria vista desde arriba ($-12\pi$ en el otro sentido).

### Tu turno 7

<details>
<summary>🟠 <strong>7.A (2025-02-25 T1b)</strong> — Demostrar que la circulación de f = (2z, g(x,y,z), 2x), con g ∈ C¹(R³), sobre cualquier curva cerrada contenida en un plano y = k es nula.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — hipótesis.** $f\in C^1(\mathbb R^3)$ porque $g\in C^1$. Sea $C$ una curva cerrada simple regular a trozos contenida en el plano $y=k$, y $S$ la región de ese plano encerrada por $C$: es una superficie plana, orientable, con borde $C$ y versor normal $\check n=(0,1,0)$ o $(0,-1,0)$ según cómo se recorra $C$. Vale Stokes.

**Paso 2 — rotor.**

$$
\operatorname{rot}f=\big(R'_y-Q'_z,\ P'_z-R'_x,\ Q'_x-P'_y\big)=\big(0-g'_z,\ 2-2,\ g'_x-0\big)=(-g'_z,\ 0,\ g'_x).
$$

**Paso 3.** La segunda componente del rotor es $0$, así que $\operatorname{rot}f\cdot\check n=\pm0=0$ en todo punto de $S$:

$$
\oint_Cf\cdot ds=\iint_S\operatorname{rot}f\cdot\check n\,d\sigma=\iint_S0\,d\sigma=0.\qquad\blacksquare
$$

**Otra forma, sin Stokes (sirve aunque la curva se cruce):** sobre $y=k$ es $dy=0$, entonces $f\cdot ds=2z\,dx+2x\,dz=d(2xz)$, y la integral de un diferencial exacto sobre una curva cerrada es $0$.

</details>

</details>

Los V/F que se resuelven con Stokes (`2025-05-20 T2b`, `2026-07-28 T2b`) están en §14.

---
## 8. Campos conservativos: potencial, independencia de la trayectoria, condición necesaria, líneas de campo (8 veces en total)

**La idea en criollo.** Un campo conservativo es un gradiente disfrazado: $f=\nabla\varphi$. Integrarlo a lo largo de una curva es "deshacer la derivada", así que solo importan los puntos de salida y de llegada, como en Barrow. Toda la teoría de esta sección sale de esa frase.

### 8.1 Texto modelo: campo de gradientes y función potencial (`2024-12-10 T2a`, `2025-07-15 T2a`, `2025-12-09 T2a`)

> Sea $f=(P,Q):A\subseteq\mathbb R^2\to\mathbb R^2$ un campo vectorial, con $A$ abierto. Se dice que $f$ es un **campo de gradientes** (o **conservativo**) en $A$ si existe un campo escalar diferenciable $\varphi:A\to\mathbb R$ tal que
>
> $$
> \nabla\varphi(x,y)=f(x,y)\quad\forall(x,y)\in A,\qquad\text{es decir}\qquad\varphi'_x=P,\quad\varphi'_y=Q .
> $$
>
> A $\varphi$ se la llama **función potencial** de $f$ en $A$. (Si $A$ es conexo, dos funciones potenciales de $f$ difieren en una constante.)

### 8.2 Texto modelo: independencia de la trayectoria, con demostración (`2024-03-05 T2a`, `2024-12-10 T2a`, `2025-09-25 T1a`, `2025-12-02 T1a`)

> **Hipótesis:** $f:A\subseteq\mathbb R^n\to\mathbb R^n$ continuo y conservativo en el abierto $A$, con función potencial $\varphi$ (o sea $\varphi\in C^1(A)$ y $\nabla\varphi=f$); $C\subset A$ una curva regular a trozos que une $P$ con $Q$.
> **Tesis:** $\displaystyle\int_Cf\cdot ds=\int_C\nabla\varphi\cdot ds=\varphi(Q)-\varphi(P)$. La integral depende solo de los extremos y no del camino.
>
> **Paso 1 (definición de integral de línea).** Supongo primero $C$ regular, parametrizada por $g:[a,b]\to A$ de clase $C^1$, con $g(a)=P$, $g(b)=Q$:
>
> $$
> \int_Cf\cdot ds=\int_a^bf\big(g(t)\big)\cdot g'(t)\,dt=\int_a^b\nabla\varphi\big(g(t)\big)\cdot g'(t)\,dt .
> $$
>
> **Paso 2 (regla de la cadena).** Defino $h(t)=\varphi\big(g(t)\big)$, $h:[a,b]\to\mathbb R$. Entonces $h'(t)=\nabla\varphi\big(g(t)\big)\cdot g'(t)$: es exactamente el integrando.
>
> **Paso 3 (regla de Barrow).** Como $h'$ es continua,
>
> $$
> \int_Cf\cdot ds=\int_a^bh'(t)\,dt=h(b)-h(a)=\varphi\big(g(b)\big)-\varphi\big(g(a)\big)=\varphi(Q)-\varphi(P).
> $$
>
> **Paso 4 (regular a trozos).** Si $C=C_1\cup\dots\cup C_m$ con cada $C_i$ regular, de $P_{i-1}$ a $P_i$ ($P_0=P$, $P_m=Q$), aplico lo anterior en cada tramo y sumo: $\sum_i\big[\varphi(P_i)-\varphi(P_{i-1})\big]=\varphi(Q)-\varphi(P)$, porque los términos intermedios se cancelan. $\blacksquare$
>
> **Consecuencia:** si $C$ es cerrada, $P=Q$ y $\displaystyle\oint_Cf\cdot ds=0$.

> ⚠ **Diferencia con `machete.md` §8 (T-A) y la carta 1 de `flashcards.md`:** ahí la demostración está hecha para una curva $C^1$ y termina en el Paso 3. Los enunciados de final dicen "curva **regular a trozos**" (`2024-03-05 T2a`, `2025-12-02 T1a`): agregá el Paso 4, es un renglón.

### 8.3 Texto modelo: condición necesaria para que un campo sea conservativo, con demostración (`2024-05-10 T1`)

> **Enunciado.** Si $f=(P,Q)$ es de clase $C^1$ en el abierto $A\subseteq\mathbb R^2$ y es conservativo en $A$, entonces $P'_y=Q'_x$ en todo $A$ (la matriz jacobiana de $f$ es simétrica). En $\mathbb R^3$: $\operatorname{rot}f=\bar0$.
>
> **Demostración.** **Paso 1:** por ser conservativo existe $\varphi$ con $\varphi'_x=P$ y $\varphi'_y=Q$. **Paso 2:** como $P,Q\in C^1$, $\varphi\in C^2(A)$, y derivando: $P'_y=\varphi''_{xy}$, $Q'_x=\varphi''_{yx}$. **Paso 3:** por el **teorema de Schwarz** ($\varphi\in C^2$) las derivadas cruzadas son iguales: $\varphi''_{xy}=\varphi''_{yx}$. Luego $P'_y=Q'_x$. $\blacksquare$
>
> **Es necesaria, no suficiente:** $f=\dfrac{(-y,x)}{x^2+y^2}$ cumple $P'_y=Q'_x$ en $\mathbb R^2-\{(0,0)\}$ y no es conservativo ahí (su circulación por la circunferencia unitaria es $2\pi\neq0$). Sí es suficiente cuando $A$ es **simplemente conexo** (sin agujeros), por ejemplo todo $\mathbb R^2$.

### 8.4 Texto modelo: líneas de campo y líneas equipotenciales (`2024-07-30 T2a`)

> Las **líneas de campo** de $F=(P,Q):A\subseteq\mathbb R^2\to\mathbb R^2$ son las curvas contenidas en $A$ tales que, en cada uno de sus puntos, el vector $F$ es **tangente** a la curva. Si $y=y(x)$ es una línea de campo (con $P\neq0$), verifica la ecuación diferencial $\dfrac{dy}{dx}=\dfrac{Q(x,y)}{P(x,y)}$.
>
> Si $F$ es conservativo con función potencial $\varphi$, las **líneas equipotenciales** son las curvas de nivel del potencial: $\varphi(x,y)=c$.
>
> **Relación:** en cada punto donde $F\neq\bar0$, la línea de campo y la línea equipotencial que pasan por él son **ortogonales**, porque $F=\nabla\varphi$ es perpendicular a la curva de nivel de $\varphi$ (§9) y tangente a la línea de campo. Las dos familias son trayectorias ortogonales: pendiente $\dfrac QP$ para las líneas de campo y $-\dfrac PQ$ para las equipotenciales.

### 8.5 Por qué cada hipótesis

- **$A$ abierto y $C\subset A$:** la curva tiene que estar toda donde vale $f=\nabla\varphi$.
- **$f$ continuo** (independencia): hace que $h'$ sea continua y valga Barrow.
- **$f\in C^1$** (condición necesaria): hace que $\varphi\in C^2$ y valga Schwarz. Con $f$ solo continuo no se puede derivar $P$ y $Q$.
- **Simplemente conexo** (para usar $P'_y=Q'_x$ como criterio): si el dominio tiene un agujero, la igualdad de las cruzadas no garantiza nada. En ese caso se **exhibe el potencial** (`2025-07-15 T2b`, `2026-09-29 T2b`).

### 8.6 Versión mínima

"$f$ conservativo ⇔ existe $\varphi$ con $\nabla\varphi=f$ ($\varphi$ = función potencial). Entonces $\int_Cf\cdot ds=\int_a^b\nabla\varphi(g(t))\cdot g'(t)\,dt=\int_a^b\frac{d}{dt}\varphi(g(t))\,dt=\varphi(Q)-\varphi(P)$ por regla de la cadena y Barrow. Si además $f\in C^1$: $P'_y=Q'_x$ (Schwarz)."

### 8.7 Errores que lo invalidan

- En la demostración: no nombrar la regla de la cadena o Barrow, o no parametrizar la curva.
- Decir que $P'_y=Q'_x$ **implica** conservativo sin mirar el dominio.
- Buscar el potencial integrando $P$ respecto de $x$ y olvidarse la "constante" $c(y)$.
- En "línea equipotencial que pasa por un punto": dejar la familia $\varphi=c$ sin calcular $c$ con el punto.
- Confundir líneas de campo ($y'=Q/P$) con equipotenciales ($y'=-P/Q$).

### Ejemplo guiado: `2025-12-02 T1b`

**Enunciado.** Calcular la circulación de $f=\big(2xe^{xy}+x^2ye^{xy},\ x^3e^{xy}+3y^2\big)$ a lo largo de una curva abierta de $(1,0)$ a $(0,2)$.

**Paso 1 — no dan la curva: tiene que ser conservativo.** $f\in C^1(\mathbb R^2)$ y $\mathbb R^2$ es simplemente conexo. $P'_y=2x^2e^{xy}+x^2e^{xy}+x^3ye^{xy}=3x^2e^{xy}+x^3ye^{xy}$ y $Q'_x=3x^2e^{xy}+x^3ye^{xy}$: iguales ⇒ $f$ es conservativo.

**Paso 2 — potencial.** Integro $Q$ respecto de $y$ (es más fácil): $\varphi=x^2e^{xy}+y^3+c(x)$. Derivo respecto de $x$: $\varphi'_x=2xe^{xy}+x^2ye^{xy}+c'(x)$, que tiene que ser $P$ ⇒ $c'(x)=0$.

$$
\varphi(x,y)=x^2e^{xy}+y^3 .
$$

**Paso 3 — independencia de la trayectoria** (lo que se demostró en el inciso a):

$$
\int_Cf\cdot ds=\varphi(0,2)-\varphi(1,0)=(0+8)-(1+0)=7 .
$$

**Qué dejar escrito:** "$f\in C^1$ en $\mathbb R^2$ simplemente conexo y $P'_y=Q'_x$ ⇒ conservativo", el potencial con su verificación ($\nabla\varphi=f$) y la resta.

### Tu turno 8

<details>
<summary>🟠 <strong>8.A (2025-09-25 T1b)</strong> — f(x,y) = (4xy² + 1, 4x²y). Calcular la circulación a lo largo de γ(t) = (t·sen t, t·cos t), t ∈ [0, π], con su orientación natural.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** $f\in C^1(\mathbb R^2)$, $P'_y=8xy=Q'_x$ ⇒ conservativo.

**Paso 2.** $\varphi=\int(4xy^2+1)\,dx=2x^2y^2+x+c(y)$; $\varphi'_y=4x^2y+c'(y)=4x^2y$ ⇒ $c'=0$. $\varphi=2x^2y^2+x$.

**Paso 3.** Extremos: $\gamma(0)=(0,0)$ y $\gamma(\pi)=(\pi\operatorname{sen}\pi,\ \pi\cos\pi)=(0,-\pi)$.

$$
\int_\gamma f\cdot ds=\varphi(0,-\pi)-\varphi(0,0)=0-0=0 .
$$

(Verificado también integrando directo con la parametrización: da $0$.)

</details>

</details>

<details>
<summary>⚪ <strong>8.B (2024-12-10 T2b)</strong> — Comprobar que la integral de (x·f(x²+y²)) i + (y·f(x²+y²)) j a lo largo de cualquier curva C plana, cerrada y suave, orientada positivamente, es 0.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Camino 1 — exhibir el potencial** (alcanza con $f$ continua). Sea $G$ una primitiva de $f$ ($G'=f$) y $\varphi(x,y)=\tfrac12G(x^2+y^2)$. Por regla de la cadena:

$$
\varphi'_x=\tfrac12G'(x^2+y^2)\cdot2x=x\,f(x^2+y^2),\qquad\varphi'_y=y\,f(x^2+y^2).
$$

El campo es $\nabla\varphi$: es conservativo y, por independencia de la trayectoria, su circulación sobre toda curva cerrada es $\varphi(P)-\varphi(P)=0$.

**Camino 2 — Green** (si $f\in C^1$): $Q'_x=y\,f'(x^2+y^2)\cdot2x$ y $P'_y=x\,f'(x^2+y^2)\cdot2y$, así que $Q'_x-P'_y=0$ y $\oint_{C^+}=\iint_D0\,dx\,dy=0$.

</details>

</details>

<details>
<summary>⚪ <strong>8.C (2024-05-10 T1, segunda parte)</strong> — Proponer un ejemplo de campo f: R² → R² que admita función potencial y obtener, justificando, la circulación de f a lo largo de la curva cerrada C graficada (un óvalo en el primer cuadrante).</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Ejemplo:** $\varphi(x,y)=x^2+y^2$ ($\varphi\in C^2(\mathbb R^2)$) y $f=\nabla\varphi=(2x,2y)$. Verifica la condición necesaria: $P'_y=0=Q'_x$.

**Circulación:** $C$ es cerrada y está contenida en $\mathbb R^2$, donde $f=\nabla\varphi$. Por independencia de la trayectoria, tomando un punto $P_0$ de $C$ como origen y final:

$$
\oint_Cf\cdot ds=\varphi(P_0)-\varphi(P_0)=0 .
$$

Es el ejemplo que usó el examen corregido con **B** (§1.3); ahí la circulación se justificó por Green ($\iint_D(Q'_x-P'_y)\,dA=0$), que también vale.

</details>

</details>

<details>
<summary>🟠 <strong>8.D (2025-07-15 T2b)</strong> — Comprobar que F(x,y) = (2x, 2y)/(x²+y²) admite función potencial φ en R² − {(0,0)}. Si φ(1,0) = 3, hallar la línea equipotencial que pasa por (1,0).</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — el dominio tiene un agujero:** $P'_y=Q'_x$ no alcanza. **Exhibo el potencial.** $\varphi=\int\dfrac{2x}{x^2+y^2}\,dx=\ln(x^2+y^2)+c(y)$; $\varphi'_y=\dfrac{2y}{x^2+y^2}+c'(y)$ ⇒ $c'=0$.

$$
\varphi(x,y)=\ln(x^2+y^2)+C,\qquad\nabla\varphi=\left(\frac{2x}{x^2+y^2},\frac{2y}{x^2+y^2}\right)=F\ \ \checkmark\quad\text{en todo }\mathbb R^2-\{(0,0)\}.
$$

**Paso 2.** $\varphi(1,0)=\ln1+C=3$ ⇒ $C=3$.

**Paso 3 — equipotencial por $(1,0)$:** $\varphi(x,y)=\varphi(1,0)=3$ ⇒ $\ln(x^2+y^2)=0$ ⇒ $x^2+y^2=1$, la circunferencia unitaria.

</details>

</details>

<details>
<summary>🟠 <strong>8.E (2025-12-09 T2b)</strong> — Sabiendo que f = (−y/(x²+y²), x/(x²+y²)) admite función potencial ∅ en A: y > 0, con ∅(1,1) = π/4, determinar la línea equipotencial que pasa por (1,1).</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — potencial en $y>0$.** Pruebo $\varphi=-\operatorname{arctg}\!\left(\dfrac xy\right)+C$ (está definida en todo el semiplano porque $y\neq0$):

$$
\varphi'_x=-\frac{1/y}{1+x^2/y^2}=-\frac{y}{x^2+y^2}\ \checkmark\qquad
\varphi'_y=-\frac{-x/y^2}{1+x^2/y^2}=\frac{x}{x^2+y^2}\ \checkmark
$$

**Paso 2.** $\varphi(1,1)=-\tfrac\pi4+C=\tfrac\pi4$ ⇒ $C=\tfrac\pi2$. $\varphi=\tfrac\pi2-\operatorname{arctg}\!\left(\tfrac xy\right)$ (es el ángulo polar del punto).

**Paso 3.** $\varphi=\tfrac\pi4$ ⇒ $\operatorname{arctg}\!\left(\tfrac xy\right)=\tfrac\pi4$ ⇒ $x=y$. **La equipotencial es la semirrecta $y=x$ con $x>0$.**

**Atajo sin calcular el potencial:** $f\cdot(x,y)=0$, así que $f$ es perpendicular a la dirección radial; las equipotenciales (perpendiculares a $f$, §8.4) son semirrectas por el origen, y la que pasa por $(1,1)$ es $y=x$, $x>0$.

</details>

</details>

<details>
<summary>⚪ <strong>8.F (2024-07-30 T2b)</strong> — Determinar las líneas de campo de F(x,y) = (−x, 2y − 4x²).</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — EDO de las líneas de campo** ($x\neq0$):

$$
\frac{dy}{dx}=\frac QP=\frac{2y-4x^2}{-x}\quad\Longleftrightarrow\quad y'+\frac2x\,y=4x\qquad\text{(lineal de primer orden).}
$$

**Paso 2 — factor integrante** $\mu=e^{\int\frac2x dx}=x^2$: $(x^2y)'=4x^3$ ⇒ $x^2y=x^4+C$.

$$
y=x^2+\frac{C}{x^2}
$$

**Paso 3 — lo que se perdió al dividir por $x$.** Sobre el eje $y$ el campo es $F(0,y)=(0,2y)$, vertical: la recta $x=0$ también es línea de campo.

**Verificación:** $y'=2x-\dfrac{2C}{x^3}$ y $-\dfrac2x y+4x=-2x-\dfrac{2C}{x^3}+4x$ ✓.

</details>

</details>

Los V/F de campos conservativos (`2025-12-16 T1b`, `2026-07-28 T2b`, `2026-09-29 T2b`) están en §14.

---

## 9. El gradiente es perpendicular al conjunto de nivel (2 veces)

### 9.1 Texto modelo: curva de nivel y cuándo vale la perpendicularidad (`2025-02-18 T2a`)

> Sea $f:D\subseteq\mathbb R^2\to\mathbb R$ y $C\in\mathbb R$. La **curva (conjunto) de nivel $C$** de $f$ es $L_C=\{(x,y)\in D:\ f(x,y)=C\}$.
>
> Si $f$ es de clase $C^1$ en un entorno de $(x_0,y_0)\in L_C$ y $\nabla f(x_0,y_0)\neq\bar0$, entonces $\nabla f(x_0,y_0)$ es **perpendicular** a $L_C$ en $(x_0,y_0)$, es decir, a la recta tangente a $L_C$ en ese punto.

Por qué las dos condiciones: con $\nabla f(x_0,y_0)\neq\bar0$ y $f\in C^1$, el teorema de la función implícita (§4) asegura que cerca del punto $L_C$ es una curva regular, con recta tangente; y un vector nulo no es perpendicular a nada. En $\mathbb R^3$ es igual: $\nabla F(P_0)\neq\bar0$ es normal a la superficie de nivel, y de ahí sale la ecuación del plano tangente.

### 9.2 Texto modelo: la demostración (`2025-12-09 T1a`)

> **Hipótesis:** $F:\mathbb R^3\to\mathbb R$ diferenciable; $\gamma:I\to\mathbb R^3$ derivable, con $F\big(\gamma(u)\big)=k$ constante para todo $u\in I$.
> **Tesis:** la dirección de crecimiento más rápido de $F$ en $\gamma(u)$ es ortogonal al vector tangente $\gamma'(u)$.
>
> **Paso 1.** Sea $h(u)=F\big(\gamma(u)\big)$. Como $h$ es constante, $h'(u)=0$.
> **Paso 2 (regla de la cadena).** $h'(u)=\nabla F\big(\gamma(u)\big)\cdot\gamma'(u)$.
> **Paso 3.** De 1 y 2: $\nabla F\big(\gamma(u)\big)\cdot\gamma'(u)=0$, o sea $\nabla F\perp\gamma'(u)$.
> **Paso 4.** Como $F$ es diferenciable, $F'(X,\check u)=\nabla F(X)\cdot\check u=\lVert\nabla F(X)\rVert\cos\theta$, que es máxima cuando $\theta=0$: la dirección de crecimiento más rápido es la de $\nabla F$. Por el Paso 3, esa dirección es ortogonal a la tangente a la curva. $\blacksquare$

**Versión mínima:** "$F(\gamma(u))=k$ ⇒ derivando con la regla de la cadena $\nabla F(\gamma(u))\cdot\gamma'(u)=0$ ⇒ $\nabla F\perp\gamma'$; y $\nabla F$ es la dirección de máximo crecimiento porque $F'(X,\check u)=\lVert\nabla F\rVert\cos\theta$."

**Errores que lo invalidan:** no pedir $\nabla f\neq\bar0$; decir "perpendicular a la curva" sin hablar de la tangente; saltear el Paso 4 cuando el enunciado habla de "crecimiento más rápido".

### Ejemplo guiado: `2025-12-09 T1b`

**Enunciado.** Comprobar el resultado para $F=3x^2y-3yz$ y $\gamma(u)=(u,-u^2,u^2)$ en el punto $(2,-4,4)$.

**Paso 1 — $F$ es constante sobre la curva.** $F\big(\gamma(u)\big)=3u^2(-u^2)-3(-u^2)(u^2)=-3u^4+3u^4=0$ ✓.

**Paso 2 — el punto.** $(2,-4,4)=\gamma(2)$.

**Paso 3 — los dos vectores.** $\nabla F=(6xy,\ 3x^2-3z,\ -3y)$ ⇒ $\nabla F(2,-4,4)=(-48,\ 0,\ 12)$. $\gamma'(u)=(1,-2u,2u)$ ⇒ $\gamma'(2)=(1,-4,4)$.

**Paso 4 — producto escalar.** $(-48,0,12)\cdot(1,-4,4)=-48+0+48=0$ ✓: la dirección de crecimiento más rápido es ortogonal a la tangente.

### Tu turno 9

<details>
<summary>🟠 <strong>9.A (2025-02-18 T2b)</strong> — Hallar la recta de R² perpendicular a la curva de nivel 1 de z = f(x,y) en (0,0), con f definida implícitamente por z³ + y + e^(xz) − 2 = 0.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — el punto.** Con $x=y=0$: $z^3+0+1-2=0$ ⇒ $z=1$. Entonces $f(0,0)=1$: el $(0,0)$ está en la curva de nivel $1$ ✓.

**Paso 2 — función implícita.** $G=z^3+y+e^{xz}-2\in C^1$; $G(0,0,1)=0$; $G'_z=3z^2+xe^{xz}$ ⇒ $G'_z(0,0,1)=3\neq0$ ✓. $G'_x=ze^{xz}$ ⇒ $1$; $G'_y=1$.

$$
\nabla f(0,0)=\left(-\frac13,\,-\frac13\right)\neq\bar0 .
$$

**Paso 3.** La perpendicular a la curva de nivel en $(0,0)$ tiene la dirección del gradiente, $(1,1)$:

$$
(x,y)=\lambda(1,1)\quad\Longleftrightarrow\quad y=x .
$$

</details>

</details>

---

## 10. Cambio de variables en integrales dobles y coordenadas polares (3 veces)

**La idea en criollo.** Cambiar de variables es deformar la región para que quede más simple (un rectángulo). Al deformar, los pedacitos de área se estiran o se achican, y el factor que lo corrige es el módulo del jacobiano.

### 10.1 Texto modelo: el teorema (`2024-12-17 T2a`, `2025-09-25 T2a`)

> Sea $T:D^*\subset\mathbb R^2_{uv}\to D\subset\mathbb R^2_{xy}$, $T(u,v)=\big(x(u,v),\,y(u,v)\big)$, una transformación de clase **$C^1$**, **biyectiva** entre $D^*$ y $D$, con **jacobiano no nulo** en $D^*$ (salvo, a lo sumo, en un conjunto de área nula como la frontera):
>
> $$
> J(u,v)=\frac{\partial(x,y)}{\partial(u,v)}=\begin{vmatrix}x'_u&x'_v\\ y'_u&y'_v\end{vmatrix}\neq0 .
> $$
>
> Si $f:D\to\mathbb R$ es continua (integrable en $D$), entonces
>
> $$
> \iint_Df(x,y)\,dx\,dy=\iint_{D^*}f\big(x(u,v),\,y(u,v)\big)\,\lvert J(u,v)\rvert\,du\,dv .
> $$

### 10.2 Texto modelo: coordenadas polares y su jacobiano (`2026-03-03 T2a`)

> Las coordenadas polares describen un punto del plano por su distancia al origen $\rho\ge0$ y el ángulo $\varphi\in[0,2\pi)$ que forma con el semieje $x^+$:
>
> $$
> x=\rho\cos\varphi,\qquad y=\rho\operatorname{sen}\varphi,\qquad x^2+y^2=\rho^2 .
> $$
>
> $$
> J=\begin{vmatrix}x'_\rho&x'_\varphi\\ y'_\rho&y'_\varphi\end{vmatrix}=\begin{vmatrix}\cos\varphi&-\rho\operatorname{sen}\varphi\\ \operatorname{sen}\varphi&\rho\cos\varphi\end{vmatrix}=\rho\cos^2\varphi+\rho\operatorname{sen}^2\varphi=\rho .
> $$
>
> Entonces $\lvert J\rvert=\rho$ y $dx\,dy=\rho\,d\rho\,d\varphi$. El cambio conviene cuando la región está limitada por circunferencias centradas en el origen y rectas por el origen (queda un rectángulo en $\rho,\varphi$) o cuando el integrando depende de $x^2+y^2$.

(Algunos finales llaman $\theta$ al ángulo y $r$ al radio: es lo mismo.)

### 10.3 Por qué cada hipótesis

- **Biyectiva:** cada punto de $D$ se cuenta una sola vez.
- **$C^1$:** para que exista el jacobiano y sea continuo.
- **$J\neq0$:** la transformación no aplasta área. En polares $J=\rho$ se anula solo en $\rho=0$ (un punto, área nula): no molesta.
- **Módulo:** un área no puede ser negativa; el signo de $J$ solo dice si la transformación invierte la orientación.
- Con $f\equiv1$: $\text{área}(D)=\iint_{D^*}\lvert J\rvert\,du\,dv$. Si $T$ es lineal, $J$ es constante y $\text{área}(D)=\lvert J\rvert\cdot\text{área}(D^*)$.

### 10.4 Versión mínima

"Con $(x,y)=T(u,v)$ de clase $C^1$, biyectiva y con jacobiano $J\neq0$: $\iint_Df(x,y)\,dx\,dy=\iint_{D^*}f(x(u,v),y(u,v))\,\lvert J\rvert\,du\,dv$. En polares $\lvert J\rvert=\rho$."

### 10.5 Errores que lo invalidan

- Olvidar el módulo, o poner el jacobiano de la transformación inversa.
- Olvidar la $\rho$ en polares.
- En "área$(D^*)$ dada área$(D)$": multiplicar en lugar de dividir. Fijate quién es función de quién: si $(x,y)=T(u,v)$, entonces $\text{área}(D)=\lvert J\rvert\,\text{área}(D^*)$.
- Al pasar una integral de polares a cartesianas: olvidar que $\rho^2\operatorname{sen}\theta\,d\rho\,d\theta$ ya incluye el jacobiano ($\rho^2\operatorname{sen}\theta=\rho\operatorname{sen}\theta\cdot\rho$).

### Ejemplo guiado: `2026-03-03 T2b`

**Enunciado.** Plantear $\displaystyle\iint_D\sqrt{x^2+y^2}\,dx\,dy$ en cartesianas y en polares, con $D:\ x^2+y^2\le4\ \wedge\ y\ge x$.

![Regiones de los incisos b de cambio de variables: sector (2024-12-17), disco corrido bajo la recta (2025-02-11) y semidisco sobre la recta y = x (2026-03-03)](../img/07-fig3-regiones-cambio-variables.png)

**Paso 1 — la región.** Disco de radio $2$, la mitad que queda por encima de la recta $y=x$. La recta corta a la circunferencia en $(\sqrt2,\sqrt2)$ y $(-\sqrt2,-\sqrt2)$.

**Paso 2 — polares.** $y\ge x$ es $\varphi\in\left[\tfrac\pi4,\tfrac{5\pi}4\right]$; $\rho\in[0,2]$; $\sqrt{x^2+y^2}=\rho$; $dx\,dy=\rho\,d\rho\,d\varphi$:

$$
\int_{\pi/4}^{5\pi/4}\!\!\int_0^2\rho\cdot\rho\,d\rho\,d\varphi .
$$

**Paso 3 — cartesianas** (integrando primero en $y$). Para $x\in[-2,-\sqrt2]$ la franja vertical va de circunferencia a circunferencia; para $x\in[-\sqrt2,\sqrt2]$ va de la recta a la circunferencia:

$$
\int_{-2}^{-\sqrt2}\!\!\int_{-\sqrt{4-x^2}}^{\sqrt{4-x^2}}\sqrt{x^2+y^2}\,dy\,dx+\int_{-\sqrt2}^{\sqrt2}\!\!\int_{x}^{\sqrt{4-x^2}}\sqrt{x^2+y^2}\,dy\,dx .
$$

Piden plantear. Para autocorregirte: las dos dan $\pi\cdot\dfrac83=\dfrac{8\pi}{3}$ (verificado numéricamente en cartesianas).

### Tu turno 10

<details>
<summary>🟠 <strong>10.A (2025-09-25 T2b)</strong> — Mediante el cambio (x,y) = (u + 2v, 2u + v), D (plano xy) se transforma en D* (plano uv). Calcular Área(D*) sabiendo que Área(D) = 12.</summary>

<details>
<summary><strong>Resolución</strong></summary>

$$
J=\begin{vmatrix}x'_u&x'_v\\ y'_u&y'_v\end{vmatrix}=\begin{vmatrix}1&2\\ 2&1\end{vmatrix}=1-4=-3\qquad\Rightarrow\qquad\lvert J\rvert=3 .
$$

La transformación es lineal, biyectiva ($J\neq0$) y $C^1$. Por el teorema con $f\equiv1$:

$$
\text{Área}(D)=\iint_{D^*}\lvert J\rvert\,du\,dv=3\cdot\text{Área}(D^*)\qquad\Rightarrow\qquad\text{Área}(D^*)=\frac{12}{3}=4 .
$$

Reciclado del T1 del 2º parcial `2016-07-06` (ahí el dato era área $6$ y daba $2$).

</details>

</details>

<details>
<summary>🟠 <strong>10.B (2024-12-17 T2b)</strong> — Dada la integral de x = −1 a 0 de la integral de y = −x a √(2 − x²) de dy dx: graficar la región, plantearla en polares, calcularla por el sistema más conveniente e interpretar geométricamente el resultado.</summary>

<details>
<summary><strong>Resolución</strong></summary>

$$
\int_{-1}^{0}dx\int_{-x}^{\sqrt{2-x^2}}dy
$$

**Paso 1 — región** (primer panel de la figura). $-1\le x\le0$; por abajo la recta $y=-x$, por arriba la circunferencia $x^2+y^2=2$ (radio $\sqrt2$). Se cortan en $(-1,1)$. Es el **sector circular** entre el semieje $y^+$ ($\varphi=\tfrac\pi2$) y la recta $y=-x$ ($\varphi=\tfrac{3\pi}4$).

**Paso 2 — polares.**

$$
\int_{\pi/2}^{3\pi/4}\!\!\int_0^{\sqrt2}\rho\,d\rho\,d\varphi=\frac\pi4\cdot\left[\frac{\rho^2}{2}\right]_0^{\sqrt2}=\frac\pi4\cdot1=\frac\pi4 .
$$

**Paso 3 — interpretación.** El integrando es $1$: la integral es el **área** de la región, un sector de ángulo $\tfrac\pi4$ (un octavo) del círculo de radio $\sqrt2$: $\tfrac18\cdot\pi(\sqrt2)^2=\tfrac\pi4$ ✓. (En cartesianas da lo mismo, verificado.)

</details>

</details>

<details>
<summary>🟠 <strong>10.C (2025-02-11 T2a y T2b)</strong> — Graficar el conjunto de integración de la integral de θ = 0 a π/4 de la integral de ρ = 0 a 2·sen θ de ρ²·sen θ dρ dθ, y expresarla en coordenadas cartesianas.</summary>

<details>
<summary><strong>Resolución</strong></summary>

$$
\int_0^{\pi/4}\left(\int_0^{2\operatorname{sen}\theta}\rho^2\operatorname{sen}\theta\,d\rho\right)d\theta
$$

**Paso 1 — la región.** $\rho\le2\operatorname{sen}\theta$ ⇒ $\rho^2\le2\rho\operatorname{sen}\theta$ ⇒ $x^2+y^2\le2y$ ⇒ $x^2+(y-1)^2\le1$: disco de centro $(0,1)$ y radio $1$. $0\le\theta\le\tfrac\pi4$: entre el semieje $x^+$ y la recta $y=x$. Es la parte del disco que queda **debajo de $y=x$** (segundo panel de la figura); recta y circunferencia se cortan en $(0,0)$ y $(1,1)$.

**Paso 2 — el integrando.** $\rho^2\operatorname{sen}\theta\,d\rho\,d\theta=(\rho\operatorname{sen}\theta)\cdot\rho\,d\rho\,d\theta=y\,dx\,dy$.

**Paso 3 — límites en cartesianas.** Para $x\in[0,1]$: desde el arco inferior de la circunferencia, $y=1-\sqrt{1-x^2}$, hasta la recta $y=x$:

$$
\int_0^1\!\!\int_{1-\sqrt{1-x^2}}^{x}y\,dy\,dx\qquad\left(\text{o bien }\int_0^1\!\!\int_{y}^{\sqrt{2y-y^2}}y\,dx\,dy\right).
$$

Para autocorregirte: las tres integrales valen $\dfrac\pi4-\dfrac23$.

</details>

</details>

Los V/F de integrales en cilíndricas (`2024-10-09 T2b`, `2025-12-16 T1a`, `2026-07-14 T2b`) están en §14.

---

## 11. Extremos: definiciones y criterio del Hessiano (5 veces, la última en 2025-05-20) — reserva

### 11.1 Textos modelo: las definiciones (`2024-07-30 T1a`, `2024-12-17 T1a`, `2025-02-25 T2a`, `2024-07-23 T2a`)

> Sea $f:D\subseteq\mathbb R^n\to\mathbb R$ y $X_0\in D$.
>
> - $f$ alcanza un **máximo local (relativo)** en $X_0$ si existe un entorno $E(X_0)$ tal que $f(X)\le f(X_0)$ para todo $X\in E(X_0)\cap D$. **Mínimo local:** lo mismo con $f(X)\ge f(X_0)$.
> - $f$ alcanza un **máximo absoluto (global)** en $X_0$ si $f(X)\le f(X_0)$ para **todo** $X\in D$. **Mínimo absoluto:** $f(X)\ge f(X_0)$ para todo $X\in D$.
> - El extremo es **estricto** si la desigualdad es estricta para todo $X\neq X_0$, y **amplio** si hay otros puntos donde vale la igualdad.
> - **Punto silla** (para $f:U\subset\mathbb R^2\to\mathbb R$ diferenciable, $X_0$ interior de $U$): $X_0$ es punto crítico, $\nabla f(X_0)=\bar0$, pero $f$ **no** alcanza extremo local en $X_0$: en todo entorno de $X_0$ hay puntos con $f(X)>f(X_0)$ y puntos con $f(X)<f(X_0)$.

La diferencia entre local y absoluto es una sola: "existe un entorno" contra "para todo el dominio".

### 11.2 Texto modelo: criterio del Hessiano (`2025-05-20 T1a`)

> Sea $f:\mathbb R^2\to\mathbb R$ de clase **$C^2$** en un entorno de $(x_0,y_0)$, con $\nabla f(x_0,y_0)=(0,0)$ (punto crítico). Sea
>
> $$
> H=\det\begin{pmatrix}f''_{xx}&f''_{xy}\\ f''_{xy}&f''_{yy}\end{pmatrix}(x_0,y_0)=f''_{xx}\,f''_{yy}-\big(f''_{xy}\big)^2 .
> $$
>
> - Si $H>0$ y $f''_{xx}(x_0,y_0)>0$: $f$ tiene un **mínimo local** en $(x_0,y_0)$.
> - Si $H>0$ y $f''_{xx}(x_0,y_0)<0$: **máximo local**.
> - Si $H<0$: **punto silla**.
> - Si $H=0$: el criterio **no decide**; se estudia el signo de $f(X)-f(X_0)$ cerca del punto.

Lo que se cita antes de usarlo (condición necesaria): si $f$ es diferenciable y tiene un extremo local en un punto **interior** $X_0$, entonces $\nabla f(X_0)=\bar0$.

**Versión mínima:** "Máximo local en $X_0$: $f(X)\le f(X_0)$ en un entorno de $X_0$; absoluto: en todo el dominio. Silla: $\nabla f(X_0)=\bar0$ y no es extremo. Hessiano: con $f\in C^2$ y $\nabla f=\bar0$, $H>0$ da extremo (mínimo si $f''_{xx}>0$, máximo si $f''_{xx}<0$), $H<0$ silla, $H=0$ no decide."

**Errores que lo invalidan:** definir máximo local con "para todo $X\in D$"; olvidar que el Hessiano se aplica **solo en puntos críticos** y con $f\in C^2$; decir "$H=0$ ⇒ no hay extremo"; usar el Hessiano donde $f$ no es derivable (raíces, módulos).

### Ejemplo guiado: `2025-05-20 T1b`

**Enunciado.** Hallar $a$ tal que $f(x,y)=(1+y^2)(x^3-2ax^2+10)$ tenga plano tangente horizontal en $(2,0,f(2,0))$; clasificar el extremo.

**Paso 1 — plano tangente horizontal ⇔ $\nabla f(2,0)=(0,0)$** ($f$ es polinómica, $C^\infty$, diferenciable).

$$
f'_x=(1+y^2)(3x^2-4ax)\ \Rightarrow\ f'_x(2,0)=12-8a=0\ \Rightarrow\ a=\tfrac32;\qquad f'_y=2y\,(x^3-2ax^2+10)\ \Rightarrow\ f'_y(2,0)=0\ \checkmark
$$

**Paso 2 — Hessiano** con $a=\tfrac32$, $f=(1+y^2)(x^3-3x^2+10)$:

$$
f''_{xx}=(1+y^2)(6x-6)\to6,\qquad f''_{yy}=2(x^3-3x^2+10)\to12,\qquad f''_{xy}=2y(3x^2-6x)\to0 .
$$

$H=6\cdot12-0=72>0$ y $f''_{xx}=6>0$.

**Respuesta:** $a=\tfrac32$; $f$ tiene un **mínimo local** en $(2,0)$, de valor $f(2,0)=6$.

### Tu turno 11

<details>
<summary>⚪ <strong>11.A (2024-07-23 T2b)</strong> — Mostrar que f(x,y) = x²·ln(y − 5) admite en (0,6) un punto silla.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — es punto crítico.** $f'_x=2x\ln(y-5)$ ⇒ $f'_x(0,6)=0$. $f'_y=\dfrac{x^2}{y-5}$ ⇒ $f'_y(0,6)=0$. Y $f(0,6)=0$.

**Paso 2 — el Hessiano no decide.** $f''_{xx}=2\ln(y-5)\to0$, $f''_{xy}=\dfrac{2x}{y-5}\to0$, $f''_{yy}=-\dfrac{x^2}{(y-5)^2}\to0$: $H=0$.

**Paso 3 — por definición.** Cerca de $(0,6)$, con $x\neq0$:

$$
f(x,6+h)=x^2\ln(1+h)\ \begin{cases}>0=f(0,6)&\text{si }h>0\\ <0=f(0,6)&\text{si }h<0\end{cases}
$$

En todo entorno de $(0,6)$ hay puntos donde $f>f(0,6)$ y puntos donde $f<f(0,6)$: no es extremo. Como además $\nabla f(0,6)=\bar0$, **es punto silla**. Es exactamente la respuesta oficial de cátedra (`resueltos/2024-07-23_respuestas-oficiales.pdf`).

</details>

</details>

<details>
<summary>⚪ <strong>11.B (2024-12-17 T1b)</strong> — Demostrar que f(x,y) = (x − y)⁴ + (y − 1)² presenta mínimo absoluto en (1,1). ¿Es estricto o amplio?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — por definición** (no hace falta el Hessiano, y además solo daría información local). $f(1,1)=0$, y para todo $(x,y)\in\mathbb R^2$:

$$
f(x,y)=(x-y)^4+(y-1)^2\ge0=f(1,1),
$$

porque es suma de una potencia cuarta y un cuadrado. Se cumple la definición de **mínimo absoluto** en $\mathbb R^2$.

**Paso 2 — estricto.** $f(x,y)=0$ ⇔ $x-y=0$ y $y-1=0$ ⇔ $(x,y)=(1,1)$. Para todo $(x,y)\neq(1,1)$ es $f(x,y)>f(1,1)$: el mínimo es **estricto**.

</details>

</details>

<details>
<summary>⚪ <strong>11.C (2025-02-25 T2b)</strong> — ¿Alcanza f(x,y) = 9 − √(4x² + 2y⁴) un extremo relativo en (0,0)?</summary>

<details>
<summary><strong>Resolución</strong></summary>

$f(0,0)=9$ y, para todo $(x,y)$, $\sqrt{4x^2+2y^4}\ge0$ ⇒ $f(x,y)\le9=f(0,0)$. Se cumple la definición de máximo en todo $\mathbb R^2$, en particular en cualquier entorno del origen.

**Respuesta: sí**, un **máximo relativo** (que además es absoluto y estricto, porque la raíz se anula solo en $(0,0)$).

**Ojo:** acá no se puede usar el Hessiano: $f(x,0)=9-2\lvert x\rvert$ no es derivable en $x=0$, así que no existe $f'_x(0,0)$. Los extremos también pueden estar donde $f$ no es diferenciable; se decide con la definición.

</details>

</details>

<details>
<summary>⚪ <strong>11.D (2024-07-30 T1b)</strong> — Hallar los puntos de máximo local y de silla de f(x,y) = x² − cos(y) en D: π/2 &lt; y &lt; 3π/2.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — puntos críticos** ($D$ es abierto: todos sus puntos son interiores). $f'_x=2x=0$ ⇒ $x=0$. $f'_y=\operatorname{sen}y=0$ con $\tfrac\pi2<y<\tfrac{3\pi}2$ ⇒ $y=\pi$. Único punto crítico: $(0,\pi)$.

**Paso 2 — Hessiano.** $f''_{xx}=2$, $f''_{yy}=\cos y\to\cos\pi=-1$, $f''_{xy}=0$ ⇒ $H=-2<0$.

**Respuesta:** $(0,\pi)$ es **punto silla** (con $f(0,\pi)=1$) y **no hay máximos locales** en $D$: el único punto crítico es silla, y un máximo local en un abierto tiene que ser punto crítico.

</details>

</details>

Los V/F de extremos (`2024-03-05 T1b`, `2024-07-23 T1b`, `2025-07-15 T1b`, `2025-07-29 T1b`, `2026-07-14 T2a`) están en §14.

---

## 12. Punto regular de una curva y de una superficie parametrizada (3 veces, la última en 2025-02-11) — reserva

### 12.1 Textos modelo (`2024-10-09 T1a`, `2024-05-10 T2`, `2025-02-11 T1a`)

> **Curva.** Sea $C\subset\mathbb R^3$ la curva imagen de una función vectorial continua $g:[a,b]\to\mathbb R^3$ (su parametrización). $P_0=g(t_0)$ es un **punto regular** de $C$ si $g$ es derivable en $t_0$ y $g'(t_0)\neq\bar0$. En ese caso $g'(t_0)$ es un vector tangente y $C$ admite **recta tangente** en $P_0$: $X=P_0+\lambda\,g'(t_0)$. ($P_0$ es **simple** si corresponde a un único valor del parámetro.)
>
> **Superficie parametrizada.** Es la imagen $S$ de una función vectorial continua $F:D\subseteq\mathbb R^2\to\mathbb R^3$, $F(u,v)=\big(x(u,v),\,y(u,v),\,z(u,v)\big)$. $P_0=F(u_0,v_0)$ es un **punto regular** de $S$ si $F$ es diferenciable en $(u_0,v_0)$ y
>
> $$
> F'_u(u_0,v_0)\times F'_v(u_0,v_0)\neq\bar0 .
> $$
>
> Ese producto vectorial es un vector **normal** a $S$ en $P_0$, y $S$ admite ahí **plano tangente** y recta normal.

**Por qué:** si $g'(t_0)=\bar0$ no hay dirección tangente; si $F'_u\times F'_v=\bar0$, los vectores $F'_u$ y $F'_v$ son paralelos (o nulos) y no generan un plano.

**Versión mínima:** "Punto regular de una curva $g(t)$: $g'(t_0)\neq\bar0$ (hay recta tangente). Punto regular de una superficie $F(u,v)$: $F'_u\times F'_v\neq\bar0$ en el punto (hay plano tangente, con ese vector como normal)."

**Errores que lo invalidan:** evaluar en el punto $(x,y,z)$ en lugar de hallar primero los parámetros $t_0$ o $(u_0,v_0)$ que lo producen; no verificar que el punto pertenece a la curva o superficie (las tres coordenadas).

### Ejemplo guiado: `2025-02-11 T1b`

**Enunciado.** $R_0$ es la recta normal en $A=(2,1,3)$ a la superficie $S:\ X=(2u^2,\ v-u,\ v+u)$. ¿Corta al plano $x+y=z+5$? Hallar el punto.

**Paso 1 — parámetros de $A$.** $v-u=1$ y $v+u=3$ ⇒ $v=2$, $u=1$; verifico la primera: $2u^2=2$ ✓.

**Paso 2 — normal.** $X'_u=(4u,-1,1)\to(4,-1,1)$; $X'_v=(0,1,1)$.

$$
X'_u\times X'_v=\begin{vmatrix}\check i&\check j&\check k\\ 4&-1&1\\ 0&1&1\end{vmatrix}=(-2,\,-4,\,4)\neq\bar0\quad\Rightarrow\quad A\text{ es punto regular.}
$$

**Paso 3 — recta normal e intersección.** Uso la dirección $(1,2,-2)$: $R_0:\ (x,y,z)=(2+\lambda,\ 1+2\lambda,\ 3-2\lambda)$. En el plano: $(2+\lambda)+(1+2\lambda)=(3-2\lambda)+5$ ⇒ $5\lambda=5$ ⇒ $\lambda=1$.

**Respuesta:** sí, lo corta en $(3,3,1)$ (verificación: $3+3=1+5$ ✓). Coincide con la resolución manuscrita del `2025-02-11`.

### Tu turno 12

<details>
<summary>⚪ <strong>12.A (2024-05-10 T2b)</strong> — Siendo F(u,v) = (u − v, u + v, 2u² + 2v²) la parametrización de una superficie Σ, analizar si (1,1,2) es punto regular de Σ.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — parámetros.** $u-v=1$, $u+v=1$ ⇒ $u=1$, $v=0$; tercera coordenada: $2\cdot1+0=2$ ✓. El punto es $F(1,0)$.

**Paso 2.** $F'_u=(1,1,4u)$, $F'_v=(-1,1,4v)$, $F$ es $C^1$ (polinómica).

$$
F'_u\times F'_v=(4v-4u,\ -4v-4u,\ 2)\ \xrightarrow{(1,0)}\ (-4,-4,2)\neq\bar0 .
$$

**Respuesta:** sí, $(1,1,2)$ es punto regular de $\Sigma$; el plano tangente es $-4(x-1)-4(y-1)+2(z-2)=0$. Es lo que hizo el examen corregido (inciso marcado como correcto).

</details>

</details>

<details>
<summary>⚪ <strong>12.B (2024-10-09 T1b)</strong> — ¿Es P₀ = (4, −4, 3) punto regular de la curva imagen de f(t) = (t³ + 3t², t² + 4t, 3)?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — parámetro.** $t^2+4t=-4$ ⇒ $(t+2)^2=0$ ⇒ $t_0=-2$ (único). Verifico: $(-2)^3+3(-2)^2=-8+12=4$ ✓.

**Paso 2.** $f'(t)=(3t^2+6t,\ 2t+4,\ 0)$ ⇒ $f'(-2)=(12-12,\ -4+4,\ 0)=(0,0,0)$.

**Respuesta: no.** $f'(t_0)=\bar0$: con esta parametrización no hay vector tangente en $P_0$, así que $P_0$ no es punto regular de la curva (la curva tiene ahí un pico).

</details>

</details>

El V/F de punto regular y simple (`2025-05-20 T2a`) está en §14.

---

## 13. Regla de la cadena en forma matricial (1 vez, `2024-12-03 T1a`) — reserva

### 13.1 Texto modelo

> Sean $g:A\subseteq\mathbb R^n\to\mathbb R^m$ **diferenciable en $X_0$** (punto interior de $A$) y $f:B\subseteq\mathbb R^m\to\mathbb R^p$ **diferenciable en $Y_0=g(X_0)$** (punto interior de $B$). Entonces la función compuesta $h=f\circ g$ es diferenciable en $X_0$ y su matriz jacobiana es el producto de las matrices jacobianas:
>
> $$
> Dh(X_0)=Df\big(g(X_0)\big)\cdot Dg(X_0)\qquad(p\times n)=(p\times m)\cdot(m\times n).
> $$

Casos que se usan: $h(u)=F(\gamma(u))$ ⇒ $h'(u)=\nabla F(\gamma(u))\cdot\gamma'(u)$ (demostraciones de §8.2 y §9.2); $h(x,y)=f\big(u(x,y),v(x,y)\big)$ ⇒ $\nabla h=\nabla f(u,v)\cdot Dg$, o sea $h'_x=f'_u\,u'_x+f'_v\,v'_x$ y $h'_y=f'_u\,u'_y+f'_v\,v'_y$.

**Versión mínima:** "$g$ diferenciable en $X_0$ y $f$ diferenciable en $g(X_0)$ ⇒ $f\circ g$ diferenciable en $X_0$ y $D(f\circ g)(X_0)=Df(g(X_0))\cdot Dg(X_0)$."

**Errores que lo invalidan:** evaluar $Df$ en $X_0$ en lugar de en $g(X_0)$ (el punto **imagen**); invertir el orden del producto; pedir solo "derivables" (hace falta diferenciables).

### Tu turno 13

<details>
<summary>⚪ <strong>13.A (2024-12-03 T1b)</strong> — Sea F(x,y,z) = φ(z/(xy)), con φ ∈ C¹ y xy ≠ 0. Demostrar que x·F'x + y·F'y + 2z·F'z = 0.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Sea $u(x,y,z)=\dfrac{z}{xy}$, diferenciable donde $xy\neq0$, y $\varphi\in C^1$: por la regla de la cadena $F=\varphi\circ u$ es diferenciable y $F'_x=\varphi'(u)\,u'_x$, etc.

$$
u'_x=-\frac{z}{x^2y},\qquad u'_y=-\frac{z}{xy^2},\qquad u'_z=\frac{1}{xy}.
$$

$$
x\,F'_x+y\,F'_y+2z\,F'_z=\varphi'(u)\left[-\frac{z}{xy}-\frac{z}{xy}+\frac{2z}{xy}\right]=\varphi'(u)\cdot0=0.\qquad\blacksquare
$$

</details>

</details>

El V/F que usa la regla de la cadena (`2025-07-15 T1a`) está en §14.

---

## 14. Cómo se contesta un V/F, y los 29 V/F de los 26 finales

### 14.1 Qué es un V/F en este final

En 15 de los 26 finales hubo al menos un V/F dentro de los teóricos, y en 13 un T completo fueron dos V/F. Son **29 en total: 15 verdaderos y 14 falsos**, así que no hay sesgo para adivinar. Y adivinar no sirve: **el veredicto sin justificación no suma**. Lo que se corrige es la justificación.

No piden memoria: casi todos son un ejercicio corto de práctica (una cuenta de 5 a 10 renglones) disfrazado de afirmación; el único que pide una demostración es E2. Los tipos:

| Tipo de afirmación | Cuántos | Cómo se contesta |
|---|---|---|
| "Tal cuenta da tal valor / es positiva / es nula" (circulación, flujo, derivada direccional), "tal campo es conservativo", "tal identidad se cumple" | 10 | Hacé la cuenta con el teorema que corresponda y compará. Si es falso, **escribí cuánto da de verdad**. |
| "Tal integral calcula tal volumen o tal integral triple" | 3 | Planteá **tu** integral (perfil $r$–$z$, intersección) y compará los límites uno por uno. |
| Geometría: plano tangente, recta normal, punto regular, perpendicular o paralelo | 5 | Sacá los **dos vectores** (normal y director) y compará: paralelos ⇔ proporcionales; perpendiculares ⇔ producto escalar $0$. |
| "Tal función tiene / no tiene extremo, límite, es diferenciable" | 7 | Definición o criterio (Hessiano, acotado por infinitésimo, cociente incremental). |
| "Tal función es solución / tal EDO es la de la familia / tales familias son ortogonales" | 4 | Reemplazá y verificá; o derivá y eliminá la constante. |

### 14.2 La receta (8 a 10 minutos por V/F)

**Paso 1 — traducí.** ¿Qué objeto hay que calcular y con qué teorema? Escribilo: "Uso Green porque la curva es cerrada y $f\in C^1$".

**Paso 2 — hipótesis.** Una línea: clase del campo, curva cerrada, punto que pertenece a la superficie, etc. En un V/F las hipótesis son parte de la justificación.

**Paso 3 — la cuenta.** Completa, aunque sea corta.

**Paso 4 — veredicto + frase.** "**FALSO**: la circulación vale $0$, no $3\sqrt2$." El veredicto va en mayúsculas o subrayado, y la frase dice con qué número o qué propiedad lo decidiste.

Tres reglas:

- **Verdadero general** ("todo campo diferenciable…") se **demuestra**; un ejemplo no prueba nada.
- **Falso** se prueba con **un contraejemplo concreto** o con la cuenta que da otro valor. Un contraejemplo alcanza.
- Si el enunciado no aclara algo (orientación, centro), **decí qué suponés** y, si podés, mostrá que con la otra opción el veredicto no cambia.

Leyenda: 🔴 2026 · 🟠 2025 · ⚪ 2024. El enunciado va en el título; adentro, el veredicto y la justificación que hay que dejar escrita. Tapá la respuesta, contestá en papel y después abrí.

### 14.3 A. Circulación, Green, Stokes y campos conservativos (6)

<details>
<summary>🔴 <strong>A1 (2026-09-29 T2b)</strong> — V/F: el campo f: R² − {(0,0)} → R², f(x,y) = (2x/√(2x²+y²), y/√(2x²+y²)), es conservativo.</summary>

**Verdadero.** Propongo $\varphi(x,y)=\sqrt{2x^2+y^2}$, que es $C^1$ en $\mathbb R^2-\{(0,0)\}$ (el radicando es positivo ahí). Derivo:

$$
\varphi'_x=\frac{4x}{2\sqrt{2x^2+y^2}}=\frac{2x}{\sqrt{2x^2+y^2}},\qquad \varphi'_y=\frac{2y}{2\sqrt{2x^2+y^2}}=\frac{y}{\sqrt{2x^2+y^2}} .
$$

$\nabla\varphi=f$ en todo el dominio: $f$ es un campo de gradientes, o sea, conservativo.

**Ojo:** el dominio tiene un agujero (no es simplemente conexo), así que **no alcanza** con mostrar $Q'_x=P'_y$: hay que exhibir el potencial (§8.3 y §8.5). Cómo se encuentra: $\int\frac{2x}{\sqrt{2x^2+y^2}}\,dx=\sqrt{2x^2+y^2}+c(y)$, y al derivar respecto de $y$ sale $c'(y)=0$.

</details>

<details>
<summary>🔴 <strong>A2 (2026-07-28 T2b)</strong> — V/F: la circulación de f = (x², 1, z) por el triángulo A=(0,0,0), B=(1,1,0), C=(0,0,1) recorrido A→B→C→A es nula.</summary>

**Verdadero.** $f\in C^1(\mathbb R^3)$ y

$$
\operatorname{rot}f=\big(R'_y-Q'_z,\ P'_z-R'_x,\ Q'_x-P'_y\big)=(0-0,\ 0-0,\ 0-0)=\bar0 .
$$

Por Stokes, la circulación por el borde del triángulo es el flujo del rotor a través del triángulo: $0$. Otra forma: $f=\nabla\varphi$ con $\varphi=\tfrac{x^3}{3}+y+\tfrac{z^2}{2}$, y la circulación de un campo de gradientes por una curva cerrada es $0$.

</details>

<details>
<summary>🔴 <strong>A3 (2026-02-10 T2b)</strong> — V/F: la circulación de f = (y, −x) por la semicircunferencia de radio 3, y ≥ 0, es 24π.</summary>

**Falso.** Parametrizo (centro en el origen, antihoraria): $\gamma(t)=(3\cos t,\,3\operatorname{sen}t)$, $0\le t\le\pi$, $\gamma'(t)=(-3\operatorname{sen}t,\,3\cos t)$.

$$
f(\gamma(t))\cdot\gamma'(t)=(3\operatorname{sen}t)(-3\operatorname{sen}t)+(-3\cos t)(3\cos t)=-9\quad\Rightarrow\quad\int_C f\cdot ds=\int_0^\pi-9\,dt=-9\pi .
$$

En el otro sentido da $+9\pi$. En ningún caso $24\pi$.

⚠ El enunciado no dice orientación ni si la curva incluye el diámetro. No cambia nada: sobre $y=0$ es $f\cdot ds=y\,dx=0$, así que la curva cerrada también da $\mp9\pi$ (por Green: $Q'_x-P'_y=-2$ y el área es $\tfrac{9\pi}{2}$).

</details>

<details>
<summary>🟠 <strong>A4 (2025-12-16 T1b)</strong> — V/F: la circulación de f = (cos(x²) + y², sen(y²) + 2xy) por cualquier circunferencia de radio r es nula.</summary>

**Verdadero.** $f\in C^1(\mathbb R^2)$, $Q'_x=2y$ y $P'_y=2y$. Por Green, para cualquier circunferencia $C$ (cerrada, simple, regular) que encierra el disco $D$:

$$
\oint_{C^+}f\cdot ds=\iint_D\big(Q'_x-P'_y\big)\,dx\,dy=\iint_D 0\,dx\,dy=0 ,
$$

y en sentido horario también ($-0=0$). Otra forma: $Q'_x=P'_y$ en $\mathbb R^2$, simplemente conexo ⇒ $f$ es conservativo ⇒ circulación nula por toda curva cerrada.

</details>

<details>
<summary>🟠 <strong>A5 (2025-05-20 T2b)</strong> — V/F: con g &gt; 0, g ∈ C¹, la circulación de f = (y·g(x), y², z²) por el borde de S: x + y + z = 4 (1er octante), orientado (4,0,0) → (0,0,4) → (0,4,0), es positiva.</summary>

**Verdadero.** $f\in C^1$; uso Stokes.

**Paso 1 — rotor.** $\operatorname{rot}f=\big(0-0,\ 0-0,\ 0-g(x)\big)=(0,0,-g(x))$.

**Paso 2 — normal inducida.** Con $A=(4,0,0)$, $B=(0,0,4)$, $C=(0,4,0)$: $(B-A)\times(C-A)=(-4,0,4)\times(-4,4,0)=(-16,-16,-16)$. El recorrido $A\to B\to C$ induce la normal que apunta como $(-1,-1,-1)$ (hacia el origen).

**Paso 3 — flujo del rotor.** Parametrizo $S$ por $(x,y)$ sobre el triángulo $T:\ x\ge0,\ y\ge0,\ x+y\le4$; con esa orientación $\check n\,d\sigma=(-1,-1,-1)\,dx\,dy$:

$$
\oint_C f\cdot ds=\iint_T(0,0,-g(x))\cdot(-1,-1,-1)\,dx\,dy=\iint_T g(x)\,dx\,dy>0\quad\text{porque }g>0 .
$$

</details>

<details>
<summary>⚪ <strong>A6 (2024-03-05 T1a)</strong> — V/F: la circulación de f = (y² − g(y−x), y² + g(y−x)), g ∈ C¹, por la frontera de D: x ≥ y², x ≤ 2 − y², recorrida en sentido negativo, es 3√2.</summary>

**Falso.** $f\in C^1$ y la frontera de $D$ es cerrada, simple y regular a trozos: uso Green.

$$
Q'_x=-g'(y-x),\qquad P'_y=2y-g'(y-x)\quad\Rightarrow\quad Q'_x-P'_y=-2y .
$$

$D:\ y^2\le x\le2-y^2$, $-1\le y\le1$, es simétrica respecto del eje $x$ y el integrando es impar en $y$:

$$
\iint_D-2y\,dx\,dy=\int_{-1}^{1}-2y\,(2-2y^2)\,dy=0 .
$$

La circulación vale $0$ en cualquier sentido, no $3\sqrt2$. Coincide con la resolución de `resueltos/2024-03-05_resuelto.pdf`.

</details>

### 14.4 B. Flujo y Gauss (2)

<details>
<summary>🔴 <strong>B1 (2026-12-01 T2b)</strong> — V/F: el flujo de f = (0, 0, x²) a través de S, la porción del plano x + y + z = 4 en el primer octante, es negativo si S se orienta con normales de tercera componente negativa.</summary>

**Verdadero.** $S$: $z=4-x-y$ sobre $T:\ x\ge0,\ y\ge0,\ x+y\le4$. El vector normal $(-z'_x,-z'_y,1)=(1,1,1)$ tiene tercera componente positiva; la orientación pedida es la opuesta: $\check n\,d\sigma=(-1,-1,-1)\,dx\,dy$.

$$
\iint_S f\cdot\check n\,d\sigma=\iint_T(0,0,x^2)\cdot(-1,-1,-1)\,dx\,dy=-\int_0^4x^2(4-x)\,dx=-\left[\tfrac{4x^3}{3}-\tfrac{x^4}{4}\right]_0^4=-\tfrac{64}{3}<0 .
$$

Sin cuentas también sale: $f\cdot\check n$ tiene el signo de $x^2\cdot n_3\le0$ y no es idénticamente nulo.

</details>

<details>
<summary>⚪ <strong>B2 (2024-07-23 T1a)</strong> — V/F: el flujo de F = (x+y, y+z, x+z) por S: x² + y² + z² − 2z = 0 con z ≥ 1, normal de componente z positiva, vale π/2.</summary>

**Falso.** $S$ es la mitad superior de la esfera $x^2+y^2+(z-1)^2=1$: es **abierta**. La cierro con la tapa $D:\ z=1,\ x^2+y^2\le1$, con normal $(0,0,-1)$ (saliente del cuerpo).

**Paso 1 — Gauss en la semiesfera sólida $H$** ($F\in C^1$): $\operatorname{div}F=1+1+1=3$ ⇒ $\Phi_{S}+\Phi_{D}=3\cdot\text{vol}(H)=3\cdot\tfrac{2\pi}{3}=2\pi$.

**Paso 2 — tapa.** En $z=1$: $F\cdot(0,0,-1)=-(x+z)=-(x+1)$ ⇒ $\Phi_D=-\iint_{x^2+y^2\le1}(x+1)\,dx\,dy=-\pi$ (el término $x$ se anula por simetría).

**Paso 3.** $\Phi_S=2\pi-(-\pi)=3\pi\neq\tfrac\pi2$. (Verificado también con el cálculo directo: $3\pi$.)

</details>

### 14.5 C. "Esta integral en cilíndricas calcula…" (3)

Los tres son falsos y fallan en lo mismo: un límite de integración. Se resuelven dibujando el **perfil $r$–$z$** del cuerpo y buscando la intersección.

![Perfiles r–z de los tres V/F de integrales en cilíndricas: en verde el cuerpo real, en rojo lo que integra la propuesta](../img/07-fig4-vf-cilindricas.png)

<details>
<summary>🔴 <strong>C1 (2026-07-14 T2b)</strong> — V/F: ∫₀^{2π} ∫₀³ ∫_r^{√(9−r²)} r dz dr dθ calcula el volumen de V: x² + y² + z² ≤ 9, z ≥ √(x²+y²).</summary>

**Falso.** En cilíndricas $V$ es $r\le z\le\sqrt{9-r^2}$, que exige $r\le\sqrt{9-r^2}$ ⇔ $2r^2\le9$ ⇔ $r\le\tfrac{3}{\sqrt2}$. El cono y la esfera se cortan en $r=\tfrac{3}{\sqrt2}$, no en $r=3$. La integral correcta:

$$
\text{vol}(V)=\int_0^{2\pi}\!\!\int_0^{3/\sqrt2}\!\!\int_r^{\sqrt{9-r^2}}r\,dz\,dr\,d\theta=9\pi\,(2-\sqrt2)\approx16{,}6 .
$$

La propuesta, para $\tfrac{3}{\sqrt2}<r\le3$, integra con el límite inferior por encima del superior (aporte negativo). De hecho vale $2\pi\left[\int_0^3r\sqrt{9-r^2}\,dr-\int_0^3r^2\,dr\right]=2\pi(9-9)=0$: no puede ser un volumen.

</details>

<details>
<summary>🟠 <strong>C2 (2025-12-16 T1a)</strong> — V/F: el volumen de V: x² + y² + z² ≤ 12, x² + y² ≤ z es ∫₀^{2π} ∫₀^{√12} ∫_{r²}^{√(12−r²)} r dz dr dθ.</summary>

**Falso.** $V$ es $r^2\le z\le\sqrt{12-r^2}$. Intersección del paraboloide con la esfera: $z+z^2=12$ ⇒ $z=3$ ⇒ $r=\sqrt3$. El radio va de $0$ a $\sqrt3$, no a $\sqrt{12}$:

$$
\text{vol}(V)=\int_0^{2\pi}\!\!\int_0^{\sqrt3}\!\!\int_{r^2}^{\sqrt{12-r^2}}r\,dz\,dr\,d\theta=2\pi\left(8\sqrt3-\tfrac{45}{4}\right)\approx16{,}4 .
$$

La propuesta vale $2\pi\,(8\sqrt3-36)<0$: imposible para un volumen.

</details>

<details>
<summary>⚪ <strong>C3 (2024-10-09 T2b)</strong> — V/F: para V en el 1er octante con √(x²+y²) ≤ z, x² + y² ≤ 4, z ≤ 4, la integral ∭ x dx dy dz se calcula en cilíndricas como ∫₀^{π/2} ∫₀² ∫₀^r r² cos θ dz dr dθ.</summary>

**Falso.** El integrando está bien ($x\cdot\lvert J\rvert=r\cos\theta\cdot r$) y también $\theta\in[0,\tfrac\pi2]$ y $r\in[0,2]$. Falla $z$: el cuerpo está **arriba** del cono y debajo del plano, $r\le z\le4$; la propuesta integra $0\le z\le r$ (debajo del cono).

$$
\iiint_V x\,dV=\int_0^{\pi/2}\!\!\int_0^2\!\!\int_r^4r^2\cos\theta\,dz\,dr\,d\theta=\int_0^2r^2(4-r)\,dr=\tfrac{20}{3},\qquad\text{la propuesta da }\int_0^2r^3\,dr=4 .
$$

</details>

### 14.6 D. Plano tangente, recta normal y curvas (5)

<details>
<summary>🔴 <strong>D1 (2026-09-29 T2a)</strong> — V/F: la superficie x² + y² + z + sen(xz) − 1 = 0 tiene plano tangente paralelo al plano xy en el punto (0, 1, z₀).</summary>

**Falso.** Sea $F(x,y,z)=x^2+y^2+z+\operatorname{sen}(xz)-1$, $F\in C^1$.

**Paso 1 — el punto.** $F(0,1,z_0)=1+z_0-1=0$ ⇒ $z_0=0$.

**Paso 2 — normal.** $\nabla F=\big(2x+z\cos(xz),\ 2y,\ 1+x\cos(xz)\big)$ ⇒ $\nabla F(0,1,0)=(0,2,1)\neq\bar0$.

**Paso 3.** El plano tangente es paralelo al plano $xy$ ⇔ su normal es paralela a $(0,0,1)$. $(0,2,1)$ no lo es (segunda componente no nula). El plano tangente es $2(y-1)+z=0$, que no es horizontal.

</details>

<details>
<summary>🔴 <strong>D2 (2026-05-19 T2a)</strong> — V/F: el plano tangente a S: x³z + xy − xz² = −3 en (1, −1, 2) y la recta tangente a C: (t², 2t+1, 2t²) en ese punto son perpendiculares.</summary>

**Falso.** Plano y recta son perpendiculares ⇔ el director de la recta es **paralelo** a la normal del plano.

**Paso 1 — normal.** $F=x^3z+xy-xz^2+3$; $F(1,-1,2)=2-1-4+3=0$ ✓. $\nabla F=(3x^2z+y-z^2,\ x,\ x^3-2xz)$ ⇒ $\nabla F(1,-1,2)=(1,1,-3)$.

**Paso 2 — director.** $2t+1=-1$ ⇒ $t=-1$, y $\lambda(-1)=(1,-1,2)$ ✓. $\lambda'(t)=(2t,2,4t)$ ⇒ $\lambda'(-1)=(-2,2,-4)$.

**Paso 3.** $(-2,2,-4)=k\,(1,1,-3)$ pediría $k=-2$ y $k=2$ a la vez: no son paralelos. No son perpendiculares. Coincide con la resolución de Sylvina del `2026-05-19`.

</details>

<details>
<summary>🟠 <strong>D3 (2025-07-29 T1a)</strong> — V/F: si z = h(x,y) está definida por xz + z + y + ln(z − xy) = 10 cerca de (2, 1, h(2,1)), la recta normal al gráfico en ese punto es paralela a r: −2x − y + 8 = 0 ∩ z = 3.</summary>

**Falso.** $G=xz+z+y+\ln(z-xy)-10$.

**Paso 1 — el punto.** $G(2,1,z)=3z+1+\ln(z-2)-10=0$ ⇒ $z=3$ ($9+1+\ln1=10$ ✓).

**Paso 2 — normal** (director de la recta normal), con $z-xy=1$ en el punto:

$$
\nabla G=\left(z-\frac{y}{z-xy},\ 1-\frac{x}{z-xy},\ x+1+\frac{1}{z-xy}\right)\ \Rightarrow\ \nabla G(2,1,3)=(2,\,-1,\,4).
$$

**Paso 3 — director de $r$.** $y=8-2x$, $z=3$ ⇒ $(x,y,z)=(t,\,8-2t,\,3)$ ⇒ director $(1,-2,0)$.

**Paso 4.** $(2,-1,4)$ y $(1,-2,0)$ no son proporcionales (la tercera componente, $4$ contra $0$): no son paralelas. Coincide con `resueltos/2025-07-29_resuelto.pdf`.

</details>

<details>
<summary>🟠 <strong>D4 (2025-05-20 T2a)</strong> — V/F: (3, 0, 0) es punto regular y simple de C: (x,y,z) = (2t+1, t²−t, t²−1), −4 &lt; t &lt; 4.</summary>

**Verdadero.** **Pertenece y es simple:** $2t+1=3$ ⇒ $t=1$ (único valor, y $1\in(-4,4)$); con $t=1$: $t^2-t=0$ ✓, $t^2-1=0$ ✓. Un solo valor del parámetro da el punto ⇒ **simple**.

**Regular:** $\lambda'(t)=(2,\,2t-1,\,2t)$ ⇒ $\lambda'(1)=(2,1,2)\neq\bar0$ ⇒ **regular** (§12.1).

</details>

<details>
<summary>⚪ <strong>D5 (2024-07-23 T1b)</strong> — V/F: el plano tangente a z = f(x,y) + x² en (1, 2, 4) es z = 2x + 2, sabiendo que f ∈ C²(R²) admite máximo local 3 en (1,2).</summary>

**Verdadero.** $f$ es diferenciable y tiene un extremo local en $(1,2)$ (punto interior) ⇒ $\nabla f(1,2)=(0,0)$, y $f(1,2)=3$. Sea $g(x,y)=f(x,y)+x^2$, diferenciable:

$$
g(1,2)=3+1=4\ \checkmark,\qquad g'_x(1,2)=f'_x(1,2)+2\cdot1=2,\qquad g'_y(1,2)=f'_y(1,2)=0 .
$$

Plano tangente: $z=4+2(x-1)+0\,(y-2)=2x+2$. Coincide con la respuesta oficial de cátedra.

</details>

### 14.7 E. Límite, diferenciabilidad y derivada direccional (4)

<details>
<summary>🔴 <strong>E1 (2026-07-28 T1b)</strong> — V/F: f(x,y) = 2x²y/(x²+y²) (0 en el origen) es diferenciable en (0,0).</summary>

**Falso.** Es el ejemplo guiado de §3: $f'_x(0,0)=f'_y(0,0)=0$, y el cociente de la definición por la recta $h=k$ vale $\dfrac{h}{\sqrt2\,\lvert h\rvert}$, que no tiende a $0$. Otra forma: $f'((0,0),(a,b))=2a^2b\neq\nabla f(0,0)\cdot(a,b)=0$.

</details>

<details>
<summary>🔴 <strong>E2 (2026-02-24 T1a)</strong> — V/F, demostrando o con contraejemplo: «Todo campo escalar diferenciable en un punto es derivable en dicho punto».</summary>

**Verdadero**, y hay que **demostrarlo**: es el "Tu turno" 2.B de §2. Diferenciable en $X_0$ ⇒ existe $f'(X_0,\check u)=\nabla f(X_0)\cdot\check u$ para **todo** versor $\check u$ (demostración de §2.3); en particular existen las derivadas parciales. La recíproca es falsa (contraejemplo: la función de E1).

</details>

<details>
<summary>🟠 <strong>E3 (2025-07-15 T1a)</strong> — V/F: la derivada direccional de h(x,y) = f(xy, x−y) en (1,2) hacia (3,5), con matriz jacobiana Df(u,v) = (2u+v, u), es −11/5.</summary>

**Falso.** $h=f\circ g$ con $g(x,y)=(xy,\ x-y)$; $f$ tiene derivadas continuas (es $C^1$) y $g$ es polinómica: $h$ es diferenciable y vale la regla de la cadena (§13).

**Paso 1 — punto imagen.** $g(1,2)=(2,-1)$ ⇒ $Df(2,-1)=(2\cdot2-1,\ 2)=(3,2)$.

**Paso 2 — cadena.**

$$
Dg=\begin{pmatrix}y&x\\1&-1\end{pmatrix}\ \xrightarrow{(1,2)}\ \begin{pmatrix}2&1\\1&-1\end{pmatrix},\qquad\nabla h(1,2)=(3,2)\begin{pmatrix}2&1\\1&-1\end{pmatrix}=(8,\,1).
$$

**Paso 3 — versor.** Hacia $(3,5)$: $(3,5)-(1,2)=(2,3)$ ⇒ $\check u=\tfrac{1}{\sqrt{13}}(2,3)$.

**Paso 4.** $h'((1,2),\check u)=(8,1)\cdot\tfrac{(2,3)}{\sqrt{13}}=\tfrac{19}{\sqrt{13}}\approx5{,}27\neq-\tfrac{11}{5}$. (Ni el signo coincide.)

</details>

<details>
<summary>⚪ <strong>E4 (2024-10-09 T2a)</strong> — V/F: si f(x,y) = x²y³/(x²+y²) (y f(0,0) = 2), no existe el límite de f cuando (x,y) → (0,0).</summary>

**Falso.** El límite no depende del valor en el punto. Para $(x,y)\neq(0,0)$:

$$
\lvert f(x,y)\rvert=\underbrace{\frac{x^2}{x^2+y^2}}_{\text{acotado: }\le1}\cdot\underbrace{\lvert y\rvert^3}_{\to0}\ \le\ \lvert y\rvert^3\to0 ,
$$

acotado por infinitésimo ⇒ **existe** $\lim_{(x,y)\to(0,0)}f=0$. Lo que pasa es que $f$ no es continua en el origen, porque $0\neq f(0,0)=2$ (discontinuidad evitable): esa es la trampa.

</details>

### 14.8 F. Extremos y Taylor (4)

<details>
<summary>🔴 <strong>F1 (2026-07-14 T2a)</strong> — V/F: f(x,y) = xy + x³ + y² no tiene máximos locales.</summary>

**Verdadero.** $f$ es polinómica; un extremo local tiene que estar en un punto crítico.

**Paso 1.** $f'_x=y+3x^2=0$, $f'_y=x+2y=0$ ⇒ $x=-2y$ ⇒ $y+12y^2=0$ ⇒ $y=0$ o $y=-\tfrac1{12}$. Puntos críticos: $(0,0)$ y $\left(\tfrac16,-\tfrac1{12}\right)$.

**Paso 2.** $f''_{xx}=6x$, $f''_{yy}=2$, $f''_{xy}=1$ ⇒ $H=12x-1$. En $(0,0)$: $H=-1<0$, **silla**. En $\left(\tfrac16,-\tfrac1{12}\right)$: $H=1>0$ y $f''_{xx}=1>0$, **mínimo local**.

Ningún punto crítico es máximo: no hay máximos locales. (Atajo: $f''_{yy}=2>0$ en todo punto; un máximo local pediría $f''_{yy}\le0$.)

</details>

<details>
<summary>🟠 <strong>F2 (2025-07-29 T1b)</strong> — V/F: si el polinomio de Maclaurin de 2º grado de f es T₂ = 3 + 2x² + y², entonces (0,0) es mínimo local de f.</summary>

**Verdadero.** Comparando con $T_2=f(0,0)+f'_x x+f'_y y+\tfrac12\left(f''_{xx}x^2+2f''_{xy}xy+f''_{yy}y^2\right)$ (derivadas en el origen; se supone $f\in C^2$):

$$
f(0,0)=3,\quad\nabla f(0,0)=(0,0),\quad f''_{xx}=4,\quad f''_{yy}=2,\quad f''_{xy}=0 .
$$

$(0,0)$ es punto crítico, $H=4\cdot2-0=8>0$ y $f''_{xx}=4>0$ ⇒ mínimo local (de valor $3$). Coincide con `resueltos/2025-07-29_resuelto.pdf`.

</details>

<details>
<summary>🟠 <strong>F3 (2025-07-15 T1b)</strong> — V/F: f(x,y) = (x² + y⁴)·√(xy) admite en (0,0) un mínimo global en su dominio U.</summary>

**Verdadero.** $U=\{(x,y):\ xy\ge0\}$ (1er y 3er cuadrante con los ejes). Para todo $(x,y)\in U$: $x^2+y^4\ge0$ y $\sqrt{xy}\ge0$ ⇒ $f(x,y)\ge0=f(0,0)$. Es la definición de mínimo absoluto (global) en $U$ (§11.1). No es estricto: $f=0$ sobre los dos ejes.

No se usa el Hessiano: $(0,0)$ es punto frontera de $U$ y la raíz no es derivable ahí.

</details>

<details>
<summary>⚪ <strong>F4 (2024-03-05 T1b)</strong> — V/F: 2z² + xyz − xy² − x³ = 0 define z = f(x,y) cerca de (−12, 12√3, 24√3); con Hf = ((√3/2, 0), (0, √3/2)), f alcanza extremo local en (x₀,y₀).</summary>

**Verdadero.** $F=2z^2+xyz-xy^2-x^3\in C^1$. En $A=(-12,\,12\sqrt3,\,24\sqrt3)$:

$$
F(A)=3456-10368+5184+1728=0,\qquad F'_z(A)=4z+xy=96\sqrt3-144\sqrt3=-48\sqrt3\neq0 ,
$$

así que hay $z=f(x,y)$ (§4.1). Además

$$
F'_x(A)=yz-y^2-3x^2=864-432-432=0,\qquad F'_y(A)=xz-2xy=-288\sqrt3+288\sqrt3=0 ,
$$

⇒ $\nabla f(x_0,y_0)=\left(-\tfrac{F'_x}{F'_z},-\tfrac{F'_y}{F'_z}\right)=(0,0)$: **punto crítico**. Con el Hessiano dado, $H=\tfrac{\sqrt3}{2}\cdot\tfrac{\sqrt3}{2}=\tfrac34>0$ y $f''_{xx}>0$ ⇒ **mínimo local** ⇒ alcanza extremo local.

⚠ Derivando la implícita dos veces, el Hessiano real es $\operatorname{diag}\left(\tfrac{\sqrt3}{2},\tfrac{\sqrt3}{6}\right)$, no el que imprime el enunciado; el veredicto no cambia (también es mínimo). El machete §9 lo tenía sin veredicto ("—") hasta la corrección del 2026-12-07; ahora coincide.

</details>

### 14.9 G. Función implícita (1)

<details>
<summary>⚪ <strong>G1 (2024-12-10 T1b)</strong> — V/F: z = f(x,y) definida por zx + ln(z + y) = 0 verifica z'x = z·(y + z)·z'y.</summary>

**Verdadero.** $F=zx+\ln(z+y)$, $C^1$ donde $z+y>0$; donde $F'_z\neq0$ valen las fórmulas de §4.1:

$$
F'_x=z,\qquad F'_y=\frac{1}{z+y},\qquad F'_z=x+\frac{1}{z+y}\quad\Rightarrow\quad z'_x=-\frac{z}{F'_z},\qquad z'_y=-\frac{1}{(z+y)\,F'_z}.
$$

$$
z\,(y+z)\,z'_y=-\frac{z\,(y+z)}{(z+y)\,F'_z}=-\frac{z}{F'_z}=z'_x .\qquad\checkmark
$$

</details>

Los otros V/F que usan implícita son D3 y F4.

### 14.10 H. Ecuaciones diferenciales y familias de curvas (4)

<details>
<summary>🔴 <strong>H1 (2026-12-01 T2a)</strong> — V/F: la ecuación diferencial de la familia de curvas y = k·e^(x²) − 1 es y' − 2xy − 2x = 0.</summary>

**Verdadero.** Una constante ⇒ derivo una vez y la elimino. De la familia: $k\,e^{x^2}=y+1$.

$$
y'=2x\,k\,e^{x^2}=2x\,(y+1)\quad\Rightarrow\quad y'-2xy-2x=0 .
$$

Es de primer orden (una constante) y no contiene a $k$: es la ecuación diferencial de la familia.

</details>

<details>
<summary>🔴 <strong>H2 (2026-05-19 T2b)</strong> — V/F: la familia xy = k es ortogonal a la familia x² + y² = R².</summary>

**Falso.** Dos familias son ortogonales si en cada punto de cruce las pendientes cumplen $m_1\cdot m_2=-1$.

$xy=k$ ⇒ $y+xy'=0$ ⇒ $m_1=-\dfrac yx$. $\quad x^2+y^2=R^2$ ⇒ $2x+2yy'=0$ ⇒ $m_2=-\dfrac xy$.

$m_1\cdot m_2=1\neq-1$. No son ortogonales (las ortogonales a $xy=k$ son las hipérbolas $x^2-y^2=C$; las ortogonales a las circunferencias son las rectas $y=mx$). Coincide con la resolución de Sylvina del `2026-05-19`.

</details>

<details>
<summary>🔴 <strong>H3 (2026-02-24 T1b)</strong> — V/F: x·y' − y = x³ tiene por solución particular y = x² + 3x, que pasa por (1,3).</summary>

**Falso**, por dos motivos (alcanza con uno):

- **No es solución:** $y'=2x+3$ ⇒ $x\,y'-y=2x^2+3x-x^2-3x=x^2\neq x^3$.
- **No pasa por $(1,3)$:** $y(1)=1+3=4$.

La solución que sí pasa por $(1,3)$ es $y=\tfrac{x^3}{2}+\tfrac{5x}{2}$ (lineal: $y'-\tfrac yx=x^2$, solución general $y=\tfrac{x^3}{2}+Cx$).

</details>

<details>
<summary>⚪ <strong>H4 (2024-12-10 T1a)</strong> — V/F: x = 0 es solución singular de x·y' = 4x².</summary>

**Verdadero, con reserva** ⚠. Para $x\neq0$ la ecuación es $y'=4x$ y la solución general es $y=2x^2+C$. La recta $x=0$ **no** está en esa familia para ningún $C$ (no es gráfico de una función de $x$), pero verifica la ecuación escrita en forma diferencial, $x\,dy=4x^2\,dx$: sobre $x=0$ es $dx=0$ y queda $0=0$. Una solución que no sale de la general para ningún valor de la constante es una **solución singular**.

⚠ **Duda de enunciado:** no hay resolución de cátedra de este ítem y el veredicto depende de la definición que use. Si se exige que una solución sea una función $y(x)$, o que la singular sea la envolvente de la familia, la respuesta sería "falso" ($x=0$ no es envolvente de las parábolas $y=2x^2+C$). El machete §9 lo deja sin veredicto ("—"). En el examen: escribí la definición que usás y contestá en consecuencia.

</details>

---

## Resumen en una página

**Formato:** el T tiene inciso (a) y (b). Aprobás con **un** T bien resuelto. En (a): hipótesis completas + tesis + fórmula. En V/F: veredicto + justificación.

| Teórico | Lo que hay que escribir |
|---|---|
| Derivada direccional | $f'(X_0,\check u)=\lim_{h\to0}\dfrac{f(X_0+h\check u)-f(X_0)}{h}$, con $\lVert\check u\rVert=1$. Si $f$ es **diferenciable** en $X_0$: $f'(X_0,\check u)=\nabla f(X_0)\cdot\check u$; máxima $\lVert\nabla f\rVert$ en la dirección del gradiente. |
| Diferenciable | $f(X_0+H)=f(X_0)+\nabla f(X_0)\cdot H+\lVert H\rVert\,\varepsilon(H)$ con $\varepsilon\to0$. Diferenciable ⇒ continua y derivable en toda dirección; la recíproca es falsa. |
| Continua | existe $f(X_0)$, existe $\lim_{X\to X_0}f$ y son iguales. |
| Función implícita | $F\in C^1$, $F(A)=0$, $F'_z(A)\neq0$ ⇒ existe $z=f(x,y)$, $C^1$, con $f'_x=-F'_x/F'_z$, $f'_y=-F'_y/F'_z$. |
| Green | $f=(P,Q)\in C^1$ en un abierto que contiene a $D$ compacto, frontera $C$ cerrada simple regular a trozos, orientada positiva: $\oint_{C^+}f\cdot ds=\iint_D(Q'_x-P'_y)\,dx\,dy$. Área: $Q'_x-P'_y=1$, p. ej. $(0,x)$, $(-y,0)$, $\tfrac12(-y,x)$. |
| Gauss | $f\in C^1$, $V$ sólido compacto, $S=\partial V$ **cerrada**, regular a trozos, normal **saliente**: $\iint_S f\cdot\check n\,d\sigma=\iiint_V\operatorname{div}f\,dV$. |
| Stokes | $f\in C^1$, $S$ orientable regular a trozos, borde $C$ cerrado simple regular a trozos, orientaciones compatibles (mano derecha): $\oint_C f\cdot ds=\iint_S\operatorname{rot}f\cdot\check n\,d\sigma$. |
| Conservativo | $f=\nabla\varphi$ ($\varphi$: función potencial). $\int_C\nabla\varphi\cdot ds=\varphi(Q)-\varphi(P)$ (demostración: $h(t)=\varphi(g(t))$, cadena, Barrow). Condición necesaria: $f\in C^1$ conservativo ⇒ $Q'_x=P'_y$ (Schwarz). |
| Gradiente ⊥ nivel | $F(\gamma(t))=k$ ⇒ derivando, $\nabla F(\gamma(t_0))\cdot\gamma'(t_0)=0$. |
| Cambio de variables | $\iint_D f(x,y)\,dx\,dy=\iint_{D^*}f(x(u,v),y(u,v))\,\lvert J\rvert\,du\,dv$, transformación $C^1$, biyectiva, $J\neq0$. Polares: $J=\rho$. |
| Extremos | local: desigualdad en un entorno; absoluto: en todo el dominio; silla: $\nabla f=\bar0$ sin extremo. Hessiano ($f\in C^2$, $\nabla f=\bar0$): $H>0$ extremo (mín. si $f''_{xx}>0$), $H<0$ silla, $H=0$ no decide. |
| Punto regular | curva: $g'(t_0)\neq\bar0$. Superficie: $F'_u\times F'_v\neq\bar0$. |
| Regla de la cadena | $D(f\circ g)(X_0)=Df(g(X_0))\cdot Dg(X_0)$, con $g$ diferenciable en $X_0$ y $f$ en $g(X_0)$. |

**Función partida en el origen (el inciso (b) más repetido):** (1) derivadas por definición, $f'((0,0),(a,b))=\lim_{h\to0}\frac{f(ha,hb)}{h}$; (2) si no es lineal en $(a,b)$, o el cociente $\frac{f(h,k)-f'_xh-f'_yk}{\sqrt{h^2+k^2}}$ no tiende a $0$ por una recta ⇒ no diferenciable ⇒ no hay plano tangente.

**V/F:** traducir → hipótesis → cuenta → veredicto con el número. Verdadero general se demuestra; falso, con contraejemplo o con el valor correcto.

## Errores típicos

1. **Dejar el teórico en blanco.** Es el error que costó el `2026-09-29`. Un T con el enunciado completo y el inciso (b) planteado ya compite; en blanco, no hay forma de aprobar.
2. **Enunciar sin hipótesis.** "La circulación es la integral doble de $Q'_x-P'_y$" sin $f\in C^1$, curva cerrada y orientación es medio enunciado.
3. **Usar $\nabla f\cdot\check u$ en una función partida** sin haber probado que es diferenciable (`2026-09-29 T1b`: da $\tfrac12$ en lugar de $\tfrac18$).
4. **No normalizar la dirección** ("hacia el punto $(3,5)$" es el vector $(3,5)-(1,2)$ dividido por su norma).
5. **Aplicar Gauss a una superficie abierta** o Green a una curva abierta sin cerrarla y restar la tapa o el segmento.
6. **Orientaciones:** Green antihoraria, Gauss saliente, Stokes mano derecha. Si el enunciado da otra, cambia el signo.
7. **Concluir "conservativo" con $Q'_x=P'_y$ en un dominio con agujero.** Ahí se exhibe el potencial (A1) o se calcula una circulación.
8. **V/F sin justificar**, o "verdadero" probado con un ejemplo.
9. **Confundir "existe el límite" con "es continua"** (E4), y "existen las derivadas direccionales" con "es diferenciable" (E1).
10. **Usar el Hessiano donde no corresponde:** fuera de un punto crítico, con $H=0$, o donde $f$ no es derivable (11.A, 11.C, F3).
11. **Evaluar en el punto $(x,y,z)$ en lugar de en los parámetros** al buscar punto regular o vector tangente (primero hallar $t_0$ o $(u_0,v_0)$).
12. **Límites en cilíndricas sin mirar la intersección** (C1–C3): el radio llega hasta donde se cortan las dos superficies.

## Checkpoint

Tres teóricos tipo final. **20 minutos cada uno, con reloj, en papel y con la guía cerrada.** Los incisos (a) son reales; los (b) y los V/F son **variantes declaradas** (misma estructura que un ítem real, otros datos), verificadas con sympy. Criterio general, calibrado con el examen corregido del `2024-05-10` (T1 "B", T2 "B−"): el T cuenta como **bien resuelto** si el inciso (a) tiene hipótesis y tesis correctas y el (b) llega al resultado con el procedimiento a la vista; un error de cuenta menor baja la nota pero no lo anula; un (a) sin hipótesis o un (b) sin justificar, sí.

<details>
<summary><strong>C1</strong> — (a) Definir campo escalar diferenciable en un punto para f: A ⊆ R² → R (real: 2025-12-16 T2a). (b) Variante de 2025-12-16 T2b: ¿admite plano tangente en el origen el gráfico de f(x,y) = x·y²/(x² + y⁴), con f(0,0) = 0?</summary>

<details>
<summary><strong>Resolución y criterio de corrección</strong></summary>

**(a)** El texto modelo de §3.1: $(x_0,y_0)$ interior de $A$, existen $f'_x(x_0,y_0)$ y $f'_y(x_0,y_0)$, y el límite del cociente $\dfrac{f(x_0+h,y_0+k)-f(x_0,y_0)-f'_x\,h-f'_y\,k}{\sqrt{h^2+k^2}}$ para $(h,k)\to(0,0)$ vale $0$ (o la forma equivalente $f(X_0+H)=f(X_0)+\nabla f(X_0)\cdot H+\lVert H\rVert\,\varepsilon(H)$ con $\varepsilon(H)\to0$).

**(b)**

**Paso 1 — derivadas direccionales en el origen**, $\check u=(a,b)$:

$$
f'((0,0),\check u)=\lim_{h\to0}\frac{f(ha,hb)}{h}=\lim_{h\to0}\frac{h^3ab^2}{h\,(h^2a^2+h^4b^4)}=\lim_{h\to0}\frac{ab^2}{a^2+h^2b^4}=\begin{cases}\dfrac{b^2}{a}&a\neq0\\[2mm]0&a=0\end{cases}
$$

Existen todas; en particular $f'_x(0,0)=0$ y $f'_y(0,0)=0$.

**Paso 2 — no es diferenciable.** Si lo fuera sería $f'((0,0),\check u)=\nabla f(0,0)\cdot\check u=0$ para todo $\check u$, pero para $\check u=\tfrac1{\sqrt2}(1,1)$ vale $\tfrac{b^2}{a}=\tfrac1{\sqrt2}\neq0$. (Otra forma: por la curva $x=y^2$, $f(y^2,y)=\tfrac{y^4}{2y^4}=\tfrac12\not\to0=f(0,0)$: no es continua, así que no puede ser diferenciable.)

**Respuesta:** no es diferenciable en $(0,0)$ ⇒ el gráfico **no admite plano tangente** en el origen.

**Criterio:** (a) vale si están el punto interior, las derivadas parciales y el límite igual a $0$ (5 puntos de 10). (b) vale con una sola de las dos justificaciones completa (5 puntos); "existen las parciales ⇒ hay plano tangente" lo anula.

</details>

</details>

<details>
<summary><strong>C2</strong> — (a) Enunciar el teorema de Green e indicar cómo se usa para calcular el área de una región plana (real: 2026-03-03 T1a). (b) Variante de 2026-05-19 T1b: circulación de f = (P,Q) ∈ C¹ por el arco de parábola y = 1 − x² desde (1,0) hasta (−1,0), sabiendo que Q'x − P'y = 2 y f(x,0) = (3x², x).</summary>

<details>
<summary><strong>Resolución y criterio de corrección</strong></summary>

**(a)** El texto modelo de §5.1 más §5.2: si $Q'_x-P'_y=1$ en $D$, entonces $\text{área}(D)=\oint_{C^+}f\cdot ds$; por ejemplo $\text{área}(D)=\oint_{C^+}x\,dy=-\oint_{C^+}y\,dx=\tfrac12\oint_{C^+}(x\,dy-y\,dx)$.

**(b)**

**Paso 1 — cerrar.** El arco $C$ va de $(1,0)$ a $(-1,0)$ por arriba (antihorario). Le agrego el segmento $L$: $y=0$, de $(-1,0)$ a $(1,0)$. $C\cup L$ es cerrada, simple, regular a trozos y queda orientada positivamente; encierra $D:\ 0\le y\le1-x^2$.

**Paso 2 — Green.**

$$
\oint_{C\cup L}f\cdot ds=\iint_D2\,dx\,dy=2\int_{-1}^{1}(1-x^2)\,dx=2\cdot\tfrac43=\tfrac83 .
$$

**Paso 3 — el segmento.** En $L$: $y=0$, $dy=0$, $x$ de $-1$ a $1$ ⇒ $\int_L f\cdot ds=\int_{-1}^{1}3x^2\,dx=2$.

**Paso 4.** $\int_C f\cdot ds=\tfrac83-2=\tfrac23$.

**Criterio:** (a) con $f\in C^1$, región compacta, frontera cerrada y orientación positiva (5 puntos; sin orientación, 3). (b): cerrar y decirlo (1), Green (2), segmento con el dato $f(x,0)$ (1), resta con el sentido correcto (1). Integrar $f$ sobre el arco "a mano" no se puede: no se conoce $f$ fuera del eje.

</details>

</details>

<details>
<summary><strong>C3</strong> — Dos V/F (variantes de 2026-09-29 T2a y T2b). (a) La superficie x² + y² + z + sen(xy) − 1 = 0 tiene plano tangente paralelo al plano xy en el punto (0, 0, z₀). (b) El campo f(x,y) = (−y/(x²+y²), x/(x²+y²)), definido en R² − {(0,0)}, es conservativo porque Q'x = P'y en todo su dominio.</summary>

<details>
<summary><strong>Resolución y criterio de corrección</strong></summary>

**(a) Verdadero.** $G=x^2+y^2+z+\operatorname{sen}(xy)-1\in C^1$. $G(0,0,z_0)=z_0-1=0$ ⇒ $z_0=1$.

$$
\nabla G=\big(2x+y\cos(xy),\ 2y+x\cos(xy),\ 1\big)\ \Rightarrow\ \nabla G(0,0,1)=(0,0,1).
$$

La normal es paralela a $(0,0,1)$ ⇒ el plano tangente es $z=1$, paralelo al plano $xy$. (En el ítem real, `2026-09-29 T2a`, el punto era $(0,1,z_0)$ con $\operatorname{sen}(xz)$ y daba falso: D1.)

**(b) Falso.** Es cierto que $Q'_x=P'_y=\dfrac{y^2-x^2}{(x^2+y^2)^2}$, pero el dominio tiene un agujero y esa condición es **necesaria, no suficiente**. Contraejemplo: por la circunferencia $\gamma(t)=(\cos t,\operatorname{sen}t)$, $0\le t\le2\pi$,

$$
\oint f\cdot ds=\int_0^{2\pi}\big(-\operatorname{sen}t,\ \cos t\big)\cdot\big(-\operatorname{sen}t,\ \cos t\big)\,dt=2\pi\neq0 .
$$

Un campo conservativo tiene circulación nula por toda curva cerrada: $f$ no es conservativo. (En el ítem real, `2026-09-29 T2b`, el campo sí tenía potencial: A1.)

**Criterio:** cada V/F vale 5 puntos: 1 por el veredicto y 4 por la justificación. En (a), sin calcular $z_0$ no hay punto donde evaluar. En (b), contestar "verdadero porque $Q'_x=P'_y$" es el error 7 de la lista.

</details>

</details>

**Si los tres salieron en 20 minutos cada uno, el teórico obligatorio está cubierto.** Si falló alguno: C1 → §2 y §3; C2 → §5; C3 → §14 (grupos A y D), §8.3 y §8.5.

---

*Guía generada el 2026-12-07 para la mesa del 2026-12-16. Fuentes: `examenes/INDICE.md` (los 52 ítems `T1`/`T2` de los 26 finales, 2024-03-05 → 2026-12-01), `examenes/resueltos/` (respuestas oficiales del 2024-07-23 y resoluciones de 2024-03-05, 2024-05-10, 2024-07-30, 2024-10-09, 2025-02-11, 2025-02-18, 2025-07-29, 2026-02-10 y 2026-05-19), `repaso/machete.md` §8 y §9, `repaso/flashcards.md`, `repaso/patrones-por-mesa.md`, simulacros 02 y 03, apuntes del segundo parcial y machete del primer parcial. Los enunciados de teoremas, definiciones y demostraciones son matemática estándar redactada con la notación de los finales (agregado propio); todas las cuentas se verificaron con sympy; las figuras salen de `apuntes/img/07-figuras.py`.*
