import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 11-1 标准化前后第一主成分方向的变化
# 仿真：120 个样本，两个特征 x1（重量，千克）与 x2（长度，毫米），协方差恰为
# [[0.25, 20], [20, 2500]]，即 x1 的标准差 0.5、x2 的标准差 50、相关系数 0.8；随机种子 21。
rng = np.random.default_rng(21)
n = 120
Sig = np.array([[0.25, 20.0], [20.0, 2500.0]])
Z = rng.standard_normal((n, 2))
Z -= Z.mean(axis=0)
L = np.linalg.cholesky(Z.T @ Z / (n - 1))
Z = Z @ np.linalg.inv(L).T
w0, V0 = np.linalg.eigh(Sig)
X = Z @ (V0 @ np.diag(np.sqrt(w0)) @ V0.T)


def pca(A):
    Ac = A - A.mean(0)
    w, V = np.linalg.eigh(Ac.T @ Ac / (len(A) - 1))
    return w[::-1], V[:, ::-1], Ac


w_raw, V_raw, _ = pca(X)
Zs = (X - X.mean(0)) / X.std(0, ddof=1)
w_z, V_z, Zc = pca(Zs)
u_raw = V_raw[:, 0] * np.sign(V_raw[0, 0])
u_z = V_z[:, 0] * np.sign(V_z[0, 0])

S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.6, 3.15))
fig.subplots_adjust(left=0.09, right=0.985, top=0.955, bottom=0.165, wspace=0.30)
box = dict(boxstyle="round,pad=0.3", fc="white", ec=S.LGRAY, lw=0.6, alpha=0.94)

ax = axes[0]
ax.plot(X[:, 0], X[:, 1], "o", ms=3.4, color=S.DEEP_L, alpha=0.55, mec="none")
mu = X.mean(0)
Lr = 105.0
ax.annotate("", xy=mu + Lr * u_raw, xytext=mu,
            arrowprops=dict(arrowstyle="-|>", color=S.GOLD, lw=1.6, mutation_scale=12), zorder=5)
ax.text(0.035, 0.965, "(a) 原始量纲", transform=ax.transAxes, fontsize=9.2, color=S.INK,
        ha="left", va="top", bbox=box)
ax.text(0.965, 0.045, "第一主成分占 99.996% 的方差", transform=ax.transAxes, fontsize=9.0,
        color=S.INK, ha="right", va="bottom", bbox=box)
ax.set_xlabel("重量 $x_1$（千克）")
ax.set_ylabel("长度 $x_2$（毫米）")
ax.set_xlim(-1.75, 1.75)
ax.set_ylim(-175, 175)

ax = axes[1]
ax.plot(Zs[:, 0], Zs[:, 1], "o", ms=3.4, color=S.DEEP_L, alpha=0.55, mec="none")
ax.annotate("", xy=1.55 * u_z, xytext=(0, 0),
            arrowprops=dict(arrowstyle="-|>", color=S.GOLD, lw=1.6, mutation_scale=12), zorder=5)
ax.text(0.035, 0.965, "(b) 标准化后", transform=ax.transAxes, fontsize=9.2, color=S.INK,
        ha="left", va="top", bbox=box)
ax.text(0.965, 0.045, "第一主成分占 90.0% 的方差", transform=ax.transAxes, fontsize=9.0,
        color=S.INK, ha="right", va="bottom", bbox=box)
ax.set_xlabel("标准化后的 $z_1$")
ax.set_ylabel("标准化后的 $z_2$")
ax.set_xlim(-3.0, 3.0)
ax.set_ylim(-3.0, 3.0)

S.save(fig, "pca", "ch11", "fig11-1.png")
print("raw", w_raw, (w_raw / w_raw.sum()).round(6), u_raw.round(5))
print("z", w_z.round(4), (w_z / w_z.sum()).round(4), u_z.round(4), "corr", np.corrcoef(Zs.T)[0, 1].round(4))
