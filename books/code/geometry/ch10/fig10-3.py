import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 10-3 秩 1 近似：A 把单位圆变成椭圆，只保留 sigma1 后椭圆被压成线段
S.setup()
A = np.array([[1.0, 1.0], [0.0, 1.0]])
U, sv, Vt = np.linalg.svd(A)
s1, s2 = sv
u1, u2 = U[:, 0], U[:, 1]
t = np.linspace(0, 2 * np.pi, 400)
circ = np.vstack([np.cos(t), np.sin(t)])

fig, ax = plt.subplots(figsize=(5.6, 5.3))
fig.subplots_adjust(left=0.02, right=0.98, top=0.98, bottom=0.10)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-2.0, 2.0)
ax.set_ylim(-2.55, 1.98)

# 坐标轴
ax.annotate("", xy=(1.95, 0), xytext=(-1.95, 0),
            arrowprops=dict(arrowstyle="-|>", color=S.LGRAY, lw=0.7, mutation_scale=8))
ax.annotate("", xy=(0, 1.92), xytext=(0, -1.12),
            arrowprops=dict(arrowstyle="-|>", color=S.LGRAY, lw=0.7, mutation_scale=8))
S.label(ax, 1.97, -0.10, r"$x_1$", fs=9.8, color=S.GRAY, ha="right", va="top")
S.label(ax, 0.10, 1.94, r"$x_2$", fs=9.8, color=S.GRAY, ha="left", va="top")

# 单位圆与 A 的像
ax.plot(circ[0], circ[1], color=S.GRAY, lw=0.9, ls=(0, (4, 3)), zorder=1)
ell = U @ np.vstack([s1 * np.cos(t), s2 * np.sin(t)])
ax.plot(ell[0], ell[1], color=S.DEEP, lw=1.9, zorder=3)

# 秩 1 像：线段 [-s1 u1, s1 u1]
seg = np.vstack([-s1 * u1, s1 * u1])
ax.plot(seg[:, 0], seg[:, 1], color=S.GOLD, lw=3.2, solid_capstyle="round", zorder=5, alpha=0.95)
for p in (s1 * u1, -s1 * u1):
    ax.plot([p[0]], [p[1]], "o", ms=4.5, color=S.GOLD, zorder=6)
S.label(ax, s1 * u1[0] + 0.11, s1 * u1[1] + 0.10, r"$u_1$", fs=9.8, color=S.GOLD, ha="left", va="bottom")

# 被压掉的次轴
p2 = s2 * u2
ax.plot([0, p2[0]], [0, p2[1]], color=S.TEAL, lw=1.5, ls=(0, (3, 2)), zorder=4)
ax.plot([p2[0]], [p2[1]], "o", ms=4.2, color=S.TEAL, zorder=6)
S.label(ax, p2[0] - 0.10, p2[1] + 0.10, r"$u_2$", fs=9.8, color=S.TEAL, ha="right", va="bottom")

# 图例
S.label(ax, -1.95, -1.36, "深蓝：$A$ 的单位圆像，半轴 $\\sigma_1$ 与 $\\sigma_2$",
        fs=8.6, color=S.DEEP, ha="left", va="top")
S.label(ax, -1.95, -1.64, "赭色：秩 1 近似的像，只剩 $\\pm\\sigma_1 u_1$ 之间的一段",
        fs=8.6, color=S.GOLD, ha="left", va="top")
S.label(ax, -1.95, -1.92, "青色虚线：被压掉的次轴方向 $u_2$，半长 $\\sigma_2 = 0.618$",
        fs=8.6, color=S.TEAL, ha="left", va="top")
S.label(ax, -1.95, -2.30, "误差 $\\|A-B\\|_2 = \\sigma_2 = 0.618$",
        fs=8.6, color=S.INK, ha="left", va="top")

S.save(fig, "geometry", "ch10", "fig10-3.png")
