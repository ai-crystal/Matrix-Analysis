import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 1-2 中心化前后的数据云（仿真数据）
rng = np.random.default_rng(7)
n = 160
Z = rng.standard_normal((n, 2))
Z = Z - Z.mean(axis=0)
C = Z.T @ Z / (n - 1)
L = np.linalg.cholesky(C)
Z = Z @ np.linalg.inv(L).T                      # 样本协方差恰为单位阵
S0 = np.array([[36.0, 21.0], [21.0, 25.0]])
w, V = np.linalg.eigh(S0)
Xc = Z @ (V @ np.diag(np.sqrt(w)) @ V.T)        # 样本协方差恰为 S0
mu = np.array([75.0, 80.0])
X = Xc + mu

S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.8, 3.25))
fig.subplots_adjust(left=0.065, right=0.985, top=0.97, bottom=0.12, wspace=0.22)

ax = axes[0]
ax.plot(X[:, 0], X[:, 1], "o", ms=3.6, color=S.DEEP_L, alpha=0.65, mec="none")
ax.axhline(mu[1], color=S.GRAY, lw=0.7, ls=(0, (4, 3)), zorder=1)
ax.axvline(mu[0], color=S.GRAY, lw=0.7, ls=(0, (4, 3)), zorder=1)
ax.plot(mu[0], mu[1], "+", ms=11, mew=1.8, color=S.RED, zorder=5)
ax.annotate("均值 (75.0, 80.0)", xy=(mu[0], mu[1]), xytext=(52.5, 92.5),
            fontsize=9.0, color=S.INK,
            arrowprops=dict(arrowstyle="-|>", color=S.GRAY, lw=0.8))
ax.set_xlim(50, 100)
ax.set_ylim(60, 100)
ax.set_aspect("equal")
ax.set_xlabel("特征 1")
ax.set_ylabel("特征 2")

ax = axes[1]
ax.plot(Xc[:, 0], Xc[:, 1], "o", ms=3.6, color=S.DEEP_L, alpha=0.65, mec="none")
ax.axhline(0, color=S.GRAY, lw=0.8, zorder=1)
ax.axvline(0, color=S.GRAY, lw=0.8, zorder=1)
ax.plot(0, 0, "+", ms=11, mew=1.8, color=S.RED, zorder=5)
ax.annotate("均值移到原点", xy=(0, 0), xytext=(-24.5, 12.0),
            fontsize=9.0, color=S.INK,
            arrowprops=dict(arrowstyle="-|>", color=S.GRAY, lw=0.8,
                            connectionstyle="arc3,rad=-0.2"))
ax.set_xlim(-25, 25)
ax.set_ylim(-20, 20)
ax.set_aspect("equal")
ax.set_xlabel("中心化后的特征 1")
ax.set_ylabel("中心化后的特征 2")

S.save(fig, "pca", "ch01", "fig01-2.png")
