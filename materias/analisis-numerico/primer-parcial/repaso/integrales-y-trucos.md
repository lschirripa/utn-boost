# Integrales, identidades y trucos que ahorran tiempo — 1P Análisis Numérico

> Para el 1er recuperatorio del 2026-12-01. Es una hoja de **cuentas**, no de recetas: las integrales
> ya resueltas, las identidades que hay que tener a mano y los pasos donde se va el tiempo, por
> ejercicio. Las recetas están en el [machete](../exports/machete.html) y lo que no trae el
> ayudamemoria, en el [formulario complemento](../exports/formulario-complemento.html).
> Cada bloque marca con 🆕 lo que tomó el parcial del 2026-10-06.
>
> **No se lleva al examen.** Sirve para dos cosas: memorizar los resultados de la columna derecha y
> **controlar** una cuenta propia en diez segundos.

---

## 1 · Fourier (Ej1)

### 1.1 Las seis integrales, ya evaluadas entre $0$ y $L$

Con $\omega_0=\dfrac{\pi}{L}$ ($L$ = largo del dato). Son las únicas que aparecen al completar con paridad.

| Integral | Resultado | Con $m$ par | Con $m$ impar |
|---|---|---|---|
| $\int_0^L \cos(m\omega_0 t)\,dt$ | $0$ | $0$ | $0$ |
| $\int_0^L \operatorname{sen}(m\omega_0 t)\,dt$ | $\dfrac{L}{m\pi}\left[1-(-1)^m\right]$ | $0$ | $\dfrac{2L}{m\pi}$ |
| 🆕 $\int_0^L t\cos(m\omega_0 t)\,dt$ | $\dfrac{L^2}{m^2\pi^2}\left[(-1)^m-1\right]$ | $0$ | $-\dfrac{2L^2}{m^2\pi^2}$ |
| $\int_0^L t\operatorname{sen}(m\omega_0 t)\,dt$ | $-\dfrac{L^2}{m\pi}(-1)^m$ | $-\dfrac{L^2}{m\pi}$ | $\dfrac{L^2}{m\pi}$ |
| 🆕 $\int_0^L t^2\cos(m\omega_0 t)\,dt$ | $\dfrac{2L^3}{m^2\pi^2}(-1)^m$ | $\dfrac{2L^3}{m^2\pi^2}$ | $-\dfrac{2L^3}{m^2\pi^2}$ |
| $\int_0^L t^2\operatorname{sen}(m\omega_0 t)\,dt$ | $-\dfrac{L^3}{m\pi}(-1)^m+\dfrac{2L^3}{m^3\pi^3}\left[(-1)^m-1\right]$ | $-\dfrac{L^3}{m\pi}$ | $\dfrac{L^3}{m\pi}-\dfrac{4L^3}{m^3\pi^3}$ |

**Cómo se usan:** si el dato es $f(t)=\alpha t+\beta$, entonces $a_m=\dfrac{2}{L}\left[\alpha\int t\cos+\beta\int\cos\right]$: se combinan filas, no se integra de nuevo. La constante $\beta$ **no aporta** a los $a_m$ (su fila da $0$).

**Control con el parcial 2026** ($L=2$): Tema 1, $f=t+2$ → $a_m=\frac{2}{2}\cdot\frac{4}{m^2\pi^2}[(-1)^m-1]$, o sea $-\frac{8}{m^2\pi^2}$ para $m$ impar. Tema 2, $f=t^2$ → $a_m=\frac{2}{2}\cdot\frac{16}{m^2\pi^2}(-1)^m$.

### 1.2 Las primitivas (por si el intervalo no arranca en $0$)

$$
\int t\cos(wt)\,dt=\frac{t\operatorname{sen}(wt)}{w}+\frac{\cos(wt)}{w^2}\qquad\qquad\int t\operatorname{sen}(wt)\,dt=-\frac{t\cos(wt)}{w}+\frac{\operatorname{sen}(wt)}{w^2}
$$

$$
\int t^2\cos(wt)\,dt=\frac{t^2\operatorname{sen}(wt)}{w}+\frac{2t\cos(wt)}{w^2}-\frac{2\operatorname{sen}(wt)}{w^3}
$$

$$
\int t^2\operatorname{sen}(wt)\,dt=-\frac{t^2\cos(wt)}{w}+\frac{2t\operatorname{sen}(wt)}{w^2}+\frac{2\cos(wt)}{w^3}
$$

