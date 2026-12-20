import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import scipy.linalg as la

# 图 11-3 图上的热扩散：路径图上 e^{-tL} 作用在一端附近的热源上
n = 12
L = np.zeros((n, n))
for i in range(n - 1):
    L[i, i] += 1
    L[i + 1, i + 1] += 1
    L[i, i + 1] -= 1
    L[i + 1, i] -= 1
e = np.zeros(n)
e[5] = 1.0                       # 第 6 个节点上的单位热源

fig, ax = S.canvas(6.6, 3.6)
for t, c, m in [(0.05, S.DEEP, "o"), (0.3, S.TEAL, "s"), (1.0, S.GREEN, "^"),
                (3.0, S.GOLD, "D"), (8.0, S.RED, "v")]:
    h = la.expm(-t * L) @ e
    ax.plot(range(1, n + 1), h, color=c, marker=m, ms=4.6, lw=1.3,
            label="$t=%.2g$" % t)
ax.set_xlabel("节点编号 $i$")
ax.set_ylabel("热量 $h_i$")
ax.set_xticks(range(1, n + 1))
ax.set_xlim(0.4, 12.6)
ax.set_ylim(-0.02, 1.22)
ax.legend(loc="upper right", frameon=False, ncol=5, columnspacing=1.0,
          handlelength=1.6, fontsize=9.6)
S.save(fig, "spectrum", "ch11", "fig11-3.png")
