import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

# 图 7-1 单位圆经过 2x2 矩阵变成椭圆：对称矩阵与剪切矩阵的对比
S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.9, 3.4))
fig.subplots_adjust(left=0.03, right=0.985, top=0.93, bottom=0.06, wspace=0.10)

th = np.linspace(0, 2 * np.pi, 721)
circ = np.vstack([np.cos(th), np.sin(th)])

cases = [
    (np.array([[2.0, 1.0], [1.0, 2.0]]), "对称矩阵：特征方向就是椭圆主轴"),
    (np.array([[1.0, 1.0], [0.0, 1.0]]), "剪切矩阵：唯一的特征方向不是主轴"),
]

handles = [Line2D([], [], color=S.GRAY, ls="--", lw=1.0, label="单位圆"),
           Line2D([], [], color=S.DEEP, lw=1.2, label="像：椭圆")]

for ax, (A, title) in zip(axes, cases):
    ax.set_aspect("equal")
    ax.set_xlim(-2.55, 2.55)
    ax.set_ylim(-2.35, 2.55)
    ax.set_xticks([-2, -1, 0, 1, 2])
    ax.set_yticks([-2, -1, 0, 1, 2])
    ax.set_title(title, fontsize=8.4 * 1.28, color=S.DEEP, pad=6)
    ax.axhline(0, color=S.GRAY, lw=0.6, zorder=1)
    ax.axvline(0, color=S.GRAY, lw=0.6, zorder=1)

    ax.plot(np.cos(th), np.sin(th), ls="--", color=S.GRAY, lw=1.0, zorder=3)
    img = A @ circ
    ax.fill(img[0], img[1], color=S.DEEP_XL, alpha=0.85, zorder=2)
    ax.plot(img[0], img[1], color=S.DEEP, lw=1.2, zorder=4)
    ax.legend(handles=handles, loc="upper left", fontsize=7.6 * 1.2, frameon=True,
              framealpha=0.92, edgecolor=S.LGRAY, borderpad=0.35, handlelength=1.3,
              labelspacing=0.3)

# 左图：两条特征方向
e1 = np.array([1.0, 1.0]) / np.sqrt(2)
e2 = np.array([1.0, -1.0]) / np.sqrt(2)
for v, lab, tx, ty in [(3 * e1, r"$\lambda=3$", 1.72, 1.18),
                       (1 * e2, r"$\lambda=1$", 0.95, -1.18)]:
    axes[0].annotate("", xy=(v[0], v[1]), xytext=(0, 0),
                     arrowprops=dict(arrowstyle="-|>", color=S.GOLD, lw=1.3,
                                     shrinkA=0, shrinkB=0, mutation_scale=11), zorder=6)
    axes[0].text(tx, ty, lab, fontsize=8.2 * 1.28, color=S.GOLD, ha="left")

# 右图：特征方向 (1,0) 与主轴方向
axes[1].annotate("", xy=(1.0, 0.0), xytext=(0, 0),
                 arrowprops=dict(arrowstyle="-|>", color=S.GOLD, lw=1.3,
                                 shrinkA=0, shrinkB=0, mutation_scale=11), zorder=6)
u = np.array([1.0, 1.618034]) / np.linalg.norm([1.0, 1.618034])
p = 1.618034 * u
axes[1].annotate("", xy=(p[0], p[1]), xytext=(0, 0),
                 arrowprops=dict(arrowstyle="-|>", color=S.GREEN, lw=1.3,
                                 shrinkA=0, shrinkB=0, mutation_scale=11), zorder=6)
axes[1].text(0.92, 1.56, r"长轴 $\sigma_1=1.618$", fontsize=7.8 * 1.28, color=S.GREEN, ha="left")
axes[1].text(-2.45, -1.72, r"金色箭头：$\lambda=1$ 的特征方向", fontsize=7.6 * 1.28,
             color=S.GOLD, ha="left")
axes[1].text(-2.45, -2.15, r"绿色箭头：长轴方向（第一奇异方向）", fontsize=7.6 * 1.28,
             color=S.GREEN, ha="left")

S.save(fig, "intro", "ch07", "fig07-1.png")
