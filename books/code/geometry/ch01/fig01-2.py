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


fig, ax = S.canvas(6.8, 3.1)
ax.set_position([0.05, 0.09, 0.43, 0.80])

# (a) 不共线：张成整个平面
style(ax, (-4.2, 6.2), (-3.0, 4.2), "(a) 不共线：张成整个平面")
u = np.array([3.0, 1.0])
v = np.array([1.0, 2.0])
pts = []
for a in range(-3, 3):
    for b in range(-3, 4):
        p = a * u + b * v
        if -4.2 < p[0] < 6.2 and -3.0 < p[1] < 4.2:
            pts.append(p)
pts = np.array(pts)
ax.scatter(pts[:, 0], pts[:, 1], s=9, color=S.DEEP_L, alpha=0.75, zorder=3,
           linewidths=0)
S.arrow(ax, (0, 0), tuple(u), color=S.DEEP, lw=1.5, shrinkA=0, shrinkB=0, mutation=10)
S.arrow(ax, (0, 0), tuple(v), color=S.GOLD, lw=1.5, shrinkA=0, shrinkB=0, mutation=10)
S.label(ax, 3.25, 0.45, r"$\mathbf{u}=(3,1)$", fs=8.0, color=S.DEEP, ha="left",
        va="bottom")
S.label(ax, 1.28, 2.12, r"$\mathbf{v}=(1,2)$", fs=8.0, color=S.GOLD, ha="left",
        va="bottom")

# (b) 共线：张成一条直线
ax2 = fig.add_axes([0.55, 0.09, 0.43, 0.80])
style(ax2, (-3.4, 5.2), (-1.8, 4.8), "(b) 共线：只张成一条直线")
u2 = np.array([1.0, 2.0])
v2 = np.array([2.0, 4.0])
t = np.linspace(-1.1, 2.5, 50)
ax2.plot(t, 2 * t, color=S.DEEP_XL, lw=5.5, solid_capstyle="round", zorder=2)
ax2.scatter([k for k in range(-1, 3)], [2 * k for k in range(-1, 3)], s=14,
            color=S.DEEP_L, zorder=3)
S.arrow(ax2, (0, 0), tuple(u2), color=S.DEEP, lw=1.5, shrinkA=0, shrinkB=0, mutation=10)
S.arrow(ax2, (0, 0), tuple(v2), color=S.GOLD, lw=1.7, shrinkA=0, shrinkB=0, mutation=10)
S.label(ax2, 1.25, 1.85, r"$\mathbf{u}=(1,2)$", fs=8.0, color=S.DEEP, ha="left",
        va="top")
S.label(ax2, 2.25, 3.95, r"$\mathbf{v}=(2,4)$", fs=8.0, color=S.GOLD, ha="left",
        va="top")

S.save(fig, "geometry", "ch01", "fig01-2.png")
