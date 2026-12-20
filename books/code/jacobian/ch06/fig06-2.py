# -*- coding: utf-8 -*-
"""图 6-2　二次函数的等高线与海森矩阵的特征方向（由公式计算）。

f(x,y) = 0.5 x^T H x，H = [[2.5, 1.5], [1.5, 2.5]]，特征值 4（沿 (1,1)）与 1（沿 (1,-1)）。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import figstyle as S

fig, ax = S.canvas(6.2, 3.4)
ax.set_aspect("equal")

H = np.array([[2.5, 1.5], [1.5, 2.5]])
xs = np.linspace(-1.9, 2.4, 600)
ys = np.linspace(-2.1, 1.8, 600)
X, Y = np.meshgrid(xs, ys)
F = 0.5 * (H[0, 0] * X ** 2 + 2.0 * H[0, 1] * X * Y + H[1, 1] * Y ** 2)
cs = ax.contour(X, Y, F, levels=[0.5, 1.0, 2.0], colors=[S.LGRAY], linewidths=0.8, zorder=1)

w, V = np.linalg.eigh(H)
assert abs(w[0] - 1.0) < 1e-9 and abs(w[1] - 4.0) < 1e-9
q1 = V[:, 0]                      # 特征值 1，长轴
q2 = V[:, 1]                      # 特征值 4，短轴
if q1[0] < 0:
    q1 = -q1

# 长轴（特征值 1）：半长轴 sqrt(2c/1)，取 c = 2 处为 2
L1 = np.sqrt(2.0 * 2.0 / w[0])
ax.annotate("", xy=L1 * q1, xytext=-L1 * q1,
            arrowprops=dict(arrowstyle="<|-|>", color=S.TEAL, lw=1.4, mutation_scale=11,
                            shrinkA=0, shrinkB=0), zorder=4)
L2 = np.sqrt(2.0 * 2.0 / w[1])
ax.annotate("", xy=L2 * q2, xytext=-L2 * q2,
            arrowprops=dict(arrowstyle="<|-|>", color=S.GOLD, lw=1.4, mutation_scale=11,
                            shrinkA=0, shrinkB=0), zorder=4)
ax.plot([0], [0], "o", color=S.INK, ms=3.4, zorder=6)

S.label(ax, 1.44, -1.62, r"$\lambda_1=1$（长轴，曲率小）", fs=7.9, color=S.TEAL, ha="left", va="center")
S.label(ax, -1.50, -1.74, r"等高线 $f=0.5,\ 1,\ 2$", fs=8.0, color=S.GRAY, ha="left", va="center")
S.label(ax, 0.86, 0.96, r"$\lambda_2=4$（短轴，曲率大）", fs=8.0, color=S.GOLD, ha="left", va="bottom")

ax.set_xlim(-1.60, 2.86)
ax.set_ylim(-1.95, 1.55)
ax.set_xlabel("$x$")
ax.set_ylabel("$y$", labelpad=2, rotation=0)
ax.set_xticks([-1, 0, 1, 2])
S.save(fig, "jacobian", "ch06", "fig06-2.png")
