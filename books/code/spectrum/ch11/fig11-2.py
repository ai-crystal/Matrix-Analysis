import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import scipy.linalg as la
import math


def taylor(A, k):
    n = A.shape[0]
    S = np.eye(n)
    T = np.eye(n)
    for j in range(1, k + 1):
        T = T @ A / j
        S = S + T
    return S


def scaling_squaring(A, k=12, thr=0.5):
    nA = np.linalg.norm(A, 2)
    s = max(0, int(math.ceil(math.log2(max(nA, 1e-16) / thr))))
    B = A / 2 ** s
    E = taylor(B, k)
    for _ in range(s):
        E = E @ E
    return E


# 图 11-2 直接截断 Taylor 级数与缩放平方法的误差比较
w = np.linspace(0.5, 12.0, 47)
err = {8: [], 12: [], 16: [], "ss": []}
for wi in w:
    A = np.array([[0.0, -wi], [wi, 0.0]])
    ex = la.expm(A)
    for k in (8, 12, 16):
        err[k].append(la.norm(taylor(A, k) - ex, 2))
    err["ss"].append(la.norm(scaling_squaring(A) - ex, 2))

fig, ax = S.canvas(6.6, 3.5)
ax.semilogy(w, err[8], color=S.GOLD, lw=1.4, label=r"直接求和 $k=8$")
ax.semilogy(w, err[12], color=S.RED, lw=1.4, label=r"直接求和 $k=12$")
ax.semilogy(w, err[16], color=S.TEAL, lw=1.4, label=r"直接求和 $k=16$")
ax.semilogy(w, err["ss"], color=S.DEEP, lw=1.5, ls="--", marker="o", ms=3.6,
            markevery=3, label=r"缩放平方法（$k=12$）")
ax.set_xlabel(r"矩阵范数 $\|A\|_2=\omega$")
ax.set_ylabel(r"误差 $\|S-\exp(A)\|_2$（对数刻度）")
ax.set_xlim(0, 12.5)
ax.set_ylim(1e-17, 1e6)
ax.set_xticks(range(0, 13, 2))
ax.legend(loc="upper left", frameon=False, fontsize=9.8)
S.save(fig, "spectrum", "ch11", "fig11-2.png")
