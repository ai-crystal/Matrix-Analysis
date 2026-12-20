# -*- coding: utf-8 -*-
"""图 9-2　高斯-牛顿步的几何：残差在 J 的列空间上的投影被抵消（示意）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import figstyle as S

fig, ax = S.canvas(5.2, 3.3)
ax.set_aspect("equal")
ax.axis("off")
ax.grid(False)

e = np.array([np.cos(np.radians(25.0)), np.sin(np.radians(25.0))])
r = np.array([0.45, 0.90])
foot = (r @ e) * e
orth = r - foot
n = np.array([-e[1], e[0]])
assert orth @ n > 0
assert abs(orth @ e) < 1e-12

# 列空间所在的直线
ax.plot([-0.05 * e[0], 1.56 * e[0]], [-0.05 * e[1], 1.56 * e[1]],
        color=S.GRAY, lw=1.1, zorder=1)
ax.text(1.56 * e[0] + 0.03, 1.56 * e[1], r"$\mathrm{col}(J)$", fontsize=10.5,
        color=S.INK, ha="left", va="center")

# r 与它的投影
ax.annotate("", xy=r, xytext=(0, 0),
            arrowprops=dict(arrowstyle="-|>", color=S.DEEP, lw=1.5, mutation_scale=12,
                            shrinkA=0, shrinkB=0), zorder=4)
ax.annotate("", xy=foot, xytext=(0, 0),
            arrowprops=dict(arrowstyle="-|>", color=S.GOLD, lw=1.4, mutation_scale=11,
                            shrinkA=0, shrinkB=0), zorder=3)
ax.plot([0], [0], "o", color=S.INK, ms=3.5, zorder=6)
ax.plot([foot[0]], [foot[1]], "o", color=S.GOLD, ms=4.5, zorder=6)

# JΔ：从 r 的末端指向垂足，箭头停在直角标记之外
ax.annotate("", xy=foot + 0.085 * n, xytext=r,
            arrowprops=dict(arrowstyle="-|>", color=S.RED, lw=1.4, ls="--",
                            mutation_scale=11, shrinkA=2, shrinkB=0), zorder=5)

# 直角标记
s = 0.05
p1 = foot - s * e
p2 = p1 + s * n
p3 = foot + s * n
ax.plot([p1[0], p2[0], p3[0]], [p1[1], p2[1], p3[1]], color=S.GRAY, lw=0.8, zorder=3)

ax.text(r[0] - 0.05, r[1] + 0.06, r"$\mathbf{r}$", fontsize=12, color=S.DEEP,
        ha="right", va="bottom")
ax.text(foot[0] + 0.04, foot[1] - 0.08, r"$P\mathbf{r}$", fontsize=11.5, color=S.GOLD,
        ha="left", va="top")
mid = 0.62 * r + 0.38 * foot
ax.text(mid[0] + 0.08, mid[1] - 0.02, r"$J\boldsymbol{\Delta}=-P\mathbf{r}$", fontsize=10.5,
        color=S.RED, ha="left", va="center")

ax.text(1.30, 0.02, r"$\mathbf{r}+J\boldsymbol{\Delta}=(I-P)\mathbf{r}$，与 $\mathrm{col}(J)$ 垂直",
        fontsize=10.2, color=S.INK, ha="right", va="bottom")

ax.set_xlim(-0.12, 1.34)
ax.set_ylim(-0.06, 1.08)
S.save(fig, "jacobian", "ch09", "fig09-2.png")
