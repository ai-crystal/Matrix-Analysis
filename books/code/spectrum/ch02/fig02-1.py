import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse

# 图 2-1 子空间维数公式
fig, ax = S.diagram(6.6, 3.05, ylim=(0, 50))

S.rect(ax, 2.0, 9.0, 96.0, 39.0, fc="none", ec=S.GRAY, lw=0.8, ls=(0, (5, 3)), zorder=1)
S.label(ax, 5.5, 45.2, "环境空间", fs=7.4, color=S.GRAY, ha="left")

ax.add_patch(Ellipse((38, 29.5), 46, 26, facecolor=S.DEEP_XL, edgecolor=S.DEEP_L, lw=1.0, zorder=2))
ax.add_patch(Ellipse((62, 29.5), 46, 26, facecolor=S.GOLD_L, edgecolor=S.GOLD, lw=1.0, alpha=0.62, zorder=3))

S.label(ax, 21.0, 36.0, "U", fs=10.0, color=S.DEEP, weight="bold")
S.label(ax, 79.0, 36.0, "V", fs=10.0, color=S.GOLD, weight="bold")
S.label(ax, 50.0, 32.6, r"$U\cap V$", fs=8.0, color=S.INK)
S.label(ax, 50.0, 27.4, r"维数 $k$", fs=7.2, color=S.GRAY)
S.label(ax, 50.0, 11.6, r"$U+V$：两者合起来张成", fs=7.2, color=S.GRAY)
S.label(ax, 26.0, 22.0, r"$\dim U=p$", fs=7.2, color=S.DEEP)
S.label(ax, 74.0, 22.0, r"$\dim V=q$", fs=7.2, color=S.GOLD)

S.label(ax, 50.0, 3.6, r"$\dim U+\dim V=\dim(U+V)+\dim(U\cap V)$", fs=9.4, color=S.INK)

S.save(fig, "spectrum", "ch02", "fig02-1.png")