**Truco de partes en tabla** (para no hacer partes dos veces): una columna deriva el polinomio hasta $0$ ($t^2,\ 2t,\ 2,\ 0$), la otra integra la trigonométrica ($\cos,\ \frac{\operatorname{sen}}{w},\ -\frac{\cos}{w^2},\ -\frac{\operatorname{sen}}{w^3}$); se multiplica en diagonal con signos $+,-,+$.

### 1.3 Valor medio sin integrar

$\dfrac{a_0}{2}$ es la **altura promedio**: área bajo el dato dividido $L$.

| Dato en $(0,L)$ | $\dfrac{a_0}{2}$ |
|---|---|
| constante $c$ | $c$ |
| recta $\alpha t+\beta$ | $\dfrac{\alpha L}{2}+\beta$ (el valor en el punto medio) |
| $t^2$ | $\dfrac{L^2}{3}$ |

### 1.4 Evaluar y reindexar

$$
\cos(m\pi)=(-1)^m\qquad\operatorname{sen}(m\pi)=0\qquad(-1)^{2k}=1\qquad(-1)^{2k+1}=-1
$$

$$
(-1)^m-1=\begin{cases}0 & m\text{ par}\\-2 & m\text{ impar}\end{cases}\qquad 1-(-1)^m=\begin{cases}0 & m\text{ par}\\2 & m\text{ impar}\end{cases}\qquad\Rightarrow\ m=2k+1,\ k\ge 0
$$

$$
\cos\!\left(\tfrac{m\pi}{2}\right)=\begin{cases}0 & m\text{ impar}\\(-1)^{m/2} & m\text{ par}\end{cases}\qquad\operatorname{sen}\!\left(\tfrac{m\pi}{2}\right)=\begin{cases}0 & m\text{ par}\\(-1)^{(m-1)/2} & m\text{ impar}\end{cases}
$$

### 1.5 Pase a $C_m$ (tres renglones, sin integrar)

$$
C_0=\frac{a_0}{2}\qquad C_m=\frac{a_m-j\,b_m}{2}\qquad C_{-m}=\overline{C_m}
$$

Solo cosenos ($b_m=0$): $C_m=\dfrac{a_m}{2}$, real y **válido también para $m$ negativo**. Solo senos: $C_m=-\dfrac{j\,b_m}{2}$.

### 1.6 🆕 Sumar una serie numérica con la serie

1. Escribir la serie completa e igualarla a $f(t)$.
2. Elegir el $t$ que convierte el coseno en lo que pide la serie:

| Quiero que aparezca | Evalúo en | Porque |
|---|---|---|
| $\sum \dfrac{1}{m^2}$ o $\sum\dfrac{1}{(2k+1)^2}$ (todos positivos) | $t=0$ | $\cos 0=1$ |
| $\sum\dfrac{(-1)^m}{m^2}$ | $t=0$ si la serie ya trae $(-1)^m$; $t=L$ si no | $\cos(m\pi)=(-1)^m$ |
| $\sum\dfrac{(-1)^k}{2k+1}$ (serie de senos) | $t=\dfrac{L}{2}$ | $\operatorname{sen}\!\left(\tfrac{m\pi}{2}\right)=\pm1$ |

3. Despejar la sumatoria. Si el $t$ elegido cae en un **salto**, del lado izquierdo va el promedio de los laterales.

**Resultados para controlar:**

$$
\sum_{k=0}^{\infty}\frac{1}{(2k+1)^2}=\frac{\pi^2}{8}\qquad\sum_{m=1}^{\infty}\frac{1}{m^2}=\frac{\pi^2}{6}\qquad\sum_{m=1}^{\infty}\frac{(-1)^m}{m^2}=-\frac{\pi^2}{12}\qquad\sum_{k=0}^{\infty}\frac{(-1)^k}{2k+1}=\frac{\pi}{4}
$$

### 1.7 ⏱️ Dónde se va el tiempo en Fourier

- **Integrar de $-L$ a $L$** en vez de usar paridad: siempre $\frac{2}{L}\int_0^L$.
- **Olvidar el $\frac{2}{L}$** delante de la integral, o usar $\frac{1}{L}$.
- **Calcular $b_m$ cuando piden cosenos** (o $a_m$ cuando piden senos): se escribe "$b_m=0$ por paridad" y listo.
- **Hacer $a_0$ con la fórmula de $a_m$ poniendo $m=0$**: divide por cero. Se calcula aparte, por área.
- **No reindexar**: si los pares se anulan, la respuesta final va con $2k+1$.

---

