import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 7-2 幂迭代：方向趋于 (1,1)，放大倍数趋于 3
A = np.array([[2.0, 1.0], [1.0, 2.0]])
x = np.array([1.0, 0.0])
xs, rs = [], []
for k in range(9):
    xs.append(x.copy())
    rs.append(float(x @ (A @ x) / (x @ x)))
    x = A @ x
xs = np.array(xs)

S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.9, 3.1))
fig.subplots_adjust(left=0.065, right=0.98, top=0.93, bottom=0.16, wspace=0.26)

# (a) 归一化迭代向量在单位圆上的位置
ax = axes[0]
ax.set_aspect("equal")
ax.set_xlim(-0.15, 1.22)
ax.set_ylim(-0.15, 1.22)
ax.set_xticks([0, 0.5, 1.0])
ax.set_yticks([0, 0.5, 1.0])
ax.set_title("迭代向量的方向", fontsize=8.6 * 1.28, color=S.DEEP, pad=6)
th = np.linspace(0, np.pi / 2, 200)
ax.plot(np.cos(th), np.sin(th), ls="--", color=S.GRAY, lw=1.0, zorder=2)
ax.axhline(0, color=S.GRAY, lw=0.6)
ax.axvline(0, color=S.GRAY, lw=0.6)
d = np.array([1.0, 1.0]) / np.sqrt(2)
ax.plot([0, 1.1 * d[0]], [0, 1.1 * d[1]], color=S.GOLD, lw=1.0, ls="-", zorder=3)
ax.text(0.80, 1.04, r"主特征方向 $(1,1)$", fontsize=7.8 * 1.28, color=S.GOLD, ha="left")
u = xs / np.linalg.norm(xs, axis=1, keepdims=True)
ax.plot(u[:, 0], u[:, 1], "o", ms=5.2, color=S.DEEP, zorder=5)
ax.plot(u[0, 0], u[0, 1], "o", ms=5.2, color=S.GOLD, zorder=6)
ax.text(u[0, 0] + 0.03, u[0, 1] - 0.075, "$k=0$", fontsize=7.6 * 1.28, color=S.DEEP, ha="left")
ax.text(0.99, 0.50, "$k=1$", fontsize=7.6 * 1.28, color=S.DEEP, ha="left")
ax.set_xlabel("$x_1$ 方向")
ax.set_ylabel("$x_2$ 方向")

# (b) 每步的放大倍数
ax = axes[1]
ks = np.arange(len(rs))
ax.plot(ks, rs, "-o", color=S.DEEP, lw=1.3, ms=4.6, mfc="white", mew=1.0, zorder=3)
ax.axhline(3.0, color=S.GOLD, lw=1.0, ls="--", zorder=2)
ax.text(4.6, 3.06, r"$\lambda_1=3$", fontsize=8.4 * 1.28, color=S.GOLD, ha="left")
ax.annotate("%.4f" % rs[1], xy=(1, rs[1]), xytext=(1.35, 2.45),
            fontsize=7.4 * 1.28, color=S.DEEP,
            arrowprops=dict(arrowstyle="-", color=S.DEEP, lw=0.7, shrinkA=1, shrinkB=3))
ax.annotate("%.4f" % rs[2], xy=(2, rs[2]), xytext=(2.5, 2.72),
            fontsize=7.4 * 1.28, color=S.DEEP,
            arrowprops=dict(arrowstyle="-", color=S.DEEP, lw=0.7, shrinkA=1, shrinkB=3))
ax.set_xlim(-0.3, 8.3)
ax.set_ylim(1.9, 3.2)
ax.set_xticks(range(0, 9))
ax.set_xlabel("迭代步数 $k$")
ax.set_ylabel("放大倍数估计")
ax.set_title("每步的放大倍数", fontsize=8.6 * 1.28, color=S.DEEP, pad=6)

S.save(fig, "intro", "ch07", "fig07-2.png")
