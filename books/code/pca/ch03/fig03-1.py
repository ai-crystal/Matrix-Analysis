import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 3-1 两个方向上的投影方差与重构误差（仿真数据，样本协方差恰为 S）
rng = np.random.default_rng(21)
n = 150
S0 = np.array([[4.0, 3.0], [3.0, 9.0]])
w, V = np.linalg.eigh(S0)
i1 = int(np.argmax(w))
lam1, lam2 = w[i1], w[1 - i1]
u1 = V[:, i1] * (1 if V[1, i1] > 0 else -1)

Z = rng.standard_normal((n, 2))
Z -= Z.mean(axis=0)
L = np.linalg.cholesky(Z.T @ Z / (n - 1))
Z = Z @ np.linalg.inv(L).T
X = Z @ (V @ np.diag(np.sqrt(w)) @ V.T)

dirs = [(u1, S.GOLD, "(a) 沿 $u_1$ 投影", "a"), (np.array([1.0, 0.0]), S.TEAL, "(b) 沿 $e_1$ 投影", "b")]
S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.8, 3.55))
fig.subplots_adjust(left=0.065, right=0.985, top=0.97, bottom=0.14, wspace=0.18)

for ax, (u, col, cap, tag) in zip(axes, dirs):
    ax.plot(X[:, 0], X[:, 1], "o", ms=3.4, color=S.DEEP_L, alpha=0.5, mec="none", zorder=2)
    proj = X @ u
    P = np.outer(proj, u)
    for i in range(n):
        ax.plot([X[i, 0], P[i, 0]], [X[i, 1], P[i, 1]], color=S.GRAY, lw=0.45, alpha=0.45, zorder=1)
    ax.plot(P[:, 0], P[:, 1], "o", ms=3.0, color=col, alpha=0.9, mec="none", zorder=4)
    t = np.array([-12, 12])
    ax.plot(t * u[0], t * u[1], color=col, lw=1.5, zorder=5)
    v = u @ S0 @ u
    ax.text(0.04, 0.94, "投影方差 %.3f\n残差平方和$/(n-1)$ %.3f" % (v, np.trace(S0) - v),
            transform=ax.transAxes, fontsize=8.8, color=S.INK, ha="left", va="top",
            bbox=dict(boxstyle="round,pad=0.32", fc="white", ec=S.LGRAY, lw=0.6, alpha=0.92))
    ax.text(0.97, 0.04, cap, transform=ax.transAxes, fontsize=9.0, color=col,
            ha="right", va="bottom", weight="bold")
    ax.set_xlim(-9, 9)
    ax.set_ylim(-9, 9)
    ax.set_aspect("equal")
    ax.set_xlabel("特征 1")
    ax.set_ylabel("特征 2")

S.save(fig, "pca", "ch03", "fig03-1.png")
print("var u1", u1 @ S0 @ u1, "var e1", S0[0, 0], "trace", np.trace(S0))
print("sample var along u1", np.var(X @ u1, ddof=1), "resid", np.sum(np.sum((X - np.outer(X @ u1, u1)) ** 2, axis=1)) / (n - 1))