## 2 · Laplace (Ej2)

### 2.1 🆕 Multiplicación por $t$ y por $t^2$, ya derivadas

Para la integral impropia $\int_0^\infty t^n f(t)\,e^{-at}\,dt$: es $\mathcal{L}[t^nf]$ evaluada en $s=a$. Estas ya están derivadas:

| $f(t)$ | $\mathcal{L}[f]$ |
|---|---|
| $t^n$ | $\dfrac{n!}{s^{n+1}}$ |
| $t\,e^{-at}$ | $\dfrac{1}{(s+a)^2}$ |
| $t^2e^{-at}$ | $\dfrac{2}{(s+a)^3}$ |
| $t\operatorname{sen}(bt)$ | $\dfrac{2bs}{(s^2+b^2)^2}$ |
| $t\cos(bt)$ | $\dfrac{s^2-b^2}{(s^2+b^2)^2}$ |
| $t^2\operatorname{sen}(bt)$ | $\dfrac{2b\,(3s^2-b^2)}{(s^2+b^2)^3}$ |
| $t^2\cos(bt)$ | $\dfrac{2s\,(s^2-3b^2)}{(s^2+b^2)^3}$ |

**Control con el parcial 2026 (Tema 2):** $\int_0^\infty t^2\operatorname{sen}(2t)\,e^{-3t}dt$ → fila de $t^2\operatorname{sen}$ con $b=2$, $s=3$: $\dfrac{4\cdot(27-4)}{13^3}=\dfrac{92}{2197}$.

**Si igual hay que derivar** (lo piden "justificando"): $\mathcal{L}[t^nf]=(-1)^nF^{(n)}(s)$ y la regla del cociente $\left(\dfrac{N}{D}\right)'=\dfrac{N'D-ND'}{D^2}$. Truco: **no desarrollar el denominador**; al derivar por segunda vez se simplifica un factor $(s^2+b^2)$ arriba y abajo.

### 2.2 🆕 División por $t$: las tres integrales que salen

$$
\int_0^\infty\frac{f(t)}{t}\,e^{-at}\,dt=\int_a^\infty F(u)\,du
$$

| Viene de | Integral | Resultado |
|---|---|---|
| $\dfrac{\operatorname{sen}(bt)}{t}$ | $\int_a^\infty\dfrac{b}{u^2+b^2}\,du$ | $\dfrac{\pi}{2}-\operatorname{arctg}\dfrac{a}{b}$ |
| $\dfrac{e^{-pt}-e^{-qt}}{t}$ | $\int_a^\infty\left(\dfrac{1}{u+p}-\dfrac{1}{u+q}\right)du$ | $\ln\dfrac{a+q}{a+p}$ |
| $\dfrac{\cos(pt)-\cos(qt)}{t}$ | $\int_a^\infty\left(\dfrac{u}{u^2+p^2}-\dfrac{u}{u^2+q^2}\right)du$ | $\dfrac12\ln\dfrac{a^2+q^2}{a^2+p^2}$ |

**El truco del infinito:** los logaritmos **nunca se evalúan por separado** (cada uno diverge). Primero se juntan en un solo $\ln$ de un cociente; en $u\to\infty$ el cociente tiende a $1$ y $\ln 1=0$.

**Valores:** $\operatorname{arctg}0=0$ · $\operatorname{arctg}\frac{1}{\sqrt3}=\frac{\pi}{6}$ · $\operatorname{arctg}1=\frac{\pi}{4}$ · $\operatorname{arctg}\sqrt3=\frac{\pi}{3}$ · $\operatorname{arctg}(\infty)=\frac{\pi}{2}$.

**Control con el parcial 2026 (Tema 1):** $\int_0^\infty\dfrac{\operatorname{sen}t}{t}\,e^{-t}dt=\dfrac{\pi}{2}-\operatorname{arctg}1=\dfrac{\pi}{4}$.

### 2.3 🆕 Álgebra antes de la tabla

**Binomios** (con $t>0$ se desarrolla; **no** es la 2ª traslación):

$$
(t-a)^2=t^2-2at+a^2\qquad(t-a)^3=t^3-3at^2+3a^2t-a^3
$$

**Seno y coseno de una suma o resta:**

$$
\operatorname{sen}(A\pm B)=\operatorname{sen}A\cos B\pm\cos A\operatorname{sen}B\qquad\cos(A\pm B)=\cos A\cos B\mp\operatorname{sen}A\operatorname{sen}B
$$

