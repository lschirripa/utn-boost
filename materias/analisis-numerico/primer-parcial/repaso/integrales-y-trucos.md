## 1 · Fourier (Ej1)

### 1.1 Las seis integrales, ya evaluadas entre $0$ y $L$

Con $\omega_0=\dfrac{\pi}{L}$. Si el dato es $\alpha t+\beta$, se combinan filas; no se integra de nuevo.

| Integral | Resultado | $m$ par | $m$ impar |
|---|---|---|---|
| $\int_0^L \cos(m\omega_0 t)\,dt$ | $0$ | $0$ | $0$ |
| $\int_0^L \operatorname{sen}(m\omega_0 t)\,dt$ | $\dfrac{L}{m\pi}\left[1-(-1)^m\right]$ | $0$ | $\dfrac{2L}{m\pi}$ |
| $\int_0^L t\cos(m\omega_0 t)\,dt$ | $\dfrac{L^2}{m^2\pi^2}\left[(-1)^m-1\right]$ | $0$ | $-\dfrac{2L^2}{m^2\pi^2}$ |
| $\int_0^L t\operatorname{sen}(m\omega_0 t)\,dt$ | $-\dfrac{L^2}{m\pi}(-1)^m$ | $-\dfrac{L^2}{m\pi}$ | $\dfrac{L^2}{m\pi}$ |
| $\int_0^L t^2\cos(m\omega_0 t)\,dt$ | $\dfrac{2L^3}{m^2\pi^2}(-1)^m$ | $\dfrac{2L^3}{m^2\pi^2}$ | $-\dfrac{2L^3}{m^2\pi^2}$ |
| $\int_0^L t^2\operatorname{sen}(m\omega_0 t)\,dt$ | $-\dfrac{L^3}{m\pi}(-1)^m+\dfrac{2L^3}{m^3\pi^3}\left[(-1)^m-1\right]$ | $-\dfrac{L^3}{m\pi}$ | $\dfrac{L^3}{m\pi}-\dfrac{4L^3}{m^3\pi^3}$ |

### 1.2 Primitivas con $t^2$ y partes en tabla

$$
\int t^2\cos(wt)\,dt=\frac{t^2\operatorname{sen}(wt)}{w}+\frac{2t\cos(wt)}{w^2}-\frac{2\operatorname{sen}(wt)}{w^3}
$$

$$
\int t^2\operatorname{sen}(wt)\,dt=-\frac{t^2\cos(wt)}{w}+\frac{2t\operatorname{sen}(wt)}{w^2}+\frac{2\cos(wt)}{w^3}
$$

**Partes en tabla** (para no hacer partes dos veces): una columna deriva el polinomio hasta $0$ ($t^2,\ 2t,\ 2,\ 0$), la otra integra la trigonométrica ($\cos,\ \frac{\operatorname{sen}}{w},\ -\frac{\cos}{w^2},\ -\frac{\operatorname{sen}}{w^3}$); se multiplica en diagonal con signos $+,-,+$.

### 1.3 Valor medio sin integrar y valores en $\frac{m\pi}{2}$

| Dato en $(0,L)$ | constante $c$ | recta $\alpha t+\beta$ | $t^2$ |
|---|---|---|---|
| $\dfrac{a_0}{2}$ (par) | $c$ | $\dfrac{\alpha L}{2}+\beta$ | $\dfrac{L^2}{3}$ |

$$
\cos\!\left(\tfrac{m\pi}{2}\right)=\begin{cases}0 & m\text{ impar}\\(-1)^{m/2} & m\text{ par}\end{cases}\qquad\operatorname{sen}\!\left(\tfrac{m\pi}{2}\right)=\begin{cases}0 & m\text{ par}\\(-1)^{(m-1)/2} & m\text{ impar}\end{cases}
$$

### 1.4 Sumas conocidas, para controlar el ítem de sumar una serie

$$
\sum_{k=0}^{\infty}\frac{1}{(2k+1)^2}=\frac{\pi^2}{8}\qquad\sum_{m=1}^{\infty}\frac{1}{m^2}=\frac{\pi^2}{6}\qquad\sum_{m=1}^{\infty}\frac{(-1)^m}{m^2}=-\frac{\pi^2}{12}\qquad\sum_{k=0}^{\infty}\frac{(-1)^k}{2k+1}=\frac{\pi}{4}
$$

---

## 2 · Laplace (Ej2)

### 2.1 Multiplicación por $t$ y por $t^2$, ya derivadas

$\int_0^\infty t^n f(t)\,e^{-kt}\,dt$ es la fila correspondiente evaluada en $s=k$.

| $f(t)$ | $t\,e^{-at}$ | $t^2e^{-at}$ | $t\operatorname{sen}(bt)$ | $t\cos(bt)$ | $t^2\operatorname{sen}(bt)$ | $t^2\cos(bt)$ |
|---|---|---|---|---|---|---|
| $\mathcal{L}[f]$ | $\dfrac{1}{(s+a)^2}$ | $\dfrac{2}{(s+a)^3}$ | $\dfrac{2bs}{(s^2+b^2)^2}$ | $\dfrac{s^2-b^2}{(s^2+b^2)^2}$ | $\dfrac{2b\,(3s^2-b^2)}{(s^2+b^2)^3}$ | $\dfrac{2s\,(s^2-3b^2)}{(s^2+b^2)^3}$ |

Si hay que derivar a mano: **no desarrollar el denominador**; en la segunda derivada se simplifica un factor $(s^2+b^2)$ arriba y abajo.

### 2.2 División por $t$: las tres integrales que salen

