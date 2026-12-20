import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import matplotlib.pyplot as plt
import numpy as np

# 图 5-2 二维五点拉普拉斯矩阵（12x12 网格，n=144）自然顺序 Cholesky 分解的填充现象
m = 12
n = m * m
A = np.zeros((n, n))
for i in range(m):
    for j in range(m):
        k = i * m + j
        A[k, k] = 4.0
        if i > 0:
            A[k, k - m] = -1.0
        if i < m - 1:
            A[k, k + m] = -1.0
        if j > 0:
            A[k, k - 1] = -1.0
        if j < m - 1:
            A[k, k + 1] = -1.0
L = np.linalg.cholesky(A)
patA = A != 0
patL = np.abs(L) > 1e-12
patF = patL | patL.T
fill = patF & ~patA
print("nnz(A)=%d, nnz(factor)=%d, fill=%d" % (patA.sum(), patF.sum(), fill.sum()))

S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.6, 3.45))
fig.subplots_adjust(left=0.02, right=0.98, top=0.88, bottom=0.10, wspace=0.10)


def spy(ax, mask, color, size=1.3):
    r, c = np.nonzero(mask)
    ax.scatter(c + 1, r + 1, s=size, c=color, marker="s", linewidths=0)


ax = axes[0]
spy(ax, patA, S.DEEP)
ax.set_aspect("equal")
ax.set_xlim(0.5, n + 0.5)
ax.set_ylim(n + 0.5, 0.5)
ax.set_xticks([])
ax.set_yticks([])
ax.grid(False)
for sp in ax.spines.values():
    sp.set_visible(True)
    sp.set_color(S.GRAY)
    sp.set_linewidth(0.7)
ax.set_title("(a) $A$：672 个非零元", fontsize=10.0, color=S.INK, pad=8)

ax = axes[1]
spy(ax, patA, S.DEEP)
spy(ax, fill, S.GOLD, size=1.1)
ax.set_aspect("equal")
ax.set_xlim(0.5, n + 0.5)
ax.set_ylim(n + 0.5, 0.5)
ax.set_xticks([])
ax.set_yticks([])
ax.grid(False)
for sp in ax.spines.values():
    sp.set_visible(True)
    sp.set_color(S.GRAY)
    sp.set_linewidth(0.7)
ax.set_title("(b) 因子 $L+L^{\\mathsf{T}}$：3334 个非零元", fontsize=10.0, color=S.INK, pad=8)

fig.text(0.5, 0.018, "深蓝：原矩阵中的非零元　　金色：分解后新增的填充（2662 个）",
         ha="center", va="bottom", fontsize=8.8, color=S.GRAY)

S.save(fig, "numerical", "ch05", "fig05-2.png")