| Ángulo | $\dfrac{\pi}{6}$ | $\dfrac{\pi}{4}$ | $\dfrac{\pi}{3}$ | $\dfrac{\pi}{2}$ | $\pi$ |
|---|---|---|---|---|---|
| sen | $\dfrac12$ | $\dfrac{\sqrt2}{2}$ | $\dfrac{\sqrt3}{2}$ | $1$ | $0$ |
| cos | $\dfrac{\sqrt3}{2}$ | $\dfrac{\sqrt2}{2}$ | $\dfrac12$ | $0$ | $-1$ |

**Potencias y productos** (bajar el grado antes de transformar):

$$
\operatorname{sen}^2x=\frac{1-\cos 2x}{2}\qquad\cos^2x=\frac{1+\cos 2x}{2}\qquad\operatorname{sen}x\cos x=\frac{\operatorname{sen}2x}{2}
$$

$$
\operatorname{sen}^3x=\frac{3\operatorname{sen}x-\operatorname{sen}3x}{4}\qquad\cos^3x=\frac{3\cos x+\cos 3x}{4}
$$

$$
\operatorname{sen}A\cos B=\tfrac12\left[\operatorname{sen}(A+B)+\operatorname{sen}(A-B)\right]\quad\cos A\cos B=\tfrac12\left[\cos(A-B)+\cos(A+B)\right]\quad\operatorname{sen}A\operatorname{sen}B=\tfrac12\left[\cos(A-B)-\cos(A+B)\right]
$$

**Hiperbólicas y exponenciales:** $\operatorname{sh}x=\dfrac{e^x-e^{-x}}{2}$, $\operatorname{ch}x=\dfrac{e^x+e^{-x}}{2}$, $a^t=e^{t\ln a}$.

**Control con el parcial 2026:** Tema 1, $(t-1)^3=t^3-3t^2+3t-1$ → $\dfrac{6}{s^4}-\dfrac{6}{s^3}+\dfrac{3}{s^2}-\dfrac1s$. Tema 2, $\operatorname{sen}\!\left(2t-\frac{\pi}{3}\right)=\frac12\operatorname{sen}2t-\frac{\sqrt3}{2}\cos 2t$ → $\dfrac{1}{s^2+4}-\dfrac{\sqrt3}{2}\cdot\dfrac{s}{s^2+4}$.

### 2.4 ⏱️ Dónde se va el tiempo en Laplace

- **Intentar la integral impropia a mano** (partes dos veces): siempre es una transformada evaluada.
- **Evaluar en $s$ equivocado:** el $s$ es el número que acompaña a $-t$ en la exponencial ($e^{-3t}$ → $s=3$).
- **Usar la 2ª traslación** en $(t-1)^3$ o $\operatorname{sen}(2t-\frac{\pi}{3})$: sin escalón $E(t-a)$ en el enunciado, se desarrolla.
- **Llevar todo a denominador común** cuando no lo piden: la suma de fracciones ya es respuesta.

---

## 3 · Sistemas estables (Ej3)

### 3.1 Factorizar rápido

- **Cuadrática:** $s=\dfrac{-b\pm\sqrt{b^2-4c}}{2}$; si $b^2-4c<0$, raíces $-\dfrac{b}{2}\pm j\,\dfrac{\sqrt{4c-b^2}}{2}$.
- **Suma y producto:** $s^2+bs+c=(s-p_1)(s-p_2)$ con $p_1+p_2=-b$ y $p_1p_2=c$. Si conocés una raíz, la otra sale de la suma.
- **Completar cuadrados:** $s^2+bs+c=\left(s+\dfrac b2\right)^2+\left(c-\dfrac{b^2}{4}\right)$. Ejemplo 2026: $s^2+8s+17=(s+4)^2+1$.
- **Cúbica:** probar $\pm1,\pm2,\pm3$ (divisores del término independiente) y bajar con Ruffini.

### 3.2 🆕 Hallar $k$: la cuenta en dos líneas

- **"Que $s=p$ no sea polo/cero" o "que sea estable" con un polo en $p>0$:** el polinomio con la $k$ tiene que **anularse en $s=p$**. Se reemplaza $s=p$, se iguala a $0$ y se despeja $k$.
- Después se **divide** ese polinomio por $(s-p)$ con Ruffini para ver qué queda, y se simplifica.

**Control con el parcial 2026:** Tema 1, $1+5+3-k=0$ → $k=9$ y $s^3+5s^2+3s-9=(s-1)(s+3)^2$. Tema 2, $4+2-k=0$ → $k=6$ y $s^2+s-6=(s-2)(s+3)$.

