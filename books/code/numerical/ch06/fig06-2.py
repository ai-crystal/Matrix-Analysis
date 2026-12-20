import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import matplotlib.pyplot as plt
import numpy as np

# 图 6-2 豪斯霍尔德反射：x=(3,4) 关于直线（方向 (2,1)）反射到 (5,0)
x = np.array([3.0, 4.0])
e1 = np.array([1.0, 0.0])
Hx = np.array([5.0, 0.0])
v = x - Hx
H = np.eye(2) - 2 * np.outer(v, v) / (v @ v)
print("v=%s H=\n%s Hx=%s" % (v, np.round(H, 4), H @ x))

S.setup()
fig, ax = plt.subplots(figsize=(6.4, 4.3))
fig.subplots_adjust(left=0.02, right=0.98, top=0.98, bottom=0.02)
ax.set_aspect("equal")
ax.set_xlim(-0.75, 5.95)
ax.set_ylim(-0.75, 4.65)
ax.axis("off")
ax.grid(False)

S.line(ax, (-0.6, 0), (5.75, 0), color=S.LGRAY, lw=0.7)
S.line(ax, (0, -0.6), (0, 4.5), color=S.LGRAY, lw=0.7)

# 反射轴：方向 (2,1)
d = np.array([2.0, 1.0]) / np.sqrt(5.0)
ax.plot([-0.55 * d[0] * 1.15, 5.55], [-0.55 * d[1] * 1.15, 5.55 / 2], color=S.TEAL,
        lw=1.0, ls=(0, (6, 3)), zorder=1)

S.arrow(ax, (0, 0), tuple(x), color=S.DEEP, lw=1.6, mutation=11)
S.arrow(ax, (0, 0), tuple(Hx), color=S.DEEP, lw=1.6, mutation=11)
S.arrow(ax, tuple(Hx), tuple(x), color=S.GOLD, lw=1.4, ls="--", mutation=11)

# 反射点处的直角记号
p = (x + Hx) / 2
u = (x - Hx) / np.linalg.norm(x - Hx)   # 沿 v 方向
w = d                                    # 沿反射轴
s = 0.18
sq = np.array([p + s * u, p + s * u + s * w, p + s * w])
ax.plot(sq[:, 0], sq[:, 1], color=S.GRAY, lw=0.8, zorder=7)

S.label(ax, 2.30, 3.72, "$x=(3,4)$", fs=9.0, color=S.DEEP, ha="right")
S.label(ax, 4.15, 0.34, "$Hx=(5,0)$", fs=9.0, color=S.DEEP)
S.label(ax, 4.50, 1.62, "$v=x-Hx$", fs=9.0, color=S.GOLD, ha="left")
S.label(ax, 4.72, 3.02, "反射轴", fs=8.8, color=S.TEAL, ha="left")
S.label(ax, -0.28, -0.32, "O", fs=8.4, color=S.GRAY)
S.label(ax, 1.05, 0.32, "两段长度都是 5", fs=8.6, color=S.GRAY, ha="left")

S.save(fig, "numerical", "ch06", "fig06-2.png")
