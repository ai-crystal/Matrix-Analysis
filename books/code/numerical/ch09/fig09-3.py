# -*- coding: utf-8 -*-
"""图 9-3 三种途径得到的前 40 个奇异值的相对误差（数值计算，数据由公式构造）。"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

rng0 = np.random.default_rng(20261220)
m, n = 200, 100
Q1, _ = np.linalg.qr(rng0.standard_normal((m, m)))
Q2, _ = np.linalg.qr(rng0.standard_normal((n, n)))
sv = 10.0 ** (-0.25 * np.arange(n))          # sigma_i = 10^(-(i-1)/4)
A = Q1[:, :n] @ np.diag(sv) @ Q2.T
S_true = np.linalg.svd(A, compute_uv=False)


def rsvd_sigma(A, k, p, q, seed):
    rng = np.random.default_rng(seed)
    nn = A.shape[1]
    Om = rng.standard_normal((nn, k + p))
    Y = A @ Om
    for _ in range(q):
        Q, _ = np.linalg.qr(Y, mode="reduced")
        Y = A @ (A.T @ Q)
    Q, _ = np.linalg.qr(Y, mode="reduced")
    B = Q.T @ A
    return np.linalg.svd(B, compute_uv=False)[:k]


K, p = 40, 10
S0 = rsvd_sigma(A, K, p, 0, 20261220)
S1 = rsvd_sigma(A, K, p, 1, 20261220)
Sata = np.sqrt(np.maximum(np.linalg.eigvalsh(A.T @ A)[::-1], 0))[:K]
idx = np.arange(1, K + 1)

e0 = np.abs(S0 - S_true[:K]) / S_true[:K]
e1 = np.abs(S1 - S_true[:K]) / S_true[:K]
ea = np.abs(Sata - S_true[:K]) / S_true[:K]

fig, ax = S.canvas(6.6, 3.5)
ax.semilogy(idx, ea, color=S.RED, lw=1.3, marker="o", ms=2.6,
            label=r"对 $A^{\mathrm{T}}A$ 特征值开方")
ax.semilogy(idx, e0, color=S.GOLD, lw=1.3, marker="s", ms=2.4,
            label=r"随机化 SVD，$q=0$")
ax.semilogy(idx, e1, color=S.DEEP, lw=1.5, marker="^", ms=2.8,
            label=r"随机化 SVD，$q=1$")
ax.set_xlabel(r"奇异值序号 $i$")
ax.set_ylabel(r"相对误差 $|\tilde{\sigma}_i-\sigma_i|/\sigma_i$")
ax.set_xlim(1, K)
ax.set_ylim(1e-16, 1e3)
ax.set_xticks([1, 5, 10, 15, 20, 25, 30, 35, 40])
ax.legend(loc="lower right", frameon=False, fontsize=9.2, ncol=1)
ax.axvline(20, color=S.GRAY, lw=0.7, ls=":")
S.save(fig, "numerical", "ch09", "fig09-3.png")
