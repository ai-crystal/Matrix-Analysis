import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import matplotlib.pyplot as plt

# 图 5-2 错切矩阵 T 把单位正方形变成平行四边形
fig, ax = S.canvas(6.2, 3.0)
ax.set_aspect("equal")
ax.set_xlim(-0.6, 3.55)
ax.set_ylim(-0.62, 1.72)
ax.grid(False)
ax.axhline(0, color=S.GRAY, lw=0.6, zorder=1)
ax.axvline(0, color=S.GRAY, lw=0.6, zorder=1)

# 像：平行四边形 (0,0),(2,0),(3,1),(1,1)
pg = plt.Polygon([(0, 0), (2, 0), (3, 1), (1, 1)], closed=True,
                 fc=S.DEEP_XL, ec=S.DEEP, lw=1.0, alpha=0.95, zorder=2)
ax.add_patch(pg)
# 原像：单位正方形，只画虚线框
sq = plt.Polygon([(0, 0), (1, 0), (1, 1), (0, 1)], closed=True,
                 fc="none", ec=S.GREEN, lw=1.0, ls="--", zorder=4)
ax.add_patch(sq)

# 两列的落点
S.arrow(ax, (0, 0), (2, 0), color=S.DEEP, lw=1.5, zorder=5, mutation=11)
S.arrow(ax, (0, 0), (1, 1), color=S.DEEP, lw=1.5, zorder=5, mutation=11)

S.label(ax, 1.0, -0.32, r"$T\boldsymbol{e}_1=(2,0)$", fs=8.2, color=S.DEEP)
S.label(ax, 0.92, 1.14, r"$T\boldsymbol{e}_2=(1,1)$", fs=8.2, color=S.DEEP, ha="right")
S.label(ax, 0.48, 0.84, "面积 1", fs=7.6, color=S.GREEN)
S.label(ax, 1.95, 0.40, "面积 2", fs=8.2, color=S.DEEP)
S.label(ax, 2.52, 1.44, r"$\det T=2$", fs=8.6, color=S.DEEP)

ax.set_xlabel("")
ax.set_ylabel("")
S.save(fig, "intro", "ch05", "fig05-2.png")
