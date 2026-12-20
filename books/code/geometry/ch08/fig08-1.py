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
    ax.tick_params(labelsize=7.0, length=2.0, pad=1.0)
    ax.grid(True, color=S.LGRAY, lw=0.4, alpha=0.45)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_visible(False)
    ax.set_title(title, loc="left", fontsize=8.8, color=S.INK, pad=3)
    return ax


fig, _ = S.canvas(6.8, 3.0)
_.remove()

# (a) 剪切
ax = base(fig, [0.03, 0.10, 0.30, 0.80], (-0.45, 2.55), (-0.45, 1.75),
          "(a) 剪切：只有一条特征方向")
sq = np.array([[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]], dtype=float)
ax.plot(sq[:, 0], sq[:, 1], color=S.LGRAY, lw=0.9, ls="--", zorder=2)
img = np.array([[0, 0], [1, 0], [2, 1], [1, 1], [0, 0]], dtype=float)
ax.fill(img[:, 0], img[:, 1], color=S.DEEP_XL, alpha=0.6, zorder=2)
ax.plot(img[:, 0], img[:, 1], color=S.DEEP_L, lw=1.0, zorder=3)
t = np.linspace(-0.4, 2.5, 10)
ax.plot(t, 0 * t, color=S.GOLD, lw=2.0, zorder=4)
S.arrow(ax, (0, 0), (1, 0), color=S.GOLD, lw=1.4, shrinkA=0, shrinkB=0, mutation=9,
        zorder=5)
S.arrow(ax, (0, 0), (1, 1), color=S.INK, lw=1.0, shrinkA=0, shrinkB=0, mutation=8,
        zorder=5)
S.arrow(ax, (1, 1), (2, 1), color=S.RED, lw=1.1, shrinkA=0, shrinkB=0, mutation=8,
        zorder=5)
ax.scatter([1, 2], [0, 1], s=14, color=S.INK, zorder=6)
S.label(ax, 0.48, 0.10, r"$\mathbf{e}_1$", fs=7.6, color=S.GOLD, ha="center",
        va="bottom")
S.label(ax, 0.86, 1.10, r"$(1,1)$", fs=7.4, color=S.INK, ha="right", va="bottom")
S.label(ax, 2.08, 0.96, r"$(2,1)$", fs=7.4, color=S.RED, ha="left", va="top")
S.label(ax, 1.50, 1.24, r"$S(1,1)=(2,1)$", fs=7.2, color=S.RED, ha="center",
        va="bottom")
S.label(ax, 0.30, -0.34, "x 轴：λ = 1", fs=7.6, color=S.GOLD, ha="center",
        va="center")

# (b) 缩放 diag(2, 0.5)
ax2 = base(fig, [0.355, 0.10, 0.30, 0.80], (-0.4, 2.5), (-0.4, 1.55),
           "(b) 缩放：两条坐标轴都是")
ax2.plot(sq[:, 0], sq[:, 1], color=S.LGRAY, lw=0.9, ls="--", zorder=2)
rect = np.array([[0, 0], [2, 0], [2, 0.5], [0, 0.5], [0, 0]], dtype=float)
ax2.fill(rect[:, 0], rect[:, 1], color=S.DEEP_XL, alpha=0.6, zorder=2)
ax2.plot(rect[:, 0], rect[:, 1], color=S.DEEP_L, lw=1.0, zorder=3)
S.arrow(ax2, (0, 0), (2, 0), color=S.GOLD, lw=1.6, shrinkA=0, shrinkB=0,
        mutation=10, zorder=5)
S.arrow(ax2, (0, 0), (0, 0.5), color=S.TEAL, lw=1.8, shrinkA=0, shrinkB=0,
        mutation=10, zorder=5)
S.label(ax2, 1.15, 0.11, r"$\lambda=2$", fs=7.6, color=S.GOLD, ha="center",
        va="bottom")
S.label(ax2, 0.12, 0.52, r"$\lambda=0.5$", fs=7.6, color=S.TEAL, ha="left",
        va="bottom")
S.label(ax2, 1.55, 0.95, "虚线：原正方形", fs=7.2, color=S.GRAY, ha="center",
        va="center")

# (c) 旋转 30°
ax3 = base(fig, [0.68, 0.10, 0.31, 0.80], (-1.35, 1.45), (-0.55, 1.45),
           "(c) 旋转 30°：没有实特征方向")
th = np.pi / 6
tt = np.linspace(0, 2 * np.pi, 200)
ax3.plot(np.cos(tt), np.sin(tt), color=S.LGRAY, lw=1.0, zorder=2)
c, s = np.cos(th), np.sin(th)
S.arrow(ax3, (0, 0), (1, 0), color=S.GRAY, lw=1.0, ls="--", shrinkA=0, shrinkB=0,
        mutation=8, zorder=3)
S.arrow(ax3, (0, 0), (0, 1), color=S.GRAY, lw=1.0, ls="--", shrinkA=0, shrinkB=0,
        mutation=8, zorder=3)
S.arrow(ax3, (0, 0), (c, s), color=S.DEEP, lw=1.6, shrinkA=0, shrinkB=0,
        mutation=10, zorder=5)
S.arrow(ax3, (0, 0), (-s, c), color=S.GOLD, lw=1.6, shrinkA=0, shrinkB=0,
        mutation=10, zorder=5)
arc = Arc((0, 0), 0.7, 0.7, theta1=0, theta2=30, color=S.RED, lw=1.0, zorder=4)
ax3.add_patch(arc)
S.label(ax3, 0.98, 0.52, r"$R_{30^\circ}\mathbf{e}_1$", fs=7.2, color=S.DEEP,
        ha="left", va="center")
S.label(ax3, -0.95, 0.62, r"$R_{30^\circ}\mathbf{e}_2$", fs=7.2, color=S.GOLD,
        ha="right", va="center")
S.label(ax3, 0.62, 0.05, r"$30^\circ$", fs=7.0, color=S.RED, ha="left", va="bottom")
S.label(ax3, -1.30, -0.42, "λ = cos 30° ± i·sin 30°", fs=7.8,
        color=S.INK, ha="left", va="center")

S.save(fig, "geometry", "ch08", "fig08-1.png")
