import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import scipy.linalg as la

# 图 10-2 外尔不等式：扰动前后的奇异值
rng = np.random.default_rng(3)
Q1, _ = la.qr(rng.standard_normal((6, 6)))
Q2, _ = la.qr(rng.standard_normal((6, 6)))
sig = np.array([7.0, 5.2, 4.1, 3.0, 1.8, 0.6])
A = Q1 @ np.diag(sig) @ Q2.T
N = rng.standard_normal((6, 6))
N = N / np.linalg.norm(N, 2)
E = 0.9 * N
normE = np.linalg.norm(E, 2)
sA = la.svdvals(A)
sB = la.svdvals(A + E)

fig, ax = S.canvas(6.6, 3.5)
for i in range(6):
    ax.plot([i + 1, i + 1], [sA[i] - normE, sA[i] + normE], color=S.LGRAY, lw=7.5,
            solid_capstyle="round", zorder=1)
ax.plot(range(1, 7), sA, "o", color=S.DEEP, ms=6.5, zorder=4,
        label=r"A 的奇异值 $\sigma_i(A)$")
ax.plot(range(1, 7), sB, "s", mfc="white", mec=S.RED, ms=6.0, mew=1.4, zorder=5,
        label=r"$A+E$ 的奇异值 $\sigma_i(A+E)$")

ax.set_xticks(range(1, 7))
ax.set_xlabel("奇异值序号 $i$")
ax.set_ylabel("奇异值大小")
ax.set_xlim(0.4, 6.6)
ax.set_ylim(0, 8.3)
ax.legend(loc="upper right", frameon=False)
ax.text(0.55, 0.5, r"灰色竖条：$\sigma_i(A)\pm\|E\|_2$，这里 $\|E\|_2=0.9$",
        color=S.GRAY, fontsize=10.5)
S.save(fig, "spectrum", "ch10", "fig10-2.png")
