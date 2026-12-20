import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import matplotlib.pyplot as plt
import numpy as np

# 图 7-2 10 个点拟合 8 次多项式：L 曲线与滤波因子
rng = np.random.default_rng(3)
f = lambda t: 1.0 / (1.0 + t)
x = np.linspace(0, 1, 10)
y = f(x) + 0.01 * rng.normal(size=10)
A = np.vander(x, 9, increasing=True)
U, s, Vt = np.linalg.svd(A, full_matrices=False)
s2 = s ** 2

lam = np.logspace(-16, 3, 300)
res, nrm = [], []
for l in lam:
    c = Vt.T @ ((s / (s2 + l)) * (U.T @ y))
    res.append(np.linalg.norm(A @ c - y))
    nrm.append(np.linalg.norm(c))
res, nrm = np.array(res), np.array(nrm)

S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.9, 3.3))
fig.subplots_adjust(left=0.095, right=0.985, top=0.915, bottom=0.165, wspace=0.30)

ax = axes[0]
ax.loglog(nrm, res, "-", color=S.DEEP, lw=1.5)
for l in (1.0, 1e-4, 1e-12):
    c = Vt.T @ ((s / (s2 + l)) * (U.T @ y))
    ax.plot([np.linalg.norm(c)], [np.linalg.norm(A @ c - y)], "o", ms=4.4,
            color=S.GOLD, zorder=6)
ax.text(0.078, 0.43, r"$\lambda=1$", fontsize=8.8, color=S.GOLD, ha="left", va="center")
ax.text(2.35, 0.0105, r"$\lambda=10^{-4}$", fontsize=8.8, color=S.GOLD, ha="left", va="center")
ax.text(260, 0.046, r"$\lambda=10^{-12}$", fontsize=8.8, color=S.GOLD, ha="right", va="center")
ax.set_xlabel(r"解范数 $\|x_\lambda\|_2$")
ax.set_ylabel(r"残差 $\|Ax_\lambda-b\|_2$")
ax.set_title(r"(a) $L$ 曲线", fontsize=9.8, color=S.INK, pad=6)
ax.set_xlim(0.06, 1e4)
ax.set_ylim(3e-3, 3)

ax = axes[1]
for l, col, lab in [(1e-6, S.TEAL, r"$\lambda=10^{-6}$"),
                    (1e-4, S.DEEP, r"$\lambda=10^{-4}$"),
                    (1e-2, S.GOLD, r"$\lambda=10^{-2}$")]:
    ax.semilogy(np.arange(1, 10), s2 / (s2 + l), "o-", color=col, ms=4.0, lw=1.3, label=lab)
ax.set_xlabel(r"奇异值序号 $i$")
ax.set_ylabel(r"滤波因子 $\sigma_i^2/(\sigma_i^2+\lambda)$")
ax.set_xticks(range(1, 10))
ax.set_ylim(1e-6, 2.0)
ax.set_title("(b) 滤波因子", fontsize=9.8, color=S.INK, pad=6)
ax.legend(loc="lower left", frameon=False, fontsize=9.0)

S.save(fig, "numerical", "ch07", "fig07-2.png")
