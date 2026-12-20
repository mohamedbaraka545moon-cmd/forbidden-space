"""
FSP — Publication-quality figures for the Master Equation
Generates 6 figures as PNG (600 dpi) and PDF (vector) into ./figures/
Run: python fsp_figures.py
"""
import os
import math
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib import cm
from matplotlib.ticker import MultipleLocator
from scipy.special import gamma as gamma_fn

OUT = "figures"
os.makedirs(OUT, exist_ok=True)

# ---------- Academic style ----------
mpl.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "DejaVu Serif"],
    "mathtext.fontset": "stix",
    "axes.linewidth": 0.8,
    "axes.labelsize": 11,
    "axes.titlesize": 11,
    "xtick.labelsize": 9.5,
    "ytick.labelsize": 9.5,
    "legend.fontsize": 9,
    "xtick.direction": "in",
    "ytick.direction": "in",
    "xtick.top": True,
    "ytick.right": True,
    "xtick.major.width": 0.7,
    "ytick.major.width": 0.7,
    "xtick.minor.width": 0.5,
    "ytick.minor.width": 0.5,
    "xtick.major.size": 4,
    "ytick.major.size": 4,
    "xtick.minor.size": 2,
    "ytick.minor.size": 2,
    "axes.grid": True,
    "grid.linewidth": 0.4,
    "grid.alpha": 0.35,
    "grid.linestyle": "--",
    "figure.dpi": 120,
    "savefig.dpi": 600,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.05,
    "savefig.facecolor": "white",
})

# ---------- Mathematics ----------
def Phi(x):
    """Phi(x) = pi * (Gamma(x)+1) / x   (continuous form)"""
    x = np.asarray(x, dtype=float)
    out = np.empty_like(x)
    mask = x > 0
    out[mask] = np.pi * (gamma_fn(x[mask]) + 1.0) / x[mask]
    out[~mask] = np.nan
    return out

def y_m(x, m=2):
    """Master equation:  y_m(x) = - sin^{2m}(Phi(x)) / cosh(x)"""
    x = np.asarray(x, dtype=float)
    return -np.sin(Phi(x)) ** (2 * m) / np.cosh(x)

def is_prime(n):
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

PRIMES_SMALL = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]

def save(fig, name):
    fig.savefig(os.path.join(OUT, name + ".png"), dpi=600)
    fig.savefig(os.path.join(OUT, name + ".pdf"))
    plt.close(fig)
    print("✓", name)


# =====================================================================
# FIGURE 1 — Master equation: the flat plateau at primes (m = 2)
# =====================================================================
def fig_master_plateau():
    # continuous curve for 1 < x <= 15  (integer points highlighted)
    xs = np.linspace(1.5, 15.0, 4000)
    ys = y_m(xs, m=2)

    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    ax.axhline(0, color="black", lw=0.6)
    ax.plot(xs, ys, color="#1f4e79", lw=1.1, label=r"$y_2(x)=-\dfrac{\sin^{4}(\Phi(x))}{\cosh(x)}$")

    # integer evaluation points
    ints = np.arange(2, 16)
    yints = y_m(ints, m=2)
    ax.scatter(ints, yints, s=18, zorder=5, facecolor="white", edgecolor="black", lw=0.8,
               label=r"integer $n$")

    # highlight primes
    primes = [p for p in PRIMES_SMALL if p <= 15]
    for p in primes:
        ax.axvline(p, color="#B8860B", lw=0.4, alpha=0.35, zorder=0)
        ax.scatter(p, 0, s=42, zorder=6, color="#B8860B", edgecolor="black", lw=0.5)

    ax.set_xlabel(r"$x$")
    ax.set_ylabel(r"$y_2(x)$")
    ax.set_xlim(1.5, 15.2)
    ax.set_ylim(-0.025, 0.008)
    ax.set_title(r"Master equation $y_m(x)$ with $m=2$: zero set on $\mathbb{Z}_{\geq 2}$ is the primes",
                 pad=10)
    ax.xaxis.set_major_locator(MultipleLocator(2))
    ax.yaxis.set_major_locator(MultipleLocator(0.005))
    ax.legend(loc="lower right", frameon=True, fancybox=False, edgecolor="0.6", framealpha=0.95)
    save(fig, "fig1_master_plateau")


