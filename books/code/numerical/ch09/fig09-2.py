# -*- coding: utf-8 -*-
"""图 9-2 对 A^T A 做幂法估计最大奇异值的收敛（数值计算，数据由公式构造）。"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

rng0 = np.random.default_rng(20261220)
m, n = 200, 100
Q1, _ = np.linalg.qr(rng0.standard_normal((m, m)))
Q2, _ = np.linalg.qr(rng0.standard_normal((n, n)))
sv = 10.0 ** (-0.25 * np.arange(n))
A = Q1[:, :n] @ np.diag(sv) @ Q2.T
S_true = np.linalg.svd(A, compute_uv=False)
s1, s2 = S_true[0], S_true[1]

rng = np.random.default_rng(20261221)
v = rng.standard_normal(n)
v /= np.linalg.norm(v)
errs = []
for it in range(0, 31):
    w = A.T @ (A @ v)
    v = w / np.linalg.norm(w)
    est = np.sqrt(v @ (A.T @ (A @ v)))
    errs.append(abs(est - s1) / s1)
errs = np.array(errs)
it = np.arange(0, 31)

fig, ax = S.canvas(6.6, 3.4)
ax.semilogy(it, errs, color=S.DEEP, lw=1.5, marker="o", ms=2.6,
            label=r"幂法估计的相对误差")
# 瑞利商误差的收敛因子为 (sigma_2/sigma_1)^4
rate = (s2 / s1) ** 4
k0 = 6
c = errs[k0] / (rate ** k0)
ax.semilogy(it[k0:], c * rate ** it[k0:], color=S.GOLD, lw=1.1, ls="--",
            label=r"参考斜率 $(\sigma_2/\sigma_1)^{4k}$")
ax.set_xlabel(r"迭代次数 $k$")
ax.set_ylabel(r"$|\tilde{\sigma}_1-\sigma_1|/\sigma_1$")
ax.set_xlim(0, 30)
ax.set_ylim(1e-16, 1)
ax.legend(loc="upper right", frameon=False, fontsize=9.4)
S.save(fig, "numerical", "ch09", "fig09-2.png")
