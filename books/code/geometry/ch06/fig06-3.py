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
    ax.tick_params(labelsize=7.2, length=2.0, pad=1.0)
    ax.grid(True, color=S.LGRAY, lw=0.4, alpha=0.45)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_visible(False)
    ax.set_title(title, loc="left", fontsize=9.8, color=S.INK, pad=4)
    return ax


fig, _ = S.canvas(6.8, 3.9)
_.remove()

# (a) 单位正方形
ax = base(fig, [0.04, 0.08, 0.38, 0.82], (-0.5, 1.9), (-0.5, 1.9),
          "(a) 输入：单位正方形")
sq = np.array([[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]], dtype=float)
ax.fill(sq[:, 0], sq[:, 1], color=S.DEEP_XL, alpha=0.7, zorder=2)
ax.plot(sq[:, 0], sq[:, 1], color=S.DEEP, lw=1.3, zorder=3)
for p, lab, dx, dy, ha, va in [((1, 0), "(1,0)", 0.05, -0.06, "left", "top"),
                               ((1, 1), "(1,1)", 0.06, 0.06, "left", "bottom"),
                               ((0, 1), "(0,1)", -0.06, 0.06, "right", "bottom")]:
    ax.scatter(*p, s=16, color=S.DEEP, zorder=5)
    S.label(ax, p[0] + dx, p[1] + dy, lab, fs=7.4, color=S.DEEP, ha=ha, va=va)
S.label(ax, 0.5, 0.47, "面积 1", fs=8.6, color=S.INK, ha="center", va="center")

# (b) A=[[1,2],[2,4]] 的像：退化成线段
ax2 = base(fig, [0.46, 0.08, 0.52, 0.82], (-0.5, 3.5), (-0.8, 6.5),
           "(b) 像：压成线段，面积为 0")
A = np.array([[1.0, 2.0], [2.0, 4.0]])
seg = (A @ sq.T).T
t = np.linspace(-0.15, 1.55, 10)
ax2.plot(t, 2 * t, color=S.DEEP_L, lw=1.2, ls="--", zorder=2)
ax2.plot(seg[:, 0], seg[:, 1], color=S.GOLD, lw=3.0, solid_capstyle="round",
         zorder=4)
for p, lab, dx, dy, ha, va in [((1, 2), "(1,2)", -0.16, 0.25, "right", "bottom"),
                               ((2, 4), "(2,4)", -0.12, 0.28, "right", "bottom"),
                               ((3, 6), "(3,6)", 0.02, 0.12, "left", "bottom")]:
    ax2.scatter(*p, s=22, color=S.GOLD, zorder=6)
    S.label(ax2, p[0] + dx, p[1] + dy, lab, fs=7.4, color=S.GOLD, ha=ha, va=va)
S.label(ax2, 2.75, 1.35, "像全在直线 $y=2x$ 上", fs=7.8, color=S.INK, ha="center",
        va="center")
S.label(ax2, 2.75, 0.85, "面积 = 0，det A = 0", fs=7.8, color=S.INK, ha="center",
        va="center")
S.label(ax2, 0.15, 6.35, "A = [[1, 2], [2, 4]]\n两列成比例", fs=8.0, color=S.GRAY,
        ha="left", va="top")

S.save(fig, "geometry", "ch06", "fig06-3.png")
