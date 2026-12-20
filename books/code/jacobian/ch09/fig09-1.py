# -*- coding: utf-8 -*-
"""图 9-1　f = x^2 + 10 y^2 上梯度下降与牛顿步的对比（由公式计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
from matplotlib.lines import Line2D
import figstyle as S

fig, ax = S.canvas(6.6, 2.7)
ax.set_aspect("equal")

H = np.diag([2.0, 20.0])
eta = 1.0 / 11.0

# 等高线
xs = np.linspace(0.0, 9.9, 400)
ys = np.linspace(-1.9, 1.9, 400)
X, Y = np.meshgrid(xs, ys)
F = X ** 2 + 10.0 * Y ** 2
levels = [6, 12, 22, 36, 54, 76]
cs = ax.contour(X, Y, F, levels=levels, colors=[S.LGRAY], linewidths=0.7, zorder=1)
ax.clabel(cs, fmt="%d", fontsize=8, colors=S.GRAY, inline=True)

# 梯度下降轨迹
pts = [np.array([9.0, 1.0])]
for _ in range(9):
    p = pts[-1]
    pts.append(p - eta * (H @ p))
pts = np.array(pts)
ax.plot(pts[:, 0], pts[:, 1], "-o", color=S.DEEP, lw=1.3, ms=3.6, zorder=4)

# 牛顿步
ax.annotate("", xy=(0.0, 0.0), xytext=(9.0, 1.0),
            arrowprops=dict(arrowstyle="-|>", color=S.GOLD, lw=1.4, ls="--",
                            mutation_scale=11, shrinkA=2, shrinkB=4), zorder=5)
ax.plot([9.0], [1.0], "o", color=S.DEEP, ms=5.5, zorder=6)
ax.plot([0.0], [0.0], "o", color=S.GOLD, ms=5.5, zorder=6)

ax.text(9.02, 1.14, "起点 $(9,\\,1)$", fontsize=9.6, color=S.INK, ha="right", va="bottom")
ax.text(0.35, -0.42, "极小点 $(0,0)$", fontsize=9.6, color=S.INK, ha="left", va="top")
ax.text(4.6, 1.34, "牛顿步：一步到谷底", fontsize=9.6, color=S.GOLD, ha="center", va="center")

handles = [Line2D([], [], color=S.DEEP, lw=1.3, marker="o", ms=3.6,
                  label="梯度下降，步长 $1/11$"),
           Line2D([], [], color=S.GOLD, lw=1.4, ls="--", label="牛顿步")]
ax.legend(handles=handles, loc="lower right", bbox_to_anchor=(1.0, 0.0), framealpha=0.95,
          edgecolor=S.LGRAY, fontsize=9.0, handlelength=1.9, borderpad=0.5)

ax.set_xlim(-0.4, 10.0)
ax.set_ylim(-1.95, 1.95)
ax.set_xlabel("$x$")
ax.set_ylabel("$y$", labelpad=2, rotation=0)
ax.set_yticks([-1, 0, 1])
S.save(fig, "jacobian", "ch09", "fig09-1.png")
