import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np


fig, ax = S.canvas(6.4, 3.5)
ax.set_position([0.09, 0.11, 0.86, 0.80])
xl, yl = (-3.6, 7.6), (-2.8, 3.6)
ax.set_xlim(*xl)
ax.set_ylim(*yl)
ax.set_aspect("equal")
ax.axhline(0, color=S.GRAY, lw=0.7, zorder=1)
ax.axvline(0, color=S.GRAY, lw=0.7, zorder=1)
ax.set_xticks(range(-3, 8))
ax.set_yticks(range(-2, 4))
ax.tick_params(labelsize=8, length=2.5, pad=1.5)
ax.grid(True, color=S.LGRAY, lw=0.45, alpha=0.5)
ax.spines["left"].set_visible(False)
ax.spines["bottom"].set_visible(False)

# 零空间（过原点，方向 (-3,1)）
n = np.array([-3.0, 1.0])
t = np.linspace(-0.85, 1.05, 10)
ax.plot(t * n[0], t * n[1], color=S.TEAL, lw=1.3, ls="--", zorder=3)
# 解集：过 (3,0)，方向 (-3,1) 的平行线
p0 = np.array([3.0, 0.0])
t = np.linspace(-1.45, 2.15, 20)
ax.plot(p0[0] + t * n[0], p0[1] + t * n[1], color=S.DEEP, lw=2.0, zorder=4)
S.arrow(ax, (0, 0), (3, 0), color=S.GOLD, lw=1.4, ls="--", shrinkA=0, shrinkB=0,
        mutation=9, zorder=4)
ax.scatter([3], [0], s=40, color=S.DEEP, zorder=6)
ax.scatter([0], [1], s=22, color=S.DEEP, zorder=6)
ax.scatter([6], [-1], s=22, color=S.DEEP, zorder=6)
S.label(ax, 3.0, -0.25, r"$(3,0)$", fs=8.2, color=S.DEEP, ha="center", va="top")
S.label(ax, 0.12, 1.12, r"$(0,1)$", fs=8.0, color=S.DEEP, ha="left", va="bottom")
S.label(ax, 6.0, -1.22, r"$(6,-1)$", fs=8.0, color=S.DEEP, ha="center", va="top")
S.label(ax, 1.25, 0.10, "特解", fs=8.0, color=S.GOLD, ha="center", va="bottom")
S.label(ax, -3.45, -2.55, "虚线：零空间（过原点）", fs=8.0, color=S.TEAL, ha="left",
        va="center")
S.label(ax, 0.55, -1.95, r"实线：解集 $(3,0)+t(-3,1)$", fs=8.0, color=S.DEEP, ha="left",
        va="center")

S.save(fig, "geometry", "ch04", "fig04-3.png")
