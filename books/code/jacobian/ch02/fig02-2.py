# -*- coding: utf-8 -*-
"""图 2-2　左：f=x^2+2y^2 的等高线与梯度场；右：f=xy 的等高线与梯度场（由公式计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import matplotlib.pyplot as plt
import figstyle as S

S.setup()
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.9, 3.3))
fig.subplots_adjust(left=0.07, right=0.985, top=0.965, bottom=0.155, wspace=0.24)

# ---------- 左：x^2 + 2 y^2 ----------
xs = np.linspace(-2.1, 2.1, 400)
ys = np.linspace(-2.1, 2.1, 400)
X, Y = np.meshgrid(xs, ys)
F = X ** 2 + 2.0 * Y ** 2
ax1.contour(X, Y, F, levels=[0.5, 1.0, 2.0, 3.0, 4.0, 6.0, 8.0, 12.0],
            colors=[S.LGRAY], linewidths=0.8, zorder=1)

q = np.arange(-1.2, 1.21, 0.4)
QX, QY = np.meshgrid(q, q)
U = 2.0 * QX
V = 4.0 * QY
ax1.quiver(QX, QY, U, V, color=S.DEEP_L, angles="xy", scale_units="xy", scale=1.0 / 0.085,
           width=0.0055, headwidth=3.6, headlength=4.2, zorder=3)

# 在 (1,1) 处画金色梯度箭头
ax1.annotate("", xy=(1.0 + 0.62 * 2 / np.sqrt(20), 1.0 + 0.62 * 4 / np.sqrt(20)),
             xytext=(1.0, 1.0),
             arrowprops=dict(arrowstyle="-|>", color=S.GOLD, lw=1.6,
                             mutation_scale=11, shrinkA=0, shrinkB=0), zorder=6)
ax1.plot([1.0], [1.0], "o", color=S.INK, ms=4.0, zorder=7)
ax1.text(-2.05, 1.86, r"$\nabla f(1,1)=(2,4)$", fontsize=9.0, color=S.GOLD,
         ha="left", va="center", bbox=dict(facecolor="white", edgecolor="none", pad=1.6))
ax1.set_aspect("equal")
ax1.set_xlim(-2.1, 2.1)
ax1.set_ylim(-2.1, 2.1)
ax1.set_xticks([-2, -1, 0, 1, 2])
ax1.set_yticks([-2, -1, 0, 1, 2])
ax1.set_xlabel("$x$")
ax1.set_ylabel("$y$", labelpad=1, rotation=0)

# ---------- 右：x y ----------
xs = np.linspace(-3.4, 3.4, 500)
ys = np.linspace(-3.4, 3.4, 500)
X, Y = np.meshgrid(xs, ys)
F = X * Y
cs = ax2.contour(X, Y, F, levels=[-6.0, -4.0, -2.0, -1.0, 1.0, 2.0, 4.0, 6.0],
                 colors=[S.LGRAY], linewidths=0.8, zorder=1)

q = np.arange(-2.4, 2.41, 0.6)
QX, QY = np.meshgrid(q, q)
ax2.quiver(QX, QY, QY, QX, color=S.TEAL, angles="xy", scale_units="xy", scale=1.0 / 0.085,
           width=0.0050, headwidth=3.6, headlength=4.2, zorder=3)

ax2.annotate("", xy=(1.0 + 0.55 * 1 / np.sqrt(2), 1.0 + 0.55 * 1 / np.sqrt(2)),
             xytext=(1.0, 1.0),
             arrowprops=dict(arrowstyle="-|>", color=S.GOLD, lw=1.6,
                             mutation_scale=11, shrinkA=0, shrinkB=0), zorder=6)
ax2.plot([1.0], [1.0], "o", color=S.INK, ms=4.0, zorder=7)
ax2.set_aspect("equal")
ax2.set_xlim(-3.4, 3.4)
ax2.set_ylim(-3.4, 3.4)
ax2.set_xticks([-3, -2, -1, 0, 1, 2, 3])
ax2.set_yticks([-3, -2, -1, 0, 1, 2, 3])
ax2.set_xlabel("$x$")
ax2.set_ylabel("$y$", labelpad=1, rotation=0)

S.save(fig, "jacobian", "ch02", "fig02-2.png")
