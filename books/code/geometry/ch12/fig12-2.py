import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from scipy.optimize import minimize

# 图 12-2 左：主成分方向（仿真）；右：逻辑回归的线性决策边界（仿真）
S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.8, 3.6))
fig.subplots_adjust(left=0.075, right=0.99, top=0.97, bottom=0.215, wspace=0.24)

# ---------- 左：PCA ----------
ax = axes[0]
rng = np.random.default_rng(20261220)
S0 = np.array([[2.0, 1.0], [1.0, 2.0]])
L = np.linalg.cholesky(S0)
P = rng.standard_normal((200, 2)) @ L.T
Ss = np.cov(P.T, bias=True)
ev, evec = np.linalg.eigh(Ss)
order = np.argsort(ev)[::-1]
ev = ev[order]; evec = evec[:, order]
share = ev / ev.sum()

ax.scatter(P[:, 0], P[:, 1], s=11, color=S.DEEP_L, alpha=0.55, lw=0, zorder=1)
# 用样本协方差的 1 倍标准差椭圆
t = np.linspace(0, 2 * np.pi, 300)
ell = evec @ (np.sqrt(ev)[:, None] * np.vstack([np.cos(t), np.sin(t)]))
ax.plot(ell[0], ell[1], color=S.DEEP, lw=1.0, ls=(0, (4, 3)), zorder=2)
for k, c in [(0, S.GOLD), (1, S.TEAL)]:
    v = evec[:, k] * np.sqrt(ev[k])
    ax.annotate("", xy=(v[0], v[1]), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=c, lw=1.7, mutation_scale=11, shrinkA=0, shrinkB=0), zorder=4)
    ax.text(v[0] * 1.12, v[1] * 1.12, "$u_%d$" % (k + 1), color=c, fontsize=10,
            ha="center", va="center", zorder=5)
ax.set_aspect("equal")
ax.set_xlim(-4.6, 4.6)
ax.set_ylim(-4.6, 4.6)
ax.set_xlabel("$x_1$", fontsize=10.5)
ax.set_ylabel("$x_2$", fontsize=10.5)
ax.tick_params(labelsize=9)
ax.text(0.03, 0.965, "主成分方向", transform=ax.transAxes, ha="left", va="top", fontsize=9.8, color=S.INK)
ax.text(0.03, 0.895, "第一主成分占方差 %.1f%%" % (100 * share[0]), transform=ax.transAxes,
        ha="left", va="top", fontsize=8.6, color=S.GOLD)
ax.text(0.03, 0.835, "第二主成分占方差 %.1f%%" % (100 * share[1]), transform=ax.transAxes,
        ha="left", va="top", fontsize=8.6, color=S.TEAL)

# ---------- 右：逻辑回归 ----------
ax = axes[1]
rng = np.random.default_rng(20261222)
n0, n1 = 70, 70
C0 = rng.multivariate_normal([-0.9, -0.4], [[0.75, 0.25], [0.25, 0.6]], n0)
C1 = rng.multivariate_normal([1.1, 0.7], [[0.65, -0.15], [-0.15, 0.6]], n1)
X = np.vstack([C0, C1])
y = np.r_[np.zeros(n0), np.ones(n1)]
mu, sd = X.mean(0), X.std(0)
Z = (X - mu) / sd
Z1 = np.column_stack([np.ones(len(Z)), Z])

def nll(theta):
    s = Z1 @ theta
    return np.mean(np.logaddexp(0, s) - y * s)

def grad(theta):
    p = 1 / (1 + np.exp(-(Z1 @ theta)))
    return Z1.T @ (p - y) / len(y)

res = minimize(nll, np.zeros(3), jac=grad, method="BFGS")
theta = res.x
w = theta[1:] / sd
b = theta[0] - np.sum(theta[1:] * mu / sd)
ax.scatter(C0[:, 0], C0[:, 1], s=13, color=S.DEEP_L, alpha=0.8, lw=0)
ax.scatter(C1[:, 0], C1[:, 1], s=13, color=S.GOLD, alpha=0.85, lw=0)
xs = np.linspace(-4.5, 4.5, 200)
ys = -(w[0] * xs + b) / w[1]
ax.plot(xs, ys, color=S.INK, lw=1.6, zorder=4)
ax.set_aspect("equal")
ax.set_xlim(-4.3, 4.3)
ax.set_ylim(-3.7, 3.7)
ax.set_xlabel("$x_1$", fontsize=10.5)
ax.set_ylabel("$x_2$", fontsize=10.5)
ax.tick_params(labelsize=9)
handles = [Line2D([], [], marker="o", ls="", color=S.DEEP_L, ms=5, label="类别 0"),
           Line2D([], [], marker="o", ls="", color=S.GOLD, ms=5, label="类别 1"),
           Line2D([], [], color=S.INK, lw=1.6, label="决策边界")]
ax.legend(handles=handles, fontsize=8.4, frameon=False, loc="upper center",
          bbox_to_anchor=(0.5, -0.17), ncol=3, handletextpad=0.4, columnspacing=1.0)
ax.text(0.03, 0.965, "线性分类", transform=ax.transAxes, ha="left", va="top", fontsize=9.8, color=S.INK)
ax.text(0.03, 0.90, r"$w^{T}x+b=0$", transform=ax.transAxes, ha="left", va="top", fontsize=9.4, color=S.INK)

S.save(fig, "geometry", "ch12", "fig12-2.png")
