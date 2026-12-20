import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import eigh

# 图 10-2 同心圆环数据上图拉普拉斯 L = D - W 的前三个特征向量
# 仿真：内环半径 0.55、外环半径 1.05，各 120 个点，高斯噪声标准差 0.03，随机种子 11；
# 高斯核宽 sigma = 0.10。
rng = np.random.default_rng(11)
n = 120
t1, t2 = 2 * np.pi * rng.random(n), 2 * np.pi * rng.random(n)
X = np.vstack([np.c_[0.55 * np.cos(t1), 0.55 * np.sin(t1)] + rng.normal(0, 0.03, (n, 2)),
               np.c_[1.05 * np.cos(t2), 1.05 * np.sin(t2)] + rng.normal(0, 0.03, (n, 2))])

d2 = ((X[:, None, :] - X[None, :, :]) ** 2).sum(-1)
W = np.exp(-d2 / (2 * 0.10 ** 2))
np.fill_diagonal(W, 0)
deg = W.sum(1)
L = np.diag(deg) - W          # 未归一化的图拉普拉斯 L = D - W
ew, EV = eigh(L)


def fmt(x):
    if x < 1e-8:
        return r"$\lambda \approx 0$"
    e = int(np.floor(np.log10(x)))
    return r"$\lambda \approx %.1f\times10^{%d}$" % (x / 10 ** e, e)


S.setup()
fig, axes = plt.subplots(1, 3, figsize=(6.6, 2.6))
fig.subplots_adjust(left=0.01, right=0.99, top=0.985, bottom=0.135, wspace=0.05)

names = ["(a) 第 1 个特征向量", "(b) 第 2 个特征向量", "(c) 第 3 个特征向量"]
for j, ax in enumerate(axes):
    v = EV[:, j]
    m = np.abs(v).max()
    ax.scatter(X[:, 0], X[:, 1], c=v, cmap="RdBu_r", vmin=-m, vmax=m, s=13, linewidths=0, zorder=3)
    ax.set_xlim(-1.32, 1.32)
    ax.set_ylim(-1.32, 1.32)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.text(0.5, 0.012, names[j] + "，" + fmt(ew[j]), transform=ax.transAxes,
            ha="center", va="bottom", fontsize=8.8, color=S.INK)

S.save(fig, "pca", "ch10", "fig10-2.png")
print("eig[:6]", ew[:6])
print("u1 min/max", EV[:, 0].min(), EV[:, 0].max())
