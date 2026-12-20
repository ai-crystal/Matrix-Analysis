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
    ax.tick_params(labelsize=7.4, length=2.0, pad=1.0)
    ax.grid(True, color=S.LGRAY, lw=0.4, alpha=0.45)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_visible(False)
    ax.set_title(title, loc="left", fontsize=9.8, color=S.INK, pad=4)
    return ax


fig, _ = S.canvas(6.8, 3.6)
_.remove()

# (a) 单位正方形
ax = base(fig, [0.04, 0.08, 0.38, 0.82], (-0.5, 1.9), (-0.5, 1.9),
          "(a) 单位正方形")
sq = np.array([[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]], dtype=float)
ax.fill(sq[:, 0], sq[:, 1], color=S.DEEP_XL, alpha=0.7, zorder=2)
ax.plot(sq[:, 0], sq[:, 1], color=S.DEEP, lw=1.3, zorder=3)
for p, lab, dx, dy, ha, va in [((1, 0), "(1,0)", 0.05, -0.06, "left", "top"),
                               ((1, 1), "(1,1)", 0.06, 0.06, "left", "bottom"),
                               ((0, 1), "(0,1)", -0.06, 0.06, "right", "bottom")]:
    ax.scatter(*p, s=16, color=S.DEEP, zorder=5)
    S.label(ax, p[0] + dx, p[1] + dy, lab, fs=7.4, color=S.DEEP, ha=ha, va=va)
S.label(ax, 0.5, 0.47, "面积 1", fs=8.6, color=S.INK, ha="center", va="center")
S.label(ax, -0.4, 1.62, "det I = 1", fs=8.0, color=S.GRAY, ha="left", va="center")

# (b) A 作用后的平行四边形
ax2 = base(fig, [0.47, 0.08, 0.51, 0.82], (-0.5, 3.7), (-0.7, 2.8),
           "(b) 像：平行四边形")
A = np.array([[2.0, 1.0], [0.0, 2.0]])
sq2 = (A @ sq.T).T
ax2.fill(sq2[:, 0], sq2[:, 1], color=S.GOLD_L, alpha=0.7, zorder=2)
ax2.plot(sq2[:, 0], sq2[:, 1], color=S.GOLD, lw=1.4, zorder=3)
for p, lab, dx, dy, ha, va in [((2, 0), "(2,0)", 0.06, -0.08, "left", "top"),
                               ((3, 2), "(3,2)", 0.08, 0.08, "left", "bottom"),
                               ((1, 2), "(1,2)", -0.05, 0.10, "center", "bottom")]:
    ax2.scatter(*p, s=16, color=S.GOLD, zorder=5)
    S.label(ax2, p[0] + dx, p[1] + dy, lab, fs=7.4, color=S.GOLD, ha=ha, va=va)
# 底与高
ax2.plot([1, 1], [0, 2], color=S.GRAY, lw=0.9, ls="--", zorder=2)
ax2.plot([0.93, 1.07], [0, 0], color=S.GRAY, lw=0.9, zorder=1)
m1 = np.array([1.0, 0.0]) + 0.14 * np.array([1, 0])
ax2.plot([0.86, 1.0, 1.0], [0.14, 0.14, 0.0], color=S.GRAY, lw=0.8, zorder=2)
S.label(ax2, 1.62, -0.20, "底 2", fs=7.8, color=S.INK, ha="center", va="top")
S.label(ax2, 1.22, 1.0, "高 2", fs=7.8, color=S.INK, ha="left", va="center")
S.label(ax2, 1.62, 0.42, "面积 = 4", fs=8.4, color=S.INK, ha="center", va="center", zorder=8)
S.label(ax2, 0.12, 2.55, "A = [[2, 1], [0, 2]]，det A = 4",
        fs=8.0, color=S.GRAY, ha="left", va="center")

S.save(fig, "geometry", "ch06", "fig06-1.png")
