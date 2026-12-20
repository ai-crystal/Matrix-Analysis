import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

# 图 4-2 求和的顺序：float32 下逐项相加与 numpy 成对求和的相对误差（数值实验）
S.setup()
n_max = 100000
arr = np.full(n_max, np.float32(0.1), dtype=np.float32)
ns = np.unique(np.round(np.logspace(1, 5, 400)).astype(int))
ns = ns[ns <= n_max]

# 逐项顺序相加：cumsum 在 float32 中就是从头到尾的累加
cs = np.cumsum(arr, dtype=np.float32)
rel_naive = np.abs(cs[ns - 1].astype(np.float64) - ns * 0.1) / (ns * 0.1)
# numpy.sum 采用成对求和
rel_pair = np.array([abs(float(arr[:n].sum()) - n * 0.1) / (n * 0.1) for n in ns])

fig, ax = S.canvas(6.5, 3.5)
ax.loglog(ns, np.maximum(rel_naive, 2e-9), color=S.DEEP, lw=1.5,
          label="逐项顺序相加（float32）")
ax.loglog(ns, np.maximum(rel_pair, 2e-9), color=S.GOLD, lw=1.5,
          label="成对求和（numpy.sum，float32）")
ax.axhline(2.0 ** -24, color=S.GRAY, lw=0.8, ls=(0, (3, 2)), zorder=1,
           label=r"float32 的 $u=2^{-24}\approx6.0\times10^{-8}$")

ax.text(3.0e3, 7.0e-3, "逐项相加：误差随 $n$ 线性增长", fontsize=8.0, color=S.DEEP,
        ha="left", va="center")
ax.text(3.0e3, 2.0e-3, "成对求和：误差停在 $u$ 附近", fontsize=8.0, color=S.GOLD,
        ha="left", va="center")

ax.set_xlim(8, 1.5e5)
ax.set_ylim(2e-9, 3e-2)
ax.set_xlabel(r"求和项数 $n$（每项都是 float32 的 0.1）", fontsize=9.6)
ax.set_ylabel("相对误差", fontsize=10.0)
ax.tick_params(labelsize=8.4)
ax.legend(loc="upper left", frameon=False, fontsize=7.8, handlelength=1.8,
          bbox_to_anchor=(0.01, 0.995), borderaxespad=0.2)

S.save(fig, "numerical", "ch04", "fig04-2.png")
