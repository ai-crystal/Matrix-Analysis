import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import matplotlib.pyplot as plt
import numpy as np
import mpmath as mp

# 图 7-1 范德蒙矩阵：条件数与条件数的平方，以及两种解法的实际误差
mp.mp.dps = 80
rng = np.random.default_rng(3)
f = lambda t: 1.0 / (1.0 + t)
degrees = np.arange(1, 12)
condA, condA2, errN, errQ = [], [], [], []


def ref_solve(A, y):
    """用 80 位十进制精度解正规方程，作为参照。"""
    m, n = A.shape
    Am = mp.matrix(m, n)
    ym = mp.matrix(y)
    for i in range(m):
        for j in range(n):
            Am[i, j] = mp.mpf(float(A[i, j]))
    cm = mp.lu_solve(Am.T * Am, Am.T * ym)
    return np.array([float(v) for v in cm])


for d in degrees:
    xx = np.linspace(0, 1, d + 2)
    A = np.vander(xx, d + 1, increasing=True)
    y = f(xx) + 0.01 * rng.normal(size=len(xx))
    Q, R = np.linalg.qr(A)
    cq = np.linalg.solve(R, Q.T @ y)
    cn = np.linalg.solve(A.T @ A, A.T @ y)
    ref = ref_solve(A, y)
    ca = np.linalg.cond(A)
    condA.append(ca)
    condA2.append(ca ** 2)
    errN.append(np.linalg.norm(cn - ref) / np.linalg.norm(ref))
    errQ.append(np.linalg.norm(cq - ref) / np.linalg.norm(ref))

S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.9, 3.3))
fig.subplots_adjust(left=0.085, right=0.985, top=0.915, bottom=0.165, wspace=0.33)

ax = axes[0]
ax.semilogy(degrees, condA, "o-", color=S.DEEP, ms=3.6, lw=1.3, label=r"$\kappa(A)$")
ax.semilogy(degrees, condA2, "s-", color=S.GOLD, ms=3.4, lw=1.3,
            label=r"$\kappa(A^{\mathsf{T}}A)$")
ax.axhline(1.0 / 2.220446049250313e-16, color=S.RED, lw=0.9, ls="--")
ax.text(1.0, 1.6e14, "双精度 $1/\\varepsilon\\approx4.5\\times10^{15}$", fontsize=8.6,
        color=S.RED, ha="left", va="bottom")
ax.set_xlim(0.6, 11.4)
ax.set_ylim(1, 3e18)
ax.set_xticks([1, 3, 5, 7, 9, 11])
ax.set_xlabel("多项式次数 $d$")
ax.set_ylabel("条件数")
ax.legend(loc="lower right", frameon=False, fontsize=9.0)
ax.set_title("(a) 条件数被平方", fontsize=9.8, color=S.INK, pad=6)

ax = axes[1]
ax.semilogy(degrees, errN, "o-", color=S.RED, ms=3.6, lw=1.3, label="正规方程")
ax.semilogy(degrees, errQ, "s-", color=S.DEEP, ms=3.4, lw=1.3, label="QR 分解")
ax.set_xlim(0.6, 11.4)
ax.set_ylim(5e-17, 30)
ax.set_xticks([1, 3, 5, 7, 9, 11])
ax.set_xlabel("多项式次数 $d$")
ax.set_ylabel("系数的相对误差")
ax.legend(loc="upper left", frameon=False, fontsize=9.0)
ax.set_title("(b) 两种解法的实际误差", fontsize=9.8, color=S.INK, pad=6)

S.save(fig, "numerical", "ch07", "fig07-1.png")
