import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
from scipy.special import betainc

# 图 11-1 单位球中赤道带 |x1| <= a 的体积比例（由公式计算，不完全 Beta 函数）
fig, ax = S.canvas(5.9, 3.1)
n = np.unique(np.round(np.logspace(np.log10(2), np.log10(2000), 300)).astype(int))
n_fine = np.logspace(np.log10(2), np.log10(2000), 500)

for a, c, lab, ytxt in [(0.2, S.DEEP, r"$|x_1|\leq 0.2$", 0.975),
                        (0.1, S.GOLD, r"$|x_1|\leq 0.1$", 0.895),
                        (0.05, S.TEAL, r"$|x_1|\leq 0.05$", 0.815)]:
    f = betainc(0.5, (n_fine + 1) / 2.0, a * a)
    ax.plot(n_fine, f, color=c, lw=1.8)
    ax.text(2.3, ytxt, lab, color=c, fontsize=9.6, ha="left", va="top")

# 标注 n=1000、a=0.1 的点
f1000 = betainc(0.5, (1000 + 1) / 2.0, 0.1 ** 2)
ax.plot([1000], [f1000], "o", ms=4.6, color=S.GOLD, zorder=5)

ax.set_xscale("log")
ax.set_xlim(2, 2000)
ax.set_ylim(0, 1.04)
ax.set_xlabel("维数 $n$（对数刻度）")
ax.set_ylabel("体积比例")
S.save(fig, "geometry", "ch11", "fig11-1.png")
