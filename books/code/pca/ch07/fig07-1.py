import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from scipy.spatial.distance import cdist
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra

# 图 7-1 瑞士卷数据：原始三维、PCA、Isomap、LLE 的二维结果（仿真）
rng = np.random.default_rng(7)
n = 800
u = rng.uniform(0, 1, n)
t = 1.5 * np.pi * (1 + 2 * u)
h = rng.uniform(0, 12, n)
X = np.c_[t * np.cos(t), h, t * np.sin(t)]

# PCA：中心化后取前两个主成分
Xc = X - X.mean(0)
U, s, Vt = np.linalg.svd(Xc, full_matrices=False)
Ypca = U[:, :2] * s[:2]
print("PCA 方差比例", (s ** 2 / (s ** 2).sum())[:3].round(3))

# k 近邻图（对称化）
D = cdist(X, X)
k = 10
idx = np.argsort(D, axis=1)[:, 1:k + 1]
A = np.zeros((n, n))
for i in range(n):
    A[i, idx[i]] = D[i, idx[i]]
A = np.maximum(A, A.T)

# Isomap：图上最短路 + 经典多维缩放
G = dijkstra(csr_matrix(A), directed=False)
J = np.eye(n) - np.ones((n, n)) / n
B = -0.5 * J @ (G ** 2) @ J
w, V = np.linalg.eigh(B)
w, V = w[::-1], V[:, ::-1]
Yi = V[:, :2] * np.sqrt(np.maximum(w[:2], 0))

# LLE：局部重构权重 + 拉普拉斯特征向量
reg = 1e-3
Wl = np.zeros((n, n))
for i in range(n):
    Z = X[idx[i]] - X[i]
    C = Z @ Z.T
    C = C + reg * np.trace(C) * np.eye(k)
    ww = np.linalg.solve(C, np.ones(k))
    ww = ww / ww.sum()
    Wl[i, idx[i]] = ww
M = (np.eye(n) - Wl).T @ (np.eye(n) - Wl)
wl, Vl = np.linalg.eigh(M)
Yl = Vl[:, 1:3]
print("Isomap 前两个特征值", w[:3].round(1))
print("LLE 前三个特征值", wl[:3])
print("相关系数：Isomap-1 与 t", np.corrcoef(Yi[:, 0], t)[0, 1].round(3),
      "LLE-1 与 t", np.corrcoef(Yl[:, 0], t)[0, 1].round(3),
      "PCA-1 与 t", np.corrcoef(Ypca[:, 0], t)[0, 1].round(3))

cmap = LinearSegmentedColormap.from_list("roll", ["#EBD8B4", "#2E7A78", "#2E3A7C"])
cn = (t - t.min()) / (t.max() - t.min())

S.setup()
fig = plt.figure(figsize=(6.8, 5.3))
ax0 = fig.add_axes([0.005, 0.515, 0.48, 0.47], projection="3d")
ax1 = fig.add_axes([0.545, 0.545, 0.435, 0.41])
ax2 = fig.add_axes([0.055, 0.055, 0.42, 0.37])
ax3 = fig.add_axes([0.565, 0.055, 0.40, 0.37])

ax0.scatter(X[:, 0], X[:, 1], X[:, 2], c=cn, cmap=cmap, s=4.0, alpha=0.85, linewidths=0)
ax0.view_init(elev=12, azim=-72)
ax0.set_xlabel("$x_1$", labelpad=-2)
ax0.set_ylabel("$x_2$", labelpad=-2)
ax0.set_zlabel("$x_3$", labelpad=-2)
ax0.set_xticks([])
ax0.set_yticks([])
ax0.set_zticks([])
ax0.set_box_aspect(None, zoom=0.90)
ax0.grid(False)
for a in (ax0.xaxis, ax0.yaxis, ax0.zaxis):
    a.pane.set_facecolor("white")
    a.pane.set_edgecolor(S.LGRAY)
    a._axinfo["axisline"]["color"] = S.GRAY
ax0.text2D(0.02, 0.97, "原始数据（3 维）", transform=ax0.transAxes, ha="left", va="top",
           fontsize=10.2, color=S.INK, weight="bold")

for ax, Y, lab in ((ax1, Ypca, "PCA"), (ax2, Yi, "Isomap"), (ax3, Yl, "LLE")):
    ax.scatter(Y[:, 0], Y[:, 1], c=cn, cmap=cmap, s=4.0, alpha=0.85, linewidths=0)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.grid(False)
    ax.set_aspect("equal", adjustable="datalim")
    ax.text(0.015, 0.975, lab, transform=ax.transAxes, ha="left", va="top",
            fontsize=10.2, color=S.INK, weight="bold")

S.save(fig, "pca", "ch07", "fig07-1.png")
