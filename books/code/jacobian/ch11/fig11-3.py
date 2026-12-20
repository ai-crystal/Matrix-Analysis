# -*- coding: utf-8 -*-
"""图 11-3　约束曲线的切空间：切向量落在雅可比的零空间（由公式计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import figstyle as S

fig, ax = S.canvas(4.9, 3.3)
ax.set_aspect("equal")

t = np.linspace(0.0, 2.0 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), color=S.DEEP_L, lw=1.3, zorder=2)

a = np.radians(50.0)
p = np.array([np.cos(a), np.sin(a)])
tan = np.array([-np.sin(a), np.cos(a)])

# 切线
ax.plot([p[0] - 0.72 * tan[0], p[0] + 0.72 * tan[0]],
        [p[1] - 0.72 * tan[1], p[1] + 0.72 * tan[1]],
        ls="--", color=S.GOLD, lw=1.1, zorder=1)

# 梯度（外法向）与切向量
ax.annotate("", xy=p + 0.62 * p, xytext=p,
            arrowprops=dict(arrowstyle="-|>", color=S.DEEP, lw=1.3, mutation_scale=11,
                            shrinkA=0, shrinkB=0), zorder=5)
ax.annotate("", xy=p + 0.60 * tan, xytext=p,
            arrowprops=dict(arrowstyle="-|>", color=S.GOLD, lw=1.3, mutation_scale=11,
                            shrinkA=0, shrinkB=0), zorder=5)
ax.plot([p[0]], [p[1]], "o", color=S.INK, ms=4.5, zorder=6)

ax.text(p[0] - 0.04, p[1] + 0.02, r"$\mathbf{p}$", fontsize=11.5, color=S.INK,
        ha="right", va="top")
ax.text(1.06, 1.24, r"$\nabla F(\mathbf{p})$", fontsize=10.5, color=S.DEEP, ha="left", va="center")
ax.text(0.26, 1.30, r"$\mathbf{t}$", fontsize=11, color=S.GOLD, ha="left", va="center")
ax.text(1.62, 0.42, r"$J\mathbf{t}=0$", fontsize=9.8, color=S.GOLD, ha="right", va="center")
ax.text(-1.32, -1.26, r"$F(x_1,x_2)=x_1^2+x_2^2-1=0$", fontsize=10, color=S.GRAY,
        ha="left", va="bottom")

ax.set_xlim(-1.35, 1.68)
ax.set_ylim(-1.36, 1.45)
ax.set_xlabel("$x_1$", labelpad=1)
ax.set_ylabel("$x_2$", rotation=0, labelpad=8)
ax.set_xticks([-1, 0, 1])
ax.set_yticks([-1, 0, 1])
S.save(fig, "jacobian", "ch11", "fig11-3.png")
