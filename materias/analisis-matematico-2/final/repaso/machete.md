# Machete — Final AM2 (versión corta)

> Fórmulas y métodos de todo lo que puede caer, sin ejemplos. Notación de las guías:
> $f=(P,Q,R)$, $\check n$ versor normal, $N$ normal sin normalizar, $\varphi$ potencial.
> En toda respuesta: **nombre del teorema + hipótesis + orientación elegida**.

## 1 · Flujo

$$
\Phi=\iint_S f\cdot\check n\,d\sigma=\iint_D f\big(\sigma(u,v)\big)\cdot N\,du\,dv,\qquad N=\sigma'_u\times\sigma'_v\ \ (\text{sin normalizar})
$$

Cambiar la orientación cambia el signo. **Antes de decidir, calcular siempre** $\operatorname{div}f=P'_x+Q'_y+R'_z$.

| El enunciado dice | Camino |
|---|---|
| "frontera de…", "saliente", "exterior" | Gauss (1.1) |
| superficie abierta (paraboloide, semiesfera) con campo feo o con funciones desconocidas, y divergencia corta | Gauss con tapa (1.2) |
| campo solenoidal del que sólo dan $f(x,y,0)$ | Gauss con tapa (1.2) |
| porción de un plano, plano tangente, gráfica con campo polinómico, cilindro en el primer octante | directo (1.3) |
| "flujo del rotor" | Stokes (2.5) |

### 1.1 Gauss

Hipótesis: $f\in C^1$ en $V$, $S=\partial V$ cerrada, normal saliente.

$$
\oiint_S f\cdot\check n\,d\sigma=\iiint_V\operatorname{div}f\,dV
$$

① Divergencia. ② Describir $V$ y elegir coordenadas (§5). ③ Integrar, con el jacobiano.

- $\operatorname{div}f=k$ constante ⇒ $\Phi=k\cdot\operatorname{vol}(V)$. Solenoidal ($\operatorname{div}f=0$) ⇒ flujo nulo por toda superficie cerrada.
- Si piden el flujo de $\nabla\varphi$: primero armar el campo derivando $\varphi$.
- "¿Se puede aplicar Gauss en forma directa?" Completar cuadrados y ver si la superficie es cerrada; abierta ⇒ no.

### 1.2 Gauss con tapa (superficie abierta)

1. Cerrar $S$ con una tapa plana $T$ (en $z=k$); queda el cuerpo $V$.
2. $\iiint_V\operatorname{div}f\,dV$.
3. Flujo saliente por la tapa: piso, normal $(0,0,-1)$ ⇒ $\Phi_T=-\iint R(x,y,k)\,dA$; techo, normal $(0,0,1)$ ⇒ $\Phi_T=+\iint R(x,y,k)\,dA$.
4. Restar:

$$
\Phi_S=\iiint_V\operatorname{div}f\,dV-\Phi_T\qquad(\text{flujo saliente por }S)
$$

5. Comparar la saliente con la orientación pedida: cúpula ⇒ saliente coincide con $z^+$; cuenco ⇒ es la opuesta y cambia el signo.

Solenoidal con $f(x,y,0)$ dado: la triple da $0$ ⇒ $\Phi_S=-\Phi_T$.

### 1.3 Directo

1. Elegir $N$ de la tabla y ajustar el signo a la orientación pedida (si no coincide, $-N$).
2. Reemplazar la superficie en el campo (por ejemplo $z=g(x,y)$).
3. $f\cdot N$, e integrar sobre la **proyección** (no multiplicar por $\lVert N\rVert$).

