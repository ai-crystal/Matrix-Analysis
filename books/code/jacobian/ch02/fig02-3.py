# -*- coding: utf-8 -*-
"""图 2-3　f=x^2+2y^2 上的梯度下降：左为轨迹，右为不同步长下函数值的变化（由式 (2.6) 精确计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import matplotlib.pyplot as plt
import figstyle as S

S.setup()
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.9, 3.15))
fig.subplots_adjust(left=0.075, right=0.985, top=0.965, bottom=0.16, wspace=0.24)

# ---------- 左：轨迹 ----------
xs = np.linspace(-0.5, 1.25, 300)
ys = np.linspace(-1.05, 1.2, 300)
X, Y = np.meshgrid(xs, ys)
F = X ** 2 + 2.0 * Y ** 2
ax1.contour(X, Y, F, levels=[0.25, 0.5, 1.0, 1.5, 2.0, 3.0], colors=[S.LGRAY],
            linewidths=0.8, zorder=1)

colors = {0.1: S.DEEP, 0.3: S.TEAL, 0.45: S.GOLD}
for eta, c in colors.items():
    k = np.arange(0, 7)
    px = (1.0 - 2.0 * eta) ** k
    py = (1.0 - 4.0 * eta) ** k
    ax1.plot(px, py, "-o", color=c, lw=1.2, ms=3.4, zorder=4, label="步长 $%g$" % eta)
ax1.plot([0.0], [0.0], marker="*", color=S.GRAY, ms=8.5, zorder=5, ls="none")
ax1.plot([1.0], [1.0], "o", color=S.INK, ms=4.8, zorder=6)
ax1.text(1.04, 1.03, "起点 $(1,1)$", fontsize=8.8, color=S.INK, ha="left", va="center")
ax1.text(-0.42, -0.86, "谷底 $(0,0)$", fontsize=8.6, color=S.GRAY, ha="left", va="center",
         bbox=dict(facecolor="white", edgecolor="none", pad=1.2))
ax1.set_aspect("equal")
ax1.set_xlim(-0.48, 1.26)
ax1.set_ylim(-1.06, 1.22)
ax1.set_xticks([0, 0.5, 1.0])
ax1.set_yticks([-1, -0.5, 0, 0.5, 1])
ax1.set_xlabel("$x$")
ax1.set_ylabel("$y$", labelpad=1, rotation=0)
ax1.legend(loc="lower right", framealpha=0.95, edgecolor=S.LGRAY, fontsize=8.2,
           handlelength=1.7, borderpad=0.4, labelspacing=0.35, bbox_to_anchor=(1.0, 0.02))

# ---------- 右：函数值 ----------
k = np.arange(0, 13)
series = [(0.1, S.DEEP, "0.10"), (0.3, S.TEAL, "0.30"), (0.49, S.PLUM, "0.49"), (0.52, S.RED, "0.52")]
for eta, c, lab in series:
    fk = (1.0 - 2.0 * eta) ** (2 * k) + 2.0 * (1.0 - 4.0 * eta) ** (2 * k)
    ax2.semilogy(k, fk, "-o", color=c, lw=1.2, ms=3.2)
    if eta == 0.3:
        ax2.text(10.6, 1.1e-8, lab, fontsize=8.6, color=c, ha="left", va="center")
    else:
        ax2.text(12.35, fk[-1], lab, fontsize=8.6, color=c, ha="left", va="center")
ax2.text(0.2, 2.2e-8, "曲线旁的数字为步长 $\\eta$", fontsize=8.4, color=S.GRAY,
         ha="left", va="bottom")
ax2.set_xlim(-0.3, 13.9)
ax2.set_ylim(5e-9, 90)
ax2.set_xticks([0, 2, 4, 6, 8, 10, 12])
ax2.set_xlabel("迭代次数 $k$")
ax2.set_ylabel("$f(\\mathbf{x}_k)$", labelpad=2)

S.save(fig, "jacobian", "ch02", "fig02-3.png")
