import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial.distance import cdist

# 图 7-3 同心结构上的线性 PCA 与核 PCA（仿真）
rng = np.random.default_rng(11)
n = 150
r = 0.4 * np.sqrt(rng.uniform(0, 1, n))
th = rng.uniform(0, 2 * np.pi, n)
Xi = np.c_[r * np.cos(th), r * np.sin(th)]                 # 内圆盘
th = rng.uniform(0, 2 * np.pi, n)
ro = 1.2 + 0.05 * rng.standard_normal(n)
Xo = np.c_[ro * np.cos(th), ro * np.sin(th)]               # 外环
X = np.r_[Xi, Xo]
y = np.r_[np.zeros(n, int), np.ones(n, int)]
N = len(X)

# 线性 PCA
Xc = X - X.mean(0)
U, s, Vt = np.linalg.svd(Xc, full_matrices=False)
ratio = (s ** 2 / (s ** 2).sum())[:2]
p1 = Xc @ Vt[0]
print("线性 PCA 方差比例", ratio.round(3), "两组 PC1 均值差（标准化）",
      round((p1[y == 1].mean() - p1[y == 0].mean()) / p1.std(), 3))

# 核 PCA（RBF 核）
sig = 0.6
K = np.exp(-cdist(X, X, "sqeuclidean") / (2 * sig ** 2))
H = np.eye(N) - np.ones((N, N)) / N
Kc = H @ K @ H
w, V = np.linalg.eigh(Kc)
w, V = w[::-1], V[:, ::-1]
pos = w > 1e-9 * w[0]
print("核矩阵的秩", int(pos.sum()), "前三个特征值", w[:3].round(2),
      "第一分量占比", round(w[0] / w[pos].sum(), 3))
c1, c2 = V[:, 0], V[:, 1]
sep = (c1[y == 1].mean() - c1[y == 0].mean()) / c1.std()
print("核 PCA 第一分量两组均值差（标准化）", round(sep, 3))
print("两组在第一分量上的取值范围", c1[y == 0].min().round(4), c1[y == 0].max().round(4),
      "|", c1[y == 1].min().round(4), c1[y == 1].max().round(4))

cols = [S.DEEP, S.GOLD]
S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.8, 3.25))
fig.subplots_adjust(left=0.06, right=0.985, top=0.92, bottom=0.14, wspace=0.18)

ax = axes[0]
for i in range(2):
    ax.plot(X[y == i, 0], X[y == i, 1], "o", ms=3.6, color=cols[i], alpha=0.8, mec="none")
mu = X.mean(0)
L = 1.55
ax.annotate("", xy=(mu[0] + L * Vt[0][0], mu[1] + L * Vt[0][1]), xytext=mu,
            arrowprops=dict(arrowstyle="-|>", color=S.RED, lw=1.2))
ax.annotate("", xy=(mu[0] + 0.75 * Vt[1][0], mu[1] + 0.75 * Vt[1][1]), xytext=mu,
            arrowprops=dict(arrowstyle="-|>", color=S.RED, lw=0.9, ls="--"))
ax.text(mu[0] + 0.80 * Vt[0][0] - 0.10, mu[1] + 0.80 * Vt[0][1] - 0.10, "第一主成分",
        fontsize=8.8, color=S.RED, ha="right", va="top")
ax.set_xlim(-1.62, 1.62)
ax.set_ylim(-1.62, 1.62)
ax.set_aspect("equal")
ax.set_xlabel("$x_1$")
ax.set_ylabel("$x_2$")
ax.set_title("(a) 线性 PCA 的方向", loc="left", fontsize=9.8, color=S.INK, pad=4)

ax = axes[1]
for i in range(2):
    ax.plot(c1[y == i], c2[y == i], "o", ms=3.6, color=cols[i], alpha=0.8, mec="none")
ax.axvline(0, color=S.GRAY, lw=0.8, ls=(0, (3, 3)))
ax.set_xlabel("第一核主成分")
ax.set_ylabel("第二核主成分")
ax.set_title("(b) 核 PCA 的前两个坐标", loc="left", fontsize=9.8, color=S.INK, pad=4)

S.save(fig, "pca", "ch07", "fig07-3.png")
