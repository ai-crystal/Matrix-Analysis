import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np


def lanczos(A, v0, k, reorth=True):
    """Lanczos 过程：返回三对角矩阵的对角元 alpha 与次对角元 beta。"""
    n = len(v0)
    Q = np.zeros((n, k + 1))
    Q[:, 0] = v0 / np.linalg.norm(v0)
    alpha, beta = [], []
    b = 0.0
    for j in range(k):
        w = A @ Q[:, j]
        if j > 0:
            w = w - b * Q[:, j - 1]
        a = Q[:, j] @ w
        w = w - a * Q[:, j]
        if reorth:
            w = w - Q[:, :j + 1] @ (Q[:, :j + 1].T @ w)
            w = w - Q[:, :j + 1] @ (Q[:, :j + 1].T @ w)
        b2 = np.linalg.norm(w)
        alpha.append(a)
        beta.append(b2)
        if b2 < 1e-13:
            break
        Q[:, j + 1] = w / b2
        b = b2
    return np.array(alpha), np.array(beta)


def ritz(alpha, beta, k):
    T = np.diag(alpha[:k]) + np.diag(beta[:k - 1], 1) + np.diag(beta[:k - 1], -1)
    return np.linalg.eigvalsh(T)


# 图 8-3 Lanczos：里茨值误差随步数变化
rng = np.random.default_rng(1)
n = 300
Q, _ = np.linalg.qr(rng.normal(size=(n, n)))
lam = np.concatenate(([10.0, 8.0], np.linspace(0.0, 1.0, n - 2)))
A = Q @ np.diag(lam) @ Q.T
kmax = 40
a, b = lanczos(A, rng.normal(size=n), kmax)
err_hi, err_lo = [], []
for k in range(1, kmax + 1):
    r = ritz(a, b, k)
    err_hi.append(abs(r[-1] - 10.0))
    err_lo.append(abs(r[0] - 0.0))

n2 = 100
L = np.diag(np.full(n2, 2.0)) + np.diag(np.full(n2 - 1, -1.0), 1) + np.diag(np.full(n2 - 1, -1.0), -1)
a2, b2 = lanczos(L, rng.normal(size=n2), kmax)
lam2 = np.linalg.eigvalsh(L)
err_lap = [abs(ritz(a2, b2, k)[-1] - lam2[-1]) for k in range(1, kmax + 1)]
print("outlier err_hi at k=10: %.2e  err_lo at k=10: %.2e k=40: %.2e" % (err_hi[9], err_lo[9], err_lo[-1]))
print("laplacian err_hi at k=10: %.2e k=40: %.2e" % (err_lap[9], err_lap[-1]))

ks = np.arange(1, kmax + 1)
floor = 1e-13
fig, ax = S.canvas(6.4, 3.5)
ax.semilogy(ks, np.maximum(err_hi, floor), "o-", color=S.DEEP, ms=3.0, lw=1.3, markevery=2,
            label="孤立的大特征值（10）")
ax.semilogy(ks, np.maximum(err_lo, floor), "s-", color=S.GOLD, ms=3.0, lw=1.3, markevery=2,
            label="密集谱的下端（0 附近）")
ax.semilogy(ks, np.maximum(err_lap, floor), "^-", color=S.TEAL, ms=3.2, lw=1.3, markevery=2,
            label="一维拉普拉斯矩阵（$n=100$）的最大特征值")
ax.set_xlim(0, 42)
ax.set_ylim(floor, 30)
ax.set_xlabel("Lanczos 步数 $k$")
ax.set_ylabel(r"里茨值与真特征值之差 $|\theta-\lambda|$")
ax.legend(loc="center right", frameon=False, fontsize=8.6, labelspacing=0.5)
S.save(fig, "numerical", "ch08", "fig08-3.png")
