import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

# 图 3-2 希尔伯特矩阵的条件数随阶数增长（双精度，numpy 计算）
S.setup()
ns = np.arange(1, 13)
conds = []
for n in ns:
    H = np.array([[1.0 / (i + j + 1) for j in range(n)] for i in range(n)])
    conds.append(np.linalg.cond(H, 2))
conds = np.array(conds)

fig, ax = S.canvas(6.4, 3.4)
ax.semilogy(ns, conds, color=S.DEEP, lw=1.5, marker="o", ms=4.6,
            mfc="white", mew=1.2, zorder=4, label=r"$\kappa_2(H_n)$")
ax.axhline(1.0 / 2.220446049250313e-16, color=S.RED, lw=0.9, ls=(0, (5, 3)),
           zorder=1)
ax.text(1.15, 1.0 / 2.220446049250313e-16 * 1.8,
        r"$1/\varepsilon\approx4.5\times10^{15}$：舍入误差淹没最小的奇异值",
        fontsize=7.6, color=S.RED, ha="left", va="bottom")

ax.annotate("$n=10$：$\\kappa_2\\approx1.60\\times10^{13}$",
            xy=(10, conds[9]), xytext=(4.3, 2.5e14), fontsize=8.0, color=S.DEEP,
            ha="left", va="center",
            arrowprops=dict(arrowstyle="-|>", color=S.DEEP, lw=0.8,
                            shrinkA=2, shrinkB=3, mutation_scale=8))
ax.annotate("$n=12$：$1.81\\times10^{16}$",
            xy=(12, conds[11]), xytext=(7.7, 3.0e17), fontsize=8.0, color=S.DEEP,
            ha="left", va="center",
            arrowprops=dict(arrowstyle="-|>", color=S.DEEP, lw=0.8,
                            shrinkA=2, shrinkB=3, mutation_scale=8))

ax.text(1.5, 2.5e9, "每加 2 阶，条件数约增大 1000 倍", fontsize=8.0,
        color=S.GRAY, ha="left", va="center")

ax.set_xlim(0.6, 12.6)
ax.set_ylim(0.6, 1e20)
ax.set_xticks(range(2, 13, 2))
ax.set_xlabel(r"阶数 $n$", fontsize=10.0)
ax.set_ylabel(r"条件数 $\kappa_2(H_n)$", fontsize=10.0)
ax.tick_params(labelsize=8.4)
ax.legend(loc="upper left", frameon=False, fontsize=8.4, handlelength=1.8,
          bbox_to_anchor=(0.015, 0.98))

S.save(fig, "numerical", "ch03", "fig03-2.png")
