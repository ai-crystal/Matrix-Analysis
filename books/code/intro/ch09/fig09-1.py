import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
from matplotlib.patches import FancyArrowPatch

# 图 9-1 二维相关数据云与两条主成分轴（仿真：二元正态，均值 0，相关 0.8，两个方差均为 1，样本 200）
rng = np.random.default_rng(7)
Y = rng.multivariate_normal([0, 0], [[1.0, 0.8], [0.8, 1.0]], size=200)
Smat = np.cov(Y.T)
w, V = np.linalg.eigh(Smat)
order = np.argsort(w)[::-1]
w = w[order]
V = V[:, order]
v1, v2 = V[:, 0], V[:, 1]
if v1[0] < 0:
    v1 = -v1
if v2[1] < 0:
    v2 = -v2
ratio = w / w.sum()

fig, ax = S.canvas(4.9, 4.9)
fig.subplots_adjust(left=0.155, right=0.975, top=0.97, bottom=0.12)

ax.scatter(Y[:, 0], Y[:, 1], s=9, color=S.DEEP_L, alpha=0.55, linewidths=0, zorder=2)

# 2 倍标准差椭圆
th = np.linspace(0, 2 * np.pi, 240)
ell = 2 * (np.sqrt(w[0]) * np.cos(th)[:, None] * v1 + np.sqrt(w[1]) * np.sin(th)[:, None] * v2)
ax.plot(ell[:, 0], ell[:, 1], color=S.GRAY, lw=1.0, ls="--", zorder=3)

# 主轴箭头：长度正比于该方向的标准差
for v, lam, col in [(v1, w[0], S.DEEP), (v2, w[1], S.GOLD)]:
    tip = 2.4 * np.sqrt(lam) * v
    ax.add_patch(FancyArrowPatch((0, 0), tip, arrowstyle="-|>", mutation_scale=11,
                                 color=col, lw=1.6, zorder=5, shrinkA=0, shrinkB=0))

ax.plot([0], [0], marker="+", color=S.INK, ms=7, mew=1.2, zorder=6)

# 图例样式的标注
ax.plot([], [], color=S.DEEP, lw=1.6, label="第一主成分方向，解释 %.1f%%" % (100 * ratio[0]))
ax.plot([], [], color=S.GOLD, lw=1.6, label="第二主成分方向，解释 %.1f%%" % (100 * ratio[1]))
ax.plot([], [], color=S.GRAY, lw=1.0, ls="--", label="两倍标准差椭圆")
leg = ax.legend(loc="upper left", fontsize=7.9 * S.FS, frameon=True, framealpha=0.92,
                edgecolor=S.LGRAY, borderpad=0.55, handlelength=1.6, labelspacing=0.45)
leg.get_frame().set_linewidth(0.6)

ax.set_xlim(-4.2, 4.2)
ax.set_ylim(-4.2, 4.2)
ax.set_aspect("equal")
ax.set_xlabel("特征 1（已标准化）")
ax.set_ylabel("特征 2（已标准化）")
ax.set_xticks([-4, -2, 0, 2, 4])
ax.set_yticks([-4, -2, 0, 2, 4])

S.save(fig, "intro", "ch09", "fig09-1.png")
