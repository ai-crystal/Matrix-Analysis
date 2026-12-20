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


sq = np.array([[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]], float)

fig, _ = S.canvas(6.8, 2.9)
_.remove()

# (a) 投影到 x 轴
ax = base(fig, [0.06, 0.10, 0.40, 0.78], (-2.4, 4.8), (-1.7, 3.2), "(a) 投影到 x 轴")
for k in range(-2, 5):
    ax.scatter([k], [0], s=16, color=S.TEAL, zorder=5)
    ax.plot([k, k], [-1.7, 3.2], color=S.DEEP_XL, lw=0.7, zorder=2)
for k in range(1, 4):
    ax.plot([-2.4, 4.8], [k, k], color=S.DEEP_XL, lw=0.7, zorder=2)
ax.plot(sq[:, 0], sq[:, 1], color=S.GOLD, lw=1.0, ls="--", zorder=3)
ax.plot([0, 1], [0, 0], color=S.DEEP, lw=3.2, solid_capstyle="round", zorder=6)
S.label(ax, -2.3, 2.60, r"$(1,1)\mapsto(1,0)$", fs=7.8, color=S.DEEP, ha="left",
        va="center")
S.label(ax, 0.5, 1.32, "原正方形", fs=7.6, color=S.GOLD, ha="center", va="bottom")
S.label(ax, 1.55, -0.62, "像是线段 [0, 1]", fs=7.8, color=S.DEEP, ha="left",
        va="center")
S.arrow(ax, (1.3, -0.35), (0.9, -0.06), color=S.DEEP, lw=0.8, mutation=7)

# (b) 关于 x 轴反射
ax2 = base(fig, [0.56, 0.10, 0.40, 0.78], (-2.4, 4.4), (-2.2, 2.8), "(b) 关于 x 轴反射")
for k in range(-2, 5):
    ax2.plot([k, k], [-2.2, 2.8], color=S.DEEP_XL, lw=0.8, zorder=2)
for k in range(-2, 3):
    ax2.plot([-2.4, 4.4], [k, k], color=S.DEEP_XL, lw=0.8, zorder=2)
F = np.array([[1.0, 0.0], [0.0, -1.0]])
q = (F @ sq.T).T
ax2.plot(sq[:, 0], sq[:, 1], color=S.GOLD, lw=1.0, ls="--", zorder=3)
ax2.fill(q[:, 0], q[:, 1], color=S.DEEP_BG, alpha=0.9, zorder=2.5, lw=0)
ax2.plot(q[:, 0], q[:, 1], color=S.DEEP, lw=1.2, zorder=3)
S.arrow(ax2, (0, 0), (2, 1), color=S.GOLD, lw=1.2, ls="--", shrinkA=0, shrinkB=0,
        mutation=9, zorder=4)
S.arrow(ax2, (0, 0), (2, -1), color=S.DEEP, lw=1.3, shrinkA=0, shrinkB=0,
        mutation=9, zorder=4)
S.label(ax2, 0.5, 1.08, "原正方形", fs=7.6, color=S.GOLD, ha="center", va="bottom")
S.label(ax2, 0.5, -1.12, "像", fs=7.8, color=S.DEEP, ha="center", va="top")
S.label(ax2, -2.3, 2.45, r"$(2,1)\mapsto(2,-1)$", fs=7.8, color=S.DEEP, ha="left",
        va="center")

S.save(fig, "geometry", "ch02", "fig02-2.png")
