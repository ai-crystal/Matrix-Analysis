import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

# 图 5-2 平行分析：真实特征值与随机数据的特征值基准（仿真）
real = np.array([3.844, 1.756, 0.5, 0.5, 0.5, 0.3, 0.3, 0.3])
rng = np.random.default_rng(20261220)
n, p, reps = 500, 8, 1000
ev = np.empty((reps, p))
for r in range(reps):
    Z = rng.standard_normal((n, p))
    ev[r] = np.linalg.eigvalsh(np.corrcoef(Z, rowvar=False))[::-1]
p95 = np.percentile(ev, 95, axis=0)
mean = ev.mean(axis=0)
k = np.arange(1, 9)

fig, ax = S.canvas(6.6, 3.3)
ax.plot(k, real, "-o", color=S.DEEP, ms=5.4, mec="white", mew=0.8, lw=1.5, label="真实数据的特征值", zorder=5)
ax.plot(k, p95, "--^", color=S.GOLD, ms=4.8, mec="white", mew=0.6, lw=1.1,
        label="随机数据特征值的 95% 分位", zorder=4)
ax.plot(k, mean, ":s", color=S.GRAY, ms=3.8, mec="white", mew=0.5, lw=1.0,
        label="随机数据特征值的均值", zorder=3)
ax.annotate(r"$\lambda_2=1.756$ 高于基准 1.161", xy=(2, 1.756), xytext=(3.05, 2.45),
            fontsize=9.0, color=S.INK, arrowprops=dict(arrowstyle="-|>", color=S.GRAY, lw=0.8))
ax.annotate(r"$\lambda_3=0.5$ 低于基准 1.103", xy=(3, 0.5), xytext=(4.55, 0.60),
            fontsize=9.0, color=S.INK, arrowprops=dict(arrowstyle="-|>", color=S.GRAY, lw=0.8))
ax.set_xlim(0.55, 8.45)
ax.set_ylim(0, 4.15)
ax.set_xticks(k)
ax.set_xlabel("主成分序号 $k$")
ax.set_ylabel("特征值")
ax.legend(loc="upper right", frameon=False, handlelength=2.1, borderaxespad=0.4)

S.save(fig, "pca", "ch05", "fig05-2.png")
