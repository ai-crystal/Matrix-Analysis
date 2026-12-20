import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial.distance import cdist

# 图 7-2 双月数据上的 t-SNE 二维嵌入（仿真，仅用于可视化）
rng = np.random.default_rng(1)
nm = 300
t1 = rng.uniform(0, np.pi, nm)
t2 = rng.uniform(0, np.pi, nm)
X = np.r_[np.c_[np.cos(t1), np.sin(t1)], np.c_[1 - np.cos(t2), 0.5 - np.sin(t2)]]
X = X + rng.standard_normal(X.shape) * 0.06
y = np.r_[np.zeros(nm, int), np.ones(nm, int)]
n = len(X)


def hbeta(D, beta):
    P = np.exp(-D * beta)
    s = P.sum(axis=1, keepdims=True)
    P = P / np.maximum(s, 1e-300)
    H = np.log(np.maximum(s, 1e-300)).ravel() + beta * np.sum(D * P, axis=1)
    return H, P


def tsne(X, perplexity=30.0, iters=1000, seed=3, lr=200.0, exag=12.0, exag_iters=250):
    rng = np.random.default_rng(seed)
    n = len(X)
    D = cdist(X, X, "sqeuclidean")
    P = np.zeros((n, n))
    logU = np.log(perplexity)
    for i in range(n):
        Di = np.delete(D[i], i)[None, :]
        lo, hi, b = 0.0, np.inf, 1.0
        for _ in range(100):
            H, Pi = hbeta(Di, b)
            Hd = H[0] - logU
            if abs(Hd) < 1e-5:
                break
            if Hd > 0:
                lo = b
                b = b * 2 if np.isinf(hi) else (b + hi) / 2
            else:
                hi = b
                b = b / 2 if lo == 0 else (b + lo) / 2
        _, Pi = hbeta(Di, b)
        P[i, np.arange(n) != i] = Pi[0]
    P = np.maximum((P + P.T) / (2 * n), 1e-12)
    Y = rng.standard_normal((n, 2)) * 1e-4
    dY = np.zeros_like(Y)
    iY = np.zeros_like(Y)
    gains = np.ones_like(Y)
    for it in range(iters):
        ex = exag if it < exag_iters else 1.0
        num = 1.0 / (1.0 + cdist(Y, Y, "sqeuclidean"))
        np.fill_diagonal(num, 0.0)
        Q = np.maximum(num / num.sum(), 1e-12)
        PQ = (ex * P - Q) * num
        for i in range(n):
            dY[i] = (PQ[i][:, None] * (Y[i] - Y)).sum(axis=0) * 4
        mom = 0.5 if it < exag_iters else 0.8
        gains = np.maximum(np.where(np.sign(dY) != np.sign(iY), gains + 0.2, gains * 0.8), 0.01)
        iY = mom * iY - lr * gains * dY
        Y = Y + iY
        Y = Y - Y.mean(0)
    num = 1.0 / (1.0 + cdist(Y, Y, "sqeuclidean"))
    np.fill_diagonal(num, 0.0)
    Q = np.maximum(num / num.sum(), 1e-12)
    kl = (P * np.log(P / Q)).sum()
    return Y, kl


Y, kl = tsne(X, perplexity=30, iters=1000, seed=3)
D = cdist(Y, Y)
np.fill_diagonal(D, np.inf)
acc = (y[D.argmin(1)] == y).mean()
print("KL", round(kl, 4), "1-NN 准确率", round(acc, 4))

cols = [S.DEEP, S.GOLD]
S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.8, 3.2))
fig.subplots_adjust(left=0.055, right=0.985, top=0.915, bottom=0.09, wspace=0.16)

ax = axes[0]
for c, lab in zip(cols, ["半月 A", "半月 B"]):
    ax.plot(X[y == cols.index(c), 0], X[y == cols.index(c), 1], "o", ms=3.4, color=c,
            alpha=0.75, mec="none", label=lab)
ax.set_aspect("equal")
ax.set_xlabel("$x_1$")
ax.set_ylabel("$x_2$")
ax.legend(loc="upper right", frameon=False, handletextpad=0.3, borderaxespad=0.2, fontsize=9.2)
ax.set_title("(a) 原始数据", loc="left", fontsize=9.8, color=S.INK, pad=4)

ax = axes[1]
for i, (c, lab) in enumerate(zip(cols, ["半月 A", "半月 B"])):
    ax.plot(Y[y == i, 0], Y[y == i, 1], "o", ms=3.4, color=c, alpha=0.75, mec="none")
ax.set_xticks([])
ax.set_yticks([])
ax.set_aspect("equal", adjustable="datalim")
ax.set_title("(b) t-SNE 嵌入（困惑度 30）", loc="left", fontsize=9.8, color=S.INK, pad=4)

S.save(fig, "pca", "ch07", "fig07-2.png")
