import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
from matplotlib.patches import Arc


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


def grid(ax, M, kmin, kmax, color, lw, zorder=2):
    d1, d2 = M[:, 0], M[:, 1]
    for k in range(kmin, kmax + 1):
        for p, d in ((k * d1, d2), (k * d2, d1)):
            q = p + 7 * d
            ax.plot([p[0], q[0]], [p[1], q[1]], color=color, lw=lw, zorder=zorder)


fig, _ = S.canvas(6.8, 3.3)
_.remove()
xl, yl = (-1.6, 3.4), (-1.6, 2.8)

# (a) 剪切：只有 x 轴方向不变
ax = base(fig, [0.06, 0.08, 0.40, 0.80], xl, yl, "(a) 剪切：只有 x 轴方向不变")
Sh = np.array([[1.0, 1.0], [0.0, 1.0]])
grid(ax, Sh, -3, 3, S.DEEP_XL, 0.9, zorder=2)
S.line(ax, (-1.5, 0), (3.3, 0), color=S.DEEP, lw=2.4, zorder=4)
S.arrow(ax, (0, 0), (1, 0), color=S.DEEP, lw=1.2, shrinkA=0, shrinkB=0, mutation=8, zorder=5)
S.arrow(ax, (0, 0), (1, 1), color=S.GOLD, lw=1.2, ls="--", shrinkA=0, shrinkB=0,
        mutation=8, zorder=5)
S.arrow(ax, (0, 0), (2, 1), color=S.GOLD, lw=1.5, shrinkA=0, shrinkB=0, mutation=9,
        zorder=5)
S.label(ax, 0.55, -0.28, r"$\mathbf{v}=(1,0)$", fs=7.8, color=S.DEEP, ha="center", va="top")
S.label(ax, 0.12, 1.22, r"$\mathbf{u}=(1,1)$", fs=7.8, color=S.GOLD, ha="left", va="bottom")
S.label(ax, 2.08, 0.72, r"$S\mathbf{u}=(2,1)$", fs=7.8, color=S.GOLD, ha="left", va="center")
S.label(ax, -1.5, -1.35, "x 轴上的向量保持不动", fs=7.8, color=S.DEEP, ha="left",
        va="center")

# (b) 旋转 90°：没有一个方向保持不动
ax2 = base(fig, [0.56, 0.08, 0.40, 0.80], xl, yl, "(b) 旋转 90°：没有方向不动")
R = np.array([[0.0, -1.0], [1.0, 0.0]])
grid(ax2, R, -3, 3, S.DEEP_XL, 0.9, zorder=2)
S.arrow(ax2, (0, 0), (1.2, 0), color=S.DEEP, lw=1.5, shrinkA=0, shrinkB=0, mutation=9)
S.arrow(ax2, (0, 0), (0, 1.2), color=S.TEAL, lw=1.5, shrinkA=0, shrinkB=0, mutation=9)
ax2.add_patch(Arc((0, 0), 1.6, 1.6, theta1=0, theta2=90, color=S.GRAY, lw=0.9, zorder=3))
S.label(ax2, 1.32, 0.0, r"$\mathbf{v}$", fs=8.2, color=S.DEEP, ha="left", va="center")
S.label(ax2, 0.0, 1.34, r"$R\mathbf{v}$", fs=8.0, color=S.TEAL, ha="center", va="bottom")
S.label(ax2, 0.78, 0.95, r"$90^\circ$", fs=7.8, color=S.GRAY, ha="left", va="bottom")
S.label(ax2, -1.5, -1.35, "每个非零向量都被转过 90°", fs=7.8, color=S.INK, ha="left",
        va="center")

S.save(fig, "geometry", "ch03", "fig03-3.png")
