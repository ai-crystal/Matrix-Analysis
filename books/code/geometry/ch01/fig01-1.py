import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S


def style(ax, xlim, ylim):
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


fig, ax = S.canvas(6.8, 3.15)
ax.set_position([0.05, 0.09, 0.43, 0.86])

# (a) 加法：首尾相接与平行四边形
style(ax, (-1.2, 7.3), (-1.2, 5.2))
u = (3.0, 1.0)
v = (1.0, 2.0)
s = (4.0, 3.0)
S.line(ax, u, s, color=S.GRAY, lw=0.9, ls="--", zorder=2)
S.line(ax, v, s, color=S.GRAY, lw=0.9, ls="--", zorder=2)
S.arrow(ax, (0, 0), u, color=S.DEEP, lw=1.5, shrinkA=0, shrinkB=0, mutation=10)
S.arrow(ax, (0, 0), v, color=S.GOLD, lw=1.5, shrinkA=0, shrinkB=0, mutation=10)
S.arrow(ax, (0, 0), s, color=S.TEAL, lw=1.7, shrinkA=0, shrinkB=0, mutation=10)
S.label(ax, 1.95, 0.10, r"$\mathbf{u}$", fs=8.4, color=S.DEEP, ha="center", va="bottom")
S.label(ax, 0.45, 1.18, r"$\mathbf{v}$", fs=8.4, color=S.GOLD, ha="right", va="center")
S.label(ax, 4.22, 3.12, r"$\mathbf{u}+\mathbf{v}=(4,3)$", fs=8.2, color=S.TEAL, ha="left", va="center")
S.label(ax, -1.05, 4.75, "(a) 首尾相接", fs=8.2, color=S.INK, ha="left")

# (b) 数乘：2u, u/2, -u
ax2 = fig.add_axes([0.55, 0.09, 0.43, 0.86])
style(ax2, (-4.2, 7.4), (-2.4, 4.2))
S.arrow(ax2, (0, 0), (6, 2), color=S.DEEP_L, lw=1.5, shrinkA=0, shrinkB=0, mutation=10)
S.arrow(ax2, (0, 0), (3, 1), color=S.DEEP, lw=1.7, shrinkA=0, shrinkB=0, mutation=10)
S.arrow(ax2, (0, 0), (1.5, 0.5), color=S.GOLD, lw=1.5, shrinkA=0, shrinkB=0, mutation=10)
S.arrow(ax2, (0, 0), (-3, -1), color=S.RED, lw=1.5, shrinkA=0, shrinkB=0, mutation=10)
S.label(ax2, 6.15, 1.45, r"$2\mathbf{u}$", fs=8.4, color=S.DEEP_L, ha="left")
S.label(ax2, 2.35, 1.05, r"$\mathbf{u}$", fs=8.4, color=S.DEEP, ha="left", va="bottom")
S.label(ax2, 0.75, -0.35, r"$\frac{1}{2}\mathbf{u}$", fs=8.0, color=S.GOLD, ha="left", va="top")
S.label(ax2, -3.0, -1.35, r"$-\mathbf{u}$", fs=8.4, color=S.RED, ha="center", va="top")
S.label(ax2, -4.0, 3.75, "(b) 按倍数伸缩", fs=8.2, color=S.INK, ha="left")

S.save(fig, "geometry", "ch01", "fig01-1.png")
