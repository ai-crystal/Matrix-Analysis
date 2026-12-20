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
    ax.grid(True, color=S.LGRAY, lw=0.45, alpha=0.55)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_visible(False)
    ax.set_title(title, loc="left", fontsize=10.5, color=S.INK, pad=4)
    return ax


fig, _ = S.canvas(6.8, 3.4)
_.remove()

# (a) 标准基下的坐标
ax = base(fig, [0.06, 0.08, 0.40, 0.80], (-2.2, 4.4), (-2.2, 3.4), "(a) 标准基：w 的坐标是 (3, 1)")
w = np.array([3.0, 1.0])
S.arrow(ax, (0, 0), (1, 0), color=S.GOLD, lw=1.3, shrinkA=0, shrinkB=0, mutation=8)
S.arrow(ax, (0, 0), (0, 1), color=S.GOLD, lw=1.3, shrinkA=0, shrinkB=0, mutation=8)
S.label(ax, 0.55, -0.38, r"$\mathbf{e}_1$", fs=8.2, color=S.GOLD, ha="center", va="top")
S.label(ax, -0.34, 0.5, r"$\mathbf{e}_2$", fs=8.2, color=S.GOLD, ha="right", va="center")
S.line(ax, (3, 0), (3, 1), color=S.DEEP_L, lw=0.9, ls="--", zorder=2)
S.line(ax, (0, 1), (3, 1), color=S.DEEP_L, lw=0.9, ls="--", zorder=2)
S.arrow(ax, (0, 0), tuple(w), color=S.DEEP, lw=1.6, shrinkA=0, shrinkB=0, mutation=10)
S.label(ax, 1.35, 0.78, r"$\mathbf{w}$", fs=8.6, color=S.DEEP, ha="center")
S.label(ax, 3.0, -0.35, r"$3$", fs=8.0, color=S.DEEP, ha="center", va="top")
S.label(ax, 0.25, 1.12, r"$1$", fs=8.0, color=S.DEEP, ha="left", va="bottom")
S.label(ax, 3.15, 0.55, r"$(3,1)$", fs=8.0, color=S.DEEP, ha="left", va="center")

# (b) 斜基 b1=(1,1), b2=(1,-1) 下的坐标
ax2 = base(fig, [0.56, 0.08, 0.40, 0.80], (-2.2, 4.4), (-2.2, 3.4),
           "(b) 斜基：同一支 w 的坐标是 (2, 1)")
ax2.grid(False)
b1 = np.array([1.0, 1.0])
b2 = np.array([1.0, -1.0])
for a in range(-4, 6):
    p = a * b1
    q = p + 8 * b2
    ax2.plot([p[0], q[0]], [p[1], q[1]], color=S.DEEP_XL, lw=0.8, zorder=1.5)
for b in range(-6, 7):
    p = b * b2
    q = p + 8 * b1
    ax2.plot([p[0], q[0]], [p[1], q[1]], color=S.DEEP_XL, lw=0.8, zorder=1.5)
S.arrow(ax2, (0, 0), tuple(b1), color=S.GOLD, lw=1.3, shrinkA=0, shrinkB=0, mutation=8)
S.arrow(ax2, (0, 0), tuple(b2), color=S.TEAL, lw=1.3, shrinkA=0, shrinkB=0, mutation=8)
S.label(ax2, 0.38, 0.95, r"$\mathbf{b}_1$", fs=8.2, color=S.GOLD, ha="right", va="bottom")
S.label(ax2, -0.18, -0.80, r"$\mathbf{b}_2$", fs=8.2, color=S.TEAL, ha="right", va="center")
S.line(ax2, tuple(2 * b1), tuple(w), color=S.DEEP_L, lw=0.9, ls="--", zorder=2)
S.line(ax2, tuple(1 * b2), tuple(w), color=S.DEEP_L, lw=0.9, ls="--", zorder=2)
S.arrow(ax2, (0, 0), tuple(w), color=S.DEEP, lw=1.6, shrinkA=0, shrinkB=0, mutation=10)
ax2.scatter([2], [2], s=20, color=S.GOLD, zorder=5)
ax2.scatter([1], [-1], s=20, color=S.TEAL, zorder=5)
S.label(ax2, 1.55, 0.72, r"$\mathbf{w}$", fs=8.6, color=S.DEEP, ha="center")
S.label(ax2, 2.15, 2.05, r"$2\mathbf{b}_1$", fs=8.0, color=S.GOLD, ha="left", va="center")
S.label(ax2, 1.15, -1.15, r"$1\mathbf{b}_2$", fs=8.0, color=S.TEAL, ha="left", va="top")

S.save(fig, "geometry", "ch03", "fig03-1.png")
