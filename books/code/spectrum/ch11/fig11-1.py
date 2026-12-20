import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import scipy.linalg as la

# 图 11-1 矩阵指数的流：螺旋收缩的相图
A = np.array([[-0.3, 2.0], [-2.0, -0.3]])
fig, ax = S.canvas(5.6, 4.8)
ax.set_aspect("equal")

g = np.linspace(-2.2, 2.2, 15)
X, Y = np.meshgrid(g, g)
U = A[0, 0] * X + A[0, 1] * Y
V = A[1, 0] * X + A[1, 1] * Y
spd = np.hypot(U, V)
ax.quiver(X, Y, U / (spd + 1e-9), V / (spd + 1e-9), color=S.LGRAY, scale=34,
          width=0.0032, zorder=1)

ts = np.linspace(0, 4.0, 400)
for r0, th0 in [(1.9, 0.3), (1.9, 2.4), (1.9, 4.4), (1.0, 1.2), (1.0, 3.4)]:
    x0 = np.array([r0 * np.cos(th0), r0 * np.sin(th0)])
    pts = np.array([la.expm(A * t) @ x0 for t in ts])
    ax.plot(pts[:, 0], pts[:, 1], color=S.DEEP, lw=1.3, zorder=3)
    ax.plot([x0[0]], [x0[1]], "o", color=S.GOLD, ms=4.6, zorder=5)

ax.plot([0], [0], "o", color=S.RED, ms=4.5, zorder=6)
ax.text(0.16, -0.22, r"$x_0=0$", color=S.RED, fontsize=10.5)

ax.set_xlim(-2.3, 2.3)
ax.set_ylim(-2.3, 2.3)
ax.set_xticks([-2, -1, 0, 1, 2])
ax.set_yticks([-2, -1, 0, 1, 2])
ax.set_xlabel("$x_1$")
ax.set_ylabel("$x_2$")
ax.text(-2.22, 1.98, r"特征值 $-0.3\pm 2i$", fontsize=10.5, color=S.INK)
ax.text(-2.22, -2.22, "灰箭头为向量场 $Ax$，蓝线为 $x(t)=e^{At}x_0$，圆点为 $x_0$",
        fontsize=9.6, color=S.GRAY)
S.save(fig, "spectrum", "ch11", "fig11-1.png")
