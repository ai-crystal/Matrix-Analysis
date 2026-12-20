import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 10-2 条件数：同一个转角下，不同 sigma1/sigma2 把单位圆拉成不同扁度的椭圆
S.setup()
t = np.linspace(0, 2 * np.pi, 500)
th = np.deg2rad(30.0)
R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
pairs = [(1.0, 1.0), (1.618034, 0.618034), (3.0, 1.0 / 3.0)]
cols = [S.TEAL, S.DEEP, S.GOLD]

fig, ax = plt.subplots(figsize=(5.6, 4.5))
fig.subplots_adjust(left=0.02, right=0.98, top=0.985, bottom=0.045)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-3.35, 3.35)
ax.set_ylim(-2.0, 3.1)

ax.plot(np.cos(t), np.sin(t), color=S.GRAY, lw=0.9, ls=(0, (4, 3)), zorder=1)
labels = [r"$\kappa = 1$：仍是一个圆",
          r"$\kappa = 2.618$：剪切矩阵",
          r"$\kappa = 9$：压得很扁"]
lpos = [(-1.9, 1.15), (-2.55, 1.72), (-3.25, 2.55)]
for (s1, s2), c, lab, lp in zip(pairs, cols, labels, lpos):
    e = R @ np.vstack([s1 * np.cos(t), s2 * np.sin(t)])
    ax.plot(e[0], e[1], color=c, lw=1.8, zorder=3)
    S.label(ax, lp[0], lp[1], lab, fs=8.8, color=c, ha="left", va="bottom")

S.label(ax, 0.0, -3.18, "三条曲线都满足 $\\sigma_1\\sigma_2 = 1$，面积相同", fs=9.2, color=S.INK, ha="center", va="bottom")
S.save(fig, "geometry", "ch10", "fig10-2.png")