# =====================================================================
# FIGURE 2 — comparison m = 1 vs m = 2 at primes (tangency order)
# =====================================================================
def fig_tangency_order():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.6, 3.0), sharey=True)

    xs = np.linspace(1.5, 9.5, 2500)
    for ax, m, color, title in [
        (ax1, 1, "#a33", r"$m=1$: $y_1(p)=y_1'(p)=0$, $y_1''(p)\neq 0$"),
        (ax2, 2, "#1f4e79", r"$m=2$: $y_2^{(r)}(p)=0$ for $r=0,1,2$"),
    ]:
        ys = y_m(xs, m=m)
        ax.axhline(0, color="black", lw=0.6)
        ax.plot(xs, ys, color=color, lw=1.0)
        for p in [2, 3, 5, 7]:
            ax.scatter(p, 0, s=26, color="#B8860B", edgecolor="black", lw=0.5, zorder=5)
            ax.axvline(p, color="#B8860B", lw=0.4, alpha=0.3)
        ax.set_title(title, fontsize=9.5)
        ax.set_xlabel(r"$x$")
        ax.set_xlim(1.5, 9.5)
        ax.xaxis.set_major_locator(MultipleLocator(1))
    ax1.set_ylabel(r"$y_m(x)$")
    fig.suptitle("Tangency order at prime coordinates: $m=1$ vs $m=2$", y=1.02)
    save(fig, "fig2_tangency_order")


# =====================================================================
# FIGURE 3 — Forbidden Space surface  y + z = -sech(x), 0 < x < 6
# =====================================================================
def fig_forbidden_space_3d():
    from mpl_toolkits.mplot3d import Axes3D  # noqa

    fig = plt.figure(figsize=(6.2, 5.0))
    ax = fig.add_subplot(111, projection="3d")

    X = np.linspace(0.001, 6.0, 160)
    S = np.linspace(0, 1, 60)
    Xg, Sg = np.meshgrid(X, S)
    sech = 1.0 / np.cosh(Xg)
    Y = -sech * Sg
    Z = -sech * (1 - Sg)

    ax.plot_surface(Xg, Y, Z, cmap="Blues", alpha=0.35, linewidth=0, antialiased=True,
                    rstride=4, cstride=4, edgecolor="none")
    # boundary curves
    ax.plot(X, -1.0 / np.cosh(X), np.zeros_like(X), color="black", lw=0.8)
    ax.plot(X, np.zeros_like(X), -1.0 / np.cosh(X), color="black", lw=0.8)

    # trajectory on surface (y2, z2)
    xt = np.linspace(0.15, 6.0, 600)
    s4 = np.sin(Phi(xt)) ** 4
    yt = -s4 / np.cosh(xt)
    zt = -(1 - s4) / np.cosh(xt)
    ax.plot(xt, yt, zt, color="#B8860B", lw=1.8, label=r"trajectory $(y_2,z_2)$")

    # prime markers
    for p in [2, 3, 5]:
        sp = 1.0 / np.cosh(p)
        ax.scatter(p, 0, -sp, s=28, color="#B8860B", edgecolor="black", lw=0.5, zorder=6)

    ax.set_xlabel(r"$x$", labelpad=6)
    ax.set_ylabel(r"$y$", labelpad=6)
    ax.set_zlabel(r"$z$", labelpad=6)
    ax.set_title(r"Forbidden Space: $y+z=-\operatorname{sech}(x)$ with $y_2,z_2$ trajectory", pad=12)
    ax.view_init(elev=22, azim=-58)
    ax.set_box_aspect((2.0, 1.0, 1.0))
    ax.legend(loc="upper right", frameon=False, fontsize=8.5)
    save(fig, "fig3_forbidden_space")


# =====================================================================
# FIGURE 4 — Real zeros of y_m on R^+: (y,z) on Forbidden Space
# =====================================================================
def fig_real_zeros():
    # plot h_k(x) = Gamma(x)+1-kx for k=1,3,5,7 ; show at most two roots
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    xs = np.linspace(0.1, 6.0, 2000)
    g = gamma_fn(xs)

    for k, c in zip([1, 3, 5, 7], ["#1f4e79", "#2e8b57", "#B8860B", "#a33"]):
        ax.plot(xs, g + 1 - k * xs, lw=1.0, color=c, label=fr"$k={k}$")

    ax.axhline(0, color="black", lw=0.6)
    ax.set_xlabel(r"$x$")
    ax.set_ylabel(r"$\Gamma(x)+1-kx$")
    ax.set_title(r"Convexity of $h_k(x)=\Gamma(x)+1-kx$ on $(0,\infty)$: at most two real roots")
    ax.set_xlim(0.1, 6)
    ax.set_ylim(-60, 40)
    ax.legend(loc="lower left", frameon=True, fancybox=False, edgecolor="0.6")
    save(fig, "fig4_real_zeros")


