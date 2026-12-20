import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

# 图 8-3 马琴科-帕斯图尔分布：样本协方差特征值的直方图与理论曲线
S.setup()
rng = np.random.default_rng(7)
p, n = 400, 800
gamma = p / n
X = rng.standard_normal((n, p))
Smat = X.T @ X / n
ev = np.linalg.eigvalsh(Smat)

a = (1 - np.sqrt(gamma)) ** 2
b = (1 + np.sqrt(gamma)) ** 2
xs = np.linspace(a, b, 400)
dens = np.sqrt(np.maximum((b - xs) * (xs - a), 0)) / (2 * np.pi * xs * gamma)

fig, ax = S.canvas(6.4, 3.15)
ax.hist(ev, bins=46, range=(0, 3.2), density=True, color=S.DEEP_XL, edgecolor=S.DEEP_L,
        linewidth=0.6, label="样本特征值直方图")
ax.plot(xs, dens, color=S.DEEP, lw=1.6, label=r"$f_\gamma(x)$，式 (8.9)")
ax.axvline(a, color=S.RED, lw=0.9, ls=(0, (4, 3)))
ax.axvline(b, color=S.RED, lw=0.9, ls=(0, (4, 3)))
ax.axvline(1.0, color=S.GRAY, lw=0.8, ls=(0, (1.5, 3)))

ax.text(a + 0.06, 1.45, r"$a=0.0858$", fontsize=8.2, color=S.RED)
ax.text(b - 0.06, 1.45, r"$b=2.9142$", fontsize=8.2, color=S.RED, ha="right")
ax.text(1.04, 1.10, "总体特征值 1", fontsize=8.0, color=S.GRAY)
ax.annotate("最大样本特征值 2.86", xy=(ev[-1], 0.02), xytext=(1.55, 0.75),
            fontsize=8.2, color=S.INK,
            arrowprops=dict(arrowstyle="-|>", color=S.INK, lw=0.8, shrinkB=1,
                            mutation_scale=8))
ax.set_xlim(0, 3.3)
ax.set_ylim(0, 1.55)
ax.set_xlabel("特征值", fontsize=9.8)
ax.set_ylabel("密度", fontsize=9.8)
ax.tick_params(labelsize=8.4)
ax.legend(loc="upper center", frameon=False, fontsize=8.0, handlelength=1.5,
          bbox_to_anchor=(0.56, 1.03))
S.save(fig, "spectrum", "ch08", "fig08-3.png")