| Superficie | $N$ | Apunta a | Se integra en |
|---|---|---|---|
| $z=g(x,y)$ | $(-g'_x,-g'_y,1)$ | $z^+$ | $(x,y)$ en $D_{xy}$ |
| $y=g(x,z)$ | $(-g'_x,1,-g'_z)$ | $y^+$ | $(x,z)$ en $D_{xz}$ |
| $x=g(y,z)$ | $(1,-g'_y,-g'_z)$ | $x^+$ | $(y,z)$ en $D_{yz}$ |
| plano $ax+by+cz=d$ | $(a,b,c)$ | según el signo de sus componentes | proyección sobre un plano coordenado |
| cilindro $(x-a)^2+(y-b)^2=R^2$, $\sigma=(a+R\cos t,\ b+R\operatorname{sen}t,\ z)$ | $(R\cos t,R\operatorname{sen}t,0)$ | saliente | $(t,z)$ |
| esfera de radio $R$ | versor $\dfrac{(x,y,z)}{R}$ | saliente | (sale por Gauss) |

- **V/F de signo:** alcanza con el signo de $f\cdot N$ sobre la superficie, sin integrar.
- **Superficie = plano tangente a algo:** primero el plano (4.2), después directo.
- **Completar cuadrados:** $x^2+y^2=2x$ ⇔ $(x-1)^2+y^2=1$; $x^2+y^2+z^2-2z=0$ ⇔ $x^2+y^2+(z-1)^2=1$.

## 2 · Circulación (trabajo)

$$
\int_C f\cdot ds=\int_a^b f\big(\lambda(t)\big)\cdot\lambda'(t)\,dt
$$

Invertir el sentido cambia el signo; por tramos se suma. Curva plana cerrada: positivo = antihorario.

**Orden de preguntas:** ① ¿conservativo? ⇒ potencial. ② ¿plana cerrada? ⇒ Green. ③ ¿plana abierta con campo feo? ⇒ cerrar con un segmento. ④ ¿en el espacio, o dan $Df$ o $\operatorname{rot}f$? ⇒ Stokes. ⑤ Si no, por definición.

| Curva | Parametrización | Sentido |
|---|---|---|
| segmento de $A$ a $B$ | $A+t(B-A)$, $t\in[0,1]$ | de $A$ a $B$ |
| segmento sobre el eje $x$ | $(t,0)$ | queda $\int P(x,0)\,dx$ |
| circunferencia de centro $(a,b)$ y radio $R$ | $(a+R\cos t,\ b+R\operatorname{sen}t)$, $t\in[0,2\pi]$ | antihorario |
| elipse $\frac{x^2}{a^2}+\frac{y^2}{b^2}=1$ | $(a\cos t,\ b\operatorname{sen}t)$ | antihorario |
| gráfica $y=g(x)$ | $(t,g(t))$ | $x$ creciente |
| cilindro $x^2+y^2=R^2$ ∩ plano $z=ax+by+c$ | $(R\cos t,\ R\operatorname{sen}t,\ aR\cos t+bR\operatorname{sen}t+c)$ | antihorario visto desde arriba |

### 2.1 Campo conservativo y potencial

- **Test:** $P'_y=Q'_x$ (en $\mathbb R^3$, jacobiana simétrica: además $P'_z=R'_x$ y $Q'_z=R'_y$, o sea $\operatorname{rot}f=\bar 0$) **y** dominio sin agujeros ⇒ $f=\nabla\varphi$.
- **Potencial:** $\varphi=\int P\,dx+c(y,z)$ → derivar respecto de $y$ e igualar a $Q$ → derivar respecto de $z$ e igualar a $R$ → verificar $\nabla\varphi=f$.

$$
\int_C f\cdot ds=\varphi(\text{final})-\varphi(\text{inicial}),\qquad\text{curva cerrada}\Rightarrow 0
$$

- **Dominio con agujero** (denominador $x^2+y^2$): las cruzadas iguales no alcanzan. $\dfrac{(-y,x)}{x^2+y^2}$ no es conservativo en $\mathbb R^2-\{(0,0)\}$ (circulación $2\pi$ por una circunferencia centrada en el origen); sí lo es restringido a un dominio sin el agujero. $\dfrac{(2x,2y)}{x^2+y^2}$ sí: $\varphi=\ln(x^2+y^2)$. Para afirmar: exhibir $\varphi$. Para negar: circular alrededor del agujero.
- **Línea equipotencial por $P_0$:** $\varphi(x,y)=\varphi(P_0)$, recortada al dominio.

