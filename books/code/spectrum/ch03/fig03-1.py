import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 3-1 奇异值衰减曲线与截断误差曲线
S.setup()

n = 12
H = np.array([[1.0 / (i + j + 1) for j in range(n)] for i in range(n)])
sh = np.linalg.svd(H, compute_uv=False)

rng = np.random.default_rng(0)
m = 30
Sig = np.zeros((m, m))
Sig[0, 0], Sig[1, 1], Sig[2, 2] = 20.0, 12.0, 6.0
Q1, _ = np.linalg.qr(rng.standard_normal((m, m)))
Q2, _ = np.linalg.qr(rng.standard_normal((m, m)))
A = 0.2 * rng.standard_normal((m, m)) + Q1 @ Sig @ Q2.T
sa = np.linalg.svd(A, compute_uv=False)

fig, axes = plt.subplots(1, 2, figsize=(6.8, 2.85))

ax = axes[0]
ax.semilogy(np.arange(1, n + 1), sh, marker="o", ms=3.6, color=S.DEEP, lw=1.2,
            label="Hilbert 12x12")
ax.semilogy(np.arange(1, m + 1), sa, marker="s", ms=2.8, color=S.GOLD, lw=1.0,
            label="30x30 noise + rank 3")
ax.set_xlim(0, 31)
ax.set_ylim(1e-17, 2e3)
ax.set_xlabel(r"序号 $k$", fontsize=9.5)
ax.set_ylabel(r"$\sigma_k$", fontsize=9.5)
ax.legend(frameon=False, fontsize=7.6, loc="lower right", handlelength=1.6)
ax.set_xticks([1, 5, 10, 15, 20, 25, 30])
ax.tick_params(labelsize=8.0)

ax = axes[1]
ks = np.arange(0, 13)
e2 = sa[ks] / sa[0]
ef = np.sqrt(np.cumsum(sa[::-1] ** 2)[::-1]) / np.sqrt(np.sum(sa ** 2))
ef = ef[ks]
ax.semilogy(ks, e2, marker="o", ms=3.6, color=S.DEEP, lw=1.2,
            label=r"$\|A-A_k\|_2\,/\,\sigma_1$")
ax.semilogy(ks, ef, marker="^", ms=3.8, color=S.GOLD, lw=1.2,
            label=r"$\|A-A_k\|_F\,/\,\|A\|_F$")
ax.axvline(3, color=S.RED, lw=0.8, ls=(0, (4, 3)), zorder=1)
ax.text(3.25, 0.6, "k = 3", fontsize=7.8, color=S.RED)
ax.set_xlim(0, 12.3)
ax.set_ylim(5e-4, 2)
ax.set_xlabel(r"截断阶数 $k$", fontsize=9.5)
ax.set_ylabel("相对误差", fontsize=9.5)
ax.legend(frameon=False, fontsize=7.6, loc="lower left", handlelength=1.6)
ax.set_xticks(range(0, 13, 2))
ax.tick_params(labelsize=8.0)

fig.tight_layout(pad=0.4, w_pad=1.2)
S.save(fig, "spectrum", "ch03", "fig03-1.png")
