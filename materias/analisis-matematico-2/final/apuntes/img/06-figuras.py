"""Figuras de la guía 06 (integrales múltiples y de superficie desde cero, final de AM2).

Uso (desde la raíz del repo):
    venv/bin/python materias/analisis-matematico-2/final/apuntes/img/06-figuras.py
Genera 06-fig1 … 06-fig6 (PNG, tema claro) en esta misma carpeta.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon

OUT = Path(__file__).resolve().parent
AZUL, ROJO, VERDE, GRIS, NARANJA = "#1f5fa8", "#c0392b", "#2e8b57", "#9aa0a6", "#d98200"
RELLENO = "#cfe0f3"
plt.rcParams.update({
    "figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white",
    "font.size": 10.5, "axes.grid": True, "grid.alpha": 0.25, "axes.spines.top": False,
    "axes.spines.right": False,
})


def ejes(ax, xl, yl, titulo, xlabel="x", ylabel="y", igual=True):
    ax.set_xlim(*xl)
    ax.set_ylim(*yl)
    ax.axhline(0, color="black", lw=0.8)
    ax.axvline(0, color="black", lw=0.8)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.set_title(titulo, fontsize=10.5)
    if igual:
        ax.set_aspect("equal")


def guardar(fig, nombre):
    fig.tight_layout()
    fig.savefig(OUT / nombre, dpi=150)
    plt.close(fig)


def sector(ax, r, t0, t1, **kw):
    t = np.linspace(t0, t1, 200)
    xs = np.concatenate(([0], r * np.cos(t), [0]))
    ys = np.concatenate(([0], r * np.sin(t), [0]))
    ax.fill(xs, ys, **kw)


# ---------------------------------------------------------------- fig 1
def fig1():
    fig, axs = plt.subplots(2, 3, figsize=(13.5, 8.6))
    t = np.linspace(0, 2 * np.pi, 400)

    # (a) 2026-03-03 T2b: disco radio 2, y >= x
    ax = axs[0, 0]
    ax.plot(2 * np.cos(t), 2 * np.sin(t), color=GRIS, lw=1)
    sector(ax, 2, np.pi / 4, 5 * np.pi / 4, color=RELLENO, ec=AZUL, lw=1.8)
    ax.plot([-2.4, 2.4], [-2.4, 2.4], color=ROJO, lw=1.2, ls="--")
    ax.text(1.75, 1.35, "y = x", color=ROJO)
    ax.text(-1.5, 0.55, r"$0\leq r\leq 2$" + "\n" + r"$\frac{\pi}{4}\leq\varphi\leq\frac{5\pi}{4}$", color=AZUL)
    for xv in (-np.sqrt(2), np.sqrt(2)):
        ax.plot([xv, xv], [-2.4, 2.4], color=NARANJA, lw=1, ls=":")
    ax.text(-1.38, -2.3, r"$x=-\sqrt{2}$", color=NARANJA, fontsize=9)
    ax.text(1.02, -2.3, r"$x=\sqrt{2}$", color=NARANJA, fontsize=9)
    ejes(ax, (-2.6, 2.6), (-2.6, 2.6), "2026-03-03 T2b: $x^2+y^2\\leq 4$, $y\\geq x$")

    # (b) 2024-12-17 T2b: sector
    ax = axs[0, 1]
    ax.plot(np.sqrt(2) * np.cos(t), np.sqrt(2) * np.sin(t), color=GRIS, lw=1)
    sector(ax, np.sqrt(2), np.pi / 2, 3 * np.pi / 4, color=RELLENO, ec=AZUL, lw=1.8)
    ax.plot([-1.6, 0.4], [1.6, -0.4], color=ROJO, lw=1.2, ls="--")
    ax.text(-1.75, 1.68, "y = −x", color=ROJO)
    ax.plot(-1, 1, "o", color="black", ms=4)
    ax.annotate("(−1, 1)", (-1, 1), xytext=(-1.55, 0.8), fontsize=9)
    ax.text(0.1, 1.45, r"$\sqrt{2}$", fontsize=9)
    ax.text(-0.62, 0.85, "D", color=AZUL, fontsize=12)
    ax.text(0.25, 0.45, r"$0\leq r\leq\sqrt{2}$" + "\n" + r"$\frac{\pi}{2}\leq\varphi\leq\frac{3\pi}{4}$", color=AZUL)
    ejes(ax, (-1.8, 1.8), (-0.6, 1.9), "2024-12-17 T2b: un octavo de disco de radio $\\sqrt{2}$")

    # (c) 2025-02-11 T2: lente
    ax = axs[0, 2]
    ax.plot(np.cos(t), 1 + np.sin(t), color=GRIS, lw=1)
    xx = np.linspace(0, 1, 200)
    ax.fill_between(xx, 1 - np.sqrt(1 - xx**2), xx, color=RELLENO, ec=AZUL, lw=1.8)
    ax.plot([0, 1.5], [0, 1.5], color=ROJO, lw=1.2, ls="--")
    ax.text(1.55, 1.45, r"$\theta=\pi/4$" + "\n(y = x)", color=ROJO, fontsize=9)
    ax.plot(1, 1, "o", color="black", ms=4)
    ax.annotate("(1, 1)", (1, 1), xytext=(1.08, 0.85), fontsize=9)
    ax.text(1.05, 1.9, r"$\rho=2\,\mathrm{sen}\,\theta$" + "\n" + r"$x^2+(y-1)^2=1$", color=GRIS, fontsize=9)
    ax.text(0.75, -0.2, r"$1-\sqrt{1-x^2}\leq y\leq x$", color=AZUL, fontsize=9)
    ejes(ax, (-1.3, 2.3), (-0.3, 2.3), "2025-02-11 T2: $0\\leq\\rho\\leq 2\\,\\mathrm{sen}\\,\\theta$, $0\\leq\\theta\\leq\\pi/4$")

    # (d) 2025-05-20 P2: sector de elipse
    ax = axs[1, 0]
    a, b = 2, np.sqrt(2)
    ax.plot(a * np.cos(t), b * np.sin(t), color=GRIS, lw=1)
    f0 = np.arctan(1 / np.sqrt(2))
    tt = np.linspace(0, f0, 100)
    ax.fill(np.concatenate(([0], a * np.cos(tt), [0])), np.concatenate(([0], b * np.sin(tt), [0])),
            color=RELLENO, ec=AZUL, lw=1.8)
    ax.plot([0, 2.3], [0, 1.15], color=ROJO, lw=1.2, ls="--")
    ax.text(1.25, 1.2, "x = 2y", color=ROJO)
    px = 2 * np.sqrt(2 / 3)
    ax.plot(px, px / 2, "o", color="black", ms=4)
    ax.text(-2.3, -2.15, r"elipse $\frac{x^2}{4}+\frac{y^2}{2}=1$" + "\n" + r"$a=2,\ b=\sqrt{2}$", color=GRIS, fontsize=9)
    ax.text(0.75, 0.12, "D", color=AZUL, fontsize=12)
    ejes(ax, (-2.4, 2.6), (-2.3, 1.8), "2025-05-20 P2: $x^2+2y^2\\leq 4$, $0\\leq 2y\\leq x$")

    # (e) transformación lineal 2025-09-25 T2b
    ax = axs[1, 1]
    cuad = np.array([[0, 0], [1, 0], [1, 1], [0, 1]])
    img = np.array([[u + 2 * v, 2 * u + v] for u, v in cuad])
    ax.add_patch(Polygon(cuad, closed=True, fc="#f6d9b0", ec=NARANJA, lw=1.8))
    ax.add_patch(Polygon(img, closed=True, fc=RELLENO, ec=AZUL, lw=1.8, alpha=0.75))
    ax.text(0.08, -0.3, "D* (área 1)", color=NARANJA, fontsize=9)
    ax.text(1.55, 1.75, "D = φ(D*)\nárea 3", color=AZUL, fontsize=9)
    ax.annotate("", xy=(1, 2), xytext=(1, 0), arrowprops=dict(arrowstyle="->", color=GRIS))
    ax.annotate("", xy=(2, 1), xytext=(0, 1), arrowprops=dict(arrowstyle="->", color=GRIS))
    ejes(ax, (-0.4, 3.6), (-0.4, 3.6), "2025-09-25 T2b: $\\varphi(u,v)=(u+2v,\\,2u+v)$, $|J|=3$",
         xlabel="u  (o x)", ylabel="v  (o y)")

    # (f) elemento de área en polares
    ax = axs[1, 2]
    r0, r1, f0, f1 = 1.6, 2.3, 0.45, 0.85
    tt = np.linspace(f0, f1, 50)
    xs = np.concatenate((r0 * np.cos(tt), r1 * np.cos(tt[::-1])))
    ys = np.concatenate((r0 * np.sin(tt), r1 * np.sin(tt[::-1])))
    ax.fill(xs, ys, color=RELLENO, ec=AZUL, lw=1.8)
    for f in (f0, f1):
        ax.plot([0, 2.9 * np.cos(f)], [0, 2.9 * np.sin(f)], color=GRIS, lw=1)
    tfull = np.linspace(0, np.pi / 2, 100)
    for rr in (r0, r1):
        ax.plot(rr * np.cos(tfull), rr * np.sin(tfull), color=GRIS, lw=1, ls=":")
    ax.text(1.05, 1.62, r"lado $dr$", color=ROJO, fontsize=9.5, rotation=40)
    ax.text(1.95, 1.05, r"arco $r\,d\varphi$", color=ROJO, fontsize=9.5, rotation=-52)
    ax.text(0.2, 2.55, r"$dA=r\,dr\,d\varphi$", color=AZUL, fontsize=12)
    ax.text(0.55, 0.12, r"$d\varphi$", color=GRIS)
    ejes(ax, (0, 3), (0, 3), "Por qué el jacobiano de polares es $r$")

    guardar(fig, "06-fig1-regiones-y-jacobiano.png")


# ---------------------------------------------------------------- fig 2
def fig2():
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 5))
    ax = axs[0]
    r = np.linspace(0, 2.75, 300)
    ax.plot(r, r**2, color=AZUL, lw=2, label=r"piso: paraboloide $z=x^2+y^2=r^2$")
    ax.plot(r, 6 - r, color=ROJO, lw=2, label=r"techo: cono $z=6-\sqrt{x^2+y^2}=6-r$")
    rr = np.linspace(0, 2, 200)
    ax.fill_between(rr, rr**2, 6 - rr, color=RELLENO)
    ax.plot(2, 4, "o", color="black", zorder=5)
    ax.annotate("se cortan en r = 2, z = 4\n($r^2 = 6 - r$)", (2, 4), xytext=(2.25, 4.6), fontsize=9.5)
    ax.plot([2, 2], [0, 4], color=GRIS, ls="--", lw=1)
    ax.annotate("", xy=(1.0, 5.0), xytext=(1.0, 1.0), arrowprops=dict(arrowstyle="<->", color=VERDE, lw=1.6))
    ax.text(0.08, 3.3, "para cada r:\nz va de $r^2$\na $6-r$", color=VERDE, fontsize=9.5)
    ax.set_xlim(0, 3.3)
    ax.set_ylim(0, 8.2)
    ax.set_xlabel(r"$r=\sqrt{x^2+y^2}$ (distancia al eje z)")
    ax.set_ylabel("z")
    ax.set_title("Corte del cuerpo por un semiplano que contiene al eje z", fontsize=10.5)
    ax.legend(loc="upper right", fontsize=9, framealpha=0.95)

    ax = axs[1]
    t = np.linspace(0, 2 * np.pi, 300)
    ax.plot(2 * np.cos(t), 2 * np.sin(t), color=GRIS, lw=1, ls="--")
    sector(ax, 2, 0, np.pi / 2, color=RELLENO, ec=AZUL, lw=1.8)
    ax.text(0.45, 0.8, "D\n" + r"$0\leq r\leq 2$" + "\n" + r"$0\leq\varphi\leq\pi/2$", color=AZUL)
    ax.text(-2.45, -2.5, "sin «x ≥ 0, y ≥ 0» sería el disco entero", color=GRIS, fontsize=9)
    ejes(ax, (-2.6, 2.6), (-2.6, 2.6), "Proyección sobre el plano xy: cuarto de disco de radio 2")
    fig.suptitle("2026-09-29 P2 — $x^2+y^2\\leq z\\leq 6-\\sqrt{x^2+y^2}$, $x\\geq 0$, $y\\geq 0$", fontsize=12)
    guardar(fig, "06-fig2-masa-2026-09-29.png")


# ---------------------------------------------------------------- fig 3
def fig3():
    fig, axs = plt.subplots(1, 3, figsize=(14.5, 4.8))
    # (a) 2025-12-16 P1
    ax = axs[0]
    r = np.linspace(0, 2.6, 300)
    ax.plot(r, 2 * r**2, color=AZUL, lw=2, label=r"piso $z=2r^2$")
    ax.plot(r, 4 + r**2, color=ROJO, lw=2, label=r"techo $z=4+r^2$")
    rr = np.linspace(0, 2, 200)
    ax.fill_between(rr, 2 * rr**2, 4 + rr**2, color=RELLENO)
    ax.plot(2, 8, "o", color="black", zorder=5)
    ax.annotate("r = 2, z = 8", (2, 8), xytext=(1.15, 9.3), fontsize=9.5)
    ax.plot([2, 2], [0, 8], color=GRIS, ls="--", lw=1)
    ax.set_xlim(0, 2.7)
    ax.set_ylim(0, 12)
    ax.set_xlabel("r")
    ax.set_ylabel("z")
    ax.set_title("2025-12-16 P1: $2x^2+2y^2\\leq z\\leq 4+x^2+y^2$", fontsize=10.5)
    ax.legend(loc="upper left", fontsize=9)

    # (b) 2025-02-11 P4
    ax = axs[1]
    r = np.linspace(0, 4.4, 300)
    ax.plot(r, r, color=AZUL, lw=2, label=r"piso: cono $z=r$")
    ax.plot([0, 4.4], [4, 4], color=ROJO, lw=2, label=r"techo: plano $z=4$")
    ax.plot([2, 2], [0, 5], color=NARANJA, lw=2, label=r"pared: cilindro $r=2$")
    rr = np.linspace(0, 2, 100)
    ax.fill_between(rr, rr, 4, color=RELLENO)
    ax.text(0.45, 2.9, "z de r a 4\nr de 0 a 2", color=AZUL, fontsize=9.5)
    ax.text(2.45, 3.3, "esto queda\nafuera del\ncilindro", color=GRIS, fontsize=9)
    ax.set_xlim(0, 4.5)
    ax.set_ylim(0, 5)
    ax.set_xlabel("r")
    ax.set_ylabel("z")
    ax.set_aspect("equal")
    ax.set_title("2025-02-11 P4: $z\\geq\\sqrt{x^2+y^2}$, $x^2+y^2\\leq 4$, $z\\leq 4$", fontsize=10.5)
    ax.legend(loc="lower right", fontsize=8.5)

    # (c) cono ∩ esfera (2026-12-01 P3 y 2026-07-14 T2b)
    ax = axs[2]
    R = np.sqrt(2)
    r = np.linspace(0, R, 300)
    ax.plot(r, np.sqrt(R**2 - r**2), color=ROJO, lw=2, label=r"techo: esfera $z=\sqrt{R^2-r^2}$")
    ax.plot([0, 1.5], [0, 1.5], color=AZUL, lw=2, label=r"piso: cono $z=r$ ($\theta=\pi/4$)")
    rr = np.linspace(0, 1, 200)
    ax.fill_between(rr, rr, np.sqrt(R**2 - rr**2), color=RELLENO)
    ax.plot(1, 1, "o", color="black", zorder=5)
    ax.annotate("se cortan en\n$r=z=R/\\sqrt{2}$", (1, 1), xytext=(1.08, 0.45), fontsize=9.5)
    ax.plot([1, 1], [0, 1], color=GRIS, ls="--", lw=1)
    tt = np.linspace(np.pi / 4, np.pi / 2, 50)
    ax.plot(0.35 * np.cos(tt), 0.35 * np.sin(tt), color=VERDE, lw=1.5)
    ax.text(0.07, 0.42, r"$\theta\in[0,\frac{\pi}{4}]$", color=VERDE, fontsize=9.5)
    ax.annotate("", xy=(0.52, 1.25), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color=VERDE, lw=1.3))
    ax.text(0.33, 0.98, r"$\rho\in[0,R]$", color=VERDE, fontsize=9.5, rotation=67)
    ax.set_xlim(0, 1.75)
    ax.set_ylim(0, 1.75)
    ax.set_xlabel("r")
    ax.set_ylabel("z")
    ax.set_aspect("equal")
    ax.set_title("Cono ∩ esfera de radio R (2026-12-01 P3: $R=\\sqrt{2}$)", fontsize=10.5)
    ax.legend(loc="upper right", fontsize=8.5)
    fig.suptitle("Cortes r–z: de acá se leen el piso, el techo y hasta dónde llega r", fontsize=12)
    guardar(fig, "06-fig3-cortes-cuerpos.png")


# ---------------------------------------------------------------- fig 4
def fig4():
    fig, axs = plt.subplots(2, 2, figsize=(12, 9.6))
    # (a) 2026-03-03 P1 proyección xy
    ax = axs[0, 0]
    ax.add_patch(Polygon([[-2, -2], [2, -2], [2, 2], [-2, 6]], closed=True, fc=RELLENO, ec=AZUL, lw=1.8))
    ax.plot([-3, 5], [7, -1], color=ROJO, lw=1.2, ls="--")
    ax.text(2.6, 1.6, "x + y = 4", color=ROJO)
    ax.text(-1.2, 1.0, r"$-2\leq x\leq 2$" + "\n" + r"$-2\leq y\leq 4-x$", color=AZUL)
    ax.text(-1.9, -2.7, "y = −2", color=AZUL, fontsize=9)
    ax.text(-2.9, 2.0, "x = −2", color=AZUL, fontsize=9, rotation=90)
    ax.text(2.15, -0.5, "x = 2", color=AZUL, fontsize=9, rotation=90)
    ejes(ax, (-3.5, 5), (-3.2, 7), "2026-03-03 P1 — proyección sobre xy (adentro: dz)")

    # (b) 2026-03-03 P1 proyección xz
    ax = axs[0, 1]
    xx = np.linspace(-2, 2, 200)
    ax.fill_between(xx, 0, 4 - xx**2, color=RELLENO, ec=AZUL, lw=1.8)
    ax.text(-0.95, 1.5, r"$-2\leq x\leq 2$" + "\n" + r"$0\leq z\leq 4-x^2$", color=AZUL)
    ax.text(0.9, 3.5, r"$z=4-x^2$", color=AZUL)
    ejes(ax, (-3, 3), (-0.6, 4.8), "2026-03-03 P1 — proyección sobre xz (adentro: dy)", ylabel="z")

    # (c) 2024-07-23 P2 base
    ax = axs[1, 0]
    ax.add_patch(Polygon([[2, 0], [4, 0], [0, 4]], closed=True, fc=RELLENO, ec=AZUL, lw=1.8))
    ax.plot([0, 4], [4, 0], color=ROJO, lw=1.2)
    ax.plot([0, 2], [4, 0], color=VERDE, lw=1.2)
    ax.text(2.35, 2.0, "x + y = 4\n(z = 0 del techo)", color=ROJO, fontsize=9)
    ax.text(0.05, 1.3, "2x + y = 4", color=VERDE, fontsize=9, rotation=-63)
    ax.annotate("", xy=(2.9, 1.0), xytext=(1.55, 1.0), arrowprops=dict(arrowstyle="<->", color=NARANJA, lw=1.5))
    ax.text(2.2, 3.4, "y fijo (flecha):\nx va de (4−y)/2 a 4−y", color=NARANJA, fontsize=9)
    ejes(ax, (-0.5, 5), (-0.5, 5), "2024-07-23 P2 — base: entre las dos rectas")

    # (d) 2025-02-18 P4 lúnula en xz
    ax = axs[1, 1]
    xx = np.linspace(0, 2, 200)
    ax.fill_between(xx, 2 - xx, np.sqrt(4 - xx**2), color=RELLENO, ec=AZUL, lw=1.8)
    ax.text(1.75, 1.25, r"$x^2+z^2=4$", color=AZUL, fontsize=9.5)
    ax.text(0.25, 1.05, "x + z = 2", color=ROJO, fontsize=9.5, rotation=-45)
    ax.text(0.2, 2.25, r"x fijo: $2-x\leq z\leq\sqrt{4-x^2}$", color=AZUL, fontsize=9.5)
    ax.text(0.2, 0.25, "en y: de 0 a 3\n(hacia afuera del papel)", color=GRIS, fontsize=9)
    ejes(ax, (-0.3, 2.6), (-0.3, 2.6), "2025-02-18 P4 — proyección sobre xz (adentro: dy)", ylabel="z")
    guardar(fig, "06-fig4-plantear-proyecciones.png")


# ---------------------------------------------------------------- fig 5
def fig5():
    fig, axs = plt.subplots(1, 3, figsize=(14.5, 5))
    MAL = "#f3c9c4"
    # (a) 2026-07-14 T2b
    ax = axs[0]
    r = np.linspace(0, 3, 400)
    techo, piso = np.sqrt(9 - r**2), r
    c = 3 / np.sqrt(2)
    ax.plot(r, techo, color=ROJO, lw=2, label=r"$z=\sqrt{9-r^2}$ (esfera)")
    ax.plot(r, piso, color=AZUL, lw=2, label=r"$z=r$ (cono)")
    ax.fill_between(r, piso, techo, where=r <= c, color=RELLENO, label="el cuerpo V")
    ax.fill_between(r, piso, techo, where=r >= c, color=MAL, label="lo que agrega la integral dada\n(cuenta NEGATIVO: techo < piso)")
    ax.plot(c, c, "o", color="black", zorder=5)
    ax.annotate("$r=3/\\sqrt{2}$", (c, c), xytext=(1.2, 3.3), fontsize=9.5)
    ax.plot([c, c], [0, c], color=GRIS, ls="--", lw=1)
    ax.set_xlim(0, 3.3)
    ax.set_ylim(0, 5.2)
    ax.set_aspect("equal")
    ax.set_xlabel("r")
    ax.set_ylabel("z")
    ax.set_title("2026-07-14 T2b: r de 0 a 3 → FALSO", fontsize=10.5)
    ax.legend(loc="upper right", fontsize=8, framealpha=0.95)

    # (b) 2025-12-16 T1a
    ax = axs[1]
    R = np.sqrt(12)
    r = np.linspace(0, R, 400)
    techo, piso = np.sqrt(12 - r**2), r**2
    c = np.sqrt(3)
    ax.plot(r, techo, color=ROJO, lw=2, label=r"$z=\sqrt{12-r^2}$ (esfera)")
    ax.plot(r, piso, color=AZUL, lw=2, label=r"$z=r^2$ (paraboloide)")
    ax.fill_between(r, piso, techo, where=r <= c, color=RELLENO)
    ax.fill_between(r, piso, techo, where=r >= c, color=MAL)
    ax.plot(c, 3, "o", color="black", zorder=5)
    ax.annotate("$r=\\sqrt{3}$, z = 3", (c, 3), xytext=(0.25, 4.6), fontsize=9.5)
    ax.plot([c, c], [0, 3], color=GRIS, ls="--", lw=1)
    ax.set_xlim(0, 3.7)
    ax.set_ylim(0, 12.5)
    ax.set_xlabel("r")
    ax.set_ylabel("z")
    ax.set_title("2025-12-16 T1a: r de 0 a $\\sqrt{12}$ → FALSO", fontsize=10.5)
    ax.legend(loc="upper left", fontsize=8.5)

    # (c) 2024-10-09 T2b
    ax = axs[2]
    rr = np.linspace(0, 2, 100)
    ax.plot([0, 4.3], [0, 4.3], color=AZUL, lw=2, label=r"cono $z=r$")
    ax.plot([0, 4.3], [4, 4], color=ROJO, lw=2, label=r"plano $z=4$")
    ax.plot([2, 2], [0, 4.8], color=NARANJA, lw=2, label=r"cilindro $r=2$")
    ax.fill_between(rr, rr, 4, color=RELLENO, label="V: z de r a 4")
    ax.fill_between(rr, 0, rr, color=MAL, label="lo que integra la dada: z de 0 a r")
    ax.set_xlim(0, 4.4)
    ax.set_ylim(0, 7.2)
    ax.set_aspect("equal")
    ax.set_xlabel("r")
    ax.set_ylabel("z")
    ax.set_title("2024-10-09 T2b: z de 0 a r → FALSO", fontsize=10.5)
    ax.legend(loc="upper right", fontsize=8, framealpha=0.95)
    fig.suptitle("Los tres V/F de «esta integral calcula…»: azul = el cuerpo, rosa = el error", fontsize=12)
    guardar(fig, "06-fig5-vf-cortes.png")


# ---------------------------------------------------------------- fig 6
def fig6():
    fig, axs = plt.subplots(2, 3, figsize=(14, 9))
    t = np.linspace(0, 2 * np.pi, 400)
    # (a) disco corrido
    ax = axs[0, 0]
    ax.fill(2 * np.cos(t), 2 + 2 * np.sin(t), color=RELLENO, ec=AZUL, lw=1.8)
    ax.plot(0, 2, "o", color="black", ms=4)
    ax.annotate("centro (0, 2)\nradio 2", (0, 2), xytext=(0.2, 2.1), fontsize=9.5)
    ax.text(-1.9, -0.75, r"$x^2+y^2\leq 4y \Leftrightarrow x^2+(y-2)^2\leq 4$", fontsize=9.5, color=AZUL)
    ax.text(-1.4, 1.0, "área = 4π", color=AZUL)
    ejes(ax, (-2.8, 2.8), (-1.1, 4.5), "2024-03-05 P1 y 2026-05-19 P2: disco corrido")
    # (b) elipse
    ax = axs[0, 1]
    ax.fill(2 * np.cos(t), np.sin(t), color=RELLENO, ec=AZUL, lw=1.8)
    ax.text(-1.2, 0.2, "a = 2, b = 1\nárea = πab = 2π", color=AZUL)
    ejes(ax, (-2.6, 2.6), (-2, 2), "2025-07-29 P3: $x^2+4y^2\\leq 4$")
    # (c) corona
    ax = axs[0, 2]
    ax.fill(2 * np.cos(t), 2 * np.sin(t), color=RELLENO, ec=AZUL, lw=1.8)
    ax.fill(np.cos(t), np.sin(t), color="white", ec=AZUL, lw=1.8)
    ax.text(-0.8, 0.15, "hueco: r < 1", color=GRIS, fontsize=9)
    ax.text(-2.6, -2.6, "1 ≤ r ≤ 2", color=AZUL)
    ax.text(0.2, -2.6, "área = 4π − π = 3π", color=AZUL)
    ejes(ax, (-2.8, 2.8), (-2.8, 2.8), "2025-02-18 P3: corona (cono entre dos esferas)")
    # (d) cuarto de elipse
    ax = axs[1, 0]
    tt = np.linspace(0, np.pi / 2, 100)
    ax.plot(np.cos(t), 2 * np.sin(t), color=GRIS, lw=1, ls="--")
    ax.fill(np.concatenate(([0], np.cos(tt), [0])), np.concatenate(([0], 2 * np.sin(tt), [0])),
            color=RELLENO, ec=AZUL, lw=1.8)
    ax.text(0.12, 0.6, "a = 1, b = 2\nárea = πab/4\n= π/2", color=AZUL, fontsize=9.5)
    ejes(ax, (-1.6, 1.9), (-2.3, 2.4), "2025-12-02 P1: $x^2+\\frac{y^2}{4}\\leq 1$, 1er cuadrante")
    # (e) sector 2024-07-30
    ax = axs[1, 1]
    ax.plot(2 * np.cos(t), 2 * np.sin(t), color=GRIS, lw=1, ls="--")
    sector(ax, 2, np.pi / 4, np.pi / 2, color=RELLENO, ec=AZUL, lw=1.8)
    ax.plot([0, 2.2], [0, 2.2], color=ROJO, lw=1.2, ls="--")
    ax.text(1.6, 1.25, "y = x", color=ROJO)
    ax.text(-2.4, -1.2, r"$0\leq x\leq y$:" + "\n" + r"$\frac{\pi}{4}\leq\varphi\leq\frac{\pi}{2}$, $r\leq 2$", color=AZUL, fontsize=9.5)
    ejes(ax, (-2.5, 2.7), (-2.5, 2.7), "2024-07-30 P1: $z\\leq 1 \\Rightarrow r\\leq 2$; $0\\leq x\\leq y$")
    # (f) 2024-12-10 P4
    ax = axs[1, 2]
    xx = np.linspace(0, 1, 100)
    ax.fill_between(xx, 3 * xx, 4 - xx**2, color=RELLENO, ec=AZUL, lw=1.8)
    x2 = np.linspace(0, 2.1, 100)
    ax.plot(x2, 4 - x2**2, color=GRIS, lw=1)
    ax.plot(x2, 3 * x2, color=ROJO, lw=1.2, ls="--")
    ax.plot(1, 3, "o", color="black", ms=4)
    ax.annotate("(1, 3)", (1, 3), xytext=(1.1, 3.1), fontsize=9.5)
    ax.text(1.0, 4.5, r"$y_p=3x$", color=ROJO)
    ax.text(1.72, 2.0, r"$y=4-x^2$", color=GRIS)
    ax.text(0.08, 2.6, r"$3x\leq y$" + "\n" + r"$\leq 4-x^2$", color=AZUL, fontsize=9.5)
    ejes(ax, (-0.3, 2.3), (-0.4, 5), "2024-12-10 P4: $3x\\leq y\\leq 4-x^2$, $x\\geq 0$", igual=False)
    fig.suptitle("Área de superficie: lo único que se integra es la proyección D sobre el plano xy", fontsize=12)
    guardar(fig, "06-fig6-superficies-proyecciones.png")


if __name__ == "__main__":
    for f in (fig1, fig2, fig3, fig4, fig5, fig6):
        f()
    print("ok")
