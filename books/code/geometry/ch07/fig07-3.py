import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np


fig, ax = S.canvas(6.4, 3.9)
ax.set_xlim(-0.25, 1.55)
ax.set_ylim(-0.9, 1.4)
ax.set_aspect("equal")
ax.axhline(0, color=S.GRAY, lw=0.7, zorder=1)
ax.axvline(0, color=S.GRAY, lw=0.7, zorder=1)
ax.set_xticks([0, 0.5, 1.0, 1.5])
ax.set_yticks([-0.5, 0, 0.5, 1.0])
ax.tick_params(labelsize=7.4, length=2.2, pad=1.2)
ax.grid(True, color=S.LGRAY, lw=0.4, alpha=0.45)
ax.spines["left"].set_visible(False)
ax.spines["bottom"].set_visible(False)
ax.set_title("格拉姆-施密特正交化：减去投影，剩下垂直分量", loc="left", fontsize=9.8,
             color=S.INK, pad=5)

a1 = np.array([1.0, 1.0])
a2 = np.array([1.0, 0.0])
u = a1 / np.linalg.norm(a1)
proj = (a2 @ u) * u          # (1/2, 1/2)
r2 = a2 - proj               # (1/2, -1/2)
e2 = r2 / np.linalg.norm(r2)

# q1 直线与 q2 方向
t = np.linspace(-0.15, 1.25, 10)
ax.plot(t * u[0], t * u[1], color=S.DEEP_L, lw=1.2, zorder=2)
t = np.linspace(-0.1, 1.0, 10)
ax.plot(t * e2[0], t * e2[1], color=S.TEAL, lw=0.9, ls=":", zorder=2)

# 三个向量
S.arrow(ax, (0, 0), tuple(a1), color=S.DEEP, lw=1.5, shrinkA=0, shrinkB=0,
        mutation=10, zorder=5)
S.arrow(ax, (0, 0), tuple(a2), color=S.GOLD, lw=1.5, shrinkA=0, shrinkB=0,
        mutation=10, zorder=5)
S.arrow(ax, (0, 0), tuple(proj), color=S.DEEP_L, lw=1.2, ls="--", shrinkA=0,
        shrinkB=0, mutation=8, zorder=4)
S.arrow(ax, (0, 0), tuple(r2), color=S.TEAL, lw=1.6, shrinkA=0, shrinkB=0,
        mutation=10, zorder=6)
# 平移后的残差：从投影点到 a2
ax.plot([proj[0], a2[0]], [proj[1], a2[1]], color=S.TEAL, lw=1.0, ls="--",
        zorder=3)
s = 0.14
m1 = proj + s * u
m2 = proj + s * u + s * e2
m3 = proj + s * e2
ax.plot([m1[0], m2[0], m3[0]], [m1[1], m2[1], m3[1]], color=S.GRAY, lw=0.8,
        zorder=4)

ax.scatter([proj[0]], [proj[1]], s=18, color=S.DEEP_L, zorder=7)
ax.scatter([a2[0]], [a2[1]], s=18, color=S.GOLD, zorder=7)
S.label(ax, 1.04, 1.05, r"$\mathbf{a}_1=(1,1)$", fs=8.0, color=S.DEEP, ha="left",
        va="bottom")
S.label(ax, 1.04, 0.02, r"$\mathbf{a}_2=(1,0)$", fs=8.0, color=S.GOLD, ha="left",
        va="center")
S.label(ax, 0.40, 0.60, r"投影 $(\frac{1}{2},\frac{1}{2})$", fs=7.6, color=S.DEEP_L,
        ha="right", va="bottom")
S.label(ax, 0.56, -0.28, r"$\mathbf{r}_2=(\frac{1}{2},-\frac{1}{2})$", fs=7.8, color=S.TEAL,
        ha="left", va="top")
S.label(ax, 0.52, 1.24, r"$\mathbf{q}_1$ 方向", fs=7.6, color=S.DEEP_L, ha="center",
        va="bottom")
S.label(ax, 0.98, -0.62, r"$\mathbf{q}_2$ 方向", fs=7.6, color=S.TEAL, ha="left",
        va="center")
S.label(ax, -0.22, -0.82, r"减去投影后残差与 $\mathbf{q}_1$ 垂直，归一即得 $\mathbf{q}_2$",
        fs=7.6, color=S.INK, ha="left", va="center")

S.save(fig, "geometry", "ch07", "fig07-3.png")
