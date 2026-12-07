"""Figuras de la guía 02 (circulación desde cero, final de AM2).

Uso (desde la raíz del repo):
    venv/bin/python materias/analisis-matematico-2/final/apuntes/img/02-figuras.py

Genera 02-fig1 … 02-fig5 en esta misma carpeta. Tema claro, etiquetas en español.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent
AZUL, ROJO, VERDE, GRIS, NARANJA = "#1f5fa8", "#c0392b", "#2e8b57", "#555555", "#d98200"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "figure.facecolor": "white", "axes.facecolor": "white"})


def flecha(ax, p, q, color=AZUL, lw=1.8):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=color, lw=lw))


def flecha_curva(ax, xs, ys, frac=0.5, color=AZUL, lw=1.8):
    """Dibuja una punta de flecha sobre la curva (xs, ys) en la fracción indicada."""
    i = int(frac * (len(xs) - 2))
    flecha(ax, (xs[i], ys[i]), (xs[i + 1], ys[i + 1]), color=color, lw=lw)


def ejes(ax, xlim, ylim, titulo):
    ax.axhline(0, color="#999999", lw=0.8)
    ax.axvline(0, color="#999999", lw=0.8)
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title(titulo, fontsize=10)


# ---------------------------------------------------------------- figura 1
def fig1():
    """Orientación positiva y cierre de una curva abierta con un segmento."""
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 4.3))

    # (a) 2026-07-14 P3: arco de parábola de (4,0) a (0,0) + segmento
    ax = axs[0]
    x = np.linspace(4, 0, 200)
    y = 4 * x - x**2
    ax.fill_between(x, 0, y, color=AZUL, alpha=0.12)
    ax.plot(x, y, color=AZUL, lw=2)
    for f in (0.25, 0.7):
        flecha_curva(ax, x, y, f)
    ax.plot([0, 4], [0, 0], color=ROJO, lw=2)
    flecha(ax, (1.6, 0), (2.4, 0), color=ROJO)
    ax.text(2.0, 4.25, "C: y = 4x − x²  (dato: de (4,0) a (0,0))", color=AZUL, ha="center")
    ax.text(2.0, -0.55, "L: segmento que agrego, de (0,0) a (4,0)", color=ROJO, ha="center")
    ax.text(2.0, 1.6, "D", fontsize=14, ha="center")
    ax.plot([0, 4], [0, 0], "ko", ms=4)
    ejes(ax, (-0.8, 4.8), (-1.1, 4.9), "Curva abierta: C ∪ L es la frontera de D,\nrecorrida en sentido antihorario (D queda a la izquierda)")

    # (b) 2026-05-19 T1b / 2026-02-10 P3: semicircunferencia + segmento
    ax = axs[1]
    t = np.linspace(0, np.pi, 200)
    ax.fill_between(2 * np.cos(t), 0, 2 * np.sin(t), color=AZUL, alpha=0.12)
    ax.plot(2 * np.cos(t), 2 * np.sin(t), color=AZUL, lw=2)
    for f in (0.2, 0.75):
        flecha_curva(ax, 2 * np.cos(t), 2 * np.sin(t), f)
    ax.plot([-2, 2], [0, 0], color=ROJO, lw=2)
    flecha(ax, (-0.4, 0), (0.4, 0), color=ROJO)
    ax.text(0, 2.2, "C: x² + y² = 4, y ≥ 0  (de (2,0) a (−2,0))", color=AZUL, ha="center")
    ax.text(0, -0.42, "L: de (−2,0) a (2,0), con y = 0, dy = 0", color=ROJO, ha="center")
    ax.text(0, 0.9, "D", fontsize=14, ha="center")
    ax.plot([-2, 2], [0, 0], "ko", ms=4)
    ejes(ax, (-2.7, 2.7), (-0.8, 2.6), "∮ sobre C ∪ L = ∬ sobre D   ⇒   ∫ sobre C = ∬ − ∫ sobre L")

    fig.tight_layout()
    fig.savefig(OUT / "02-fig1-cerrar-curva.png", dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------- figura 2
def fig2():
    """Regiones de Green de los finales (curva cerrada, frontera de D)."""
    fig, axs = plt.subplots(2, 2, figsize=(10.5, 9))

    # (a) 2026-07-28 P2: cuarto de elipse
    ax = axs[0, 0]
    t = np.linspace(0, np.pi / 2, 200)
    ax.fill(np.r_[0, np.cos(t)], np.r_[0, 3 * np.sin(t)], color=AZUL, alpha=0.12)
    ax.plot(np.cos(t), 3 * np.sin(t), color=AZUL, lw=2)
    flecha_curva(ax, np.cos(t), 3 * np.sin(t), 0.5)
    ax.plot([0, 1], [0, 0], color=AZUL, lw=2)
    ax.plot([0, 0], [3, 0], color=AZUL, lw=2)
    flecha(ax, (0.4, 0), (0.6, 0))
    flecha(ax, (0, 1.7), (0, 1.3))
    ax.text(0.33, 1.1, "D", fontsize=14)
    ax.text(0.78, 2.35, "9x² + y² = 9", color=AZUL)
    ejes(ax, (-0.6, 2.4), (-0.5, 3.4), "2026-07-28 P2 — cuarto de elipse (a = 1, b = 3)\nárea = πab/4 = 3π/4")

    # (b) 2025-12-09 P3: semidisco corrido cortado por y = x − 1
    ax = axs[0, 1]
    t = np.linspace(np.pi / 4, 5 * np.pi / 4, 200)
    xs, ys = 1 + np.cos(t), np.sin(t)
    ax.fill(xs, ys, color=AZUL, alpha=0.12)
    tt = np.linspace(0, 2 * np.pi, 300)
    ax.plot(1 + np.cos(tt), np.sin(tt), color=GRIS, lw=0.8, ls="--")
    ax.plot(xs, ys, color=AZUL, lw=2)
    xr = np.linspace(-0.2, 2.2, 10)
    ax.plot(xr, xr - 1, color=GRIS, lw=0.8, ls="--")
    ax.plot([xs[-1], xs[0]], [ys[-1], ys[0]], color=AZUL, lw=2)
    flecha_curva(ax, xs[::-1], ys[::-1], 0.5, color=ROJO)
    flecha(ax, (1.25, 0.25), (0.95, -0.05), color=ROJO)
    ax.plot(1, 0, "ko", ms=4)
    ax.text(1.05, -0.2, "(1,0)")
    ax.text(0.55, 0.35, "D", fontsize=14)
    ax.text(1.75, 1.0, "y = x − 1", color=GRIS)
    ax.text(-0.45, 1.15, "piden sentido NEGATIVO (horario): rojo", color=ROJO)
    ejes(ax, (-0.6, 2.6), (-1.3, 1.5), "2025-12-09 P3 — (x−1)² + y² ≤ 1, y ≥ x − 1\nla recta pasa por el centro: medio disco")

    # (c) 2026-09-29 P4: triángulo bajo y = x hasta x = 3
    ax = axs[1, 0]
    ax.fill([0, 3, 3], [0, 0, 3], color=AZUL, alpha=0.12)
    ax.plot([0, 3, 3, 0], [0, 0, 3, 0], color=AZUL, lw=2)
    flecha(ax, (1.3, 0), (1.7, 0))
    flecha(ax, (3, 1.3), (3, 1.7))
    flecha(ax, (1.7, 1.7), (1.3, 1.3))
    ax.text(1.9, 0.7, "D", fontsize=14)
    ax.text(0.5, 1.6, "y = φ(x) = x\n(solución de la EDO)", color=AZUL)
    ax.text(3.08, 1.0, "x = 3", color=AZUL)
    ejes(ax, (-0.6, 4.2), (-0.6, 3.6), "2026-09-29 P4 — eje x, x = 3 y la solución de la EDO\nárea = 9/2")

    # (d) 2026-12-01 P4: elipse ortogonal a y² = C x⁴
    ax = axs[1, 1]
    t = np.linspace(0, 2 * np.pi, 400)
    a, b = np.sqrt(3), np.sqrt(1.5)
    ax.fill(a * np.cos(t), b * np.sin(t), color=AZUL, alpha=0.12)
    ax.plot(a * np.cos(t), b * np.sin(t), color=AZUL, lw=2)
    for f in (0.1, 0.6):
        flecha_curva(ax, a * np.cos(t), b * np.sin(t), f)
    xr = np.linspace(-1.5, 1.5, 200)
    for k in (0.3, 1.0, 3.0):
        ax.plot(xr, k * xr**2, color=NARANJA, lw=0.9)
        ax.plot(xr, -k * xr**2, color=NARANJA, lw=0.9)
    ax.plot(1, 1, "ko", ms=4)
    ax.text(1.05, 1.05, "(1,1)")
    ax.text(-0.25, 0.25, "D", fontsize=14)
    ax.text(-2.3, 1.75, "y² = Cx⁴  (y = ±kx²)", color=NARANJA)
    ax.text(0.2, -1.6, "x² + 2y² = 3", color=AZUL)
    ejes(ax, (-2.4, 2.4), (-2.0, 2.1), "2026-12-01 P4 — la curva ortogonal por (1,1) es una elipse\na = √3, b = √(3/2), área = πab = 3√2·π/2")

    fig.tight_layout()
    fig.savefig(OUT / "02-fig2-regiones-green.png", dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------- figura 3
def fig3():
    """Stokes: curva intersección, superficie plana elegida, normal y sentido."""
    fig = plt.figure(figsize=(11, 4.8))

    # (a) 2026-12-01 P2: paraboloide z = 9 − x² − y² cortado por z = 3
    ax = fig.add_subplot(1, 2, 1, projection="3d")
    rr, tt = np.meshgrid(np.linspace(0, 3, 30), np.linspace(0, 2 * np.pi, 60))
    ax.plot_surface(rr * np.cos(tt), rr * np.sin(tt), 9 - rr**2, color=GRIS, alpha=0.12, linewidth=0)
    R = np.sqrt(6)
    r2, t2 = np.meshgrid(np.linspace(0, R, 12), np.linspace(0, 2 * np.pi, 60))
    ax.plot_surface(r2 * np.cos(t2), r2 * np.sin(t2), 3 + 0 * r2, color=AZUL, alpha=0.35, linewidth=0)
    t = np.linspace(0, 2 * np.pi, 200)
    ax.plot(R * np.cos(t), R * np.sin(t), 3 + 0 * t, color=ROJO, lw=2.2)
    for t0 in (0.3, 2.4, 4.5):
        ax.quiver(R * np.cos(t0), R * np.sin(t0), 3, -np.sin(t0), np.cos(t0), 0, length=1.0, color=ROJO, arrow_length_ratio=0.5)
    ax.quiver(0, 0, 3, 0, 0, 1, length=2.6, color=VERDE, arrow_length_ratio=0.2, lw=2)
    ax.text(0.15, 0, 5.9, "n = (0,0,1)", color=VERDE)
    ax.text(-3.0, -3.0, 4.3, "C: x²+y² = 6, z = 3", color=ROJO)
    ax.text(-1.0, -0.6, 3.0, "S: disco z = 3", color=AZUL)
    ax.set_title("2026-12-01 P2 — la curva es una circunferencia horizontal:\nS = el disco que encierra, n hacia arriba, C antihoraria vista desde arriba", fontsize=9.5)
    ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("z")
    ax.view_init(elev=22, azim=-58)

    # (b) 2025-12-02 P2: cilindro x² + y² = y cortado por el plano x + y + z = 2
    ax = fig.add_subplot(1, 2, 2, projection="3d")
    t = np.linspace(0, 2 * np.pi, 200)
    cx, cy = 0.5 * np.cos(t), 0.5 + 0.5 * np.sin(t)
    zz = np.linspace(0, 2.3, 2)
    T, Z = np.meshgrid(t, zz)
    ax.plot_surface(0.5 * np.cos(T), 0.5 + 0.5 * np.sin(T), Z, color=GRIS, alpha=0.10, linewidth=0)
    r2, t2 = np.meshgrid(np.linspace(0, 0.5, 10), t)
    X, Y = r2 * np.cos(t2), 0.5 + r2 * np.sin(t2)
    ax.plot_surface(X, Y, 2 - X - Y, color=AZUL, alpha=0.4, linewidth=0)
    ax.plot(cx, cy, 2 - cx - cy, color=ROJO, lw=2.2)
    for t0 in (0.2, 2.2, 4.3):
        p = np.array([0.5 * np.cos(t0), 0.5 + 0.5 * np.sin(t0)])
        d = np.array([-0.5 * np.sin(t0), 0.5 * np.cos(t0)])
        ax.quiver(p[0], p[1], 2 - p.sum(), d[0], d[1], -d.sum(), length=0.5, color=ROJO, arrow_length_ratio=0.5)
    ax.quiver(0, 0.5, 1.5, 1, 1, 1, length=0.55, color=VERDE, arrow_length_ratio=0.25, lw=2)
    ax.text(0.55, 1.0, 2.15, "N = (1,1,1)", color=VERDE)
    ax.plot(cx, cy, 0 * t, color=GRIS, lw=1.2, ls="--")
    ax.text(0.15, 0.2, 0.0, "D: x² + (y−½)² ≤ ¼", color=GRIS)
    ax.text(-0.9, 0.2, 2.25, "S: trozo del plano", color=AZUL)
    ax.set_title("2025-07-15 P1 ≡ 2025-12-02 P2 — plano ∩ cilindro:\nS = trozo del plano, se integra sobre la proyección D (disco corrido)", fontsize=9.5)
    ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("z")
    ax.set_xlim(-0.8, 0.8); ax.set_ylim(-0.3, 1.3); ax.set_zlim(0, 2.4)
    ax.view_init(elev=20, azim=-52)

    fig.tight_layout()
    fig.savefig(OUT / "02-fig3-stokes.png", dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------- figura 4
def fig4():
    """Dos campos con el mismo dominio agujereado: uno conservativo y otro no."""
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 5))
    X, Y = np.meshgrid(np.linspace(-2, 2, 13), np.linspace(-2, 2, 13))
    R2 = X**2 + Y**2
    R2[R2 < 0.08] = np.nan
    t = np.linspace(0, 2 * np.pi, 200)

    ax = axs[0]
    U, V = 2 * X / R2, 2 * Y / R2
    n = np.hypot(U, V)
    ax.quiver(X, Y, U / n, V / n, color=GRIS, alpha=0.65, scale=28, width=0.004)
    for rad in (0.5, 1.0, 1.5):
        ax.plot(rad * np.cos(t), rad * np.sin(t), color=AZUL, lw=2.2 if rad == 1.0 else 1.0)
    for ang in np.linspace(0, 2 * np.pi, 9)[:-1]:
        ax.plot([0.15 * np.cos(ang), 2 * np.cos(ang)], [0.15 * np.sin(ang), 2 * np.sin(ang)], color=NARANJA, lw=0.9)
    ax.plot(1, 0, "ko", ms=5)
    ax.text(1.05, 0.1, "(1,0)")
    ax.plot(0, 0, "o", mfc="white", mec="k", ms=7)
    ejes(ax, (-2.1, 2.1), (-2.1, 2.1), "f = (2x, 2y)/(x²+y²) = ∇ ln(x²+y²)\nconservativo en R² − {(0,0)}: equipotenciales = circunferencias (azul)")

    ax = axs[1]
    U, V = -Y / R2, X / R2
    n = np.hypot(U, V)
    ax.quiver(X, Y, U / n, V / n, color=GRIS, alpha=0.65, scale=28, width=0.004)
    ax.axhspan(0, 2.1, color=VERDE, alpha=0.07)
    for ang in np.linspace(np.pi / 8, 7 * np.pi / 8, 7):
        ax.plot([0.1 * np.cos(ang), 2.6 * np.cos(ang)], [0.1 * np.sin(ang), 2.6 * np.sin(ang)], color=AZUL, lw=1.0)
    ax.plot([0, 2], [0, 2], color=AZUL, lw=2.4)
    ax.plot(np.cos(t), np.sin(t), color=ROJO, lw=1.6, ls="--")
    flecha(ax, (0.02, 1.0), (-0.18, 0.98), color=ROJO)
    ax.text(-2.0, -1.55, "∮ por la circunferencia = 2π ≠ 0:\nno es conservativo en R² − {(0,0)}", color=ROJO)
    ax.text(-1.95, 1.75, "A: y > 0 (sin agujero)", color=VERDE)
    ax.plot(1, 1, "ko", ms=5)
    ax.text(1.08, 0.85, "(1,1)")
    ax.plot(0, 0, "o", mfc="white", mec="k", ms=7)
    ejes(ax, (-2.1, 2.1), (-2.1, 2.1), "f = (−y, x)/(x²+y²): derivadas cruzadas iguales, pero…\nen A sí admite potencial (el ángulo): equipotenciales = semirrectas")

    fig.tight_layout()
    fig.savefig(OUT / "02-fig4-conservativo-agujero.png", dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------- figura 5
def fig5():
    """Parametrizaciones y sentido: la misma curva recorrida en los dos sentidos."""
    fig, axs = plt.subplots(1, 3, figsize=(11.5, 3.9))
    t = np.linspace(0, 2 * np.pi, 200)

    ax = axs[0]
    ax.plot(2 * np.cos(t), 2 * np.sin(t), color=AZUL, lw=2)
    for f in (0.1, 0.35, 0.6, 0.85):
        flecha_curva(ax, 2 * np.cos(t), 2 * np.sin(t), f)
    ax.plot(2, 0, "ko", ms=4)
    ax.text(2.08, 0.12, "t = 0")
    ax.text(-1.25, 0.1, "(R cos t, R sen t)\nt de 0 a 2π", color=AZUL)
    ejes(ax, (-2.8, 2.9), (-2.6, 2.6), "Circunferencia: antihoraria (C⁺)")

    ax = axs[1]
    a, b = 2.0, 1.0
    ax.plot(a * np.cos(t), 1 + b * np.sin(t), color=AZUL, lw=2)
    for f in (0.1, 0.6):
        flecha_curva(ax, a * np.cos(t), 1 + b * np.sin(t), f)
    ax.plot(0, 1, "k+", ms=8)
    ax.text(0.1, 1.08, "(0,1)")
    ax.text(-1.5, 0.45, "(2 cos t, 1 + sen t)", color=AZUL)
    ejes(ax, (-2.8, 2.9), (-1.2, 2.9), "x²/4 + y² = 2y  ⇔  x²/4 + (y−1)² = 1\n(completar cuadrados antes de parametrizar)")

    ax = axs[2]
    x = np.linspace(0, 2, 100)
    ax.plot(x, x**2, color=AZUL, lw=2)
    flecha_curva(ax, x[::-1], (x**2)[::-1], 0.45, color=ROJO)
    ax.plot([0, 2], [0, 4], "ko", ms=4)
    ax.text(2.08, 3.9, "A (t = 2)")
    ax.text(0.1, -0.35, "B (t = 0)")
    ax.text(-0.05, 2.6, "(t, t²), t de 2 a 0:\nlos límites van en el\norden del recorrido", color=ROJO)
    ejes(ax, (-0.6, 3.4), (-0.8, 4.6), "Gráfica y = g(x) recorrida «al revés»")
    ax.set_aspect("auto")

    fig.tight_layout()
    fig.savefig(OUT / "02-fig5-parametrizar.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    fig1(); fig2(); fig3(); fig4(); fig5()
    print("ok:", sorted(p.name for p in OUT.glob("02-fig*.png")))
