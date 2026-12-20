import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

# 图 7-1 非正规矩阵的瞬态增长
S.setup()
A = np.array([[0.9, 4.0], [0.0, 0.9]])
ks = np.arange(0, 46)
nrm = np.array([np.linalg.norm(np.linalg.matrix_power(A, int(k)), 2) for k in ks])
rho = np.max(np.abs(np.linalg.eigvals(A)))

fig, ax = S.canvas(6.4, 3.15)
ax.semilogy(ks, nrm, color=S.DEEP, lw=1.5, label=r"$\|A^k\|_2$")
ax.semilogy(ks, rho ** ks, color=S.GOLD, lw=1.2, ls=(0, (5, 3)),
            label=r"$\rho(A)^k=0.9^k$")
ax.axhline(1.0, color=S.GRAY, lw=0.7, ls=(0, (1.5, 3)))

kpk = int(np.argmax(nrm))
ax.plot([kpk], [nrm[kpk]], "o", ms=4.6, color=S.RED, zorder=5)
ax.annotate(r"$k=9$: $15.51$", xy=(kpk, nrm[kpk]), xytext=(14.0, 18.0),
            fontsize=8.6, color=S.INK,
            arrowprops=dict(arrowstyle="-|>", color=S.RED, lw=0.9,
                            shrinkA=1, shrinkB=2, mutation_scale=8))
ax.set_xlim(0, 45)
ax.set_ylim(0.2, 40)
ax.set_xlabel(r"$k$", fontsize=10.2)
ax.set_ylabel("范数（对数刻度）", fontsize=9.8)
ax.set_xticks([0, 5, 10, 15, 20, 25, 30, 35, 40, 45])
ax.tick_params(labelsize=8.2)
ax.legend(loc="upper right", frameon=False, fontsize=8.4, handlelength=1.8)
S.save(fig, "spectrum", "ch07", "fig07-1.png")
