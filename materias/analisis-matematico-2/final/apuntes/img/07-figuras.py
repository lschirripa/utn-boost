"""Figuras de la guía 07 (teóricos del final de AM2).

Uso (desde la raíz del repo):
    venv/bin/python materias/analisis-matematico-2/final/apuntes/img/07-figuras.py
Genera 07-fig1 … 07-fig5 en esta misma carpeta. Tema claro, etiquetas en español.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, Polygon

OUT = Path(__file__).resolve().parent
plt.rcParams.update(
    {
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "font.size": 10,
        "axes.spines.top": False,
        "axes.spines.right": False,
    }
)
AZUL, ROJO, VERDE, GRIS = "#1f6feb", "#cf222e", "#1a7f37", "#6e7781"


def flecha(ax, p, q, color=AZUL, lw=1.8, ms=14):
    ax.add_patch(
        FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=ms, color=color, lw=lw, zorder=5)
    )


# ---------------------------------------------------------------- fig 1
def fig1():
    fig = plt.figure(figsize=(11, 3.7))

    # Green
    ax = fig.add_subplot(1, 3, 1)
    t = np.linspace(0, 2 * np.pi, 400)
    r = 1 + 0.18 * np.cos(3 * t) + 0.1 * np.sin(2 * t)
    x, y = r * np.cos(t), 0.8 * r * np.sin(t)
    ax.fill(x, y, color=AZUL, alpha=0.15)
    ax.plot(x, y, color=AZUL, lw=2)
    for i in (20, 120, 220, 320):
        flecha(ax, (x[i], y[i]), (x[i + 6], y[i + 6]))
    ax.text(0, 0, "D", fontsize=14, ha="center", va="center")
    ax.text(0.95, 0.8, r"$C=\partial D$ (antihorario:" + "\nD queda a la izquierda)", fontsize=8.5, ha="center")
    ax.set_title("Green: curva cerrada plana\n↔ integral doble en D", fontsize=10)
    ax.set_aspect("equal")
    ax.set_xlim(-1.5, 1.9)
    ax.set_ylim(-1.2, 1.35)
    ax.axis("off")

    # Stokes
    ax = fig.add_subplot(1, 3, 2, projection="3d")
    u = np.linspace(0, 1, 30)
    v = np.linspace(0, 2 * np.pi, 60)
    U, V = np.meshgrid(u, v)
    X, Y, Z = U * np.cos(V), U * np.sin(V), 1 - U**2
    ax.plot_surface(X, Y, Z, color=VERDE, alpha=0.25, linewidth=0)
    ax.plot(np.cos(v), np.sin(v), 0 * v, color=VERDE, lw=2.2)
    for a in (0.3, 2.4, 4.5):
        ax.quiver(np.cos(a), np.sin(a), 0, -np.sin(a), np.cos(a), 0, length=0.45, color=VERDE, arrow_length_ratio=0.5)
    ax.quiver(0, 0, 1, 0, 0, 0.45, color=ROJO, arrow_length_ratio=0.3)
    ax.quiver(0.5, 0.3, 0.66, 0.36, 0.22, 0.36, color=ROJO, arrow_length_ratio=0.3)
    ax.text(0.08, 0, 1.38, "n", color=ROJO, fontsize=12, style="italic")
    ax.set_zlim(0, 1.5)
    ax.text(1.1, 0.4, 0, r"$C=\partial S$", color=VERDE, fontsize=10)
    ax.text(-0.9, -0.6, 0.75, "S (abierta)", fontsize=9)
    ax.set_title("Stokes: curva cerrada en el espacio\n↔ flujo del rotor por S (mano derecha)", fontsize=10)
    ax.set_axis_off()
    ax.view_init(22, -60)
    ax.set_box_aspect((1, 1, 0.9))

    # Gauss
    ax = fig.add_subplot(1, 3, 3, projection="3d")
    ph = np.linspace(0, np.pi, 30)
    th = np.linspace(0, 2 * np.pi, 60)
    PH, TH = np.meshgrid(ph, th)
    ax.plot_surface(np.sin(PH) * np.cos(TH), np.sin(PH) * np.sin(TH), np.cos(PH), color=AZUL, alpha=0.18, linewidth=0)
    for p_, t_ in ((0.4, 0.3), (1.3, -1.2), (1.5, 0.6), (2.5, -0.4), (1.0, 2.2)):
        n = np.array([np.sin(p_) * np.cos(t_), np.sin(p_) * np.sin(t_), np.cos(p_)])
        ax.quiver(*n, *(0.55 * n), color=ROJO, arrow_length_ratio=0.35)
    ax.text(0, 0, 0, r"$\Omega$", fontsize=14, ha="center")
    ax.text(0.5, 0.9, 1.25, "n saliente", color=ROJO, fontsize=10, style="italic")
    ax.set_title("Gauss: superficie cerrada\n↔ integral triple de la divergencia", fontsize=10)
    ax.set_axis_off()
    ax.view_init(18, -55)
    ax.set_box_aspect((1, 1, 1))

    fig.tight_layout()
    fig.savefig(OUT / "07-fig1-orientaciones.png", dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------- fig 2
def fig2():
    fig, ax = plt.subplots(figsize=(6.2, 4.6))
    xs = np.linspace(-0.4, 3.2, 300)
    ys = np.linspace(-0.4, 2.6, 300)
    X, Y = np.meshgrid(xs, ys)
    F = X**2 / 4 + Y**2
    cs = ax.contour(X, Y, F, levels=[0.5, 1.0, 1.5, 2.0, 2.5, 3.0], colors=GRIS, linewidths=0.9)
    ax.clabel(cs, fmt="f = %.1f", fontsize=7)
    x0, y0 = 2.0, 1.0  # f = 2
    ax.contour(X, Y, F, levels=[2.0], colors=AZUL, linewidths=2.2)
    g = np.array([x0 / 2, 2 * y0])
    g = g / np.linalg.norm(g)
    tg = np.array([-g[1], g[0]])
    ax.plot(*zip((x0 - 1.0 * tg[0], y0 - 1.0 * tg[1]), (x0 + 1.0 * tg[0], y0 + 1.0 * tg[1])), color=AZUL, ls="--", lw=1.2)
    flecha(ax, (x0, y0), (x0 + 0.95 * g[0], y0 + 0.95 * g[1]), color=ROJO, lw=2.2)
    a = np.deg2rad(18)
    ud = np.array([np.cos(a), np.sin(a)])
    flecha(ax, (x0, y0), (x0 + 0.85 * ud[0], y0 + 0.85 * ud[1]), color=VERDE, lw=2.0)
    ax.plot([x0], [y0], "ko", ms=5)
    ax.text(x0 - 0.12, y0 - 0.2, r"$X_0$", fontsize=11)
    ax.text(x0 + 0.95 * g[0] - 0.05, y0 + 0.95 * g[1] + 0.08, r"$\nabla f(X_0)$", color=ROJO, fontsize=11)
    ax.text(x0 + 0.9 * ud[0], y0 + 0.9 * ud[1] - 0.05, "ǔ", color=VERDE, fontsize=13)
    ax.text(x0 + 0.32, y0 + 0.24, r"$\theta$", fontsize=11)
    ax.text(0.05, 1.95, "- - -  recta tangente a la curva de nivel f = 2", color=AZUL, fontsize=8.5)
    ax.text(
        -0.3,
        -0.3,
        "f'(X₀, ǔ) = ∇f(X₀)·ǔ = ‖∇f(X₀)‖ cos θ"
        + "\nmáxima si ǔ ∥ ∇f · nula si ǔ ⊥ ∇f (ǔ tangente al nivel)",
        fontsize=9,
        va="bottom",
    )
    ax.set_aspect("equal")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("El gradiente es perpendicular a la curva de nivel", fontsize=10.5)
    fig.tight_layout()
    fig.savefig(OUT / "07-fig2-gradiente-nivel.png", dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------- fig 3
def fig3():
    fig, axs = plt.subplots(1, 3, figsize=(11.5, 3.9))

    # 2024-12-17 T2b
    ax = axs[0]
    th = np.linspace(np.pi / 2, 3 * np.pi / 4, 80)
    R = np.sqrt(2)
    px = np.concatenate(([0], R * np.cos(th), [0]))
    py = np.concatenate(([0], R * np.sin(th), [0]))
    ax.fill(px, py, color=AZUL, alpha=0.25)
    tt = np.linspace(0, np.pi, 200)
    ax.plot(R * np.cos(tt), R * np.sin(tt), color=GRIS, lw=1)
    xx = np.linspace(-1.5, 0.3, 10)
    ax.plot(xx, -xx, color=ROJO, lw=1.2)
    ax.plot([-1], [1], "ko", ms=4)
    ax.text(-1.62, 0.82, "(−1, 1)", fontsize=8.5)
    ax.text(-1.25, 1.52, "y = −x", color=ROJO, fontsize=9)
    ax.text(0.1, 1.42, r"$y=\sqrt{2-x^2}$", color=GRIS, fontsize=9)
    ax.text(-0.42, 0.75, r"$\pi/4$", fontsize=10)
    ax.axhline(0, color="k", lw=0.6)
    ax.axvline(0, color="k", lw=0.6)
    ax.set_title("2024-12-17 T2b\nsector: " + r"$\varphi\in[\pi/2,\,3\pi/4]$, $\rho\in[0,\sqrt{2}]$", fontsize=9.5)
    ax.set_aspect("equal")
    ax.set_xlim(-1.7, 1.2)
    ax.set_ylim(-0.3, 1.7)

    # 2025-02-11 T2
    ax = axs[1]
    tt = np.linspace(0, 2 * np.pi, 300)
    ax.plot(np.cos(tt), 1 + np.sin(tt), color=GRIS, lw=1)
    xr = np.linspace(0, 1, 200)
    lower = 1 - np.sqrt(1 - xr**2)
    ax.fill_between(xr, lower, xr, color=AZUL, alpha=0.25)
    xx = np.linspace(0, 1.5, 10)
    ax.plot(xx, xx, color=ROJO, lw=1.2)
    ax.plot([1], [1], "ko", ms=4)
    ax.text(1.05, 0.92, "(1, 1)", fontsize=8.5)
    ax.text(1.45, 1.55, "y = x\n(θ = π/4)", color=ROJO, fontsize=9)
    ax.text(-1.25, 2.08, r"$\rho=2\,\mathrm{sen}\,\theta$:  $x^2+(y-1)^2=1$", color=GRIS, fontsize=8.5)
    ax.axhline(0, color="k", lw=0.6)
    ax.axvline(0, color="k", lw=0.6)
    ax.set_title("2025-02-11 T2\n" + r"$1-\sqrt{1-x^2}\leq y\leq x$, $0\leq x\leq 1$", fontsize=9.5)
    ax.set_aspect("equal")
    ax.set_xlim(-1.3, 2.3)
    ax.set_ylim(-0.3, 2.4)

    # 2026-03-03 T2b
    ax = axs[2]
    th = np.linspace(np.pi / 4, 5 * np.pi / 4, 150)
    ax.fill(2 * np.cos(th), 2 * np.sin(th), color=AZUL, alpha=0.25)
    tt = np.linspace(0, 2 * np.pi, 300)
    ax.plot(2 * np.cos(tt), 2 * np.sin(tt), color=GRIS, lw=1)
    xx = np.linspace(-2.2, 2.2, 10)
    ax.plot(xx, xx, color=ROJO, lw=1.2)
    s2 = np.sqrt(2)
    ax.plot([s2, -s2], [s2, -s2], "ko", ms=4)
    ax.axvline(-s2, color=GRIS, ls=":", lw=1)
    ax.text(-s2 - 0.05, -2.45, r"$x=-\sqrt{2}$", fontsize=8.5, ha="center")
    ax.text(1.75, 2.15, "y = x", color=ROJO, fontsize=9)
    ax.text(-0.9, 0.6, "D", fontsize=13)
    ax.axhline(0, color="k", lw=0.6)
    ax.axvline(0, color="k", lw=0.6)
    ax.set_title("2026-03-03 T2b\n" + r"polares: $\varphi\in[\pi/4,\,5\pi/4]$, $\rho\in[0,2]$", fontsize=9.5)
    ax.set_aspect("equal")
    ax.set_xlim(-2.6, 2.6)
    ax.set_ylim(-2.7, 2.5)

    for ax in axs:
        ax.set_xlabel("x")
        ax.set_ylabel("y")
    fig.tight_layout()
    fig.savefig(OUT / "07-fig3-regiones-cambio-variables.png", dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------- fig 4
def fig4():
    fig, axs = plt.subplots(1, 3, figsize=(11.5, 3.9))

    # 2024-10-09 T2b
    ax = axs[0]
    r = np.linspace(0, 2, 100)
    ax.fill_between(r, r, 4, color=VERDE, alpha=0.25, label="V real: r ≤ z ≤ 4")
    ax.fill_between(r, 0, r, color=ROJO, alpha=0.2, label="lo que integra la propuesta: 0 ≤ z ≤ r")
    ax.plot(r, r, color="k", lw=1.5)
    ax.text(1.25, 1.0, "z = r (cono)", fontsize=8.5, rotation=38)
    ax.axhline(4, color=GRIS, lw=1)
    ax.axvline(2, color=GRIS, lw=1)
    ax.set_title("2024-10-09 T2b: falla el rango de z", fontsize=9.5)
    ax.legend(fontsize=7.5, loc="upper left")
    ax.set_xlim(0, 2.9)
    ax.set_ylim(0, 5.6)

    # 2025-12-16 T1a
    ax = axs[1]
    R = np.sqrt(12)
    r = np.linspace(0, R, 300)
    ax.plot(r, np.sqrt(12 - r**2), color=AZUL, lw=1.5, label=r"esfera $z=\sqrt{12-r^2}$")
    ax.plot(r, r**2, color="k", lw=1.5, label=r"paraboloide $z=r^2$")
    rr = np.linspace(0, np.sqrt(3), 100)
    ax.fill_between(rr, rr**2, np.sqrt(12 - rr**2), color=VERDE, alpha=0.25)
    rr2 = np.linspace(np.sqrt(3), R, 100)
    ax.fill_between(rr2, np.sqrt(12 - rr2**2), np.minimum(rr2**2, 6), color=ROJO, alpha=0.15)
    ax.plot([np.sqrt(3)], [3], "ko", ms=5)
    ax.text(np.sqrt(3) + 0.08, 3.15, r"$r=\sqrt{3}$, $z=3$", fontsize=8.5)
    ax.text(2.35, 1.0, "acá el «techo»\nqueda debajo\ndel «piso»", fontsize=7.5, color=ROJO)
    ax.set_title("2025-12-16 T1a: r llega hasta √3, no √12", fontsize=9.5)
    ax.legend(fontsize=7.5, loc="upper right")
    ax.set_xlim(0, 3.8)
    ax.set_ylim(0, 6)

    # 2026-07-14 T2b
    ax = axs[2]
    r = np.linspace(0, 3, 300)
    ax.plot(r, np.sqrt(9 - r**2), color=AZUL, lw=1.5, label=r"esfera $z=\sqrt{9-r^2}$")
    ax.plot(r, r, color="k", lw=1.5, label=r"cono $z=r$")
    ri = 3 / np.sqrt(2)
    rr = np.linspace(0, ri, 100)
    ax.fill_between(rr, rr, np.sqrt(9 - rr**2), color=VERDE, alpha=0.25)
    rr2 = np.linspace(ri, 3, 100)
    ax.fill_between(rr2, np.sqrt(9 - rr2**2), rr2, color=ROJO, alpha=0.15)
    ax.plot([ri], [ri], "ko", ms=5)
    ax.text(ri + 0.08, ri + 0.12, r"$r=3/\sqrt{2}$", fontsize=8.5)
    ax.set_title("2026-07-14 T2b: r llega hasta 3/√2, no 3", fontsize=9.5)
    ax.legend(fontsize=7.5, loc="upper right")
    ax.set_xlim(0, 3.6)
    ax.set_ylim(0, 3.6)

    for ax in axs:
        ax.set_xlabel("r")
        ax.set_ylabel("z")
    fig.suptitle("V/F «esta integral en cilíndricas calcula…»: mirar el perfil r–z (verde = el cuerpo)", fontsize=10)
    fig.tight_layout()
    fig.savefig(OUT / "07-fig4-vf-cilindricas.png", dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------- fig 5
def fig5():
    fig, axs = plt.subplots(1, 3, figsize=(11.5, 3.8))

    # 2026-05-19 T1b
    ax = axs[0]
    t = np.linspace(0, np.pi, 200)
    ax.fill(2 * np.cos(t), 2 * np.sin(t), color=AZUL, alpha=0.15)
    ax.plot(2 * np.cos(t), 2 * np.sin(t), color=AZUL, lw=2)
    ax.plot([-2, 2], [0, 0], color=ROJO, lw=2)
    for a in (0.6, 1.57, 2.5):
        flecha(ax, (2 * np.cos(a), 2 * np.sin(a)), (2 * np.cos(a + 0.08), 2 * np.sin(a + 0.08)))
    flecha(ax, (-0.2, 0), (0.25, 0), color=ROJO)
    ax.text(1.35, 1.75, "C (dato)", color=AZUL, fontsize=9)
    ax.text(-0.5, -0.38, "L: tapa que agrego", color=ROJO, fontsize=9)
    ax.text(0.75, 0.75, "D\nárea = 2π", ha="center", fontsize=10)
    ax.text(2.02, -0.33, "(2,0)", fontsize=8)
    ax.text(-2.5, -0.33, "(−2,0)", fontsize=8)
    ax.set_title("2026-05-19 T1b: cerrar con el segmento L\n" + r"$\int_C=\oint_{C\cup L}-\int_L$", fontsize=9.5)
    ax.set_aspect("equal")
    ax.set_xlim(-2.7, 2.7)
    ax.set_ylim(-0.7, 2.5)

    # 2026-03-03 T1b
    ax = axs[1]
    x = np.linspace(0, 4, 200)
    ax.fill_between(x, x**2 - 2 * x, 2 * x, color=AZUL, alpha=0.15)
    xx = np.linspace(-0.5, 4.4, 200)
    ax.plot(xx, xx**2 - 2 * xx, color="k", lw=1.5)
    ax.plot(xx, 2 * xx, color=ROJO, lw=1.5)
    flecha(ax, (2.0, 0.0), (2.4, 0.96 - 0.0 + 0.0))
    flecha(ax, (2.6, 5.2), (2.2, 4.4), color=ROJO)
    ax.plot([0, 4], [0, 8], "ko", ms=4)
    ax.text(4.05, 7.2, "(4, 8)", fontsize=8.5)
    ax.text(2.9, 1.0, r"$y=x^2-2x$", fontsize=9)
    ax.text(0.5, 5.0, "y = 2x", color=ROJO, fontsize=9)
    ax.text(1.7, 2.2, "D", fontsize=13)
    ax.set_title("2026-03-03 T1b: frontera antihoraria\n(por la parábola de ida, por la recta de vuelta)", fontsize=9.5)
    ax.set_xlim(-0.8, 5)
    ax.set_ylim(-1.6, 9.5)

    # 2024-12-03 T2b
    ax = axs[2]
    tri = np.array([(-1, 0), (2, 0), (0, 3)])
    ax.add_patch(Polygon(tri, closed=True, facecolor=AZUL, alpha=0.15, edgecolor=AZUL, lw=2))
    flecha(ax, (0.3, 0), (0.8, 0))
    flecha(ax, (1.1, 1.35), (0.8, 1.8))
    flecha(ax, (-0.45, 1.65), (-0.6, 1.2))
    for p, lab, dx, dy in (((-1, 0), "(−1,0)", -0.25, -0.3), ((2, 0), "(2,0)", -0.05, -0.3), ((0, 3), "(0,3)", 0.08, 0.02)):
        ax.plot(*p, "ko", ms=4)
        ax.text(p[0] + dx, p[1] + dy, lab, fontsize=8.5)
    ax.text(0.3, 0.9, "área = 9/2", ha="center", fontsize=10)
    ax.set_title("2024-12-03 T2b: triángulo, sentido positivo\n" + r"$Q'_x-P'_y=-3$ constante", fontsize=9.5)
    ax.set_aspect("equal")
    ax.set_xlim(-1.6, 2.6)
    ax.set_ylim(-0.6, 3.4)

    for ax in axs:
        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.axhline(0, color="k", lw=0.5)
        ax.axvline(0, color="k", lw=0.5)
    fig.tight_layout()
    fig.savefig(OUT / "07-fig5-green-incisos-b.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    fig4()
    fig5()
    print("ok: 5 figuras en", OUT)
