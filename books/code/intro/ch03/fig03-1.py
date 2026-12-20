import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

# 图 3-1 分立的谱线：原子光谱（示意）与矩阵 K 的谱（由特征值计算）
fig, ax = S.diagram(6.8, 3.2, ylim=(0, 46))

# 上：原子光谱，谱线位置仅示意
y_up = 33.0
S.label(ax, 4, 43.0, "原子光谱（示意）", fs=8.6, weight="bold", color=S.GOLD, ha="left")
S.line(ax, (10, y_up), (95, y_up), color=S.GRAY, lw=0.9)
for x in (26.0, 44.0, 58.0, 72.5):
    S.line(ax, (x, y_up - 4.6), (x, y_up + 5.2), color=S.GOLD, lw=1.6, zorder=4)
S.label(ax, 52, 41.0, "波长", fs=7.4, color=S.GRAY)
S.arrow(ax, (61, 41.0), (69, 41.0), color=S.GRAY, lw=0.7, mutation=7)

# 下：矩阵 K 的谱，按特征值定位
y_dn = 13.0
S.label(ax, 4, 23.0, "矩阵 K 的谱", fs=8.6, weight="bold", color=S.DEEP, ha="left")
lam = np.array([2 - np.sqrt(2), 2.0, 2 + np.sqrt(2)])
scale = lambda v: 10.0 + v / 4.0 * 85.0
S.line(ax, (10, y_dn), (95, y_dn), color=S.GRAY, lw=0.9)
for t in (0, 1, 2, 3, 4):
    xt = scale(t)
    S.line(ax, (xt, y_dn - 0.9), (xt, y_dn + 0.9), color=S.GRAY, lw=0.7)
    S.label(ax, xt, y_dn - 6.8, "%d" % t, fs=7.4, color=S.GRAY)
for v in lam:
    S.line(ax, (scale(v), y_dn - 4.6), (scale(v), y_dn + 5.2), color=S.DEEP, lw=1.6, zorder=4)
    S.label(ax, scale(v), y_dn + 7.4, "%.3f" % v, fs=7.6, color=S.DEEP)
S.label(ax, 90, y_dn - 6.8, r"$\lambda$", fs=8.4, color=S.GRAY)

S.save(fig, "intro", "ch03", "fig03-1.png")
