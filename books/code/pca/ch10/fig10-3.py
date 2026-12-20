import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import eigh

# 图 10-3 双月数据上前两个非平凡扩散坐标（t = 1）
# 仿真：两个月牙各 100 个点，噪声标准差 0.08，随机种子 7；高斯核宽 sigma = 0.15。
# 转移矩阵 P = D^{-1} W，其特征向量 psi_k = D^{-1/2} v_k（v_k 为 L_sym 的特征向量），
# 特征值 mu_k = 1 - lambda_k；扩散坐标取 mu_k * psi_k，k = 2, 3。
rng = np.random.default_rng(7)
n = 100
t = np.pi * rng.random(n)
X = np.vstack([np.c_[np.cos(t), np.sin(t)] + rng.normal(0, 0.08, (n, 2)),
               np.c_[1 - np.cos(t), 0.5 - np.sin(t)] + rng.normal(0, 0.08, (n, 2))])
y = np.r_[np.zeros(n), np.ones(n)].astype(int)

d2 = ((X[:, None, :] - X[None, :, :]) ** 2).sum(-1)
W = np.exp(-d2 / (2 * 0.15 ** 2))
np.fill_diagonal(W, 0)
deg = W.sum(1)
Dm = np.diag(1 / np.sqrt(deg))
L = np.eye(len(X)) - Dm @ W @ Dm
lam, V = eigh(L)
mu = 1 - lam
psi = Dm @ V
c1, c2 = mu[1] * psi[:, 1], mu[2] * psi[:, 2]

S.setup()
fig, ax = plt.subplots(figsize=(4.7, 3.5))
fig.subplots_adjust(left=0.145, right=0.975, top=0.975, bottom=0.145)
for cl, col, name in ((0, S.DEEP, "月牙 A"), (1, S.GOLD, "月牙 B")):
    ax.plot(c1[y == cl], c2[y == cl], "o", ms=4.2, color=col, alpha=0.8, mec="none", label=name)
ax.set_xlabel("扩散坐标 1（$\\mu_2\\psi_2$）")
ax.set_ylabel("扩散坐标 2（$\\mu_3\\psi_3$）")
ax.set_xlim(-0.040, 0.040)
ax.set_ylim(-0.050, 0.028)
ax.legend(loc="lower center", fontsize=9.0, frameon=True, framealpha=0.95,
          edgecolor=S.LGRAY, ncol=2, handletextpad=0.35, columnspacing=1.2,
          borderpad=0.45)

S.save(fig, "pca", "ch10", "fig10-3.png")
print("mu[:4]", mu[:4].round(5))
print("c1 range", c1.min().round(4), c1.max().round(4), "c2 range", c2.min().round(4), c2.max().round(4))
