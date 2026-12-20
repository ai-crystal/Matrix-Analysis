import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

# 图 5-3 纯噪声数据的特征值分布与马琴科-帕斯图尔分布（仿真）
rng = np.random.default_rng(20261220)
n, p = 1000, 200
Z = rng.standard_normal((n, p))
C = np.corrcoef(Z, rowvar=False)
w = np.linalg.eigvalsh(C)
gam = p / n
a, b = (1 - np.sqrt(gam)) ** 2, (1 + np.sqrt(gam)) ** 2

fig, ax = S.canvas(6.6, 3.45)
fig.subplots_adjust(bottom=0.30)
ax.axvspan(1.0, 2.78, color=S.GOLD_L, alpha=0.35, lw=0, zorder=0)
ax.hist(w, bins=40, density=True, color=S.DEEP_XL, edgecolor=S.DEEP_L, lw=0.6,
        label="仿真得到的 200 个特征值", zorder=2)
x = np.linspace(a, b, 500)
dens = np.sqrt(np.maximum((b - x) * (x - a), 0)) / (2 * np.pi * gam * x)
ax.plot(x, dens, color=S.DEEP, lw=1.6, label="马琴科-帕斯图尔密度", zorder=4)
ax.axvline(1.0, color=S.GOLD, lw=1.2, ls=(0, (5, 3)), zorder=3, label=r"凯泽门槛 $\lambda=1$")
ax.axvline(b, color=S.RED, lw=0.9, ls=(0, (2, 2)), zorder=3)
ax.text(b + 0.06, 1.02, "理论上界\n" r"$(1+\sqrt{\gamma})^2=2.094$", ha="left", va="top",
        fontsize=9.0, color=S.RED, linespacing=1.5)
ax.annotate(r"$\lambda>1$ 的区域里有 89 个特征值", xy=(1.55, 0.52), xytext=(1.16, 0.86),
            fontsize=9.2, color=S.INK, arrowprops=dict(arrowstyle="-|>", color=S.GRAY, lw=0.8))
ax.set_xlim(0.15, 2.78)
ax.set_ylim(0, 1.08)
ax.set_xlabel("特征值")
ax.set_ylabel("密度")
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.20), ncol=2, frameon=False,
          handlelength=2.0, columnspacing=1.4)

S.save(fig, "pca", "ch05", "fig05-3.png")
