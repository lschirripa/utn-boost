"""Figuras de la guía 05-extremos-taylor-desde-cero.md.

Uso (desde la raíz del repo):
    venv/bin/python materias/analisis-matematico-2/final/apuntes/img/05-figuras.py
Genera 05-fig1 … 05-fig6 (PNG) en esta misma carpeta.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import brentq

OUT = Path(__file__).resolve().parent
AZUL, ROJO, VERDE, GRIS, NARANJA = "#1f77b4", "#d62728", "#2ca02c", "#555555", "#ff7f0e"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})


def guardar(fig, nombre):
    fig.tight_layout()
    fig.savefig(OUT / nombre, dpi=140, facecolor="white")
    plt.close(fig)


# ---------- fig1: los tres tipos de punto crítico (curvas de nivel) ----------
def fig1():
    u = np.linspace(-2, 2, 300)
    X, Y = np.meshgrid(u, u)
    casos = [
        (X**2 + Y**2, "Mínimo local: $f=x^2+y^2$\nalrededor del punto, $f$ es mayor", "mín"),
        (-(X**2) - Y**2, "Máximo local: $f=-x^2-y^2$\nalrededor del punto, $f$ es menor", "máx"),
        (X**2 - Y**2, "Punto silla: $f=x^2-y^2$\nsube por un lado y baja por el otro", "silla"),
    ]
    fig, ax = plt.subplots(1, 3, figsize=(11.5, 4.1))
    for a, (Z, titulo, etiqueta) in zip(ax, casos):
        cs = a.contourf(X, Y, Z, levels=14, cmap="RdBu_r", alpha=0.85)
        a.contour(X, Y, Z, levels=14, colors="black", linewidths=0.4)
        a.plot([0], [0], "o", color="black", ms=7)
        a.annotate(etiqueta, (0, 0), xytext=(0.25, 0.3), fontsize=11, fontweight="bold")
        a.set_title(titulo, fontsize=10)
        a.set_xlabel("$x$")
        a.set_ylabel("$y$")
        a.set_aspect("equal")
        fig.colorbar(cs, ax=a, shrink=0.75, label="valor de $f$")
    ax[2].annotate("", xy=(1.5, 0), xytext=(0.3, 0), arrowprops=dict(arrowstyle="->", color="black"))
    ax[2].text(0.75, -0.3, "sube", fontsize=9)
    ax[2].annotate("", xy=(0, 1.5), xytext=(0, 0.75), arrowprops=dict(arrowstyle="->", color="black"))
    ax[2].text(-0.55, 1.1, "baja", fontsize=9)
    guardar(fig, "05-fig1-tipos-de-punto-critico.png")


# ---------- fig2: 2025-02-11 P1, T = x²y + y² + x² ----------
def fig2():
    x = np.linspace(-2.4, 2.4, 400)
    y = np.linspace(-2.0, 1.4, 400)
    X, Y = np.meshgrid(x, y)
    T = X**2 * Y + Y**2 + X**2
    fig, a = plt.subplots(figsize=(7.2, 5.2))
    niveles = [0.05, 0.25, 0.6, 1.0, 1.5, 2.5, 4, 6]
    cs = a.contour(X, Y, T, levels=niveles, cmap="viridis", linewidths=1.1)
    a.clabel(cs, fmt="%g", fontsize=8)
    a.contour(X, Y, T, levels=[-2, -1, -0.4], colors=GRIS, linewidths=0.8, linestyles="dashed")
    r2 = np.sqrt(2)
    a.plot([0], [0], "o", color=VERDE, ms=9)
    caja = dict(boxstyle="round,pad=0.25", fc="white", ec="none", alpha=0.92)
    a.annotate("$(0,0)$: mínimo local, $T=0$", (0, 0), xytext=(-1.05, 0.42), color=VERDE,
               fontweight="bold", bbox=caja)
    a.plot([-r2, r2], [-1, -1], "s", color=ROJO, ms=8)
    a.annotate("$(\\sqrt{2},-1)$: silla, $T=1$", (r2, -1), xytext=(0.35, -1.38), color=ROJO,
               fontweight="bold", bbox=caja)
    a.annotate("$(-\\sqrt{2},-1)$: silla, $T=1$", (-r2, -1), xytext=(-2.35, -1.38), color=ROJO,
               fontweight="bold", bbox=caja)
    a.set_xlabel("$x$")
    a.set_ylabel("$y$")
    a.set_title("Curvas de nivel de $T(x,y)=x^2y+y^2+x^2$ (2025-02-11 P1)\n"
                "alrededor del mínimo se cierran; en la silla se cruzan (nivel 1)")
    a.grid(alpha=0.2)
    guardar(fig, "05-fig2-criticos-2025-02-11-p1.png")


# ---------- fig3: cuando el Hessiano no decide / no existe ----------
def fig3():
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
    # (a) signo de x² ln(y-5) cerca de (0,6)
    x = np.linspace(-1, 1, 300)
    y = np.linspace(5.3, 6.7, 300)
    X, Y = np.meshgrid(x, y)
    F = X**2 * np.log(Y - 5)
    a = ax[0]
    a.contourf(X, Y, np.sign(F), levels=[-1.5, -0.5, 0.5, 1.5], colors=["#f4b6b6", "#ffffff", "#b6d4f4"])
    a.axhline(6, color="black", lw=1)
    a.axvline(0, color="black", lw=1)
    a.plot([0], [6], "o", color="black", ms=8)
    a.text(0.25, 6.4, "$f>0$\n($y>6$, $x\\neq0$)", color=AZUL, fontweight="bold")
    a.text(0.25, 5.5, "$f<0$\n($y<6$, $x\\neq0$)", color=ROJO, fontweight="bold")
    a.text(-0.95, 6.03, "$f=0$ sobre $y=6$ y sobre $x=0$", fontsize=8)
    a.set_title("$f=x^2\\ln(y-5)$ cerca de $(0,6)$: $H$ es la matriz nula,\n"
                "pero $f$ toma los dos signos ⇒ punto silla (2024-07-23 T2b)", fontsize=10)
    a.set_xlabel("$x$")
    a.set_ylabel("$y$")
    # (b) corte de 9 - sqrt(4x²+2y⁴) con y = 0 y con x = 0
    s = np.linspace(-1.5, 1.5, 400)
    b = ax[1]
    b.plot(s, 9 - 2 * np.abs(s), color=AZUL, label="corte $y=0$:  $9-2\\,|x|$  (pico: no hay $f_x$)")
    b.plot(s, 9 - np.sqrt(2) * s**2, color=NARANJA, label="corte $x=0$:  $9-\\sqrt{2}\\,y^2$")
    b.plot([0], [9], "o", color="black", ms=7)
    b.axhline(9, color=GRIS, lw=0.8, ls="--")
    b.text(0.55, 9.05, "techo: $f\\leq 9$", color=GRIS)
    b.set_ylim(5.5, 9.6)
    b.set_xlabel("$x$  (o $y$)")
    b.set_ylabel("$f$")
    b.set_title("$f=9-\\sqrt{4x^2+2y^4}$: máximo en $(0,0)$ sin gradiente\n"
                "(2025-02-25 T2b): se prueba con $f\\leq 9=f(0,0)$", fontsize=10)
    b.legend(loc="lower center", fontsize=8.5)
    b.grid(alpha=0.25)
    guardar(fig, "05-fig3-cuando-el-hessiano-no-decide.png")


# ---------- fig4: 2026-05-19 P4, f = y en el disco ----------
def fig4():
    fig, a = plt.subplots(figsize=(5.8, 5.6))
    t = np.linspace(0, 2 * np.pi, 400)
    a.fill(2 * np.cos(t), 2 * np.sin(t), color="#dbe9f6")
    a.plot(2 * np.cos(t), 2 * np.sin(t), color=AZUL, lw=2, label="frontera $x^2+y^2=4$")
    for c in [-2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2]:
        half = np.sqrt(max(4 - c**2, 0))
        a.plot([-half, half], [c, c], color=GRIS, lw=0.8)
        a.text(2.15, c - 0.06, f"$f={c:g}$", fontsize=7.5, color=GRIS)
    a.plot([0], [2], "o", color=ROJO, ms=9)
    a.plot([0], [-2], "o", color=VERDE, ms=9)
    a.annotate("máximo absoluto\n$f(0,2)=2$", (0, 2), xytext=(-2.9, 2.25), color=ROJO, fontweight="bold")
    a.annotate("mínimo absoluto\n$f(0,-2)=-2$", (0, -2), xytext=(-2.9, -2.75), color=VERDE, fontweight="bold")
    a.annotate("", xy=(-0.2, 1.0), xytext=(-0.2, 0.15), arrowprops=dict(arrowstyle="->", color="black", lw=1.5))
    a.text(-0.35, 0.58, "$\\nabla f=(0,1)$ nunca se anula:\nsin críticos adentro", fontsize=8.5, ha="right", va="center",
           bbox=dict(boxstyle="round,pad=0.2", fc="#dbe9f6", ec="none"))
    a.set_xlim(-3.1, 3.1)
    a.set_ylim(-3.1, 3.1)
    a.set_aspect("equal")
    a.set_xlabel("$x$")
    a.set_ylabel("$y$")
    a.set_title("$f(x,y)=y$ en $D:\\ x^2+y^2\\leq4$ (2026-05-19 P4)\ncurvas de nivel = rectas horizontales")
    guardar(fig, "05-fig4-disco-2026-05-19-p4.png")


# ---------- fig5: 2025-07-29 P2, f(x) = 3 sen 2x + 2 en [0, π] ----------
def fig5():
    x = np.linspace(0, np.pi, 400)
    f = 3 * np.sin(2 * x) + 2
    fig, a = plt.subplots(figsize=(7.4, 4.0))
    a.plot(x, f, color=AZUL, lw=2, label="$f(x)=3\\,\\mathrm{sen}(2x)+2$")
    xt = np.linspace(0, 0.55, 10)
    a.plot(xt, 6 * xt + 2, color=NARANJA, ls="--", label="recta tangente $y=6x+2$")
    a.plot([np.pi / 4], [5], "o", color=ROJO, ms=8)
    a.plot([3 * np.pi / 4], [-1], "o", color=VERDE, ms=8)
    a.plot([0, np.pi], [2, 2], "o", color="black", ms=6)
    a.annotate("máximo: $f(\\pi/4)=5$", (np.pi / 4, 5), xytext=(1.05, 4.8), color=ROJO, fontweight="bold")
    a.annotate("mínimo: $f(3\\pi/4)=-1$", (3 * np.pi / 4, -1), xytext=(0.95, -1.1), color=VERDE, fontweight="bold")
    a.annotate("bordes: $f(0)=f(\\pi)=2$", (np.pi, 2), xytext=(2.05, 2.5))
    a.axhline(0, color="black", lw=0.8)
    a.set_xticks([0, np.pi / 4, np.pi / 2, 3 * np.pi / 4, np.pi])
    a.set_xticklabels(["0", "$\\pi/4$", "$\\pi/2$", "$3\\pi/4$", "$\\pi$"])
    a.set_xlabel("$x$")
    a.set_ylabel("$y$")
    a.set_title("Extremos en un intervalo cerrado (2025-07-29 P2):\ncríticos de adentro + los dos bordes")
    a.legend(loc="lower left", fontsize=9)
    a.grid(alpha=0.25)
    guardar(fig, "05-fig5-intervalo-2025-07-29-p2.png")


# ---------- fig6: aproximación lineal de la implícita reciclada ----------
def fig6():
    def z_real(x, y=1.0):
        g = lambda z: x * z + z + y + np.log(z - x * y) - 10
        return brentq(g, x * y + 1e-9, 20)

    xs = np.linspace(1.4, 2.6, 121)
    zs = np.array([z_real(v) for v in xs])
    lin = 3 - 0.5 * (xs - 2)
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.0))
    a = ax[0]
    a.plot(xs, zs, color=AZUL, lw=2, label="$z=f(x,1)$ (la implícita, numérica)")
    a.plot(xs, lin, color=ROJO, ls="--", lw=1.6, label="aprox. lineal $3-\\frac{1}{2}(x-2)$")
    a.plot([2], [3], "o", color="black", ms=7)
    a.annotate("punto base $(2,1,3)$", (2, 3), xytext=(2.05, 3.12))
    a.set_xlabel("$x$  (con $y=1$ fijo)")
    a.set_ylabel("$z$")
    a.set_title("Cerca del punto base la recta tangente\nse confunde con la curva")
    a.legend(fontsize=8.5)
    a.grid(alpha=0.25)
    b = ax[1]
    b.plot(xs, np.abs(zs - lin), color=VERDE, lw=2)
    b.axvspan(1.9, 2.1, color=VERDE, alpha=0.12)
    b.text(1.91, 0.02, "zona de los\nenunciados\n($\\Delta x\\approx0{,}02$)", fontsize=8.5)
    b.set_xlabel("$x$")
    b.set_ylabel("error $|f-\\mathrm{aprox}|$")
    b.set_title("El error crece como $\\Delta x^2$: por eso el punto pedido\nsiempre está pegado al punto base")
    b.grid(alpha=0.25)
    guardar(fig, "05-fig6-aproximacion-lineal.png")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    fig4()
    fig5()
    fig6()
    print("ok")
