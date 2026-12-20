import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import matplotlib.pyplot as plt
import numpy as np

# 图 7-3 10 个点拟合 8 次多项式：最小二乘、岭回归、截断 SVD 的拟合曲线与误差
rng = np.random.default_rng(3)
f = lambda t: 1.0 / (1.0 + t)
x = np.linspace(0, 1, 10)
y = f(x) + 0.01 * rng.normal(size=10)
A = np.vander(x, 9, increasing=True)
xt = np.linspace(0, 1, 401)
At = np.vander(xt, 9, increasing=True)
ft = f(xt)

Q, R = np.linalg.qr(A)
c_ls = np.linalg.solve(R, Q.T @ y)
c_ridge = np.linalg.solve(A.T @ A + 1e-4 * np.eye(9), A.T @ y)
U, s, Vt = np.linalg.svd(A, full_matrices=False)
k = 5
c_tsvd = Vt[:k].T @ ((U[:, :k].T @ y) / s[:k])

curves = [(c_ls, S.RED, "最小二乘（8 次）"), (c_ridge, S.DEEP, r"岭回归 $\lambda=10^{-4}$"),
          (c_tsvd, S.GOLD, "截断 SVD，$k=5$")]
for c, _, _ in curves:
    print("max dev %.3e" % np.abs(At @ c - ft).max())

S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.9, 3.3))
fig.subplots_adjust(left=0.085, right=0.985, top=0.915, bottom=0.165, wspace=0.28)

ax = axes[0]
ax.plot(xt, ft, "-", color=S.GRAY, lw=1.0, label=r"真值 $1/(1+t)$")
for c, col, lab in curves:
    ax.plot(xt, At @ c, "-", color=col, lw=1.4, label=lab)
ax.plot(x, y, "o", ms=4.2, color=S.INK, label="观测点", zorder=8)
ax.set_xlabel("$t$")
ax.set_ylabel("$y$")
ax.set_xlim(0, 1)
ax.set_ylim(0.40, 1.10)
ax.legend(loc="lower left", frameon=False, fontsize=8.4, labelspacing=0.35)
ax.set_title("(a) 拟合曲线", fontsize=9.8, color=S.INK, pad=6)

ax = axes[1]
for c, col, lab in curves:
    ax.plot(xt, At @ c - ft, "-", color=col, lw=1.3, label=lab)
ax.axhline(0, color=S.GRAY, lw=0.7)
ax.set_xlabel("$t$")
ax.set_ylabel("预测误差")
ax.set_xlim(0, 1)
ax.set_ylim(-0.07, 0.075)
ax.legend(loc="upper center", frameon=False, fontsize=8.4, labelspacing=0.35)
ax.set_title("(b) 预测误差", fontsize=9.8, color=S.INK, pad=6)

S.save(fig, "numerical", "ch07", "fig07-3.png")
