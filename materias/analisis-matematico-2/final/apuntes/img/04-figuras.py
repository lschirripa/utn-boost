"""Figuras de la guía 04-varias-variables-desde-cero.md.

Uso (desde la raíz del repo):
    venv/bin/python materias/analisis-matematico-2/final/apuntes/img/04-figuras.py
Genera 04-fig1 … 04-fig5 (PNG) en esta misma carpeta.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

OUT = Path(__file__).resolve().parent
AZUL, ROJO, VERDE, GRIS, NARANJA = "#1f77b4", "#d62728", "#2ca02c", "#555555", "#ff7f0e"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})


def guardar(fig, nombre):
    fig.tight_layout()
    fig.savefig(OUT / nombre, dpi=140, facecolor="white")
    plt.close(fig)


def flecha(ax, p, v, color, texto=None, dt=(0.05, 0.05), lw=2.2):
    ax.annotate("", xy=(p[0] + v[0], p[1] + v[1]), xytext=p,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, shrinkA=0, shrinkB=0))
    if texto:
        ax.text(p[0] + v[0] + dt[0], p[1] + v[1] + dt[1], texto, color=color, fontsize=10, fontweight="bold")


# ---------- fig1: gradiente, curvas de nivel y las tres direcciones ----------
def fig1():
    u = np.linspace(-0.6, 2.6, 300)
    w = np.linspace(-1.0, 2.0, 300)
    X, Y = np.meshgrid(u, w)
    Z = X**2 / 2 + Y**2
    p = np.array([1.0, 0.5])
    g = np.array([1.0, 1.0])  # gradiente de x²/2 + y² en (1; 0,5)
    ug = g / np.linalg.norm(g)
    un = np.array([-ug[1], ug[0]])
    fig, ax = plt.subplots(figsize=(7.4, 6.2))
    niveles = [0.1, 0.35, 0.75, 1.3, 2.0, 2.9, 4.0]
    cs = ax.contour(X, Y, Z, levels=niveles, colors=GRIS, linewidths=0.9)
    ax.clabel(cs, fmt="f = %.2f", fontsize=8)
    ax.contour(X, Y, Z, levels=[0.75], colors=AZUL, linewidths=2.2)
    flecha(ax, p, 0.9 * ug, ROJO, "máxima: versor $\\nabla f/\\|\\nabla f\\|$\n$f'=+\\|\\nabla f\\|$")
    flecha(ax, p, -0.9 * ug, NARANJA, "mínima (máximo decrecimiento):\n$-\\nabla f/\\|\\nabla f\\|$,  $f'=-\\|\\nabla f\\|$", dt=(-0.95, -0.62))
    flecha(ax, p, 0.9 * un, VERDE, "nula: $\\perp\\nabla f$", dt=(-0.55, 0.06))
    flecha(ax, p, -0.9 * un, VERDE, "nula", dt=(0.05, -0.12))
    ax.plot(*p, "o", color="black", ms=7)
    ax.text(p[0] + 0.07, p[1] - 0.2, "$X_0$", fontsize=11)
    ax.text(-0.5, 1.75, "curva de nivel que pasa por $X_0$ (azul):\nel gradiente es perpendicular a ella", color=AZUL, fontsize=9)
    ax.set_title("Gradiente, curvas de nivel y direcciones de derivada máxima, mínima y nula\n"
                 "(ejemplo: $f=x^2/2+y^2$ en $X_0=(1;\\,0{,}5)$, $\\nabla f=(1,1)$)", fontsize=10)
    ax.set_xlabel("$x$")
    ax.set_ylabel("$y$")
    ax.set_aspect("equal")
    guardar(fig, "04-fig1-gradiente-y-nivel.png")


# ---------- fig2: planos tangentes paralelos a un plano dado (2026-07-14 P1) ----------
def fig2():
    fig = plt.figure(figsize=(7.6, 6.4))
    ax = fig.add_subplot(111, projection="3d")
    th = np.linspace(0, 2 * np.pi, 60)
    ph = np.linspace(0, np.pi, 40)
    TH, PH = np.meshgrid(th, ph)
    a, c = np.sqrt(5), np.sqrt(10)
    ax.plot_surface(a * np.sin(PH) * np.cos(TH), a * np.sin(PH) * np.sin(TH), c * np.cos(PH),
                    color=AZUL, alpha=0.25, linewidth=0.2, edgecolor=AZUL)
    n = np.array([4.0, 4.0, 2.0])
    r2 = np.sqrt(2)
    for signo, color in ((1, ROJO), (-1, NARANJA)):
        p = signo * np.array([r2, r2, r2])
        # base del plano tangente
        e1 = np.array([1.0, -1.0, 0.0]) / np.sqrt(2)
        e2 = np.cross(n, e1)
        e2 /= np.linalg.norm(e2)
        s = np.linspace(-1.7, 1.7, 2)
        S, T = np.meshgrid(s, s)
        ax.plot_surface(p[0] + S * e1[0] + T * e2[0], p[1] + S * e1[1] + T * e2[1], p[2] + S * e1[2] + T * e2[2],
                        color=color, alpha=0.45)
        ax.scatter(*p, color="black", s=25)
        v = signo * n / np.linalg.norm(n) * 2.0
        ax.quiver(*p, *v, color=color, lw=2.2, arrow_length_ratio=0.2)
        ax.text(*(p + v * 1.1), "$\\nabla F(X_0)$", color=color, fontsize=10)
    ax.text(r2, r2 + 0.5, r2 - 1.2, "$(\\sqrt{2},\\sqrt{2},\\sqrt{2})$", fontsize=9)
    ax.text(-r2, -r2 - 0.4, -r2 - 1.1, "$(-\\sqrt{2},-\\sqrt{2},-\\sqrt{2})$", fontsize=9)
    ax.set_title("Plano tangente paralelo a un plano dado (2026-07-14 P1)\n"
                 "$S:\\ 2x^2+2y^2+z^2=10$; paralelo a $4x+4y+2z=25$  $\\Leftrightarrow$  $\\nabla F(X_0)=\\lambda(4,4,2)$",
                 fontsize=10)
    ax.set_xlabel("$x$")
    ax.set_ylabel("$y$")
    ax.set_zlabel("$z$")
    ax.set_xlim(-4, 4)
    ax.set_ylim(-4, 4)
    ax.set_zlim(-4, 4)
    ax.view_init(elev=20, azim=-28)
    guardar(fig, "04-fig2-plano-tangente-paralelo.png")


# ---------- fig3: esquema de la regla de la cadena (2026-09-29 P1) ----------
def fig3():
    fig, ax = plt.subplots(figsize=(10.2, 3.5))
    ax.axis("off")
    ax.set_xlim(0, 10.2)
    ax.set_ylim(0, 3.5)
    cajas = [
        (0.2, "plano $(x,y)$\npunto $A=(2,1)$", AZUL),
        (3.75, "plano $(u,v)$\npunto imagen $g(A)=(3,4)$", NARANJA),
        (7.6, "recta real\n$h(A)=f(3,4)$", VERDE),
    ]
    for x0, texto, color in cajas:
        ax.add_patch(FancyBboxPatch((x0, 1.35), 2.4, 1.15, boxstyle="round,pad=0.08", fc="white", ec=color, lw=2))
        ax.text(x0 + 1.2, 1.93, texto, ha="center", va="center", fontsize=10)
    for x0, x1, texto in ((2.7, 3.7, "$g(x,y)=(x^2-y^2,\\ 2xy)$\n$Dg(A)$ se evalúa en $A$"),
                          (6.25, 7.55, "$f(u,v)$\n$\\nabla f$ se evalúa en $g(A)$")):
        ax.add_patch(FancyArrowPatch((x0, 1.93), (x1, 1.93), arrowstyle="-|>", mutation_scale=18, lw=2, color=GRIS))
        ax.text((x0 + x1) / 2, 2.95, texto, ha="center", va="center", fontsize=9, color=GRIS)
    ax.text(5.1, 0.62, "$\\nabla h(A)=\\nabla f(g(A))\\cdot Dg(A)=(-2,\\ 1)\\cdot[\\,(4,-2);\\ (2,4)\\,]=(-6,\\ 8)$",
            ha="center", fontsize=11, color=ROJO)
    ax.text(5.1, 0.15, "El error típico: evaluar $\\nabla f$ en $(2,1)$ en vez de en el punto imagen $(3,4)$.",
            ha="center", fontsize=9)
    ax.set_title("Regla de la cadena: quién se evalúa dónde (2026-09-29 P1, $h=f\\circ g$)", fontsize=10)
    guardar(fig, "04-fig3-cadena-punto-imagen.png")


# ---------- fig4: curva paramétrica, recta tangente y plano normal (2026-12-01 P1) ----------
def fig4():
    fig = plt.figure(figsize=(7.6, 6.2))
    ax = fig.add_subplot(111, projection="3d")
    t = np.linspace(1.2, 2.45, 200)
    ax.plot(t**3 - 2 * t**2, t**2 - 2, np.exp(t - 2), color=AZUL, lw=2.4, label="curva $\\lambda(t)=(t^3-2t^2,\\ t^2-2,\\ e^{t-2})$")
    p = np.array([0.0, 2.0, 1.0])
    T = np.array([4.0, 4.0, 1.0])
    s = np.linspace(-0.42, 0.42, 2)
    ax.plot(p[0] + s * T[0], p[1] + s * T[1], p[2] + s * T[2], color=ROJO, lw=2, label="recta tangente: dirección $\\lambda'(2)=(4,4,1)$")
    # plano normal 4x + 4y + z = 9 (pasa por (0,2,1))
    e1 = np.array([1.0, -1.0, 0.0]) / np.sqrt(2)
    e2 = np.cross(T, e1)
    e2 /= np.linalg.norm(e2)
    a = np.linspace(-0.9, 0.9, 2)
    A, B = np.meshgrid(a, a)
    ax.plot_surface(p[0] + A * e1[0] + B * e2[0], p[1] + A * e1[1] + B * e2[1], p[2] + A * e1[2] + B * e2[2],
                    color=VERDE, alpha=0.35)
    ax.scatter(*p, color="black", s=30)
    ax.text(p[0] + 0.1, p[1] - 0.75, p[2] + 0.12, "$(0,2,1)$, $t_0=2$", fontsize=9)
    ax.text(p[0] - 1.4, p[1] + 0.2, p[2] + 0.75, "plano normal a la curva\n(su normal es $\\lambda'(2)$)", color=VERDE, fontsize=9)
    ax.set_title("Curva paramétrica: recta tangente y plano normal (2026-12-01 P1)\n"
                 "todo plano perpendicular a la recta tangente tiene normal $(4,4,1)$", fontsize=10)
    ax.set_xlabel("$x$")
    ax.set_ylabel("$y$")
    ax.set_zlabel("$z$")
    ax.legend(loc="lower left", fontsize=8)
    ax.view_init(elev=20, azim=-110)
    guardar(fig, "04-fig4-curva-tangente-plano-normal.png")


# ---------- fig5: función partida: las pendientes por cada recta no arman un plano ----------
def fig5():
    th = np.linspace(0, 2 * np.pi, 400)
    fig, ax = plt.subplots(1, 2, figsize=(11.4, 4.2))
    a = ax[0]
    a.plot(th, np.cos(th) ** 3, color=ROJO, lw=2.2, label="lo que da la definición: $\\cos^3\\theta$")
    a.plot(th, np.cos(th), color=AZUL, lw=2, ls="--", label="lo que daría $\\nabla f(0,0)\\cdot v=\\cos\\theta$")
    a.plot([np.pi / 3], [1 / 8], "o", color=ROJO, ms=7)
    a.plot([np.pi / 3], [1 / 2], "o", color=AZUL, ms=7)
    a.annotate("versor $v=(\\frac{1}{2},\\frac{\\sqrt{3}}{2})$: da $\\frac{1}{8}$", (np.pi / 3, 1 / 8), xytext=(2.3, 0.45), color=ROJO,
               arrowprops=dict(arrowstyle="->", color=ROJO))
    a.annotate("y no $\\frac{1}{2}$", (np.pi / 3, 1 / 2), xytext=(2.3, 0.8), color=AZUL,
               arrowprops=dict(arrowstyle="->", color=AZUL))
    a.set_xticks([0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi])
    a.set_xticklabels(["0", "$\\pi/2$", "$\\pi$", "$3\\pi/2$", "$2\\pi$"])
    a.set_xlabel("ángulo $\\theta$ del versor $v=(\\cos\\theta,\\ \\mathrm{sen}\\,\\theta)$")
    a.set_ylabel("derivada direccional en $(0,0)$")
    a.set_title("$f=x^3/(x^2+y^2)$ (2026-09-29 T1b): existen todas las\ndireccionales, pero NO valen $\\nabla f\\cdot v$: no es diferenciable",
                fontsize=10)
    a.legend(fontsize=8, loc="lower left")
    a.axhline(0, color=GRIS, lw=0.6)

    b = ax[1]
    t = np.linspace(-1, 1, 401)
    for ang, color in ((0, GRIS), (np.pi / 6, VERDE), (np.pi / 2, ROJO)):
        ca, sa = np.cos(ang), np.sin(ang)
        tt = t[np.abs(t) > 1e-9]
        val = (tt * sa) / np.sqrt((tt * ca) ** 2 + (tt * sa) ** 2)
        neg, pos = tt < 0, tt > 0
        etiqueta = {0: "versor $(1,0)$: vale 0 siempre", np.pi / 6: "versor $(\\frac{\\sqrt{3}}{2},\\frac{1}{2})$: salta de $-\\frac{1}{2}$ a $\\frac{1}{2}$",
                    np.pi / 2: "versor $(0,1)$: salta de $-1$ a $1$"}[ang]
        b.plot(tt[neg], val[neg], color=color, lw=2.2, label=etiqueta)
        b.plot(tt[pos], val[pos], color=color, lw=2.2)
    b.plot([0], [0], "o", color="black", ms=6)
    b.text(0.03, 0.08, "$f(0,0)=0$", fontsize=9)
    b.set_xlabel("$h$ (me muevo por la recta $h\\cdot u$, con $u$ versor)")
    b.set_ylabel("$f(h\\cdot u)$")
    b.set_title("$f=y/\\sqrt{x^2+y^2}$ (2025-07-29 T2b): con $b\\neq0$ hay un salto\nen $h=0$: no existe la direccional y $f$ no es continua", fontsize=10)
    b.legend(fontsize=8, loc="lower right")
    guardar(fig, "04-fig5-funcion-partida.png")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    fig4()
    fig5()
    print("ok")
