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
    ax.grid(True, color=S.LGRAY, lw=0.45, alpha=0.5)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_visible(False)
    ax.set_title(title, loc="left", fontsize=10.5, color=S.INK, pad=4)
    return ax


def right_angle(ax, u, v, s=0.42):
    u = u / np.linalg.norm(u)
    v = v / np.linalg.norm(v)
    p1, p3 = s * u, s * v
    p2 = p1 + p3
    ax.plot([p1[0], p2[0], p3[0]], [p1[1], p2[1], p3[1]], color=S.GRAY, lw=0.8, zorder=3)


fig, _ = S.canvas(6.8, 3.6)
_.remove()

# (a) 输入空间
xl, yl = (-4.2, 4.2), (-4.2, 4.4)
ax = base(fig, [0.05, 0.07, 0.40, 0.82], xl, yl, "(a) 输入空间：行空间与零空间")
r = np.array([1.0, 3.0])
n = np.array([-3.0, 1.0])
t1 = np.linspace(-0.88, 1.4, 10)
t2 = np.linspace(-2.5, 1.3, 10)
ax.plot(t1 * r[0], t1 * r[1], color=S.GOLD, lw=2.0, alpha=0.9, zorder=3)
ax.plot(t2 * n[0], t2 * n[1], color=S.TEAL, lw=2.0, alpha=0.9, zorder=3)
S.arrow(ax, (0, 0), tuple(r), color=S.GOLD, lw=1.4, shrinkA=0, shrinkB=0, mutation=9,
        zorder=4)
S.arrow(ax, (0, 0), tuple(n), color=S.TEAL, lw=1.4, shrinkA=0, shrinkB=0, mutation=9,
        zorder=4)
right_angle(ax, r, n, 0.45)
S.label(ax, 1.42, 3.45, r"$(1,3)$", fs=7.8, color=S.GOLD, ha="left", va="center")
S.label(ax, -3.15, 1.45, r"$(-3,1)$", fs=7.8, color=S.TEAL, ha="left", va="bottom")
S.label(ax, 1.55, -3.45, "行空间：维数 1", fs=8.0, color=S.GOLD, ha="left", va="center")
S.label(ax, -4.0, -3.45, "零空间：维数 1", fs=8.0, color=S.TEAL, ha="left", va="center")

# (b) 输出空间
ax2 = base(fig, [0.55, 0.07, 0.40, 0.82], xl, yl, "(b) 输出空间：列空间与左零空间")
c = np.array([1.0, 2.0])
m = np.array([-2.0, 1.0])
t1 = np.linspace(-1.3, 1.9, 10)
t2 = np.linspace(-2.2, 1.2, 10)
ax2.plot(t1 * c[0], t1 * c[1], color=S.DEEP, lw=2.0, zorder=3)
ax2.plot(t2 * m[0], t2 * m[1], color=S.PLUM, lw=2.0, zorder=3)
S.arrow(ax2, (0, 0), tuple(c), color=S.DEEP, lw=1.4, shrinkA=0, shrinkB=0, mutation=9,
        zorder=4)
S.arrow(ax2, (0, 0), tuple(m), color=S.PLUM, lw=1.4, shrinkA=0, shrinkB=0, mutation=9,
        zorder=4)
right_angle(ax2, c, m, 0.45)
S.label(ax2, 1.42, 2.40, r"$(1,2)$", fs=7.8, color=S.DEEP, ha="left", va="center")
S.label(ax2, -2.15, 1.45, r"$(-2,1)$", fs=7.8, color=S.PLUM, ha="left", va="bottom")
S.label(ax2, 0.35, -3.45, "列空间：维数 1", fs=8.0, color=S.DEEP, ha="left", va="center")
S.label(ax2, -4.0, -3.45, "左零空间：维数 1", fs=8.0, color=S.PLUM, ha="left", va="center")

S.save(fig, "geometry", "ch04", "fig04-2.png")
