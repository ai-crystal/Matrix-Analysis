# -*- coding: utf-8 -*-
"""图 10-2 不同条件数下共轭梯度的 A-范数误差随迭代次数的下降（数值计算/仿真）。"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np


def cg_diag(kappa, n=100, maxit=120, seed=20261220):
    d = np.logspace(0, np.log10(kappa), n)     # 对角元几何分布，从 1 到 kappa
    b = np.random.default_rng(seed).standard_normal(n)
    xs = b / d
    x = np.zeros(n)
    r = b - d * x
    p = r.copy()
    rs = r @ r
    e0 = np.sqrt(np.sum(d * (x - xs) ** 2))
    hist = [1.0]
    for it in range(1, maxit + 1):
        Ap = d * p
        a = rs / (p @ Ap)
        x = x + a * p
        r = r - a * Ap
        rsn = r @ r
        hist.append(np.sqrt(np.sum(d * (x - xs) ** 2)) / e0)
        if np.sqrt(rsn) < 1e-14:
            break
        p = r + (rsn / rs) * p
        rs = rsn
    return np.array(hist)


fig, ax = S.canvas(6.6, 3.5)
colors = {10: S.GOLD, 100: S.TEAL, 1000: S.DEEP}
for kappa in (10, 100, 1000):
    h = cg_diag(kappa)
    k = np.arange(len(h))
    ax.semilogy(k, h, color=colors[kappa], lw=1.5, label="条件数 %d" % kappa)
    print("kappa=%d: 迭代 %d 步，最后一项 %.2e" % (kappa, len(h) - 1, h[-1]))

ax.set_xlabel(r"迭代次数 $k$")
ax.set_ylabel(r"相对误差 $\|x_k-x^*\|_A/\|x_0-x^*\|_A$")
ax.set_xlim(0, 120)
ax.set_ylim(1e-16, 2)
ax.legend(loc="lower left", fontsize=9.2, frameon=True, facecolor="white",
          edgecolor="none", framealpha=0.92)
S.save(fig, "numerical", "ch10", "fig10-2.png")
