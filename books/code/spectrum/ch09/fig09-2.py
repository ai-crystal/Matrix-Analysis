import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

# 图 9-2 Gram-Schmidt：把第二个列向量减去在第一个方向上的投影
a1 = np.array([3.0, 1.0])
a2 = np.array([1.0, 3.0])
q1 = a1 / np.linalg.norm(a1)
proj = (a2 @ q1) * q1
res = a2 - proj

fig, ax = S.canvas(5.6, 4.4)
ax.set_aspect("equal")

S.arrow(ax, (0, 0), tuple(a1), color=S.DEEP, lw=1.3, mutation=11, shrinkA=0, shrinkB=0)
S.arrow(ax, (0, 0), tuple(a2), color=S.RED, lw=1.3, mutation=11, shrinkA=0, shrinkB=0)
S.arrow(ax, (0, 0), tuple(proj), color=S.TEAL, lw=1.2, mutation=10, shrinkA=0, shrinkB=0)
S.arrow(ax, tuple(a2), tuple(proj), color=S.GOLD, lw=1.2, mutation=10, shrinkA=0, shrinkB=0)

# 沿 a1 方向的虚线延长
tt = np.linspace(0, 1.55, 2)
ax.plot(tt * a1[0], tt * a1[1], color=S.GRAY, lw=0.9, ls="--", zorder=1)

# 直角标记
u = res / np.linalg.norm(res)
w = q1
m = proj + 0.22 * u
ax.plot([m[0], m[0] + 0.22 * w[0]], [m[1], m[1] + 0.22 * w[1]], color=S.GRAY, lw=0.8)
ax.plot([m[0] + 0.22 * w[0], m[0] + 0.22 * w[0] - 0.22 * u[0]],
        [m[1] + 0.22 * w[1], m[1] + 0.22 * w[1] - 0.22 * u[1]], color=S.GRAY, lw=0.8)

ax.text(a1[0] + 0.10, a1[1] - 0.34, r"$a_1$", color=S.DEEP, fontsize=13)
ax.text(a2[0] - 0.34, a2[1] + 0.12, r"$a_2$", color=S.RED, fontsize=13)
ax.text(proj[0] * 0.55 + 0.05, proj[1] * 0.55 - 0.32, r"$(q_1^{\top}a_2)\,q_1$",
        color=S.TEAL, fontsize=12)
ax.text(1.86, 2.28, r"$a_2-(q_1^{\top}a_2)q_1\;\parallel\;q_2$", color=S.GOLD, fontsize=12)
ax.text(-0.05, 3.62, r"$q_1=a_1/\|a_1\|$", color=S.DEEP, fontsize=12)

ax.set_xlim(-0.3, 3.9)
ax.set_ylim(-0.3, 3.9)
ax.set_xticks([0, 1, 2, 3])
ax.set_yticks([0, 1, 2, 3])
ax.grid(True, alpha=0.45)
S.save(fig, "spectrum", "ch09", "fig09-2.png")
