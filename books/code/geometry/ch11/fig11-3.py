import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
from scipy.spatial.distance import pdist

# 图 11-3 单位立方体中 200 个点的最远与最近距离之比随维数的变化（仿真，11 次重复取中位数）
S.setup()
N = 200
dims = np.array([3, 10, 30, 100, 300, 1000, 3000, 10000])
med, q25, q75 = [], [], []
for d in dims:
    ratios = []
    for s in range(11):
        rng = np.random.default_rng(20261220 + s)
        P = rng.random((N, d))
        dist = pdist(P)
        ratios.append(dist.max() / dist.min())
    med.append(np.median(ratios))
    q25.append(np.percentile(ratios, 25))
    q75.append(np.percentile(ratios, 75))
med = np.array(med); q25 = np.array(q25); q75 = np.array(q75)

fig, ax = S.canvas(5.9, 3.1)
ax.fill_between(dims, q25, q75, color=S.DEEP_XL, alpha=0.75, lw=0, label="中间 50% 的重复")
ax.plot(dims, med, color=S.DEEP, lw=1.8, marker="o", ms=4.4, label="11 次重复的中位数")
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlim(2.4, 15000)
ax.set_ylim(0.95, 130)
ax.set_xticks([3, 10, 30, 100, 300, 1000, 3000, 10000])
ax.set_xticklabels(["3", "10", "30", "100", "300", "1000", "3000", "10000"])
S.label(ax, 3.1, 1.52, "n = 1000：1.16", fs=9.3, color=S.INK, ha="left", va="bottom")
S.label(ax, 3.1, 1.04, "n = 10000：1.05", fs=9.3, color=S.INK, ha="left", va="bottom")
ax.set_xlabel("维数 $n$（对数刻度）")
ax.set_ylabel("最远距离 / 最近距离")
ax.legend(fontsize=8.8, frameon=False, loc="upper right")
S.save(fig, "geometry", "ch11", "fig11-3.png")
