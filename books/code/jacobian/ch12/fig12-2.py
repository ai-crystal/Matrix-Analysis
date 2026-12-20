# -*- coding: utf-8 -*-
"""图 12-2　神经正切核：参数空间里的梯度内积给出输入空间的核矩阵（示意与公式计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import figstyle as S

fig, ax = S.diagram(6.7, 3.0)

# 左：参数空间里的两个梯度向量
S.rect(ax, 18, 4, 38, 42, fc=S.BG, ec=S.GRAY, lw=0.7)
S.label(ax, 37, 43.2, r"参数空间 $\mathbb{R}^P$", fs=8.6, color=S.GRAY)
S.arrow(ax, (26, 11), (41, 35), color=S.DEEP, lw=1.2)
S.arrow(ax, (26, 11), (50, 12.5), color=S.GOLD, lw=1.2)
ax.plot([26], [11], "o", color=S.INK, ms=3.2, zorder=6)
S.label(ax, 42.5, 36.5, r"$\nabla_{\boldsymbol{\theta}}f(\mathbf{x})$", fs=8.4, ha="left", color=S.DEEP)
S.label(ax, 50, 17.5, r"$\nabla_{\boldsymbol{\theta}}f(\mathbf{x}')$", fs=8.4, ha="center", color=S.GOLD)
S.label(ax, 37, 7.0, r"$K(\mathbf{x},\mathbf{x}')=\langle\,\mathbf{g},\ \mathbf{g}'\,\rangle$",
        fs=8.8, color=S.INK)

# 右：线性模型的核矩阵
X = np.array([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])
K = X @ X.T
x0, y0, cell = 63.0, 14.0, 7.0
cols = {0: (S.BG, S.INK), 1: (S.DEEP_XL, S.INK), 2: (S.DEEP_L, S.WHITE)}
for i in range(3):
    for j in range(3):
        v = int(round(K[i, j]))
        fc, tc = cols[v]
        cx = x0 + j * cell
        cy = y0 + (2 - i) * cell
        S.rect(ax, cx, cy, cell, cell, fc=fc, ec=S.WHITE, lw=0.8, zorder=3)
        S.label(ax, cx + cell / 2, cy + cell / 2, "%d" % v, fs=8.8, color=tc, zorder=6)
    S.label(ax, x0 - 1.5, y0 + (2 - i) * cell + cell / 2, r"$\mathbf{x}_%d$" % (i + 1),
            fs=8.4, ha="right", color=S.INK)
for j in range(3):
    S.label(ax, x0 + j * cell + cell / 2, y0 - 1.5, r"$\mathbf{x}_%d$" % (j + 1),
            fs=8.4, color=S.INK)
S.label(ax, x0 + 1.5 * cell, 39.6, r"核矩阵 $K$", fs=9.0, color=S.INK)
S.label(ax, x0 + 1.5 * cell, 8.0, r"线性模型，$K_{ij}=\mathbf{x}_i^{\mathrm{T}}\mathbf{x}_j$",
        fs=8.0, color=S.GRAY)
S.save(fig, "jacobian", "ch12", "fig12-2.png")
