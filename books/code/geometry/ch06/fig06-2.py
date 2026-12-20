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


def draw_orient(ax, pts, color, fill):
    poly = np.array(pts + [pts[0]], dtype=float)
    ax.fill(poly[:, 0], poly[:, 1], color=fill, alpha=0.65, zorder=2)
    ax.plot(poly[:, 0], poly[:, 1], color=color, lw=1.2, zorder=3)
    for p in pts:
        ax.scatter(*p, s=14, color=color, zorder=6)
    for a, b in zip(pts, pts[1:] + [pts[0]]):
        S.arrow(ax, a, b, color=color, lw=1.1, mutation=8, shrinkA=1.5,
                shrinkB=1.5, zorder=5)


fig, _ = S.canvas(6.8, 3.5)
_.remove()

base_rect = np.array([[0, 0], [1, 0], [1, 1], [0, 1]], dtype=float)

# (a) 旋转 60°
ax = base(fig, [0.04, 0.08, 0.43, 0.82], (-1.35, 1.15), (-1.1, 1.55),
          "(a) 旋转 60°：det = +1")
th = np.pi / 3
R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
ax.plot(*np.vstack([base_rect, base_rect[0]]).T, color=S.LGRAY, lw=0.9, ls="--",
        zorder=1)
draw_orient(ax, [tuple(R @ p) for p in base_rect], S.DEEP, S.DEEP_XL)
p1 = tuple(R @ np.array([1, 0]))
S.label(ax, p1[0] + 0.10, p1[1] - 0.05, r"$R\mathbf{e}_1$", fs=7.6, color=S.DEEP,
        ha="left", va="top")
S.label(ax, -0.95, -0.95, "逆时针，定向不变", fs=7.8, color=S.INK, ha="left",
        va="center")

# (b) 关于 x 轴反射
ax2 = base(fig, [0.51, 0.08, 0.43, 0.82], (-1.0, 1.45), (-1.35, 1.25),
           "(b) 关于 x 轴反射：det = -1")
F = np.array([[1.0, 0.0], [0.0, -1.0]])
ax2.plot(*np.vstack([base_rect, base_rect[0]]).T, color=S.LGRAY, lw=0.9, ls="--",
         zorder=1)
draw_orient(ax2, [tuple(F @ p) for p in base_rect], S.GOLD, S.GOLD_L)
S.label(ax2, 1.05, -0.62, r"$F\mathbf{e}_1$", fs=7.6, color=S.GOLD, ha="left",
        va="top")
S.label(ax2, -0.95, -1.20, "顺时针，定向翻转", fs=7.8, color=S.INK, ha="left",
        va="center")

S.save(fig, "geometry", "ch06", "fig06-2.png")
