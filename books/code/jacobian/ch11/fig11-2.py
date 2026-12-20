# -*- coding: utf-8 -*-
"""图 11-2　协方差传播：单位圆经 J 作用变成椭圆（由公式计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import figstyle as S

fig, ax = S.canvas(5.0, 3.2)
ax.set_aspect("equal")

J = np.array([[2.0, 1.0], [0.0, 0.5]])
t = np.linspace(0.0, 2.0 * np.pi, 400)
U = np.stack([np.cos(t), np.sin(t)])
Y = J @ U

ax.plot(U[0], U[1], ls="--", color=S.GRAY, lw=1.1, label="输入单位圆", zorder=2)
ax.plot(Y[0], Y[1], color=S.DEEP, lw=1.7, label="输出椭圆", zorder=3)

w, v = np.linalg.eigh(J @ J.T)
for i, lab in [(1, "长半轴 2.25"), (0, "短半轴 0.44")]:
    d = np.sqrt(w[i]) * v[:, i]
    ax.annotate("", xy=d, xytext=-d,
                arrowprops=dict(arrowstyle="<->", color=S.GOLD, lw=1.0, mutation_scale=9,
                                shrinkA=0, shrinkB=0), zorder=4)

ax.text(-2.45, 1.05, "长半轴 2.25", fontsize=9.2, color=S.GOLD, ha="left", va="center")
ax.text(2.45, -0.80, "短半轴 0.44", fontsize=9.2, color=S.GOLD, ha="right", va="center")

ax.set_xlim(-2.6, 2.6)
ax.set_ylim(-1.25, 1.35)
ax.set_xlabel("$x_1$")
ax.set_ylabel("$x_2$", rotation=0, labelpad=8)
ax.set_xticks([-2, -1, 0, 1, 2])
ax.set_yticks([-1, 0, 1])
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.17), ncol=2, frameon=False, fontsize=9.4,
          handlelength=1.8, columnspacing=1.6)
S.save(fig, "jacobian", "ch11", "fig11-2.png")
