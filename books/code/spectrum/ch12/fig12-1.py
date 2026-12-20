import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import math

# 图 12-1 尖峰模型下的样本特征值分布：主体与离群点
p, n = 200, 800
g = p / n
theta = 1.5
rng = np.random.default_rng(11)
vals = []
for _ in range(150):
    Z = rng.standard_normal((p, n))
    Z[0] *= np.sqrt(1.0 + theta)
    vals.append(np.linalg.eigvalsh(Z @ Z.T / n))
vals = np.concatenate(vals)

a = (1 - math.sqrt(g)) ** 2
b = (1 + math.sqrt(g)) ** 2
x = np.linspace(a, b, 400)
dens = np.sqrt((b - x) * (x - a)) / (2 * math.pi * g * x)

fig, ax = S.canvas(6.6, 3.5)
cnt, bins, _ = ax.hist(vals, bins=90, range=(0.1, 3.1), color=S.DEEP_XL, ec=S.DEEP_L, lw=0.5)
bw = bins[1] - bins[0]
ax.plot(x, dens * len(vals) * bw, color=S.DEEP, lw=1.6, label="马琴科-帕斯图尔密度")
ax.axvline(b, color=S.GRAY, ls="--", lw=0.9, label=r"主体边缘 $(1+\sqrt{\gamma})^2=2.25$")
lam = (1 + theta) * (1 + g / theta)
ax.annotate("离群特征值\n$(1+\\theta)(1+\\gamma/\\theta)\\approx2.92$",
            xy=(lam, 40), xytext=(2.02, 520), fontsize=10.2, color=S.RED,
            arrowprops=dict(arrowstyle="->", color=S.RED, lw=0.9))
ax.set_xlabel("样本协方差矩阵的特征值")
ax.set_ylabel("频数")
ax.set_xlim(0.05, 3.12)
ax.set_ylim(0, 900)
ax.legend(loc="upper right", frameon=False)
S.save(fig, "spectrum", "ch12", "fig12-1.png")
