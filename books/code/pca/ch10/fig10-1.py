import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import eigh

# 图 10-1 双月数据：第一主成分的方向与谱聚类的划分
# 仿真：两个月牙各 100 个点，噪声标准差 0.08，随机种子 7；高斯核宽 sigma = 0.15。
rng = np.random.default_rng(7)
n = 100
t = np.pi * rng.random(n)
X = np.vstack([np.c_[np.cos(t), np.sin(t)] + rng.normal(0, 0.08, (n, 2)),
               np.c_[1 - np.cos(t), 0.5 - np.sin(t)] + rng.normal(0, 0.08, (n, 2))])
y = np.r_[np.zeros(n), np.ones(n)].astype(int)

# PCA 第一主成分
mu = X.mean(0)
Xc = X - mu
w, V = np.linalg.eigh(Xc.T @ Xc / (len(X) - 1))
u1 = V[:, 1] if V[1, 1] > 0 else -V[:, 1]

# 谱聚类：高斯核、归一化拉普拉斯、前两个特征向量行归一化后做 k 均值
d2 = ((X[:, None, :] - X[None, :, :]) ** 2).sum(-1)
W = np.exp(-d2 / (2 * 0.15 ** 2))
np.fill_diagonal(W, 0)
deg = W.sum(1)
Dm = np.diag(1 / np.sqrt(deg))
L = np.eye(len(X)) - Dm @ W @ Dm
ew, EV = eigh(L)
U = EV[:, :2]
Un = U / np.linalg.norm(U, axis=1, keepdims=True)


def kmeans(Z, k=2, restarts=40, seed=0):
    r = np.random.default_rng(seed)
    best, bestl = np.inf, None
    for _ in range(restarts):
        C = Z[r.choice(len(Z), k, replace=False)]
        for _ in range(100):
            lab = ((Z[:, None, :] - C[None, :, :]) ** 2).sum(-1).argmin(1)
            C2 = np.array([Z[lab == j].mean(0) if np.any(lab == j) else C[j] for j in range(k)])
            if np.allclose(C2, C):
                break
            C = C2
        cost = ((Z[:, None, :] - C[None, :, :]) ** 2).sum(-1).min(1).sum()
        if cost < best:
            best, bestl = cost, lab.copy()
    return bestl


lab = kmeans(Un)

S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.6, 3.25))
fig.subplots_adjust(left=0.075, right=0.985, top=0.955, bottom=0.155, wspace=0.22)
box = dict(boxstyle="round,pad=0.28", fc="white", ec=S.LGRAY, lw=0.6, alpha=0.94)

ax = axes[0]
for c, col in ((0, S.DEEP), (1, S.GOLD)):
    ax.plot(X[y == c, 0], X[y == c, 1], "o", ms=3.6, color=col, alpha=0.75, mec="none")
# 第一主成分轴：过均值点、方向 u1 的直线，箭头指向正向
p0, p1 = mu - 1.75 * u1, mu + 1.75 * u1
ax.annotate("", xy=p1, xytext=p0, arrowprops=dict(arrowstyle="-|>", color=S.RED, lw=1.2,
            alpha=0.9, mutation_scale=11), zorder=1)
ax.text(0.035, 0.965, "(a) 第一主成分的方向", transform=ax.transAxes, fontsize=9.2, color=S.INK,
        ha="left", va="top", bbox=box)

ax = axes[1]
for c, col in ((0, S.DEEP), (1, S.GOLD)):
    ax.plot(X[lab == c, 0], X[lab == c, 1], "o", ms=3.6, color=col, alpha=0.75, mec="none")
ax.text(0.035, 0.965, "(b) 谱聚类的划分", transform=ax.transAxes, fontsize=9.2, color=S.INK,
        ha="left", va="top", bbox=box)

for ax in axes:
    ax.set_xlim(-1.75, 2.15)
    ax.set_ylim(-1.25, 1.55)
    ax.set_aspect("equal")
    ax.set_xlabel("$x_1$")
    ax.set_ylabel("$x_2$")

S.save(fig, "pca", "ch10", "fig10-1.png")
z = Xc @ u1
a, b = z[y == 0], z[y == 1]
print("lam", (w / w.sum()).round(4), "u1", u1.round(4))
print("ranges", a.min().round(3), a.max().round(3), b.min().round(3), b.max().round(3))
print("spectral eig", ew[:5].round(5))
print("acc", max((lab == y).mean(), (lab == 1 - y).mean()))
print("mu", mu.round(3))