| Viene de | $\int_k^\infty F(u)\,du$ | Resultado |
|---|---|---|
| $\dfrac{\operatorname{sen}(bt)}{t}$ | $\int_k^\infty\dfrac{b}{u^2+b^2}\,du$ | $\dfrac{\pi}{2}-\operatorname{arctg}\dfrac{k}{b}$ |
| $\dfrac{e^{-pt}-e^{-qt}}{t}$ | $\int_k^\infty\left(\dfrac{1}{u+p}-\dfrac{1}{u+q}\right)du$ | $\ln\dfrac{k+q}{k+p}$ |
| $\dfrac{\cos(pt)-\cos(qt)}{t}$ | $\int_k^\infty\left(\dfrac{u}{u^2+p^2}-\dfrac{u}{u^2+q^2}\right)du$ | $\dfrac12\ln\dfrac{k^2+q^2}{k^2+p^2}$ |

$\operatorname{arctg}\frac{1}{\sqrt3}=\frac{\pi}{6}$ · $\operatorname{arctg}1=\frac{\pi}{4}$ · $\operatorname{arctg}\sqrt3=\frac{\pi}{3}$

### 2.3 Potencias ya bajadas (evitan Euler)

$$
\operatorname{sen}^2x=\frac{1-\cos 2x}{2}\qquad\cos^2x=\frac{1+\cos 2x}{2}\qquad\operatorname{sen}^3x=\frac{3\operatorname{sen}x-\operatorname{sen}3x}{4}\qquad\cos^3x=\frac{3\cos x+\cos 3x}{4}
$$

$$
\operatorname{sh}x=\frac{e^x-e^{-x}}{2}\qquad\operatorname{ch}x=\frac{e^x+e^{-x}}{2}
$$

---

## 3 · Sistemas estables (Ej3)

### 3.1 Factorizar un cuadrático sin resolvente

$s^2+bs+c=(s-p_1)(s-p_2)$ con $p_1+p_2=-b$ y $p_1\,p_2=c$: si ya conocés una raíz (el polo que se cancela), la otra sale de la suma. Raíces complejas: $-\dfrac{b}{2}\pm j\,\dfrac{\sqrt{4c-b^2}}{2}$.

### 3.2 Fracciones simples con escalón: las constantes sin armar el sistema

| $Y(s)$ | Planteo | Atajo |
|---|---|---|
| $\dfrac{N(s)}{s\,(s+a)^2}$ | $\dfrac{A}{s}+\dfrac{B}{s+a}+\dfrac{C}{(s+a)^2}$ | $A$ y $C$ por tapado; $A+B=$ coeficiente de $s^2$ de $N$ (si $N$ no tiene $s^2$, $B=-A$) |
| $\dfrac{N(s)}{s\left[(s+a)^2+b^2\right]}$ | $\dfrac{A}{s}+\dfrac{Bs+C}{(s+a)^2+b^2}$ | $A$ por tapado; $A+B=$ coeficiente de $s^2$ de $N$; $2aA+C=$ coeficiente de $s$ de $N$ |

**El par complejo, ya prestado y antitransformado:**

$$
\frac{Bs+C}{(s+a)^2+b^2}\ \longrightarrow\ B\,e^{-at}\cos bt+\frac{C-aB}{b}\,e^{-at}\operatorname{sen}bt
$$

---

## 4 · Transformada Z (Ej4)

### 4.1 Ecuación en diferencias de 1er orden, ya despejada

$$
x(n+1)-a\,x(n)=g(n),\quad x(0)=x_0\qquad\Longrightarrow\qquad X(z)=\frac{z\,x_0+\mathcal{Z}[g(n)]}{z-a}
$$

**Fracciones simples de $\frac{X}{z}$ con dos polos, por tapado:**

$$
\frac{\alpha z+\beta}{(z-p)(z-q)}=\frac{A}{z-p}+\frac{B}{z-q}\qquad A=\frac{\alpha p+\beta}{p-q}\qquad B=\frac{\alpha q+\beta}{q-p}
$$

**Potencias que se equivocan:** $(-3)^2=9$ · $(-3)^3=-27$ · $3^{n+1}=3\cdot3^n$ · $(-1)^n\,3^n=(-3)^n$

### 4.2 Suma de una serie: $X(z)$ ya evaluada en $z=c$

| Término general | $\dfrac{a^n}{c^n}$ | $\dfrac{(-1)^n}{c^n}$ | $\dfrac{n}{c^n}$ | $\dfrac{n\,a^n}{c^n}$ | $\dfrac{a^n}{n!\,c^n}$ |
|---|---|---|---|---|---|
| Suma desde $n=0$ | $\dfrac{c}{c-a}$ | $\dfrac{c}{c+1}$ | $\dfrac{c}{(c-1)^2}$ | $\dfrac{a\,c}{(c-a)^2}$ | $e^{a/c}$ |

Si la suma arranca en $n=1$, se resta $x(0)$.

---

## 5 · Integrales sueltas

$$
\int_0^\infty e^{-at}dt=\frac1a\qquad\int\frac{du}{u+p}=\ln\lvert u+p\rvert\qquad\int\frac{du}{u^2+b^2}=\frac1b\operatorname{arctg}\frac ub\qquad\int\frac{u\,du}{u^2+b^2}=\frac12\ln(u^2+b^2)
$$

---
*Generado el 2026-12-01. Complemento del machete: acá van solo las cuentas ya hechas que el machete no trae; las recetas, identidades y frases están en `repaso/machete.md`. Todo verificado con sympy.*
