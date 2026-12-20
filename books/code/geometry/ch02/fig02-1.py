import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np


def draw_panel(fig, rect, A, xlim, ylim, title, labs):
    ax = fig.add_axes(rect)
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axhline(0, color=S.GRAY, lw=0.7, zorder=1)
    ax.axvline(0, color=S.GRAY, lw=0.7, zorder=1)
    ax.set_xticks(range(int(np.ceil(xlim[0])), int(xlim[1]) + 1))
    ax.set_yticks(range(int(np.ceil(ylim[0])), int(ylim[1]) + 1))
    ax.tick_params(labelsize=7.5, length=2.2, pad=1.2)
    ax.grid(True, color=S.LGRAY, lw=0.45, alpha=0.55)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_visible(False)
    ax.set_title(title, loc="left", fontsize=10.5, color=S.INK, pad=4)

    # 标准网格的像
    for k in range(-5, 6):
        for P in (np.array([k, -5.0]), np.array([k, 5.0])), (np.array([-5.0, k]), np.array([5.0, k])):
            q = A @ np.vstack([P[0], P[1]]).T
            ax.plot(q[0], q[1], color=S.DEEP_XL, lw=0.9, zorder=2)
    # 单位正方形的像
    sq = np.array([[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]], float)
    q = (A @ sq.T).T
    ax.fill(q[:, 0], q[:, 1], color=S.DEEP_BG, alpha=0.9, zorder=2.5, lw=0)
    ax.plot(q[:, 0], q[:, 1], color=S.DEEP, lw=0.9, zorder=3)
    # 基向量的像
    for k, col in ((0, S.DEEP), (1, S.GOLD)):
        v = A @ np.array([1.0 if k == 0 else 0.0, 1.0 if k == 1 else 0.0])
        S.arrow(ax, (0, 0), tuple(v), color=col, lw=1.4, shrinkA=0, shrinkB=0,
                mutation=8, zorder=4)
        dx, dy, ha, va = labs[k]
        ax.annotate(r"$\mathbf{a}_%d$" % (k + 1), xy=tuple(v), xytext=(dx, dy),
                    textcoords="offset points", fontsize=10.5, color=col,
                    ha=ha, va=va, zorder=6)
    return ax


fig, _ = S.canvas(6.8, 2.75)
_.remove()

th = np.deg2rad(30)
R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
Sh = np.array([[1.0, 1.0], [0.0, 1.0]])
Sc = np.diag([2.0, 0.5])

draw_panel(fig, [0.045, 0.10, 0.29, 0.76], R, (-2.0, 3.2), (-1.2, 3.4), "(a) 旋转 30°",
           {0: (5, -14, "left", "top"), 1: (-5, 2, "right", "bottom")})
draw_panel(fig, [0.365, 0.10, 0.29, 0.76], Sh, (-1.6, 4.2), (-1.2, 2.8), "(b) 剪切 k=1",
           {0: (2, -7, "center", "top"), 1: (2, 6, "left", "bottom")})
draw_panel(fig, [0.685, 0.10, 0.29, 0.76], Sc, (-1.6, 3.4), (-1.2, 2.4), "(c) 缩放 (2, 0.5)",
           {0: (5, 0, "left", "center"), 1: (-5, 0, "right", "center")})

S.save(fig, "geometry", "ch02", "fig02-1.png")
