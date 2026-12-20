import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np


def style(ax, xlim, ylim, title):
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axhline(0, color=S.GRAY, lw=0.7, zorder=1)
    ax.axvline(0, color=S.GRAY, lw=0.7, zorder=1)
    ax.set_xticks(range(int(xlim[0]), int(xlim[1]) + 1))
    ax.set_yticks(range(int(ylim[0]), int(ylim[1]) + 1))
    ax.tick_params(labelsize=8, length=2.5, pad=1.5)
    ax.grid(True, color=S.LGRAY, lw=0.45, alpha=0.6)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_visible(False)
    ax.set_title(title, loc="left", fontsize=11, color=S.INK, pad=5)


fig, ax = S.canvas(6.8, 3.5)
ax.set_position([0.05, 0.08, 0.43, 0.80])

# (a) 过原点的直线：对加法封闭
style(ax, (-0.9, 4.1), (-0.6, 6.8), "(a) 过原点：仍在直线上")
t = np.linspace(-0.5, 2.0, 40)
ax.plot(t, 2 * t, color=S.DEEP_XL, lw=5.0, solid_capstyle="round", zorder=2)
S.arrow(ax, (0, 0), (1, 2), color=S.DEEP, lw=1.5, shrinkA=0, shrinkB=0, mutation=10)
S.arrow(ax, (1, 2), (3, 6), color=S.GOLD, lw=1.5, shrinkA=0, shrinkB=0, mutation=10)
S.label(ax, 0.42, 1.50, r"$\mathbf{u}$", fs=8.4, color=S.DEEP, ha="right", va="center")
S.label(ax, 1.42, 3.50, r"$\mathbf{v}$", fs=8.4, color=S.GOLD, ha="right", va="center")
S.label(ax, 3.15, 6.35, r"$\mathbf{u}+\mathbf{v}$", fs=8.4, color=S.TEAL, ha="left",
        va="center")
ax.scatter([3], [6], s=22, color=S.TEAL, zorder=5)
S.label(ax, -0.75, 6.15, r"$y=2x$", fs=8.2, color=S.DEEP, ha="left", va="center")

# (b) 不过原点：加法跑出直线
ax2 = fig.add_axes([0.55, 0.08, 0.43, 0.80])
style(ax2, (-0.9, 3.4), (-0.9, 5.0), "(b) 不过原点：跑出直线")
t = np.linspace(-0.8, 1.6, 40)
ax2.plot(t, 2 * t + 1, color=S.GOLD, lw=1.3, ls="--", zorder=2)
S.arrow(ax2, (0, 0), (0, 1), color=S.DEEP, lw=1.5, shrinkA=0, shrinkB=0, mutation=10)
S.arrow(ax2, (0, 0), (1, 3), color=S.GOLD, lw=1.5, shrinkA=0, shrinkB=0, mutation=10)
S.arrow(ax2, (0, 0), (1, 4), color=S.RED, lw=1.6, shrinkA=0, shrinkB=0, mutation=10)
ax2.scatter([1], [4], s=22, color=S.RED, zorder=5)
S.label(ax2, -0.08, 1.05, r"$\mathbf{u}$", fs=8.4, color=S.DEEP, ha="right", va="bottom")
S.label(ax2, 1.12, 2.65, r"$\mathbf{v}$", fs=8.4, color=S.GOLD, ha="left", va="center")
S.label(ax2, 0.86, 4.12, r"$\mathbf{u}+\mathbf{v}$", fs=8.4, color=S.RED, ha="right",
        va="bottom")
S.label(ax2, 0.32, 0.22, r"$y=2x+1$", fs=8.2, color=S.GOLD, ha="left", va="center")

S.save(fig, "geometry", "ch01", "fig01-3.png")