# =====================================================================
# FIGURE 5 — Fibonacci sieve  f(x)  (integer zeros = Fibonacci)
# =====================================================================
def fig_fibonacci():
    xs = np.linspace(1.4, 14.4, 4000)
    t1 = np.sqrt(5 * xs * xs + 4)
    t2 = np.sqrt(5 * xs * xs - 4)
    ys = -(np.sin(np.pi * t1) ** 4) * (np.sin(np.pi * t2) ** 4) / np.cosh(xs)

    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    ax.axhline(0, color="black", lw=0.6)
    ax.plot(xs, ys, color="#1f4e79", lw=1.0,
            label=r"$f(x)=-\dfrac{\sin^4(\pi\sqrt{5x^2+4})\,\sin^4(\pi\sqrt{5x^2-4})}{\cosh(x)}$")

    fibs = [1, 2, 3, 5, 8, 13]
    for f in fibs:
        if 1.4 <= f <= 14.4:
            ax.axvline(f, color="#B8860B", lw=0.4, alpha=0.35)
            ax.scatter(f, 0, s=42, color="#B8860B", edgecolor="black", lw=0.5, zorder=6)

    ints = np.arange(2, 15)
    vals = []
    for n in ints:
        a = math.sqrt(5 * n * n + 4)
        b = math.sqrt(5 * n * n - 4)
        vals.append(-(math.sin(math.pi * a) ** 4) * (math.sin(math.pi * b) ** 4) / math.cosh(n))
    ax.scatter(ints, vals, s=18, zorder=5, facecolor="white", edgecolor="black", lw=0.8,
               label=r"integer $n$")

    ax.set_xlabel(r"$x$")
    ax.set_ylabel(r"$f(x)$")
    ax.set_title(r"Baraka Fibonacci sieve: integer zeros are exactly the Fibonacci numbers")
    ax.set_xlim(1.4, 14.4)
    ax.set_ylim(-0.002, 0.0006)
    ax.legend(loc="lower right", frameon=True, fancybox=False, edgecolor="0.6", fontsize=8.5)
    save(fig, "fig5_fibonacci_sieve")


# =====================================================================
# FIGURE 6 — Density of real zeros ~ Gamma(N)
# =====================================================================
def fig_density():
    # for N = 2..12 compute floor(Phi(N+1)/pi) - floor(Phi(N)/pi)
    Ns = np.arange(2, 12)
    counts = []
    for N in Ns:
        phi_N = math.pi * (math.factorial(N - 1) + 1) / N
        phi_N1 = math.pi * (math.factorial(N) + 1) / (N + 1)
        counts.append(int(math.floor(phi_N1 / math.pi) - math.floor(phi_N / math.pi)))
    counts = np.array(counts, dtype=float)

    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    ax.plot(Ns, counts, "o-", color="#1f4e79", lw=1.1, ms=5, label=r"exact count")
    ax.plot(Ns, np.array([math.factorial(int(n) - 1) for n in Ns]), "--",
            color="#B8860B", lw=1.0, label=r"$\Gamma(N)=(N-1)!$")
    ax.set_yscale("log")
    ax.set_xlabel(r"$N$")
    ax.set_ylabel(r"# real zeros of $y_2$ in $[N,N+1]$")
    ax.set_title(r"Density of real zeros of $y_m$: grows like $\Gamma(N)$")
    ax.legend(loc="upper left", frameon=True, fancybox=False, edgecolor="0.6")
    save(fig, "fig6_real_zero_density")


# =====================================================================
if __name__ == "__main__":
    fig_master_plateau()
    fig_tangency_order()
    fig_forbidden_space_3d()
    fig_real_zeros()
    fig_fibonacci()
    fig_density()
    print("\nAll figures written to ./figures/  (PNG 600 dpi + PDF vector)")