### 2.2 Green (curva plana cerrada)

Hipótesis: $f=(P,Q)\in C^1$ en un abierto que contiene a $D$; $C=\partial D$ cerrada, simple, regular a trozos, orientada positivamente.

$$
\oint_{C^+}f\cdot ds=\iint_D\big(Q'_x-P'_y\big)\,dx\,dy
$$

- Si $Q'_x-P'_y=k$ constante: $k\cdot\text{área}(D)$. Si piden sentido horario: signo $-$.
- Si dan $Df$ en lugar de $f$: $Q'_x$ es fila 2, columna 1; $P'_y$ es fila 1, columna 2.
- Si el borde de $D$ es "la solución de…" o "la trayectoria ortogonal a…": resolver primero la EDO (§3), verificarla y después Green.

### 2.3 Green con curva abierta

① Cerrar con un segmento $L$ de modo que $C\cup L$ quede antihoraria. ② Doble sobre $D$. ③ Restar el segmento:

$$
\int_C f\cdot ds=\iint_D\big(Q'_x-P'_y\big)\,dx\,dy-\int_L f\cdot ds,\qquad\text{sobre el eje }x:\ \int_L=\int P(x,0)\,dx
$$

Sirve también con datos parciales: dan $Q'_x-P'_y$ y el valor del campo sobre el eje, $f(x,0)$.

### 2.4 Área por Green

$$
\text{área}(D)=\oint_{C^+}x\,dy=-\oint_{C^+}y\,dx=\frac12\oint_{C^+}x\,dy-y\,dx
$$

Campos con $Q'_x-P'_y=1$: $(0,x)$, $(-y,0)$, $\tfrac12(-y,x)$.

### 2.5 Stokes (curva en el espacio)

Hipótesis: $f\in C^1$; $S$ orientable, regular a trozos, con borde $C$ cerrado; orientaciones compatibles (mano derecha).

$$
\oint_C f\cdot ds=\iint_S\operatorname{rot}f\cdot\check n\,d\sigma,\qquad\operatorname{rot}f=\big(R'_y-Q'_z,\ P'_z-R'_x,\ Q'_x-P'_y\big)
$$

1. Hallar la curva: igualar las dos superficies ⇒ proyección $D$ y plano donde vive.
2. Tomar $S$ **plana** con ese borde.
3. Rotor. Si dan $Df=(a_{ij})$: $\operatorname{rot}f=(a_{32}-a_{23},\ a_{13}-a_{31},\ a_{21}-a_{12})$; la diagonal no se usa.
4. $\operatorname{rot}f\cdot N$, reemplazando $z$ por la ecuación del plano; integrar sobre $D$.
5. Escribir la orientación: normal hacia arriba ⇔ curva antihoraria vista desde arriba.

| $S$ | $N$ | Queda |
|---|---|---|
| disco en $z=z_0$ | $(0,0,1)$ | 3ª componente del rotor |
| plano $z=ax+by+c$ | $(-a,-b,1)$ | sobre la proyección $D$ |
| plano $y=k$ | $(0,1,0)$ | 2ª componente del rotor |

Sobre un disco centrado en el origen, los términos con $x$, $y$ o $xy$ sueltos integran $0$. $\iint_D x\,dA=\bar x\cdot\text{área}(D)$.

### 2.6 "Hallar $g$ (o la constante) para que…"

| Condición | Ecuación |
|---|---|
| conservativo / trabajo nulo por toda curva cerrada | $P'_y=Q'_x$ |
| circulación $=k\cdot$ área para toda región | $Q'_x-P'_y\equiv k$ |
| solenoidal | $\operatorname{div}f=0$ |
| flujo $=k\cdot$ volumen para todo cuerpo | $\operatorname{div}f\equiv k$ |

