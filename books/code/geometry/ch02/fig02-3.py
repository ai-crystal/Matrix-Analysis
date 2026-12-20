import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np


def draw_panel(fig, rect, A_mid, A_end, xlim, ylim, title, note_xy, mat):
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

    sq = np.array([[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]], float)
    for k in range(-6, 7):
        for P in (np.array([k, -6.0]), np.array([k, 6.0])), (np.array([-6.0, k]), np.array([6.0, k])):
            q = A_mid @ np.vstack([P[0], P[1]]).T
            ax.plot(q[0], q[1], color=S.DEEP_XL, lw=0.8, ls=(0, (3, 2)), zorder=2)
            q = A_end @ np.vstack([P[0], P[1]]).T
            ax.plot(q[0], q[1], color=S.DEEP_XL, lw=1.0, zorder=2)
    qm = (A_mid @ sq.T).T
    ax.plot(qm[:, 0], qm[:, 1], color=S.GOLD, lw=1.0, ls="--", zorder=3)
    q = (A_end @ sq.T).T
    ax.fill(q[:, 0], q[:, 1], color=S.DEEP_BG, alpha=0.9, zorder=2.5, lw=0)
    ax.plot(q[:, 0], q[:, 1], color=S.DEEP, lw=1.0, zorder=3)
    for k in (0, 1):
        v = A_end @ np.array([1.0 if k == 0 else 0.0, 1.0 if k == 1 else 0.0])
        S.arrow(ax, (0, 0), tuple(v), color=S.TEAL, lw=1.3, shrinkA=0, shrinkB=0,
                mutation=8, zorder=4)
    p = A_end @ np.array([1.0, 1.0])
    ax.scatter([p[0]], [p[1]], s=26, color=S.RED, zorder=6)
    S.label(ax, note_xy[0], note_xy[1], r"$(1,1)\mapsto(%s)$" % note_xy[2], fs=7.8,
            color=S.RED, ha="right", va="bottom")
    S.label(ax, xlim[0] + 0.15, ylim[0] + 0.15, mat, fs=7.6, color=S.DEEP, ha="left",
            va="bottom")
    return ax


fig, _ = S.canvas(6.8, 3.2)
_.remove()

R = np.array([[0.0, -1.0], [1.0, 0.0]])
D = np.diag([2.0, 1.0])

# (a) 先沿 x 拉伸，再旋转 90°：RD = [[0,-1],[2,0]]，把 (1,1) 送到 (-1,2)
draw_panel(fig, [0.06, 0.10, 0.39, 0.78], D, R @ D, (-4.0, 2.3), (-1.5, 3.0),
           "(a) 先拉伸，再旋转", (-1.08, 2.08, "-1,2"),
           r"$RD$：列 $(0,2)$ 与 $(-1,0)$")
# (b) 先旋转 90°，再沿 x 拉伸：DR = [[0,-2],[1,0]]，把 (1,1) 送到 (-2,1)
draw_panel(fig, [0.56, 0.10, 0.39, 0.78], R, D @ R, (-4.0, 2.3), (-1.5, 3.0),
           "(b) 先旋转，再拉伸", (-2.08, 1.08, "-2,1"),
           r"$DR$：列 $(0,1)$ 与 $(-2,0)$")

S.save(fig, "geometry", "ch02", "fig02-3.png")
