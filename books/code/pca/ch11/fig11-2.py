import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 11-2 一个离群点把第一主成分拉偏
# 仿真：100 个点，协方差恰为 [[1, 0.6], [0.6, 1]]（特征值 1.6 与 0.4，第一主方向 45.0°），
# 随机种子 3；再加入一个位于 (6, -2) 的点。加入后第一主方向变为 35.8°。
rng = np.random.default_rng(3)
n = 100
Sig = np.array([[1.0, 0.6], [0.6, 1.0]])
Z = rng.standard_normal((n, 2))
Z -= Z.mean(axis=0)
L = np.linalg.cholesky(Z.T @ Z / (n - 1))
Z = Z @ np.linalg.inv(L).T
w0, V0 = np.linalg.eigh(Sig)
X = Z @ (V0 @ np.diag(np.sqrt(w0)) @ V0.T)
out = np.array([[6.0, -2.0]])
X2 = np.vstack([X, out])


def pc(A):
    Ac = A - A.mean(0)
    w, V = np.linalg.eigh(Ac.T @ Ac / (len(A) - 1))
    w, V = w[::-1], V[:, ::-1]
    u = V[:, 0] * np.sign(V[0, 0])
    return w, u, A.mean(0)


w_a, u_a, mu_a = pc(X)
w_b, u_b, mu_b = pc(X2)
ang_a = np.degrees(np.arctan2(u_a[1], u_a[0]))
ang_b = np.degrees(np.arctan2(u_b[1], u_b[0]))

S.setup()
fig, ax = plt.subplots(figsize=(5.5, 4.3))
fig.subplots_adjust(left=0.115, right=0.975, top=0.975, bottom=0.125)
box = dict(boxstyle="round,pad=0.3", fc="white", ec=S.LGRAY, lw=0.6, alpha=0.94)

ax.plot(X[:, 0], X[:, 1], "o", ms=4.0, color=S.DEEP_L, alpha=0.55, mec="none", label="100 个样本点")
ax.plot(out[:, 0], out[:, 1], "X", ms=8.5, color=S.RED, mec="white", mew=0.7, zorder=6, label="离群点 (6, -2)")

ax.annotate("", xy=mu_a + 1.5 * u_a, xytext=mu_a,
            arrowprops=dict(arrowstyle="-|>", color=S.GRAY, lw=1.4, ls="--", mutation_scale=11), zorder=4)
ax.annotate("", xy=mu_b + 3.6 * u_b, xytext=mu_b,
            arrowprops=dict(arrowstyle="-|>", color=S.GOLD, lw=1.7, mutation_scale=12), zorder=5)

ax.text(0.97, 0.95, "虚线：无离群点时 45.0°\n实线：加入后 35.8°", transform=ax.transAxes, fontsize=9.0,
        color=S.INK, ha="right", va="top", bbox=box, linespacing=1.5)
ax.text(0.965, 0.045, "第一主成分方差比例 80.0% → 71.1%", transform=ax.transAxes, fontsize=9.0,
        color=S.INK, ha="right", va="bottom", bbox=box)
ax.set_xlabel("$x_1$")
ax.set_ylabel("$x_2$")
ax.set_xlim(-3.2, 6.8)
ax.set_ylim(-3.4, 3.4)
ax.legend(loc="lower left", fontsize=8.8, frameon=True, framealpha=0.95, edgecolor=S.LGRAY,
          handletextpad=0.3, borderpad=0.45, bbox_to_anchor=(0.005, 0.005))

S.save(fig, "pca", "ch11", "fig11-2.png")
print("no outlier", w_a.round(3), (w_a / w_a.sum()).round(3), "angle %.1f" % ang_a)
print("with outlier", w_b.round(3), (w_b / w_b.sum()).round(3), "angle %.1f" % ang_b)
