# -*- coding: utf-8 -*-
"""图 4-3　圆 x^2+y^2=1 上的隐函数求导：切线斜率 -x/y，梯度为法向（由公式计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import matplotlib.pyplot as plt
import figstyle as S

fig, ax = S.canvas(4.6, 4.4)
ax.set_aspect("equal")

th = np.linspace(0, 2 * np.pi, 500)
ax.plot(np.cos(th), np.sin(th), color=S.DEEP, lw=1.6, zorder=3)

# P 点与切线
P = np.array([0.6, 0.8])
xs = np.linspace(-0.30, 1.45, 50)
ax.plot(xs, 1.25 - 0.75 * xs, color=S.GOLD, lw=1.3, ls="--", zorder=4)
ax.plot([P[0]], [P[1]], "o", color=S.INK, ms=4.6, zorder=6)

# 梯度（法向）
g = np.array([1.2, 1.6])
ax.annotate("", xy=P + 0.26 * g, xytext=P,
            arrowprops=dict(arrowstyle="-|>", color=S.TEAL, lw=1.5, mutation_scale=11,
                            shrinkA=0, shrinkB=0), zorder=5)

# Q=(1,0) 处的竖直切线
ax.plot([1.0, 1.0], [-0.78, 0.78], color=S.RED, lw=1.2, ls=":", zorder=4)
ax.plot([1.0], [0.0], "o", color=S.INK, ms=4.6, zorder=6)

ax.text(0.48, 0.60, "$P=(0.6,\\,0.8)$", fontsize=9.2, color=S.INK, ha="right", va="top")
ax.text(0.65, 1.30, "$\\nabla F=(1.2,\\,1.6)$", fontsize=9.2, color=S.TEAL, ha="left", va="bottom")
ax.text(-0.22, 1.20, "切线", fontsize=9.0, color=S.GOLD, ha="right", va="center")
ax.text(1.07, -0.55, "$F_y=0$\n切线竖直", fontsize=9.0, color=S.RED, ha="left", va="center",
        linespacing=1.4)
ax.text(0.95, -0.10, "$Q=(1,0)$", fontsize=9.2, color=S.INK, ha="right", va="top")

ax.set_xlim(-1.45, 1.50)
ax.set_ylim(-1.30, 1.42)
ax.set_xticks([-1, 0, 1])
ax.set_yticks([-1, 0, 1])
ax.set_xlabel("$x$")
ax.set_ylabel("$y$", labelpad=1, rotation=0)

S.save(fig, "jacobian", "ch04", "fig04-3.png")
