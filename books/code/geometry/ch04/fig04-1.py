import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np


def base(fig, rect, xlim, ylim, title):
    ax = fig.add_axes(rect)
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axhline(0, color=S.GRAY, lw=0.7, zorder=1)
    ax.axvline(0, color=S.GRAY, lw=0.7, zorder=1)
    ax.set_xticks(range(int(np.ceil(xlim[0])), int(xlim[1]) + 1))
    ax.set_yticks(range(int(np.ceil(ylim[0])), int(ylim[1]) + 1))
    ax.tick_params(labelsize=7.8, length=2.2, pad=1.2)
    ax.grid(True, color=S.LGRAY, lw=0.45, alpha=0.5)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_visible(False)
    ax.set_title(title, loc="left", fontsize=10.5, color=S.INK, pad=4)
    return ax


fig, _ = S.canvas(6.8, 3.9)
_.remove()

# (a) 输入平面
xl, yl = (-4.2, 4.2), (-4.2, 4.2)
ax = base(fig, [0.05, 0.07, 0.40, 0.82], xl, yl, "(a) 输入空间：零空间是一条线")
n = np.array([3.0, -1.0])
t = np.linspace(-1.35, 1.35, 10)
ax.plot(t * n[0], t * n[1], color=S.TEAL, lw=2.0, zorder=3)
ax.scatter([1], [0], s=30, color=S.DEEP, zorder=6)
ax.scatter([0], [1], s=30, color=S.GOLD, zorder=6)
ax.scatter([3], [-1], s=26, color=S.TEAL, zorder=6)
ax.scatter([-3], [1], s=26, color=S.TEAL, zorder=6)
S.label(ax, 1.15, 0.10, r"$\mathbf{e}_1$", fs=8.2, color=S.DEEP, ha="left", va="bottom")
S.label(ax, 0.0, 1.2, r"$\mathbf{e}_2$", fs=8.2, color=S.GOLD, ha="center", va="bottom")
S.label(ax, 3.15, -1.15, r"$(3,-1)$", fs=7.8, color=S.TEAL, ha="left", va="top")
S.label(ax, -2.80, 1.30, r"$(-3,1)$", fs=7.8, color=S.TEAL, ha="left", va="bottom")
S.label(ax, -3.95, -3.65, "零空间上的点全被送到原点", fs=7.8, color=S.TEAL, ha="left",
        va="center")

# (b) 输出平面
ax2 = base(fig, [0.55, 0.07, 0.40, 0.82], (-3.4, 4.2), (-4.6, 7.4),
           "(b) 输出空间：像是一条直线")
c = np.array([1.0, 2.0])
t = np.linspace(-2.2, 3.5, 10)
ax2.plot(t * c[0], t * c[1], color=S.DEEP, lw=2.0, zorder=3)
for k in range(-2, 4):
    ax2.scatter([k * c[0]], [k * c[1]], s=20, color=S.DEEP_L, zorder=4)
ax2.scatter([1], [2], s=34, color=S.DEEP, zorder=6)
ax2.scatter([3], [6], s=34, color=S.GOLD, zorder=6)
S.label(ax2, 1.15, 1.55, r"$A\mathbf{e}_1=(1,2)$", fs=7.8, color=S.DEEP, ha="left",
        va="center")
S.label(ax2, 2.80, 5.80, r"$A\mathbf{e}_2=(3,6)$", fs=7.8, color=S.GOLD, ha="right",
        va="center")
S.label(ax2, -0.55, -3.65, r"像：直线 $y=2x$，维数 1", fs=7.8, color=S.DEEP, ha="left",
        va="center")

S.save(fig, "geometry", "ch04", "fig04-1.png")
