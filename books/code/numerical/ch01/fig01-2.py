import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import mpmath as mp
import matplotlib.pyplot as plt

# 图 1-2 灾难性抵消：直接公式与稳定公式的相对误差（双精度）
S.setup()
mp.mp.dps = 50

xs = np.logspace(-10, -0.5, 90)
rel_direct, rel_stable = [], []
for x in xs:
    exact = float(1 - mp.cos(mp.mpf(float(x))))
    d = 1.0 - np.cos(x)
    s = 2.0 * np.sin(x / 2.0) ** 2
    rel_direct.append(abs(d - exact) / exact)
    rel_stable.append(max(abs(s - exact) / exact, 2e-17))

fig, ax = S.canvas(6.6, 3.3)
ax.loglog(xs, rel_direct, color=S.DEEP, lw=1.5, label=r"直接算 $1-\cos x$")
ax.loglog(xs, rel_stable, color=S.GOLD, lw=1.5, ls=(0, (5, 2)),
          label=r"改用 $2\sin^2(x/2)$")
ax.axhline(2.0 ** -52, color=S.GRAY, lw=0.8, ls=(0, (2, 2)), zorder=1)
ax.text(1.6e-10, 4.5e-16, r"机器精度 $2^{-52}$", fontsize=7.8, color=S.GRAY)
ax.axvline(1e-8, color=S.RED, lw=0.7, ls=(0, (3, 2)), zorder=1)
ax.annotate("$x=10^{-8}$：直接算得 0，\n相对误差 100%",
            xy=(1e-8, 1.0), xytext=(3.5e-7, 0.25), fontsize=7.6, color=S.RED,
            ha="left", va="center",
            arrowprops=dict(arrowstyle="-|>", color=S.RED, lw=0.8,
                            shrinkA=1.5, shrinkB=2.5, mutation_scale=8))
ax.set_xlim(1e-10, 0.3)
ax.set_ylim(1e-17, 40.0)
ax.set_xlabel(r"$x$", fontsize=10.5)
ax.set_ylabel("相对误差", fontsize=10.5)
ax.tick_params(labelsize=8.4)
ax.legend(frameon=False, fontsize=8.4, loc="upper right", handlelength=1.8,
          bbox_to_anchor=(0.99, 0.80), borderaxespad=0.4)

S.save(fig, "numerical", "ch01", "fig01-2.png")
