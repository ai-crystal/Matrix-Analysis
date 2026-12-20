import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

# 图 10-3 截断误差：谱范数误差等于下一个奇异值，弗罗贝尼乌斯误差是尾部的平方和
n = 12
sig = 3.0 * 0.62 ** np.arange(n)          # 人为给定的奇异值，按公式生成
k = np.arange(0, n)
spec_err = np.array([sig[i] for i in k])
fro_err = np.array([np.sqrt(np.sum(sig[i:] ** 2)) for i in k])

fig, ax = S.canvas(6.6, 3.5)
ax.semilogy(np.arange(1, n + 1), sig, "o", color=S.DEEP, ms=5.5, label=r"奇异值 $\sigma_i$")
ax.semilogy(k, spec_err, "-", color=S.RED, lw=1.5, marker="s", ms=4.2,
            label=r"谱范数误差 $\|A-A_k\|_2$")
ax.semilogy(k, fro_err, "--", color=S.TEAL, lw=1.5, marker="^", ms=4.2,
            label=r"弗罗贝尼乌斯误差 $\|A-A_k\|_F$")
ax.set_xlabel("截断秩 $k$（散点为奇异值序号 $i$）")
ax.set_ylabel("误差（对数刻度）")
ax.set_xlim(-0.4, 12.4)
ax.set_ylim(5e-3, 10)
ax.set_xticks(range(0, 13, 2))
ax.legend(loc="lower left", frameon=False)
S.save(fig, "spectrum", "ch10", "fig10-3.png")
