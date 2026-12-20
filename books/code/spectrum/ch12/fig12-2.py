import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import math

# 图 12-2 尖峰协方差模型的 BBP 相变：仿真与理论曲线
p, n = 200, 800
g = p / n
rng = np.random.default_rng(7)


def mean_max_eig(theta, reps=100):
    out = []
    for _ in range(reps):
        Z = rng.standard_normal((p, n))
        Z[0] *= np.sqrt(1.0 + theta)
        out.append(np.linalg.eigvalsh(Z @ Z.T / n)[-1])
    return np.mean(out)


ths = np.concatenate([[0.0], np.linspace(0.1, 3.0, 16)])
sim = np.array([mean_max_eig(t) for t in ths])
tt = np.linspace(0, 3.2, 400)
edge = (1 + math.sqrt(g)) ** 2
th_c = math.sqrt(g)
theory = np.where(tt > th_c, (1 + tt) * (1 + g / np.maximum(tt, 1e-12)), edge)

fig, ax = S.canvas(6.6, 3.6)
ax.plot(tt, theory, color=S.DEEP, lw=1.6, label="理论曲线")
ax.plot(ths, sim, "o", color=S.RED, ms=4.4, mfc="white", mew=1.2,
        label=r"仿真均值（$p=200$，$n=800$，每个点 100 次重复）")
ax.axvline(th_c, color=S.GRAY, ls="--", lw=0.9)
ax.axhline(edge, color=S.GRAY, ls=":", lw=0.9)
ax.text(th_c + 0.05, 2.03, r"$\theta_c=\sqrt{\gamma}=0.5$", color=S.GRAY, fontsize=10.2)
ax.text(1.55, edge + 0.03, r"主体边缘 $(1+\sqrt{\gamma})^2=2.25$", color=S.GRAY, fontsize=10.2)
ax.set_xlabel(r"信号强度 $\theta$")
ax.set_ylabel("样本协方差最大特征值")
ax.set_xlim(-0.05, 3.2)
ax.set_ylim(1.95, 4.6)
ax.legend(loc="upper left", frameon=False)
S.save(fig, "spectrum", "ch12", "fig12-2.png")