Queda una EDO en $g$ (al derivar $g'(x)$ respecto de $x$ aparece $g''$). El dato $f(0,1)=(\dots)$ da $g(0)$ y $g'(0)$. Resolver con §3 y verificar.

## 3 · Ecuaciones diferenciales

SG: familia con tantas constantes como el orden. SP: la SG con las constantes fijadas. SS: solución que no sale de la SG. **V/F "¿es solución?":** derivar, reemplazar y ver si queda una identidad.

### 3.1 Primer orden

| Tipo | Forma | Método |
|---|---|---|
| separable | $y'=A(x)\,B(y)$ | $\displaystyle\int\frac{dy}{B(y)}=\int A(x)\,dx+C$ |
| lineal | $y'+P(x)\,y=Q(x)$ (coeficiente de $y'$ igual a 1) | $\mu=e^{\int P\,dx}$, $\ y=\dfrac1\mu\left(\displaystyle\int\mu\,Q\,dx+C\right)$ |
| homogénea | $y'=F(y/x)$ | $y=ux$, $y'=u+xu'$ ⇒ separable en $u$ |
| $M\,dx+N\,dy=0$ | — | dividir por $dx$, despejar $y'$ y clasificar |

### 3.2 Familias de curvas y trayectorias ortogonales

1. **Ecuación diferencial de la familia:** derivar y **eliminar la constante** ⇒ $y'=f(x,y)$.
2. **Trayectorias ortogonales:** cambiar por $y'=-\dfrac{1}{f(x,y)}$ y resolver.
3. Si piden la que pasa por un punto: fijar la constante al final.

Dos familias son ortogonales ⇔ el producto de sus pendientes es $-1$ en cada punto. Pares conocidos: $y=kx^n\ \perp\ x^2+ny^2=C$; $\ xy=k\ \perp\ x^2-y^2=C$.

**Líneas de campo** de $F=(P,Q)$: $\dfrac{dy}{dx}=\dfrac{Q}{P}$. Si $F=\nabla\varphi$, son ortogonales a las equipotenciales $\varphi=c$.

### 3.3 Segundo orden: $y''+ay'+by=h(x)$

$y=y_H+y_p$. Primero $y_H$ con $r^2+ar+b=0$:

| Raíces | $y_H$ |
|---|---|
| $r_1\ne r_2$ reales | $C_1e^{r_1x}+C_2e^{r_2x}$ |
| $r$ doble | $(C_1+C_2x)\,e^{rx}$ |
| $\alpha\pm\beta i$ | $e^{\alpha x}\big(C_1\cos\beta x+C_2\operatorname{sen}\beta x\big)$ |

Después $y_p$, mirando **antes** si hay resonancia (el candidato ya está en $y_H$):

| $h(x)$ | Candidato | Con resonancia |
|---|---|---|
| polinomio de grado $n$ | polinomio completo de grado $n$ | $\times x$ (pasa cuando $r=0$ es raíz) |
| $k\,e^{mx}$ | $A\,e^{mx}$ | $\times x$; si $m$ es raíz doble, $\times x^2$ |
| $\cos\omega x$ o $\operatorname{sen}\omega x$ | $A\cos\omega x+B\operatorname{sen}\omega x$ | $\times x$ (pasa cuando $r=\pm\omega i$) |

Derivar el candidato, reemplazar e igualar coeficientes.

**Condiciones:** se aplican a $y_H+y_p$ completa. "Recta tangente $y=mx+c$ en $(0,y_0)$" ⇒ $y(0)=c$ e $y'(0)=m$. "Pasa por el origen con pendiente 2" ⇒ $y(0)=0$, $y'(0)=2$.

