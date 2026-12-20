import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import matplotlib.pyplot as plt
import numpy as np

# 图 6-1 单位正方形在秩 0、1、2 的 2x2 矩阵下的像
S.setup()
fig, axes = plt.subplots(1, 3, figsize=(6.8, 2.6))
fig.subplots_adjust(left=0.03, right=0.985, top=0.88, bottom=0.05, wspace=0.12)

cases = [
    ([[0, 0], [0, 0]], "秩 0：压成一点"),
    ([[1, 1], [1, 1]], "秩 1：压成线段"),
    ([[2, 1], [0, 1]], "秩 2：仍是平行四边形"),
]

for ax, (M, title) in zip(axes, cases):
    M = np.array(M, dtype=float)
    ax.set_aspect("equal")
    ax.set_xlim(-0.5, 3.4)
    ax.set_ylim(-0.5, 2.4)
    ax.grid(False)
    ax.set_xticks([0, 1, 2, 3])
    ax.set_yticks([0, 1, 2])
    ax.axhline(0, color=S.GRAY, lw=0.6, zorder=1)
    ax.axvline(0, color=S.GRAY, lw=0.6, zorder=1)
    ax.set_title(title, fontsize=8.8 * 1.28, color=S.DEEP, pad=6)

    # 原像：单位正方形
    sq = plt.Polygon([(0, 0), (1, 0), (1, 1), (0, 1)], closed=True,
                     fc="none", ec=S.GREEN, lw=1.0, ls="--", zorder=4)
    ax.add_patch(sq)
    # 像
    pts = [(0, 0), (1, 0), (1, 1), (0, 1)]
    img = [(M[0][0] * x + M[0][1] * y, M[1][0] * x + M[1][1] * y) for x, y in pts]
    if title.startswith("秩 0"):
        ax.plot([0], [0], marker="o", ms=7, color=S.DEEP, zorder=5)
    elif title.startswith("秩 1"):
        ax.plot([img[0][0], img[2][0]], [img[0][1], img[2][1]],
                color=S.DEEP, lw=2.2, zorder=5, solid_capstyle="round")
        ax.plot([img[0][0], img[2][0]], [img[0][1], img[2][1]],
                marker="o", ms=3.6, ls="none", color=S.DEEP, zorder=6)
    else:
        pg = plt.Polygon(img, closed=True, fc=S.DEEP_XL, ec=S.DEEP, lw=1.0,
                         alpha=0.95, zorder=2)
        ax.add_patch(pg)

axes[0].text(0.05, 2.12, "像只有一个点", fontsize=7.6 * 1.28, color=S.GRAY, ha="left")
axes[1].text(1.15, 0.45, "像是一条线段", fontsize=7.6 * 1.28, color=S.GRAY, ha="left")
axes[2].text(0.55, 1.55, "像是整个平行四边形", fontsize=7.6 * 1.28, color=S.GRAY, ha="left")

S.save(fig, "intro", "ch06", "fig06-1.png")
