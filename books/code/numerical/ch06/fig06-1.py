import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import matplotlib.pyplot as plt
import numpy as np

# 图 6-1 格拉姆-施密特：a2 减去在 q1 方向上的投影，剩下的 z 与 q1 垂直
a1 = np.array([3.0, 1.0])
a2 = np.array([1.0, 2.0])
q1 = a1 / np.linalg.norm(a1)
r12 = q1 @ a2
p = r12 * q1          # 投影向量 (1.5, 0.5)
z = a2 - p            # 垂直分量 (-0.5, 1.5)
q2 = z / np.linalg.norm(z)
print("q1=%s r12=%.4f p=%s z=%s r22=%.4f q2=%s" %
      (np.round(q1, 4), r12, p, z, np.linalg.norm(z), np.round(q2, 4)))

S.setup()
fig, ax = plt.subplots(figsize=(6.4, 3.7))
fig.subplots_adjust(left=0.02, right=0.98, top=0.98, bottom=0.02)
ax.set_aspect("equal")
ax.set_xlim(-1.45, 3.9)
ax.set_ylim(-0.55, 2.7)
ax.axis("off")
ax.grid(False)

# 坐标轴（细线，不带箭头）
S.line(ax, (-1.35, 0), (3.85, 0), color=S.LGRAY, lw=0.7)
S.line(ax, (0, -0.5), (0, 2.65), color=S.LGRAY, lw=0.7)

# 向量
S.arrow(ax, (0, 0), tuple(a1), color=S.DEEP, lw=1.5, mutation=11)
S.arrow(ax, (0, 0), tuple(a2), color=S.DEEP, lw=1.5, mutation=11)
S.arrow(ax, (0, 0), tuple(q1), color=S.TEAL, lw=1.2, mutation=9)
S.arrow(ax, (0, 0), tuple(q2), color=S.TEAL, lw=1.2, ls="--", mutation=9)
S.arrow(ax, tuple(p), tuple(a2), color=S.GOLD, lw=1.6, mutation=11)
ax.plot([p[0]], [p[1]], "o", ms=4.5, color=S.GOLD, zorder=8)

# 直角记号
u, w = q1, q2
s = 0.14
sq = np.array([p + s * u, p + s * u + s * w, p + s * w])
ax.plot(sq[:, 0], sq[:, 1], color=S.GRAY, lw=0.8, zorder=7)

# 文字
S.label(ax, 2.42, 0.56, "$a_1=(3,1)$", fs=8.8, color=S.DEEP)
S.label(ax, 1.12, 1.98, "$a_2=(1,2)$", fs=8.8, color=S.DEEP, ha="left")
S.label(ax, 0.52, 0.54, "$q_1$", fs=8.8, color=S.TEAL)
S.label(ax, -0.50, 0.74, "$q_2$", fs=8.8, color=S.TEAL, ha="right")
S.label(ax, 1.55, 0.22, "$r_{12}q_1$", fs=8.8, color=S.GOLD)
S.label(ax, -0.22, 1.30, "$z=a_2-r_{12}q_1$", fs=8.8, color=S.GOLD, ha="right")
S.label(ax, -0.22, -0.28, "O", fs=8.4, color=S.GRAY)

S.save(fig, "numerical", "ch06", "fig06-1.png")