**Lo que piden después:** máximo y mínimo de la solución en $[a,b]$ (puntos con $y'=0$ más los dos bordes); un límite; la curva como borde de una región (Green) o como parte de una curva en el espacio (4.5).

## 4 · Cálculo diferencial en varias variables

### 4.1 Gradiente y derivada direccional ($f$ diferenciable)

$$
f'(X_0,\check u)=\nabla f(X_0)\cdot\check u,\qquad\lVert\check u\rVert=1
$$

Con $\nabla f=(p,q)$: máxima $\lVert\nabla f\rVert$ en $\dfrac{\nabla f}{\lVert\nabla f\rVert}$; mínima $-\lVert\nabla f\rVert$ en el opuesto ("máximo decrecimiento"); nula en $\pm\dfrac{(-q,p)}{\lVert\nabla f\rVert}$. Normalizar siempre la dirección. Recta normal a la curva de nivel por $P$: dirección $\nabla f(P)$.

### 4.2 Plano tangente y recta normal

| Superficie | Normal | Plano tangente en $P$ |
|---|---|---|
| $F(x,y,z)=c$ | $\nabla F(P)$ | $\nabla F(P)\cdot(X-P)=0$ |
| gráfico $z=f(x,y)$ | $(f'_x,f'_y,-1)$ | $z=f(P)+f'_x\,(x-x_0)+f'_y\,(y-y_0)$ |
| paramétrica $\sigma(u,v)$ | $\sigma'_u\times\sigma'_v$ en $(u_0,v_0)$ | con esa normal, por $P=\sigma(u_0,v_0)$ |

Recta normal: $X=P+t\,\vec n$. "Paralelo al plano $ax+by+cz=d$": $\nabla F(X_0)=\lambda(a,b,c)$ y $X_0\in S$. "Horizontal" o "paralelo al $xy$": $F'_x=F'_y=0$. Plano ⟂ recta: normal del plano ∥ dirección de la recta.

### 4.3 Función implícita: $F(x,y,z)=0$ define $z=f(x,y)$

① Hallar $z_0$ (punto completo $P$). ② Escribir las hipótesis: $F(P)=0$, $F\in C^1$ en un entorno de $P$, $F'_z(P)\ne0$. ③ Derivar:

$$
f'_x=-\frac{F'_x}{F'_z},\qquad f'_y=-\frac{F'_y}{F'_z}\qquad(\text{evaluadas en }P)
$$

Después se usa $\nabla f$ como en 4.1, 4.2 o 4.7.

### 4.4 Regla de la cadena: $h=f\circ g$

$$
\nabla h(A)=\nabla f\big(g(A)\big)\cdot Dg(A)
$$

$\nabla f$ se evalúa en el punto imagen $g(A)$, no en $A$. Si el dato es un plano tangente al gráfico de $f$, de ahí salen $f$ y $\nabla f$ en ese punto. Un producto como $x\cdot f(x,y)$ no es composición: regla del producto.

### 4.5 Curvas en el espacio

- Paramétrica $\lambda(t)$: hallar $t_0$ con $\lambda(t_0)=P$ (verificar las tres componentes); tangente $\lambda'(t_0)$.
- Intersección de $F_1=0$ y $F_2=0$: tangente $\nabla F_1(P)\times\nabla F_2(P)$.
- Recta tangente: $X=P+t\,\vec T$. Plano normal: $\vec T\cdot(X-P)=0$.
- Punto regular: curva, $\lambda'(t_0)\ne\bar 0$; superficie, $\sigma'_u\times\sigma'_v\ne\bar 0$. Punto simple: un único valor del parámetro.

### 4.6 Función partida en el origen: todo por definición

**Derivada direccional**, con $\check u=(a,b)$, $a^2+b^2=1$:

$$
f'\big((0,0),(a,b)\big)=\lim_{h\to0}\frac{f(ha,hb)-f(0,0)}{h}
$$

Ojo: $\sqrt{h^2}=\lvert h\rvert$; si queda $\lvert h\rvert$, límites laterales. Las parciales son $(1,0)$ y $(0,1)$.

**Continuidad:** $\lim_{(x,y)\to(0,0)}f=f(0,0)$. Para afirmar, acotar con $\dfrac{x^2}{x^2+y^2}\le1$, $\dfrac{y^2}{x^2+y^2}\le1$, $\dfrac{\lvert x\rvert}{\sqrt{x^2+y^2}}\le1$. Para negar, dos caminos con límite distinto (ejes, $y=mx$).

**Diferenciable ("admite plano tangente"):** ① parciales por definición; ② cociente

$$
q(h,k)=\frac{f(h,k)-f(0,0)-f'_x(0,0)\,h-f'_y(0,0)\,k}{\sqrt{h^2+k^2}}
$$

③ probar $k=h$: si no tiende a $0$, no es diferenciable; para afirmar que sí, acotar $\lvert q\rvert$.

$C^1$ ⇒ diferenciable ⇒ continua, con todas las direccionales $=\nabla f\cdot\check u$ y con plano tangente. Ninguna vuelve. Atajos para negar: no es continua; falta alguna direccional; la direccional no es lineal en $(a,b)$.

### 4.7 Aproximación lineal y Taylor de grado 2

$$
f(x,y)\approx f(x_0,y_0)+f'_x(x_0,y_0)\,(x-x_0)+f'_y(x_0,y_0)\,(y-y_0)
$$

Punto base redondo; incrementos = pedido − base, con signo.

$$
p_2=f+f'_x\,\Delta x+f'_y\,\Delta y+\tfrac12\Big(f''_{xx}\,\Delta x^2+2f''_{xy}\,\Delta x\,\Delta y+f''_{yy}\,\Delta y^2\Big)
$$

Leer de un $p_2$ dado: $f''_{xx}=2\cdot\text{coef}(\Delta x^2)$, $f''_{xy}=\text{coef}(\Delta x\,\Delta y)$, $f''_{yy}=2\cdot\text{coef}(\Delta y^2)$. Sin términos lineales ⇒ punto crítico. Si viene en potencias de $x$, $y$: $\nabla f(a,b)=\nabla p_2(a,b)$.

### 4.8 Extremos

① $f'_x=0$, $f'_y=0$: factorizar y resolver por casos; filtrar con el dominio. ② Hessiano en cada punto:

$$
\det Hf=f''_{xx}\,f''_{yy}-\big(f''_{xy}\big)^2
$$

| $\det Hf>0$, $f''_{xx}>0$ | $\det Hf>0$, $f''_{xx}<0$ | $\det Hf<0$ | $\det Hf=0$ |
|---|---|---|---|
| mínimo local | máximo local | punto silla | no decide: signo de $f(X)-f(P_0)$ |

- **Absolutos en un cerrado y acotado** (existen por Weierstrass): críticos del interior + frontera parametrizada ($h(t)=f(\gamma(t))$, $h'(t)=0$) + vértices; comparar valores.
- **Sin derivadas o si no decide:** $f(X)\ge f(P_0)$ para todo $X$ ⇒ mínimo absoluto; estricto si la igualdad vale sólo en $P_0$.

## 5 · Integrales múltiples, áreas y longitud

$$
\iint_D f(x,y)\,dx\,dy=\iint_{D^*}f\big(x(u,v),y(u,v)\big)\,\lvert J\rvert\,du\,dv,\qquad J=\begin{vmatrix}x'_u&x'_v\\ y'_u&y'_v\end{vmatrix}
$$

| Sistema | Fórmulas | $\lvert J\rvert$ |
|---|---|---|
| polares / cilíndricas | $x=r\cos\varphi$, $y=r\operatorname{sen}\varphi$, ($z=z$) | $r$ |
| polares corridas | $x=x_0+r\cos\varphi$, $y=y_0+r\operatorname{sen}\varphi$ | $r$ |
| polares elípticas | $x=a\,r\cos\varphi$, $y=b\,r\operatorname{sen}\varphi$, $0\le r\le1$ | $a\,b\,r$ |
| esféricas ($\theta$ desde $z^+$) | $x=\rho\operatorname{sen}\theta\cos\varphi$, $y=\rho\operatorname{sen}\theta\operatorname{sen}\varphi$, $z=\rho\cos\theta$ | $\rho^2\operatorname{sen}\theta$ |
| lineal | $x=\alpha u+\beta v$, $y=\gamma u+\delta v$ | $\lvert\alpha\delta-\beta\gamma\rvert$; $\ \text{área}(D)=\lvert J\rvert\cdot\text{área}(D^*)$ |

### 5.1 Volumen y masa

Cuerpo: piso $\le z\le$ techo sobre $D$. Borde de $D$: **igualar piso y techo**; si hay un cilindro, manda el radio más chico.

$$
V=\iint_D(\text{techo}-\text{piso})\,dA,\qquad m=\iiint_V\delta\,dV=\int_{\varphi_1}^{\varphi_2}\!\!\int_0^{r_0}\!\!\int_{\text{piso}}^{\text{techo}}\delta\cdot r\,dz\,dr\,d\varphi
$$

- **Superficies con $r$:** paraboloide $z=r^2$ o $z=c-r^2$; cono $z=r$ o $z=c-r$; esfera $z=\sqrt{R^2-r^2}$; cilindro $r=R$. Cono ∩ esfera de radio $R$: $r=z=\frac{R}{\sqrt2}$; en esféricas $0\le\rho\le R$, $0\le\theta\le\frac\pi4$.
- **Ángulos:** primer cuadrante u octante $0\le\varphi\le\frac\pi2$; $x\ge0$: $-\frac\pi2\le\varphi\le\frac\pi2$; $y\ge x$: desde $\frac\pi4$; $0\le x\le y$: $\frac\pi4\le\varphi\le\frac\pi2$.
- **Densidad proporcional a la distancia:** al eje $z$ ⇒ $k\,r$; al plano $xy$ ⇒ $k\lvert z\rvert$; al plano $yz$ ⇒ $k\lvert x\rvert$.
- **Plantear:** listar las desigualdades (más las escondidas: octante, techo $\ge$ piso) → variable de adentro entre dos superficies → sombra. **Dos integrales distintas** = dos proyecciones (sobre $xy$ con $dz$ adentro; sobre $xz$ con $dy$ adentro).
- **V/F de una integral dada:** revisar jacobiano, $z$ de piso a techo, $r$ hasta la intersección y el ángulo.

### 5.2 Área de superficie e integral de superficie

Para $z=g(x,y)$ sobre $D$:

$$
d\sigma=\sqrt{1+(g'_x)^2+(g'_y)^2}\,dx\,dy,\qquad\text{área}(S)=\iint_D d\sigma,\qquad\iint_S h\,d\sigma=\iint_D h\big(x,y,g(x,y)\big)\,d\sigma
$$

Masa de una chapa: $h=$ densidad. Cono $z=\sqrt{x^2+y^2}$: $d\sigma=\sqrt2\,dA$; cono $z=c\,r$: $\sqrt{1+c^2}$; plano $z=ax+by+d$: $\sqrt{1+a^2+b^2}$. Si la raíz es constante: **constante × área$(D)$**.

### 5.3 Áreas, volúmenes, centro y longitud de curva

**Áreas:** disco $\pi R^2$ · elipse $\pi ab$ · corona $\pi(R_2^2-R_1^2)$ · sector $\tfrac12\alpha R^2$ · triángulo $\tfrac12bh$. **Volúmenes:** esfera $\tfrac43\pi R^3$ · cilindro $\pi R^2h$ · cono $\tfrac13\pi R^2h$ · tetraedro de interceptos $a,b,c$: $\tfrac{abc}{6}$. Disco corrido: $x^2+y^2\le2ay$ ⇔ $x^2+(y-a)^2\le a^2$. Centro: $\iint_D y\,dA=\bar y\cdot\text{área}(D)$.

$$
L=\int_a^b\lVert r'(t)\rVert\,dt
$$

## 6 · Teóricos: qué escribir

Inciso (a): hipótesis completas + tesis + fórmula. V/F: veredicto + la cuenta que lo justifica.

| Teórico | Texto |
|---|---|
| Green | Hipótesis y fórmula de 2.2. Área: elegir $f$ con $Q'_x-P'_y=1$ ⇒ $\oint_{C^+}f\cdot ds=\iint_D1\,dx\,dy=\text{área}(D)$ (2.4). |
| Gauss | $f\in C^1$, $V$ sólido compacto, $S=\partial V$ **cerrada**, regular a trozos, normal **saliente**: $\iint_S f\cdot\check n\,d\sigma=\iiint_V\operatorname{div}f\,dV$. |
| Stokes | Hipótesis y fórmula de 2.5. |
| Función implícita | $F\in C^1$, $F(A)=0$, $F'_z(A)\ne0$ ⇒ existe $z=f(x,y)$, $C^1$, con $f'_x=-F'_x/F'_z$, $f'_y=-F'_y/F'_z$. |
| Diferenciable | $f(X_0+H)=f(X_0)+\nabla f(X_0)\cdot H+\lVert H\rVert\,\varepsilon(H)$ con $\varepsilon\to0$. Diferenciable ⇒ continua y derivable en toda dirección; la recíproca es falsa. |
| Continua | existe $f(X_0)$, existe $\lim_{X\to X_0}f$ y son iguales. |
| Derivada direccional | $f'(X_0,\check u)=\lim_{h\to0}\dfrac{f(X_0+h\check u)-f(X_0)}{h}$, $\lVert\check u\rVert=1$. Si $f$ es **diferenciable**: $f'(X_0,\check u)=\nabla f(X_0)\cdot\check u=\lVert\nabla f\rVert\cos\theta$. |
| Cambio de variables | Fórmula de §5, con la transformación $C^1$, biyectiva y $J\ne0$. Polares: $J=r$. |
| Conservativo y potencial | $f$ es conservativo en $A$ si existe $\varphi$ diferenciable con $\nabla\varphi=f$ en $A$; $\varphi$ es la función potencial. |
| Líneas de campo | curvas a las que $F$ es tangente en cada punto: $\dfrac{dy}{dx}=\dfrac QP$. Equipotenciales: $\varphi(x,y)=c$. |
| Extremos | local: desigualdad en un entorno; absoluto: en todo el dominio; silla: $\nabla f=\bar 0$ sin extremo. Criterio del Hessiano (4.8), con $f\in C^2$ y $\nabla f=\bar 0$. |
| Punto regular | curva $g(t)$: $g'(t_0)\ne\bar 0$ (hay recta tangente). Superficie $F(u,v)$: $F'_u\times F'_v\ne\bar 0$ (hay plano tangente). |
| Regla de la cadena | $D(f\circ g)(X_0)=Df\big(g(X_0)\big)\cdot Dg(X_0)$, con $g$ diferenciable en $X_0$ y $f$ en $g(X_0)$. |

**Demostraciones (esqueleto):**

- **$f'(X_0,\check u)=\nabla f(X_0)\cdot\check u$:** definición de diferenciable con $H=h\,\check u$ ⇒ $f(X_0+h\check u)-f(X_0)=h\,\nabla f(X_0)\cdot\check u+\lvert h\rvert\,\varepsilon(h\check u)$; dividir por $h$ y tomar límite.
- **Independencia de la trayectoria:** $\int_C\nabla\varphi\cdot ds=\int_a^b\nabla\varphi(g(t))\cdot g'(t)\,dt$; con $h(t)=\varphi(g(t))$, por la cadena el integrando es $h'(t)$; por Barrow da $\varphi(Q)-\varphi(P)$. Regular a trozos: sumar tramo por tramo. Curva cerrada ⇒ $0$.
- **Condición necesaria:** conservativo y $C^1$ ⇒ $P=\varphi'_x$, $Q=\varphi'_y$ ⇒ $P'_y=\varphi''_{xy}=\varphi''_{yx}=Q'_x$ (Schwarz). No es suficiente si el dominio tiene agujeros.
- **Gradiente ⟂ nivel:** $F(\gamma(u))=k$ ⇒ derivando con la cadena, $\nabla F(\gamma(u))\cdot\gamma'(u)=0$.

---

*Generado el 2026-12-14 desde los «Resumen en una página» y textos modelo de las guías 01 a 07
(`apuntes/md/`), `estrategia.md` y `examenes/INDICE.md` (27 finales). Versión corta, sin tabla de
decisión inicial, sin resultados y sin lista de errores. La versión larga anterior quedó en
`repaso/machete-largo.md`.*
