"""Figuras de la guía 01-flujo-desde-cero.md (final de AM2).

Uso (desde la raíz del repo):
    venv/bin/python materias/analisis-matematico-2/final/apuntes/img/01-figuras.py
Genera 01-fig1 … 01-fig6 en esta misma carpeta. Tema claro, etiquetas en español.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon

OUT = Path(__file__).resolve().parent
AZUL, ROJO, VERDE, GRIS, NARANJA = "#1f5fa8", "#c0392b", "#2e8b57", "#555555", "#d98200"
plt.rcParams.update({"font.size": 11, "figure.facecolor": "white", "axes.facecolor": "white",
                     "savefig.facecolor": "white", "axes.spines.top": False, "axes.spines.right": False})


def guardar(fig, nombre):
    fig.savefig(OUT / nombre, dpi=160, bbox_inches="tight")
    plt.close(fig)


def flecha(ax, p, d, color, lw=1.8, **kw):
    ax.annotate("", xy=(p[0] + d[0], p[1] + d[1]), xytext=p,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, **kw))


# ------------------------------------------------------------------ fig 1
def fig1():
    """Idea de flujo: mismo campo, dos orientaciones; cerrada vs abierta."""
    fig, axs = plt.subplots(1, 3, figsize=(13, 4.2))
    x = np.linspace(-1.6, 1.6, 200)
    curva = 0.35 * x**2

    for ax, signo, titulo in ((axs[0], 1, "Normal hacia arriba: el campo la cruza\n«a favor» → flujo positivo"),
                              (axs[1], -1, "Misma superficie, normal opuesta:\nmismo campo → flujo negativo")):
        ax.plot(x, curva, color=AZUL, lw=2.5)
        for xi in np.linspace(-1.2, 1.2, 5):
            yi = 0.35 * xi**2
            n = np.array([-0.7 * xi, 1.0])
            n = signo * 0.55 * n / np.linalg.norm(n)
            flecha(ax, (xi, yi), n, ROJO)
        for xi in np.linspace(-1.4, 1.4, 6):
            flecha(ax, (xi, -0.75), (0, 0.5), GRIS, lw=1.2)
            flecha(ax, (xi, 1.25), (0, 0.5), GRIS, lw=1.2)
        ax.text(-1.55, 1.05, "campo $f$", color=GRIS)
        ax.text(0.12 if signo > 0 else -1.75, 0.62 if signo > 0 else -0.35, r"$\hat{n}$", color=ROJO, fontsize=14)
        ax.text(1.05, 0.2, "$S$", color=AZUL, fontsize=13)
        ax.set_title(titulo, fontsize=10.5)
        ax.set_xlim(-1.9, 1.9); ax.set_ylim(-1.0, 2.0); ax.set_aspect("equal"); ax.axis("off")

    ax = axs[2]
    t = np.linspace(0, 2 * np.pi, 300)
    ax.plot(1.1 * np.cos(t), 0.8 * np.sin(t) + 0.4, color=AZUL, lw=2.5)
    ax.fill(1.1 * np.cos(t), 0.8 * np.sin(t) + 0.4, color=AZUL, alpha=0.08)
    for ti in np.linspace(0, 2 * np.pi, 9)[:-1]:
        p = (1.1 * np.cos(ti), 0.8 * np.sin(ti) + 0.4)
        n = np.array([0.8 * np.cos(ti), 1.1 * np.sin(ti)])
        n = 0.5 * n / np.linalg.norm(n)
        flecha(ax, p, n, ROJO)
    ax.text(-0.35, 0.35, "cuerpo $V$", color=AZUL)
    ax.text(1.2, 1.25, "normal\nsaliente", color=ROJO, fontsize=10)
    ax.set_title("Superficie cerrada (frontera de un cuerpo):\nla orientación «natural» es la saliente → Gauss", fontsize=10.5)
    ax.set_xlim(-1.9, 2.1); ax.set_ylim(-1.0, 2.0); ax.set_aspect("equal"); ax.axis("off")
    guardar(fig, "01-fig1-idea-flujo.png")


# ------------------------------------------------------------------ fig 2
def fig2():
    """Las tres superficies que se parametrizan: gráfica, cilindro, esfera (cortes)."""
    fig, axs = plt.subplots(1, 3, figsize=(13, 4.2))

    ax = axs[0]  # gráfica z = g(x,y): corte + proyección
    x = np.linspace(-2, 2, 200)
    ax.plot(x, 4 - x**2, color=AZUL, lw=2.5)
    ax.plot([-2, 2], [0, 0], color=VERDE, lw=4, solid_capstyle="butt")
    for xi in (-1.3, 0.0, 1.3):
        zi = 4 - xi**2
        n = np.array([2 * xi, 1.0]); n = 0.9 * n / np.linalg.norm(n)
        flecha(ax, (xi, zi), n, ROJO)
        ax.plot([xi, xi], [0, zi], color=GRIS, lw=0.8, ls=":")
    ax.text(0.2, 4.55, r"$N=(-g'_x,\,-g'_y,\,1)$", color=ROJO)
    ax.text(-1.95, -0.7, "proyección $D_{xy}$ (ahí integrás)", color=VERDE)
    ax.text(1.75, 3.1, "$z=g(x,y)$", color=AZUL)
    ax.set_title("Gráfica: los parámetros son $x$ e $y$", fontsize=10.5)
    ax.set_xlim(-3, 3.2); ax.set_ylim(-1.1, 5.6); ax.set_xlabel("$x$ (o $y$)"); ax.set_ylabel("$z$")

    ax = axs[1]  # cilindro visto desde arriba
    t = np.linspace(0, 2 * np.pi, 300)
    ax.plot(2 * np.cos(t), 2 * np.sin(t), color=AZUL, lw=2.5)
    for ti in np.linspace(0, 2 * np.pi, 9)[:-1]:
        flecha(ax, (2 * np.cos(ti), 2 * np.sin(ti)), (0.8 * np.cos(ti), 0.8 * np.sin(ti)), ROJO)
    ti = np.pi / 4
    ax.plot([0, 2 * np.cos(ti)], [0, 2 * np.sin(ti)], color=GRIS, lw=1)
    arc = np.linspace(0, ti, 30)
    ax.plot(0.7 * np.cos(arc), 0.7 * np.sin(arc), color=GRIS, lw=1)
    ax.text(0.8, 0.25, "$t$", color=GRIS)
    ax.text(-1.45, -0.75, r"$N=(R\cos t,\ R\,\mathrm{sen}\,t,\ 0)$", color=ROJO, fontsize=10)
    ax.set_title("Cilindro $x^2+y^2=R^2$ (vista desde arriba):\nparámetros $t$ (ángulo) y $z$ (altura)", fontsize=10.5)
    ax.set_xlim(-3.2, 3.2); ax.set_ylim(-3.2, 3.2); ax.set_aspect("equal"); ax.set_xlabel("$x$"); ax.set_ylabel("$y$")

    ax = axs[2]  # esfera: corte meridiano
    th = np.linspace(0, np.pi, 200)
    ax.plot(2 * np.sin(th), 2 * np.cos(th), color=AZUL, lw=2.5)
    ax.plot(-2 * np.sin(th), 2 * np.cos(th), color=AZUL, lw=2.5)
    for thi in (np.pi / 6, np.pi / 2, 5 * np.pi / 6):
        for s in (1, -1):
            p = (s * 2 * np.sin(thi), 2 * np.cos(thi))
            flecha(ax, p, (0.4 * p[0], 0.4 * p[1]), ROJO)
    thi = np.pi / 6
    ax.plot([0, 2 * np.sin(thi)], [0, 2 * np.cos(thi)], color=GRIS, lw=1)
    ax.plot([0, 0], [0, 2], color=GRIS, lw=1)
    arc = np.linspace(0, thi, 20)
    ax.plot(0.8 * np.sin(arc), 0.8 * np.cos(arc), color=GRIS, lw=1)
    ax.text(0.12, 0.95, r"$\theta$", color=GRIS)
    ax.text(-1.15, -0.9, r"$\hat{n}=\dfrac{(x,y,z)}{R}$", color=ROJO, fontsize=10)
    ax.set_title("Esfera de radio $R$ (corte vertical):\nparámetros $\\theta$ (desde $z^+$) y $\\varphi$ (giro)", fontsize=10.5)
    ax.set_xlim(-3.2, 3.2); ax.set_ylim(-3.2, 3.2); ax.set_aspect("equal"); ax.set_xlabel("eje horizontal"); ax.set_ylabel("$z$")
    fig.tight_layout()
    guardar(fig, "01-fig2-normales.png")


# ------------------------------------------------------------------ fig 3
def fig3():
    """2026-12-01 P3: cuerpo esfera ∩ cono en el primer octante."""
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.6))
    ax = axs[0]
    R = np.sqrt(2)
    th = np.linspace(0, np.pi / 4, 80)
    xs = np.concatenate(([0], R * np.sin(th), [0]))
    zs = np.concatenate(([0], R * np.cos(th), [0]))
    ax.fill(xs, zs, color=AZUL, alpha=0.18)
    tt = np.linspace(0, np.pi / 2, 100)
    ax.plot(R * np.sin(tt), R * np.cos(tt), color=AZUL, lw=1.2, ls="--")
    ax.plot(R * np.sin(th), R * np.cos(th), color=AZUL, lw=2.5, label=r"esfera $\rho=\sqrt{2}$")
    ax.plot([0, 1.3], [0, 1.3], color=NARANJA, lw=1.2, ls="--")
    ax.plot([0, 1], [0, 1], color=NARANJA, lw=2.5, label=r"cono $z=\sqrt{x^2+y^2}$  ($\theta=\pi/4$)")
    ax.plot([0, 0], [0, R], color=GRIS, lw=2.5)
    ax.plot([1, 1], [0, 1], color=GRIS, lw=0.8, ls=":")
    ax.plot([0, 1], [1, 1], color=GRIS, lw=0.8, ls=":")
    arc = np.linspace(0, np.pi / 4, 20)
    ax.plot(0.45 * np.sin(arc), 0.45 * np.cos(arc), color=GRIS, lw=1)
    ax.text(0.07, 0.52, r"$\theta\in[0,\frac{\pi}{4}]$", color=GRIS, fontsize=10)
    ax.text(0.2, 1.05, "$V$", color=AZUL, fontsize=14)
    ax.text(1.02, -0.12, "1", color=GRIS); ax.text(-0.1, 0.97, "1", color=GRIS)
    ax.text(-0.17, R - 0.03, r"$\sqrt{2}$", color=GRIS)
    flecha(ax, (R * np.sin(np.pi / 8), R * np.cos(np.pi / 8)), (0.17, 0.4), ROJO)
    flecha(ax, (0.55, 0.55), (0.28, -0.28), ROJO)
    ax.text(0.86, 0.18, "normales\nsalientes", color=ROJO, fontsize=9.5)
    ax.set_title("Corte vertical (distancia al eje $z$ vs. $z$)", fontsize=10.5)
    ax.set_xlabel(r"$\sqrt{x^2+y^2}$"); ax.set_ylabel("$z$")
    ax.set_xlim(-0.25, 2.05); ax.set_ylim(-0.2, 2.05); ax.set_aspect("equal"); ax.legend(loc="upper right", fontsize=9)

    ax = axs[1]
    a = np.linspace(0, np.pi / 2, 80)
    ax.fill(np.concatenate(([0], np.cos(a), [0])), np.concatenate(([0], np.sin(a), [0])), color=AZUL, alpha=0.18)
    ax.plot(np.cos(a), np.sin(a), color=AZUL, lw=2.5)
    full = np.linspace(0, 2 * np.pi, 200)
    ax.plot(np.cos(full), np.sin(full), color=AZUL, lw=1, ls="--")
    ax.plot([0, 1], [0, 0], color=GRIS, lw=2.5); ax.plot([0, 0], [0, 1], color=GRIS, lw=2.5)
    ax.text(0.12, 0.3, r"$x\geq 0,\ y\geq 0$" + "\n" + r"$\varphi\in[0,\frac{\pi}{2}]$", color=AZUL, fontsize=10)
    ax.axhline(0, color=GRIS, lw=0.6); ax.axvline(0, color=GRIS, lw=0.6)
    ax.set_title("Vista desde arriba (sombra del cuerpo):\nun cuarto de disco de radio 1", fontsize=10.5)
    ax.set_xlabel("$x$"); ax.set_ylabel("$y$")
    ax.set_xlim(-1.3, 1.5); ax.set_ylim(-1.3, 1.5); ax.set_aspect("equal")
    fig.tight_layout()
    guardar(fig, "01-fig3-esfera-cono.png")


# ------------------------------------------------------------------ fig 4
def fig4():
    """2026-09-29 P3: semiesfera abierta + tapa."""
    fig, ax = plt.subplots(figsize=(9.6, 4.4))
    th = np.linspace(-np.pi / 2, np.pi / 2, 200)
    xs, zs = 2 * np.sin(th), 2 * np.cos(th)
    ax.fill(np.concatenate((xs, [-2])), np.concatenate((zs, [0])), color=AZUL, alpha=0.12)
    ax.plot(xs, zs, color=AZUL, lw=2.8)
    ax.plot([-2, 2], [0, 0], color=NARANJA, lw=2.8, ls="--")
    for thi in (-np.pi / 3, -np.pi / 8, np.pi / 8, np.pi / 3):
        p = (2 * np.sin(thi), 2 * np.cos(thi))
        flecha(ax, p, (0.35 * p[0], 0.35 * p[1]), ROJO)
    for xi in (-1.2, 0, 1.2):
        flecha(ax, (xi, 0), (0, -0.65), NARANJA)
    ax.text(1.75, 1.45, r"$\Sigma$: $z=\sqrt{4-x^2-y^2}$" + "\n(la que piden, abierta)", color=AZUL)
    ax.text(0.2, 2.75, r"$\hat{n}$ saliente = tercera componente positiva", color=ROJO, fontsize=10)
    ax.text(1.35, -0.6, r"tapa $T$: disco $z=0$," + "\n" + r"normal saliente $(0,0,-1)$", color=NARANJA, fontsize=10)
    ax.text(-0.45, 0.8, "cuerpo $V$\n(semiesfera maciza)", color=AZUL, fontsize=10)
    ax.text(-6.3, 1.6, r"$\Phi_\Sigma+\Phi_T=\iiint_V \mathrm{div}\,f\,dV$", fontsize=12)
    ax.text(-6.3, 0.9, r"$\Rightarrow\ \Phi_\Sigma=\iiint_V \mathrm{div}\,f\,dV-\Phi_T$", fontsize=12)
    ax.set_xlim(-6.5, 4.8); ax.set_ylim(-1.2, 3.1); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title("Superficie abierta + tapa = superficie cerrada (corte vertical)", fontsize=11)
    guardar(fig, "01-fig4-semiesfera-tapa.png")


# ------------------------------------------------------------------ fig 5
def fig5():
    """2025-07-15 P4 ≡ 2025-12-02 P4: cilindro x²+y²=2x, primer octante."""
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.4))
    ax = axs[0]
    t = np.linspace(0, 2 * np.pi, 300)
    ax.plot(1 + np.cos(t), np.sin(t), color=AZUL, lw=1, ls="--")
    tt = np.linspace(0, np.pi, 150)
    ax.plot(1 + np.cos(tt), np.sin(tt), color=AZUL, lw=2.8)
    for ti in (np.pi / 6, np.pi / 2, 5 * np.pi / 6):
        flecha(ax, (1 + np.cos(ti), np.sin(ti)), (0.5 * np.cos(ti), 0.5 * np.sin(ti)), ROJO)
    ti = np.pi / 3
    ax.plot([1, 1 + np.cos(ti)], [0, np.sin(ti)], color=GRIS, lw=1)
    arc = np.linspace(0, ti, 20)
    ax.plot(1 + 0.3 * np.cos(arc), 0.3 * np.sin(arc), color=GRIS, lw=1)
    ax.text(1.33, 0.1, "$t$", color=GRIS)
    ax.plot([1], [0], "o", color=GRIS, ms=4); ax.text(0.83, -0.2, "$(1,0)$", color=GRIS, fontsize=9.5)
    ax.text(2.02, -0.2, "$t=0$", color=GRIS, fontsize=9.5); ax.text(-0.42, -0.2, r"$t=\pi$", color=GRIS, fontsize=9.5)
    ax.text(1.45, 1.25, "normal saliente\n" + r"$(\cos t,\ \mathrm{sen}\,t,\ 0)$", color=ROJO, fontsize=10)
    ax.axhline(0, color=GRIS, lw=0.6); ax.axvline(0, color=GRIS, lw=0.6)
    ax.set_title(r"Desde arriba: $x^2+y^2=2x\ \Leftrightarrow\ (x-1)^2+y^2=1$;" + "\nprimer octante → la mitad con $y\\geq 0$", fontsize=10.5)
    ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.set_xlim(-0.8, 3.2); ax.set_ylim(-1.3, 1.9); ax.set_aspect("equal")

    ax = axs[1]
    techo = 2 - 2 * np.cos(tt)
    ax.fill_between(tt, 0, techo, color=AZUL, alpha=0.18)
    ax.plot(tt, techo, color=AZUL, lw=2.5)
    ax.text(1.25, 0.45, "dominio de los parámetros\n$0\\leq t\\leq\\pi$,  $0\\leq z\\leq 2-2\\cos t$", color=AZUL)
    ax.text(0.05, 3.95, r"techo: $z=4-(x^2+y^2)=4-2x=2-2\cos t$", color=AZUL, fontsize=10)
    ax.set_xticks([0, np.pi / 2, np.pi]); ax.set_xticklabels(["0", r"$\pi/2$", r"$\pi$"])
    ax.set_xlabel("$t$"); ax.set_ylabel("$z$"); ax.set_ylim(0, 4.4)
    ax.set_title("El cilindro «desenrollado»: sobre este dominio integrás", fontsize=10.5)
    fig.tight_layout()
    guardar(fig, "01-fig5-cilindro-corrido.png")


# ------------------------------------------------------------------ fig 6
def fig6():
    """Proyecciones (dominios de integración) de cuatro flujos directos reales."""
    fig, axs = plt.subplots(1, 4, figsize=(15, 4.1))

    ax = axs[0]  # 2026-12-01 T2b
    ax.add_patch(Polygon([(0, 0), (4, 0), (0, 4)], closed=True, color=AZUL, alpha=0.18))
    ax.plot([4, 0], [0, 4], color=AZUL, lw=2.5)
    ax.text(1.5, 2.7, "$y=4-x$", color=AZUL)
    ax.text(0.5, 1.0, "$D_{xy}$", color=AZUL, fontsize=13)
    ax.set_title("2026-12-01 T2b\nplano $x+y+z=4$, 1.er octante", fontsize=10)
    ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.set_xlim(-0.3, 4.6); ax.set_ylim(-0.3, 4.6); ax.set_aspect("equal")

    ax = axs[1]  # 2024-12-03 P3
    ax.add_patch(Polygon([(0, 0), (2, 2), (0, 4)], closed=True, color=AZUL, alpha=0.18))
    ax.plot([0, 2.3], [0, 2.3], color=AZUL, lw=2); ax.plot([0, 2.3], [4, 1.7], color=AZUL, lw=2)
    ax.plot([2, 2], [0, 4.4], color=NARANJA, lw=1.5, ls="--")
    ax.text(2.1, 3.3, "$x=2$\n($z=4-x^2=0$)", color=NARANJA, fontsize=9)
    ax.text(0.7, 0.15, "$y=x$", color=AZUL); ax.text(0.55, 3.8, "$y=4-x$", color=AZUL)
    ax.text(0.3, 1.9, "$D_{xy}$", color=AZUL, fontsize=13)
    ax.set_title("2024-12-03 P3\n$z=4-x^2$, $x\\leq y\\leq 4-x$", fontsize=10)
    ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.set_xlim(-0.3, 4.2); ax.set_ylim(-0.3, 4.6); ax.set_aspect("equal")

    ax = axs[2]  # 2024-10-09 P1
    a = np.linspace(0, np.pi, 150)
    ax.fill(np.cos(a), 2 * np.sin(a), color=AZUL, alpha=0.18)
    ax.plot(np.cos(a), 2 * np.sin(a), color=AZUL, lw=2.5)
    ax.plot([-1, 1], [0, 0], color=AZUL, lw=2.5)
    ax.text(-0.45, 0.8, "$D_{xy}$", color=AZUL, fontsize=13)
    ax.text(-1.9, 2.25, r"$x^2+\frac{y^2}{4}\leq 1$, $y\geq 0$", color=AZUL)
    ax.set_title("2024-10-09 P1\nporción de plano sobre media elipse", fontsize=10)
    ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.set_xlim(-2.2, 2.2); ax.set_ylim(-0.3, 2.9); ax.set_aspect("equal")

    ax = axs[3]  # 2026-02-10 P2
    x = np.linspace(-3, 3, 200)
    ax.fill_between(x, 0, 9 - x**2, color=AZUL, alpha=0.18)
    ax.plot(x, 9 - x**2, color=AZUL, lw=2.5)
    ax.text(-1.0, 3.5, "$D_{xz}$", color=AZUL, fontsize=13)
    ax.text(-0.3, 9.4, "$z=9-x^2$", color=AZUL)
    ax.set_title("2026-02-10 P2\n$y=x^2$: se proyecta sobre el plano $xz$", fontsize=10)
    ax.set_xlabel("$x$"); ax.set_ylabel("$z$"); ax.set_xlim(-3.6, 3.6); ax.set_ylim(0, 10.5)
    fig.tight_layout()
    guardar(fig, "01-fig6-proyecciones.png")


if __name__ == "__main__":
    for f in (fig1, fig2, fig3, fig4, fig5, fig6):
        f()
    print("ok:", sorted(p.name for p in OUT.glob("01-fig*.png")))
