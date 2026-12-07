"""Figuras de la guía 03 (ecuaciones diferenciales desde cero, final de AM2).

Uso (desde la raíz del repo):
    venv/bin/python materias/analisis-matematico-2/final/apuntes/img/03-figuras.py
Genera 03-fig1 … 03-fig6 (PNG, tema claro) en esta misma carpeta.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent
AZUL, ROJO, VERDE, GRIS, NARANJA = "#1f5fa8", "#c0392b", "#2e8b57", "#9aa0a6", "#d98200"
plt.rcParams.update({
    "figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white",
    "font.size": 11, "axes.grid": True, "grid.alpha": 0.25, "axes.spines.top": False,
    "axes.spines.right": False,
})


def ejes(ax, xl, yl, titulo):
    ax.set_xlim(*xl)
    ax.set_ylim(*yl)
    ax.axhline(0, color="black", lw=0.8)
    ax.axvline(0, color="black", lw=0.8)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title(titulo, fontsize=11)


def guardar(fig, nombre):
    fig.tight_layout()
    fig.savefig(OUT / nombre, dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------- fig 1
def fig1():
    fig, ax = plt.subplots(figsize=(6.4, 4.6))
    x = np.linspace(0.25, 3, 400)
    for C in (-3, -2, -1, -0.4, 0.4, 1, 2, 3):
        ax.plot(x, x**2 + C / x**2, color=GRIS, lw=1)
    ax.plot([], [], color=GRIS, lw=1, label=r"solución general $y=x^2+C/x^2$ (una curva por cada $C$)")
    ax.plot(x, x**2, color=ROJO, lw=2.4, label=r"solución particular por $(1,1)$: $C=0$, $y=x^2$")
    ax.plot(1, 1, "o", color="black", zorder=5)
    ax.annotate("(1, 1)", (1, 1), xytext=(1.12, 0.35))
    ejes(ax, (0, 3), (-2, 8), "La solución general es una familia; el punto elige una curva")
    ax.legend(loc="upper left", fontsize=9, framealpha=0.95)
    guardar(fig, "03-fig1-familia-solucion.png")


# ---------------------------------------------------------------- fig 2
def fig2():
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.9))
    X, Y = np.meshgrid(np.linspace(-7, 7, 500), np.linspace(-7, 7, 500))
    ks = [-16, -9, -4, -1, 1, 4, 9, 16]
    # izquierda: xy = k contra circunferencias
    ax = axs[0]
    ax.contour(X, Y, X * Y, levels=ks, colors=AZUL, linewidths=1, linestyles="solid")
    ax.contour(X, Y, X**2 + Y**2, levels=[4, 12, 24, 40], colors=NARANJA, linewidths=1)
    ax.plot([], [], color=AZUL, label=r"$xy=k$")
    ax.plot([], [], color=NARANJA, label=r"$x^2+y^2=R^2$")
    ax.set_aspect("equal")
    ejes(ax, (-7, 7), (-7, 7), "NO ortogonales: producto de pendientes = +1")
    ax.legend(loc="upper right", fontsize=9, framealpha=0.95)
    # derecha: xy = k contra y^2 - x^2 = C
    ax = axs[1]
    ax.contour(X, Y, X * Y, levels=ks, colors=AZUL, linewidths=1, linestyles="solid")
    ax.contour(X, Y, Y**2 - X**2, levels=[-30, -8, -2, 2, 8, 30], colors=GRIS, linewidths=1, linestyles="solid")
    ax.contour(X, Y, X**2 - Y**2, levels=[16], colors=ROJO, linewidths=2.4)
    ax.contour(X, Y, X * Y, levels=[15], colors=AZUL, linewidths=2.2)
    ax.plot(5, 3, "o", color="black", zorder=5)
    ax.annotate("(5, 3)", (5, 3), xytext=(5.2, 3.5))
    ax.plot([], [], color=AZUL, label=r"$xy=K$ (familia dada)")
    ax.plot([], [], color=GRIS, label=r"$y^2-x^2=C$ (familia ortogonal)")
    ax.plot([], [], color=ROJO, lw=2.4, label=r"$x^2-y^2=16$: la que pasa por $(5,3)$")
    ax.set_aspect("equal")
    ejes(ax, (-7, 7), (-7, 7), "Ortogonales: se cortan a 90° en todos los cruces")
    ax.legend(loc="upper left", fontsize=8.5, framealpha=0.95)
    guardar(fig, "03-fig2-ortogonales.png")


# ---------------------------------------------------------------- fig 3
def fig3():
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.9))
    # izquierda: F = (-x, 2y - 4x^2)
    ax = axs[0]
    X, Y = np.meshgrid(np.linspace(-2.5, 2.5, 21), np.linspace(-3, 6, 21))
    U, V = -X, 2 * Y - 4 * X**2
    N = np.hypot(U, V) + 1e-9
    ax.quiver(X, Y, U / N, V / N, color=GRIS, scale=32, width=0.003)
    for C in (-3, -1, -0.2, 0.2, 1, 3):
        for signo in (1, -1):
            x = signo * np.linspace(0.12, 2.5, 400)
            y = x**2 + C / x**2
            y[np.abs(y) > 20] = np.nan
            ax.plot(x, y, color=AZUL, lw=1.1)
    x = np.linspace(-2.5, 2.5, 300)
    ax.plot(x, x**2, color=ROJO, lw=2.2, label=r"$C=0$: $y=x^2$")
    ax.plot([], [], color=AZUL, label=r"$y=x^2+C/x^2$")
    ejes(ax, (-2.5, 2.5), (-3, 6), r"Líneas de campo de $F=(-x,\ 2y-4x^2)$")
    ax.legend(loc="lower right", fontsize=9, framealpha=0.95)
    # derecha: F = (x - y, x + y)
    ax = axs[1]
    X, Y = np.meshgrid(np.linspace(-4, 4, 21), np.linspace(-4, 4, 21))
    U, V = X - Y, X + Y
    N = np.hypot(U, V) + 1e-9
    ax.quiver(X, Y, U / N, V / N, color=GRIS, scale=32, width=0.003)
    th = np.linspace(-5, 1.6, 800)
    for A in (0.25, 0.7):
        ax.plot(A * np.exp(th) * np.cos(th), A * np.exp(th) * np.sin(th), color=AZUL, lw=1)
    A = np.sqrt(2) * np.exp(np.pi / 4)
    th = np.linspace(-6, 0.5, 900)
    ax.plot(A * np.exp(th) * np.cos(th), A * np.exp(th) * np.sin(th), color=ROJO, lw=2.2,
            label=r"por $(1,-1)$: $r=\sqrt{2}\,e^{\theta+\pi/4}$")
    ax.plot(1, -1, "o", color="black", zorder=5)
    ax.annotate("(1, −1)", (1, -1), xytext=(1.2, -1.6))
    ax.plot([], [], color=AZUL, label=r"otras: $r=A\,e^{\theta}$")
    ax.set_aspect("equal")
    ejes(ax, (-4, 4), (-4, 4), r"Líneas de campo de $F=(x-y,\ x+y)$: espirales")
    ax.legend(loc="upper left", fontsize=9, framealpha=0.95)
    guardar(fig, "03-fig3-lineas-de-campo.png")


# ---------------------------------------------------------------- fig 4
def fig4():
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.4))
    ax = axs[0]
    x = np.linspace(-1, 0.6, 300)
    ax.plot(x, 3 * np.exp(2 * x) + x, color=AZUL, lw=2.2, label=r"$y=3e^{2x}+x$")
    ax.plot(x, 7 * x + 3, color=ROJO, lw=1.6, ls="--", label=r"recta tangente $y=7x+3$")
    ax.plot(0, 3, "o", color="black", zorder=5)
    ax.annotate(r"$(0,3)$: $y(0)=3$, $y'(0)=7$", (0, 3), xytext=(-0.95, 5.2),
                arrowprops=dict(arrowstyle="->", color="black"))
    ejes(ax, (-1, 0.6), (-5, 10), "«Recta tangente en (0, y₀)» = dos condiciones iniciales")
    ax.legend(loc="lower right", fontsize=9, framealpha=0.95)
    ax = axs[1]
    x = np.linspace(0, np.pi, 300)
    ax.plot(x, 3 * np.sin(2 * x) + 2, color=AZUL, lw=2.2, label=r"$f(x)=3\,\mathrm{sen}(2x)+2$")
    for xx, yy, txt in ((np.pi / 4, 5, "máximo 5 en x = π/4"), (3 * np.pi / 4, -1, "mínimo −1 en x = 3π/4")):
        ax.plot(xx, yy, "o", color=ROJO, zorder=5)
        ax.annotate(txt, (xx, yy), xytext=(xx - 0.55, yy + (0.5 if yy > 0 else -0.9)))
    ax.plot([0, np.pi], [2, 2], "s", color="black", zorder=5)
    ax.annotate("bordes: f(0) = f(π) = 2", (0, 2), xytext=(0.9, 1.35))
    ax.set_xticks([0, np.pi / 4, np.pi / 2, 3 * np.pi / 4, np.pi])
    ax.set_xticklabels(["0", "π/4", "π/2", "3π/4", "π"])
    ejes(ax, (0, np.pi), (-2.2, 6.2), "Máximo y mínimo de la solución en [0, π]")
    ax.legend(loc="upper right", fontsize=9, framealpha=0.95)
    guardar(fig, "03-fig4-segundo-orden.png")


def flecha(ax, p, q, color):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=color, lw=1.8))


# ---------------------------------------------------------------- fig 5
def fig5():
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.9))
    # izquierda: 2026-09-29 P4
    ax = axs[0]
    ax.fill([0, 3, 3], [0, 0, 3], color=AZUL, alpha=0.18)
    ax.plot([0, 3.6], [0, 3.6], color=ROJO, lw=2, label=r"$y=\varphi(x)=x$ (solución de la EDO)")
    ax.plot([3, 3], [-0.5, 4], color=VERDE, lw=1.6, label=r"$x=3$")
    ax.plot([0, 3, 3, 0], [0, 0, 3, 0], color="black", lw=1.6)
    flecha(ax, (1.2, 0), (1.8, 0), "black")
    flecha(ax, (3, 1.2), (3, 1.8), "black")
    flecha(ax, (1.8, 1.8), (1.2, 1.2), "black")
    ax.text(1.85, 0.75, "D\nárea = 9/2", ha="center")
    ax.set_aspect("equal")
    ejes(ax, (-0.5, 4), (-0.5, 4), "2026-09-29 P4: el borde sale de una EDO de 2º orden")
    ax.legend(loc="upper left", fontsize=9, framealpha=0.95)
    # derecha: 2026-12-01 P4
    ax = axs[1]
    x = np.linspace(-2.2, 2.2, 400)
    for c in (0.25, 0.6, 1, 2):
        ax.plot(x, c * x**2, color=GRIS, lw=1)
        ax.plot(x, -c * x**2, color=GRIS, lw=1)
    X, Y = np.meshgrid(np.linspace(-2.2, 2.2, 400), np.linspace(-2.2, 2.2, 400))
    ax.contour(X, Y, X**2 + 2 * Y**2, levels=[0.6, 1.5, 5], colors=AZUL, linewidths=1, linestyles="--")
    t = np.linspace(0, 2 * np.pi, 300)
    a, b = np.sqrt(3), np.sqrt(1.5)
    ax.fill(a * np.cos(t), b * np.sin(t), color=AZUL, alpha=0.18)
    ax.plot(a * np.cos(t), b * np.sin(t), color=ROJO, lw=2.2, label=r"$x^2+2y^2=3$ (pasa por $(1,1)$)")
    ax.plot([], [], color=GRIS, label=r"familia $y^2=Cx^4$")
    ax.plot([], [], color=AZUL, ls="--", label=r"haz ortogonal $x^2+2y^2=K$")
    for t0 in (0.35, 2.0, 3.6, 5.2):
        p = (a * np.cos(t0), b * np.sin(t0))
        q = (a * np.cos(t0 + 0.18), b * np.sin(t0 + 0.18))
        flecha(ax, p, q, "black")
    ax.plot(1, 1, "o", color="black", zorder=5)
    ax.annotate("(1, 1)", (1, 1), xytext=(1.1, 1.25))
    ax.text(0, -0.62, "D:  área = 3π/√2", ha="center", va="center",
            bbox=dict(facecolor="white", edgecolor="none", alpha=0.85, pad=1.5))
    ax.set_aspect("equal")
    ejes(ax, (-2.2, 2.2), (-2.2, 2.2), "2026-12-01 P4: el borde es una trayectoria ortogonal")
    ax.legend(loc="upper left", fontsize=8.5, framealpha=0.95)
    guardar(fig, "03-fig5-green-con-edo.png")


# ---------------------------------------------------------------- fig 6
def fig6():
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.7))
    # izquierda: 2024-05-10 P1
    ax = axs[0]
    x = np.linspace(0, 2, 200)
    ax.fill_between(x, x**2 + 1, 2 * x + 1, color=AZUL, alpha=0.18)
    xx = np.linspace(-0.8, 2.6, 300)
    ax.plot(xx, xx**2 + 1, color=ROJO, lw=2, label=r"$y=x^2+1$ (solución de la EDO)")
    ax.plot(xx, 2 * xx + 1, color=VERDE, lw=1.8, label=r"$y=2x+1$")
    ax.plot(xx, 2 * xx, color=GRIS, lw=1.2, ls="--", label=r"tangente $y=2x$ en $(1,2)$")
    ax.plot([0, 2, 1], [1, 5, 2], "o", color="black", zorder=5)
    ax.annotate("(0, 1)", (0, 1), xytext=(-0.75, 1.3))
    ax.annotate("(2, 5)", (2, 5), xytext=(2.08, 4.5))
    flecha(ax, (0.9, 1.81), (1.3, 2.69), "black")
    flecha(ax, (1.3, 3.6), (0.9, 2.8), "black")
    ax.text(1.0, 2.55, "D", ha="center")
    ejes(ax, (-0.8, 2.6), (-0.5, 6.5), "2024-05-10 P1: área(D) = 4/3, sentido antihorario")
    ax.legend(loc="upper left", fontsize=8.5, framealpha=0.95)
    # derecha: 2024-12-10 P4
    ax = axs[1]
    x = np.linspace(0, 1, 200)
    ax.fill_between(x, 3 * x, 4 - x**2, color=AZUL, alpha=0.18)
    xx = np.linspace(0, 2.2, 300)
    ax.plot(xx, 4 - xx**2, color=VERDE, lw=1.8, label=r"$y=4-x^2$")
    ax.plot(xx, 3 * xx, color=ROJO, lw=2, label=r"$y=y_p(x)=3x$ (solución de la EDO)")
    ax.plot(1, 3, "o", color="black", zorder=5)
    ax.annotate("(1, 3)", (1, 3), xytext=(1.08, 3.15))
    ax.text(0.33, 2.4, r"$D_{xy}$", ha="center")
    ejes(ax, (-0.2, 2.2), (-0.3, 4.6), r"2024-12-10 P4: proyección de la superficie $z=y^3$")
    ax.legend(loc="upper right", fontsize=9, framealpha=0.95)
    guardar(fig, "03-fig6-regiones-con-edo.png")


if __name__ == "__main__":
    for f in (fig1, fig2, fig3, fig4, fig5, fig6):
        f()
    print("ok:", sorted(p.name for p in OUT.glob("03-fig*.png")))
