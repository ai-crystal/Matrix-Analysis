import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse

# 图 4-3 白化：把协方差为 S 的数据变成协方差为单位阵的数据
rng = np.random.default_rng(17)
n = 250
S0 = np.array([[4.0, 3.0], [3.0, 9.0]])
w, V = np.linalg.eigh(S0)
i1 = int(np.argmax(w))
lam1, lam2 = w[i1], w[1 - i1]
u1 = V[:, i1] * (1 if V[1, i1] > 0 else -1)
u2 = np.array([-u1[1], u1[0]])
ang = np.degrees(np.arctan2(u1[1], u1[0]))

Z = rng.standard_normal((n, 2))
Z -= Z.mean(axis=0)
L = np.linalg.cholesky(Z.T @ Z / (n - 1))
Z = Z @ np.linalg.inv(L).T
A = u1[:, None] * np.sqrt(lam1) @ u1[None, :] + u2[:, None] * np.sqrt(lam2) @ u2[None, :]
X = Z @ A

S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.6, 3.45))
fig.subplots_adjust(left=0.065, right=0.985, top=0.97, bottom=0.135, wspace=0.2)

box = dict(boxstyle="round,pad=0.3", fc="white", ec=S.LGRAY, lw=0.6, alpha=0.93)

ax = axes[0]
ax.plot(X[:, 0], X[:, 1], "o", ms=3.2, color=S.DEEP_L, alpha=0.5, mec="none")
ax.add_patch(Ellipse((0, 0), 2 * np.sqrt(lam1), 2 * np.sqrt(lam2), angle=ang,
                     fc="none", ec=S.TEAL, lw=1.3, zorder=4))
ax.text(0.035, 0.965, "白化前\n协方差 (4, 3; 3, 9)",
        transform=ax.transAxes, fontsize=9.2, color=S.INK, ha="left", va="top", bbox=box)
ax.text(0.97, 0.04, "(a) 白化前", transform=ax.transAxes, fontsize=9.0, color=S.DEEP,
        ha="right", va="bottom", weight="bold")

ax = axes[1]
ax.plot(Z[:, 0], Z[:, 1], "o", ms=3.2, color=S.DEEP_L, alpha=0.5, mec="none")
t = np.linspace(0, 2 * np.pi, 300)
ax.plot(np.cos(t), np.sin(t), color=S.GOLD, lw=1.5, zorder=4)
ax.text(0.035, 0.965, "白化后\n协方差为单位阵 I",
        transform=ax.transAxes, fontsize=9.2, color=S.INK, ha="left", va="top", bbox=box)
ax.text(0.97, 0.04, "(b) 白化后", transform=ax.transAxes, fontsize=9.0, color=S.DEEP,
        ha="right", va="bottom", weight="bold")

for ax in axes:
    ax.axhline(0, color=S.GRAY, lw=0.6, zorder=1)
    ax.axvline(0, color=S.GRAY, lw=0.6, zorder=1)
    ax.set_xlim(-6.2, 6.2)
    ax.set_ylim(-6.2, 6.2)
    ax.set_aspect("equal")
    ax.set_xlabel("第 1 个特征")
    ax.set_ylabel("第 2 个特征")

S.save(fig, "pca", "ch04", "fig04-2.png")
print("whitened cov", np.round((Z.T @ Z) / (n - 1), 6))
