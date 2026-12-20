# -*- coding: utf-8 -*-
"""图 11-3 交替最小二乘做矩阵补全：同一矩阵、同一采样下两个初值的误差曲线（仿真）。"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

n, r, p = 40, 3, 0.5


def make(seed):
    rng = np.random.default_rng(seed)
    U0 = rng.standard_normal((n, r))
    V0 = rng.standard_normal((n, r))
    return U0 @ V0.T


def als(M, mask, r, iters, seed, lam=1e-6):
    rng2 = np.random.default_rng(seed)
    U = rng2.standard_normal((n, r)) * 0.1
    V = rng2.standard_normal((n, r)) * 0.1
    hist = []
    I = np.eye(r)
    for _ in range(iters):
        for i in range(n):
            J = np.where(mask[i])[0]
            VJ = V[J]
            U[i] = np.linalg.solve(VJ.T @ VJ + lam * I, VJ.T @ M[i, J])
        for j in range(n):
            Ii = np.where(mask[:, j])[0]
            UI = U[Ii]
            V[j] = np.linalg.solve(UI.T @ UI + lam * I, UI.T @ M[Ii, j])
        hist.append(np.linalg.norm(U @ V.T - M) / np.linalg.norm(M))
    return np.array(hist)


M = make(20261221)
mask = np.random.default_rng(20261321).random((n, n)) < p
h_ok = als(M, mask, r, 60, seed=0)
h_bad = als(M, mask, r, 60, seed=21)
print("观测比例 %.3f，成功 %.2e，发散 %.2e" % (mask.mean(), h_ok[-1], h_bad[-1]))

fig, ax = S.canvas(6.6, 3.4)
k = np.arange(1, 61)
ax.semilogy(k, h_bad, color=S.RED, lw=1.4, label="初值 B：误差发散")
ax.semilogy(k, h_ok, color=S.GREEN, lw=1.5, label="初值 A：误差降至 $10^{-6}$")
ax.set_xlabel("交替最小二乘的迭代轮数 $k$")
ax.set_ylabel(r"相对误差 $\|X_k-M\|_F/\|M\|_F$")
ax.set_xlim(1, 60)
ax.set_ylim(3e-7, 1e2)
ax.legend(loc="center right", fontsize=9.2, frameon=True, facecolor="white",
          edgecolor="none", framealpha=0.92)
S.save(fig, "numerical", "ch11", "fig11-3.png")
