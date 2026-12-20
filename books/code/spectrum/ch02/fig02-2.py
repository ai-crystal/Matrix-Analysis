import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 2-2 秩 1 矩阵 u v^T 把平面压到一条直线
S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.8, 3.15))

u = np.array([1.0, 0.5])          # 列向量 u
cs = [-1.0, 0.0, 1.0]

# 左：输入平面上的等值线 v^T x = c
ax = axes[0]
ax.set_aspect("equal")
ax.set_xlim(-2.35, 2.35)
ax.set_ylim(-2.35, 2.35)
ax.set_xticks([-2, 0, 2])
ax.set_yticks([-2, 0, 2])
ax.tick_params(labelsize=7.2, length=2.2, pad=1.5)
ax.set_title(r"输入平面：$v^{\mathsf{T}}x=c$ 的三条等值线", fontsize=8.2, pad=4.5)
xs = np.linspace(-2.4, 2.4, 50)
for c in cs:
    ys = 2.0 * (c - xs)
    if c == 0:
        ax.plot(xs, ys, color=S.RED, lw=1.1, ls=(0, (5, 3)), zorder=4)
    else:
        ax.plot(xs, ys, color=S.GOLD, lw=1.0, zorder=3)
ax.text(-1.45, 0.62, "c = -1", fontsize=7.2, color=S.GOLD, ha="right")
ax.text(1.06, 0.34, "c = 1", fontsize=7.2, color=S.GOLD, ha="left")
ax.text(0.34, -0.62, "c = 0", fontsize=7.2, color=S.RED, ha="left")
ax.text(-2.22, -1.72, "虚线是零空间", fontsize=7.0, color=S.RED, ha="left")
ax.text(-2.22, -2.12, r"$v^{\mathsf{T}}x=0$", fontsize=7.4, color=S.RED, ha="left")

# 右：输出平面，每条等值线整体映成一个点 c u
ax = axes[1]
ax.set_aspect("equal")
ax.set_xlim(-2.35, 2.35)
ax.set_ylim(-2.35, 2.35)
ax.set_xticks([-2, 0, 2])
ax.set_yticks([-2, 0, 2])
ax.tick_params(labelsize=7.2, length=2.2, pad=1.5)
ax.set_title(r"输出平面：每条线映成一点 $c\mathbf{u}$", fontsize=8.2, pad=4.5)
t = np.linspace(-2.45, 2.45, 40)
ax.plot(t * u[0], t * u[1], color=S.DEEP, lw=1.1, zorder=2)
for c in cs:
    p = c * u
    ax.plot([p[0]], [p[1]], marker="o", ms=4.4, color=S.RED if c == 0 else S.DEEP, zorder=5)
    if c < 0:
        ax.text(p[0] - 0.16, p[1] + 0.26, "c = %d" % c, fontsize=7.0, color=S.GRAY, ha="right")
    elif c > 0:
        ax.text(p[0] + 0.16, p[1] + 0.40, "c = %d" % c, fontsize=7.0, color=S.GRAY, ha="left")
    else:
        ax.text(p[0] + 0.16, p[1] - 0.40, "c = 0", fontsize=7.0, color=S.RED, ha="left")

fig.tight_layout(pad=0.4, w_pad=1.2)
S.save(fig, "spectrum", "ch02", "fig02-2.png")