### 3.3 🆕 Módulo por el método gráfico

$$
\lvert G(s_0)\rvert=\lvert K\rvert\cdot\frac{\prod\ \text{distancias de } s_0 \text{ a los ceros}}{\prod\ \text{distancias de } s_0 \text{ a los polos}}\qquad\text{distancia de } x_0+jy_0 \text{ a } p:\ \sqrt{(x_0-p)^2+y_0^2}
$$

Polo doble: su distancia va **al cuadrado**. No olvidar la constante $K$ de adelante.

**Control 2026 (Tema 1):** $G=\dfrac{3(s+2)}{(s+3)^2}$ en $1+j$: al cero $\sqrt{3^2+1}=\sqrt{10}$, al polo $\sqrt{4^2+1}=\sqrt{17}$ → $3\cdot\dfrac{\sqrt{10}}{17}$.

### 3.4 🆕 Fracciones simples: los tres casos con su atajo

Siempre $Y(s)=G(s)\cdot\dfrac1s$ para el escalón, así que **siempre hay un polo en $0$**.

| Denominador | Se plantea | Atajo |
|---|---|---|
| $s\,(s+a)(s+b)$ | $\dfrac{A}{s}+\dfrac{B}{s+a}+\dfrac{C}{s+b}$ | **Tapado** en cada uno: tapar el factor y evaluar en su raíz. |
| $s\,(s+a)^2$ | $\dfrac{A}{s}+\dfrac{B}{s+a}+\dfrac{C}{(s+a)^2}$ | $A$ y $C$ por tapado. $B$: **$A+B=$ coeficiente de $s^2$ del numerador** (casi siempre $0$, entonces $B=-A$). |
| $s\left[(s+a)^2+b^2\right]$ | $\dfrac{A}{s}+\dfrac{Bs+C}{(s+a)^2+b^2}$ | $A$ por tapado. $B$: $A+B=$ coeficiente de $s^2$ del numerador. $C$: igualar el coeficiente de $s$. |

**Antitransformadas que cierran cada caso:**

$$
\frac{A}{s}\to A\qquad\frac{B}{s+a}\to B\,e^{-at}\qquad\frac{C}{(s+a)^2}\to C\,t\,e^{-at}
$$

$$
\frac{Bs+C}{(s+a)^2+b^2}=B\,\frac{s+a}{(s+a)^2+b^2}+\frac{C-aB}{b}\cdot\frac{b}{(s+a)^2+b^2}\ \to\ B\,e^{-at}\cos bt+\frac{C-aB}{b}\,e^{-at}\operatorname{sen}bt
$$

**Control 2026:** Tema 1, $\dfrac{3(s+2)}{s(s+3)^2}$ → $A=\frac{6}{9}=\frac23$, $C=\frac{3\cdot(-1)}{-3}=1$, $B=-\frac23$ → $y=\frac23-\frac23e^{-3t}+t\,e^{-3t}$. Tema 2, $\dfrac{17(s+3)}{s(s^2+8s+17)}$ → $A=3$, $B=-3$, $C=17-8\cdot3=-7$ → $\frac{C-aB}{b}=\frac{-7+12}{1}=5$ → $y=3-3e^{-4t}\cos t+5e^{-4t}\operatorname{sen}t$.

**Dos controles gratis:** $y(0)=0$ (en $t=0$ la suma de los coeficientes sin $t$ da $0$) y valor final $=A=G(0)$.

### 3.5 ⏱️ Dónde se va el tiempo en Sistemas

- **Seguir con un $k$ mal calculado:** arrastra los otros dos ítems. Controlar que el factor se simplifique de verdad.
- **Armar el sistema de 3 ecuaciones** cuando el tapado da dos constantes al toque.
- **Olvidar el $\frac1s$ del escalón** y antitransformar $G$ en vez de $Y$.
- **No repartir el numerador** $Bs+C$ en "$(s+a)$" y "constante": es el paso que más errores trae.
- En el corte por el eje real, **el corte es de $Y(s)$ si hay entrada**, no de $G(s)$.

---

## 4 · Transformada Z (Ej4)

### 4.1 🆕 Ecuación en diferencias de 1er orden: el esqueleto de la cuenta

$$
x(n+1)-a\,x(n)=\text{(dato)},\quad x(0)=x_0\qquad\Rightarrow\qquad zX-z\,x_0-aX=\mathcal{Z}[\text{dato}]
$$

