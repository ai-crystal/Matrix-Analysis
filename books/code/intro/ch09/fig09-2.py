import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
from matplotlib.patches import FancyArrowPatch

# 图 9-2 四个样本的两条主成分轴与投影残差（式 9.1、9.2 的数据）
fig, ax = S.canvas(4.9, 4.9)
fig.subplots_adjust(left=0.13, right=0.975, top=0.97, bottom=0.12)

pts = np.array([[1, 2], [2, 1], [3, 4], [4, 3]], dtype=float)
mean = pts.mean(axis=0)
v1 = np.array([1, 1]) / np.sqrt(2)
v2 = np.array([1, -1]) / np.sqrt(2)

# 两条主轴
p = mean + 2.55 * v1
q = mean - 2.55 * v1
ax.plot([q[0], p[0]], [q[1], p[1]], color=S.DEEP, lw=1.2, zorder=1)
p = mean + 2.0 * v2
q = mean - 2.0 * v2
ax.plot([q[0], p[0]], [q[1], p[1]], color=S.GOLD, lw=1.2, ls="--", zorder=1)

# 残差垂线
offsets = [(0.12, 0.30), (0.12, -0.22), (-0.10, 0.24), (0.12, -0.26)]
for i, p in enumerate(pts):
    t = (p - mean) @ v1
    proj = mean + t * v1
    ax.plot([p[0], proj[0]], [p[1], proj[1]], color=S.RED, lw=1.0, ls=":", zorder=2)
    ax.plot([proj[0]], [proj[1]], marker="o", ms=4.6, mfc="white", mec=S.RED, mew=1.0, zorder=4)
    ax.plot([p[0]], [p[1]], marker="o", ms=6.0, color=S.DEEP, zorder=5)
    ax.annotate("样本 %d" % (i + 1), xy=(p[0], p[1]),
                xytext=(p[0] + offsets[i][0], p[1] + offsets[i][1]),
                fontsize=8.2 * S.FS, color=S.INK, ha="left", va="center")

# 重心
ax.plot([mean[0]], [mean[1]], marker="x", ms=7, color=S.TEAL, mew=1.4, zorder=6)
ax.annotate("重心 (2.5, 2.5)", xy=(2.5, 2.5), xytext=(0.32, 3.2),
            fontsize=8.2 * S.FS, color=S.TEAL, ha="left", va="center",
            arrowprops=dict(arrowstyle="-", color=S.TEAL, lw=0.7,
                            shrinkA=1.5, shrinkB=4.0))

# 轴的名字
ax.annotate("第一主成分 $x_1=x_2$", xy=(4.15, 4.15), xytext=(2.52, 4.62),
            fontsize=8.2 * S.FS, color=S.DEEP, ha="left", va="center")
ax.annotate("第二主成分 $x_1+x_2=5$", xy=(4.1, 0.9), xytext=(1.55, 0.38),
            fontsize=8.2 * S.FS, color=S.GOLD, ha="left", va="center")

ax.set_xlim(0.2, 5.2)
ax.set_ylim(0.0, 5.0)
ax.set_aspect("equal")
ax.set_xlabel("特征 1")
ax.set_ylabel("特征 2")
ax.set_xticks([1, 2, 3, 4, 5])
ax.set_yticks([0, 1, 2, 3, 4, 5])

S.save(fig, "intro", "ch09", "fig09-2.png")
