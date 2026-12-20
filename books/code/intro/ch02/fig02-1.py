import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

# 图 2-1 二次型 q = 2x^2 + 2xy + 3y^2 的等高线与主轴（由公式计算）
A = np.array([[2.0, 1.0], [1.0, 3.0]])
w, v = np.linalg.eigh(A)                 # 特征值升序：w = [1.382, 3.618]
lam_s, lam_l = w[0], w[1]
v_s = v[:, 0]                            # 对应较小特征值的方向，半轴较长
v_l = v[:, 1]                            # 对应较大特征值的方向，半轴较短

fig, ax = S.canvas(5.4, 4.7)
ax.set_aspect("equal")

g = np.linspace(-1.55, 1.55, 601)
X, Y = np.meshgrid(g, g)
Q = 2 * X ** 2 + 2 * X * Y + 3 * Y ** 2

ax.contourf(X, Y, Q, levels=[0, 1, 2, 3], colors=[S.DEEP_XL, S.DEEP_BG, S.WHITE], alpha=0.75, zorder=1)
ax.contour(X, Y, Q, levels=[1, 2, 3], colors=[S.DEEP, S.DEEP_L, S.GRAY], linewidths=[1.3, 0.9, 0.8], zorder=3)

ax.axhline(0, color=S.GRAY, lw=0.7, zorder=2)
ax.axvline(0, color=S.GRAY, lw=0.7, zorder=2)
ax.grid(False)

# 半轴长 1/sqrt(lambda)，方向取单位特征向量
a_s = 1.0 / np.sqrt(lam_s)               # 0.851
a_l = 1.0 / np.sqrt(lam_l)               # 0.526
p_s = a_s * v_s
p_l = a_l * v_l

for vec, a in ((v_s, 1.18 * a_s), (v_l, 1.18 * a_l)):
    ax.plot([-a * vec[0], a * vec[0]], [-a * vec[1], a * vec[1]],
            color=S.GOLD, lw=0.8, ls="--", zorder=4)

ax.annotate("", xy=p_l, xytext=(0, 0),
            arrowprops=dict(arrowstyle="-|>", color=S.RED, lw=1.4, mutation_scale=12), zorder=6)
ax.annotate("", xy=p_s, xytext=(0, 0),
            arrowprops=dict(arrowstyle="-|>", color=S.TEAL, lw=1.4, mutation_scale=12), zorder=6)

ax.text(-1.30, 1.18, "长半轴 0.851\n" + r"$\lambda=1.382$", fontsize=8.8, color=S.TEAL,
        ha="left", va="center", zorder=7)
ax.text(1.30, 1.18, "短半轴 0.526\n" + r"$\lambda=3.618$", fontsize=8.8, color=S.RED,
        ha="right", va="center", zorder=7)

ax.set_xlim(-1.35, 1.35)
ax.set_ylim(-1.35, 1.35)
ax.set_xlabel("$x$")
ax.set_ylabel("$y$")
ax.set_xticks([-1, 0, 1])
ax.set_yticks([-1, 0, 1])

S.save(fig, "intro", "ch02", "fig02-1.png")
