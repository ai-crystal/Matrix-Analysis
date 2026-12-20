import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 2-3 相关系数为零不等于独立：Y=X^2 的抛物线与强线性相关的对照
x = np.linspace(-1, 1, 81)
y_par = x ** 2
rho_par = np.corrcoef(x, y_par)[0, 1]

rho = 0.98
rng = np.random.default_rng(5)
m = 90
Z = rng.standard_normal((m, 2))
Z -= Z.mean(axis=0)
L = np.linalg.cholesky(Z.T @ Z / (m - 1))
Z = Z @ np.linalg.inv(L).T
Sig = np.array([[1.0, rho], [rho, 1.0]])
w, V = np.linalg.eigh(Sig)
Y2 = Z @ (V @ np.diag(np.sqrt(w)) @ V.T)
rho_lin = np.corrcoef(Y2[:, 0], Y2[:, 1])[0, 1]

S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.6, 2.95))
fig.subplots_adjust(left=0.08, right=0.985, top=0.96, bottom=0.17, wspace=0.24)

ax = axes[0]
ax.plot(x, y_par, "o", ms=3.3, color=S.DEEP, alpha=0.8, mec="none")
ax.axhline(0, color=S.GRAY, lw=0.7)
ax.text(-0.03, 1.16, "样本相关系数 $\\rho$ = %.3f" % rho_par, fontsize=9.2, color=S.INK, ha="left")
ax.set_xlim(-1.08, 1.08)
ax.set_ylim(-0.08, 1.32)
ax.set_xlabel("$X$")
ax.set_ylabel("$Y$")

ax = axes[1]
ax.plot(Y2[:, 0], Y2[:, 1], "o", ms=3.3, color=S.DEEP, alpha=0.8, mec="none")
ax.text(-2.65, 1.85, "样本相关系数 $\\rho$ = %.3f" % rho_lin, fontsize=9.2, color=S.INK, ha="left")
ax.set_xlim(-2.85, 2.85)
ax.set_ylim(-2.85, 2.85)
ax.set_xlabel("$X$")
ax.set_ylabel("$Y$")

S.save(fig, "pca", "ch02", "fig02-3.png")
print("rho parabola", rho_par, "rho linear", rho_lin)