$$
X(z)=\frac{z\,x_0+\mathcal{Z}[\text{dato}]}{z-a}
$$

**Transformadas del dato que aparecen:** constante $c\to\dfrac{cz}{z-1}$ · $b^n\to\dfrac{z}{z-b}$ · $(-b)^n\to\dfrac{z}{z+b}$ · $n\,b^n\to\dfrac{bz}{(z-b)^2}$.

**Una $z$ afuera:** fracciones simples de $\dfrac{X(z)}{z}$ (por tapado), después multiplicar por $z$ y leer $\dfrac{z}{z-p}\to p^n$.

$$
\frac{X}{z}=\frac{\alpha z+\beta}{(z-p)(z-q)}=\frac{A}{z-p}+\frac{B}{z-q}\qquad A=\frac{\alpha p+\beta}{p-q}\qquad B=\frac{\alpha q+\beta}{q-p}
$$

**Verificación (se escribe siempre):** $x(0)$ de la fórmula tiene que dar el dato; $x(1)$ y $x(2)$ de la fórmula tienen que coincidir con los que salen de la recurrencia.

**Potencias que se equivocan:** $(-3)^2=9$, $(-3)^3=-27$, $3^{n+1}=3\cdot3^n$, $(-1)^n\,3^n=(-3)^n$.

### 4.2 🆕 Suma de una serie evaluando $X(z)$

$$
\sum_{n=0}^{\infty}x(n)\,c^{-n}=X(z)\Big|_{z=c}\qquad\text{solo si } c \text{ está en la región de convergencia}
$$

El trabajo es **reescribir el término general** como $x(n)\cdot c^{-n}$:

| Aparece | Se lee como |
|---|---|
| $\dfrac{a^n}{c^n}$ | $x(n)=a^n$, evaluar $\dfrac{z}{z-a}$ en $z=c$ → $\dfrac{c}{c-a}$ |
| $\dfrac{n}{c^n}$ | $x(n)=n$, evaluar $\dfrac{z}{(z-1)^2}$ en $z=c$ → $\dfrac{c}{(c-1)^2}$ |
| $\dfrac{n\,a^n}{c^n}$ | evaluar $\dfrac{az}{(z-a)^2}$ en $z=c$ → $\dfrac{ac}{(c-a)^2}$ |
| $\dfrac{(-1)^n}{c^n}$ | $x(n)=(-1)^n$, evaluar $\dfrac{z}{z+1}$ → $\dfrac{c}{c+1}$ |
| $\dfrac{a^n}{n!\,c^n}$ | evaluar $e^{a/z}$ → $e^{a/c}$ |
| suma de dos términos | se separa en dos series y se suman los resultados |

**Si la suma arranca en $n=1$:** restar el término $n=0$, que es $x(0)$.

**Geométrica directa**, como control: $\sum_{n=0}^{\infty}r^n=\dfrac{1}{1-r}$ con $\lvert r\rvert<1$.

### 4.3 ⏱️ Dónde se va el tiempo en Z

- **Hacer fracciones simples de $X(z)$** en vez de $\dfrac{X(z)}{z}$: no queda nada de la tabla.
- **Olvidar el $-z\,x(0)$** del desplazamiento.
- **No verificar:** la verificación son dos renglones y avisa si el punto está bien.
- **Aritmética de fracciones** al evaluar: hacer primero el denominador ($c-a$) y recién después dividir.

---

## 5 · Herramientas generales

$$
\int u\,dv=uv-\int v\,du\qquad\int e^{-at}dt=-\frac{e^{-at}}{a}\qquad\int_0^\infty e^{-at}dt=\frac1a\qquad\int\frac{du}{u+p}=\ln\lvert u+p\rvert\qquad\int\frac{du}{u^2+b^2}=\frac1b\operatorname{arctg}\frac ub
$$

$$
\frac1j=-j\qquad j^2=-1\qquad\lvert a+bj\rvert=\sqrt{a^2+b^2}\qquad e^{jx}=\cos x+j\operatorname{sen}x\qquad\ln a-\ln b=\ln\frac ab
$$

**Ruffini en una línea:** bajar el primer coeficiente; multiplicar por la raíz y sumar al siguiente; el último número tiene que dar $0$.

---

*Generado el 2026-12-01 desde las guías `apuntes/md/01–04` y `06` (parcial del 2026-10-06 resuelto),
`repaso/formulario-complemento.md` y `repaso/machete.md`. Todas las integrales, transformadas, sumas
y controles numéricos verificados con sympy.*
