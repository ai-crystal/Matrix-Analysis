import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import matplotlib.pyplot as plt

# 图 6-1 概率 PCA 的生成模型（示意）
fig, ax = S.diagram(6.8, 3.25)

S.box(ax, 3, 24, 25, 14, "隐变量 $\\mathbf{z}$\n$k$ 维，$\\mathcal{N}(0,I_k)$", fc=S.PLUM_L, ec=S.PLUM)
S.box(ax, 37, 24, 17, 14, "载荷 $W$\n$p\\times k$", fc=S.DEEP_BG, ec=S.DEEP_L)
S.box(ax, 74, 24, 23, 14, "观测 $\\mathbf{x}$\n$p$ 维", fc=S.GREEN_L, ec=S.GREEN)

ax.add_patch(plt.Circle((64, 31), 2.6, facecolor="white", edgecolor=S.DEEP, lw=1.0, zorder=4))
S.label(ax, 64, 31, "+", fs=11.0, color=S.DEEP, weight="bold")

S.box(ax, 42, 41.5, 44, 8.2, "均值向量 $\\boldsymbol{\\mu}$（$p$ 维）", fc=S.BG, ec=S.GRAY)
S.box(ax, 40, 3.0, 48, 11.5,
      "噪声 $\\boldsymbol{\\varepsilon}\\sim\\mathcal{N}(0,\\sigma^2 I_p)$\n"
      "因子分析把 $\\sigma^2 I_p$ 换成对角阵 $\\Psi$",
      fc=S.GOLD_L, ec=S.GOLD)

S.arrow(ax, (28, 31), (37, 31), lw=1.1, mutation=10)
S.arrow(ax, (54, 31), (61.4, 31), lw=1.1, mutation=10)
S.arrow(ax, (66.6, 31), (74, 31), lw=1.1, mutation=10)
S.arrow(ax, (64, 41.5), (64, 33.6), lw=1.0, mutation=9)
S.arrow(ax, (64, 14.5), (64, 28.4), lw=1.0, mutation=9)
S.label(ax, 62.2, 37.4, "加均值", fs=8.0, color=S.GRAY, ha="right")
S.label(ax, 4.0, 12.5, "$\\mathbf{x}=W\\mathbf{z}+\\boldsymbol{\\mu}+\\boldsymbol{\\varepsilon}$",
        fs=9.4, color=S.INK, ha="left")
S.label(ax, 4.0, 5.5, "$\\mathbf{z}\\sim\\mathcal{N}(0,I_k)$，$\\boldsymbol{\\varepsilon}\\sim\\mathcal{N}(0,\\sigma^2I_p)$",
        fs=8.0, color=S.GRAY, ha="left")
S.label(ax, 32.5, 27.2, "$W\\mathbf{z}$", fs=8.0, color=S.GRAY, ha="center")

S.save(fig, "pca", "ch06", "fig06-1.png")
