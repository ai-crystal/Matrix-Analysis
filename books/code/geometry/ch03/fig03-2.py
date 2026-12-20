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
    ax.set_xticks(range(int(np.ceil(xlim[0])), int(xlim[1]) + 1))
    ax.set_yticks(range(int(np.ceil(ylim[0])), int(ylim[1]) + 1))
    ax.tick_params(labelsize=7.8, length=2.2, pad=1.2)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_visible(False)
    ax.set_title(title, loc="left", fontsize=10.5, color=S.INK, pad=4)
    return ax


def grid(ax, M, kmin, kmax, color, lw, ls="-", zorder=2):
    """画由 M 的两列作为邻边方向的整格网格。"""
    d1, d2 = M[:, 0], M[:, 1]
    for k in range(kmin, kmax + 1):
        p = k * d1
        q = p + 6 * d2
        ax.plot([p[0], q[0]], [p[1], q[1]], color=color, lw=lw, ls=ls, zorder=zorder)
        p = k * d2
        q = p + 6 * d1
        ax.plot([p[0], q[0]], [p[1], q[1]], color=color, lw=lw, ls=ls, zorder=zorder)


fig, _ = S.canvas(6.8, 3.4)
_.remove()
xl, yl = (-2.4, 3.6), (-2.2, 3.4)
A = np.array([[2.0, 1.0], [1.0, 2.0]])

# (a) 标准坐标里看这个变换
ax = base(fig, [0.06, 0.08, 0.40, 0.80], xl, yl, "(a) 标准坐标：网格被斜着拉长")
grid(ax, np.eye(2), -3, 3, S.LGRAY, 0.5, zorder=1.2)
grid(ax, A, -1, 2, S.DEEP_XL, 1.0, zorder=2)
S.arrow(ax, (0, 0), (2, 1), color=S.DEEP, lw=1.4, shrinkA=0, shrinkB=0, mutation=9)
S.arrow(ax, (0, 0), (1, 2), color=S.GOLD, lw=1.4, shrinkA=0, shrinkB=0, mutation=9)
t = np.linspace(-1.0, 1.4, 20)
ax.plot(t, t, color=S.TEAL, lw=1.3, ls="--", zorder=4)
ax.plot(t, -t, color=S.RED, lw=1.3, ls="--", zorder=4)
S.label(ax, 1.55, 1.95, r"$A\mathbf{e}_2=(1,2)$", fs=7.6, color=S.GOLD, ha="left",
        va="bottom")
S.label(ax, 2.15, 0.95, r"$A\mathbf{e}_1=(2,1)$", fs=7.6, color=S.DEEP, ha="left",
        va="bottom")
S.label(ax, 1.25, 1.42, r"$(1,1)$", fs=7.8, color=S.TEAL, ha="left", va="bottom")
S.label(ax, 1.02, -1.35, r"$(1,-1)$", fs=7.8, color=S.RED, ha="left", va="top")

# (b) 特征向量基里看同一个变换
ax2 = base(fig, [0.56, 0.08, 0.40, 0.80], xl, yl, "(b) 特征向量基：只是沿两轴缩放")
u1 = np.array([1.0, 1.0]) / np.sqrt(2)
u2 = np.array([1.0, -1.0]) / np.sqrt(2)
U = np.column_stack([u1, u2])
grid(ax2, U, -2, 3, S.LGRAY, 0.7, zorder=1.2)
grid(ax2, U @ np.diag([3.0, 1.0]), -1, 2, S.DEEP_XL, 1.0, zorder=2)
S.line(ax2, tuple(-2.2 * u1), tuple(3.0 * u1), color=S.TEAL, lw=1.1, ls="--", zorder=3)
S.line(ax2, tuple(-2.2 * u2), tuple(2.4 * u2), color=S.RED, lw=1.1, ls="--", zorder=3)
S.arrow(ax2, (0, 0), tuple(3 * u1), color=S.TEAL, lw=1.5, shrinkA=0, shrinkB=0, mutation=9)
S.arrow(ax2, (0, 0), tuple(u2), color=S.RED, lw=1.4, shrinkA=0, shrinkB=0, mutation=9)
S.label(ax2, 2.30, 2.30, r"$3$", fs=8.2, color=S.TEAL, ha="left", va="center")
S.label(ax2, 0.80, -0.52, r"$1$", fs=8.2, color=S.RED, ha="left", va="bottom")
S.label(ax2, -1.35, -1.25, "沿 (1,1) 的方向", fs=7.6, color=S.TEAL, ha="left", va="center")
S.label(ax2, -1.55, 1.55, "沿 (1,-1) 的方向", fs=7.6, color=S.RED, ha="left", va="center")

S.save(fig, "geometry", "ch03", "fig03-2.png")
