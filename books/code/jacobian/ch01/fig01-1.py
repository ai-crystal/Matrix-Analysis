# -*- coding: utf-8 -*-
"""图 1-1　y=sqrt(x) 在 x=4 处的切线与局部放大（由公式计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import matplotlib.pyplot as plt
import figstyle as S


def f(x):
    return np.sqrt(x)


def tang(x):
    return 2.0 + 0.25 * (x - 4.0)


S.setup()
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.9, 2.95))
fig.subplots_adjust(left=0.075, right=0.985, top=0.965, bottom=0.165, wspace=0.26)

# 左：整体视图
xs = np.linspace(0.45, 9.0, 400)
ax1.plot(xs, f(xs), color=S.DEEP, lw=1.6, label="曲线 $y=\\sqrt{x}$")
ax1.plot(xs, tang(xs), color=S.GOLD, lw=1.3, ls="--", label="切线")
ax1.plot([4.0], [2.0], "o", color=S.INK, ms=4.2, zorder=5)
ax1.annotate("切点 $(4,\\,2)$", xy=(4.0, 2.0), xytext=(5.6, 1.55),
             fontsize=9.2, color=S.INK,
             arrowprops=dict(arrowstyle="-", color=S.GRAY, lw=0.7,
                             shrinkA=1, shrinkB=2.5))
# 放大窗口
ax1.add_patch(plt.Rectangle((3.8, 1.94), 0.4, 0.12, fill=False, ec=S.TEAL, lw=1.0, zorder=6))
ax1.annotate("右图的窗口", xy=(4.22, 1.97), xytext=(5.1, 0.62),
             fontsize=9.2, color=S.TEAL,
             arrowprops=dict(arrowstyle="-|>", color=S.TEAL, lw=0.8,
                             shrinkA=1.5, shrinkB=1.5, mutation_scale=8))
ax1.set_xlim(0.3, 9.2)
ax1.set_ylim(0.0, 3.25)
ax1.set_xlabel("$x$")
ax1.set_ylabel("$y$", labelpad=1, rotation=0)
ax1.set_yticks([0, 1, 2, 3])
ax1.legend(loc="upper left", framealpha=0.95, edgecolor=S.LGRAY, fontsize=8.8,
           handlelength=1.9, borderpad=0.45)

# 右：局部放大
xz = np.linspace(3.8, 4.2, 200)
ax2.plot(xz, f(xz), color=S.DEEP, lw=1.8, label="曲线")
ax2.plot(xz, tang(xz), color=S.GOLD, lw=1.3, ls="--", label="切线")
ax2.plot([4.0], [2.0], "o", color=S.INK, ms=4.2, zorder=5)
ax2.set_xlim(3.79, 4.21)
ax2.set_ylim(1.94, 2.06)
ax2.set_xticks([3.8, 3.9, 4.0, 4.1, 4.2])
ax2.set_yticks([1.95, 2.00, 2.05])
ax2.set_xlabel("$x$")
ax2.text(4.205, 1.946, "曲线与切线之差\n不超过 $6.3\\times10^{-4}$", fontsize=9.0,
         color=S.GRAY, ha="right", va="bottom", linespacing=1.4)
ax2.legend(loc="upper left", framealpha=0.95, edgecolor=S.LGRAY, fontsize=8.8,
           handlelength=1.9, borderpad=0.45)

S.save(fig, "jacobian", "ch01", "fig01-1.png")
