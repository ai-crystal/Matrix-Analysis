import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 8-2 两个三角形加一条桥：拉普拉斯谱与菲德勒向量
S.setup()
edges = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (2, 3)]
n = 6
Adj = np.zeros((n, n))
for i, j in edges:
    Adj[i, j] = Adj[j, i] = 1.0
L = np.diag(Adj.sum(1)) - Adj
w, V = np.linalg.eigh(L)
f = V[:, 1]
if f[0] > 0:
    f = -f

pos = np.array([[0.0, 0.55], [0.62, 0.0], [0.62, 1.15], [1.33, 1.15], [1.33, 0.0], [1.95, 0.55]])

fig = plt.figure(figsize=(6.9, 3.05))
gs = fig.add_gridspec(1, 2, width_ratios=[1.12, 1.0], left=0.03, right=0.985,
                      top=0.95, bottom=0.17, wspace=0.16)

ax = fig.add_subplot(gs[0, 0])
ax.set_aspect("equal")
for i, j in edges:
    if (i, j) == (2, 3):
        ax.plot([pos[i, 0], pos[j, 0]], [pos[i, 1], pos[j, 1]], color=S.GOLD, lw=1.8,
                zorder=1)
    else:
        ax.plot([pos[i, 0], pos[j, 0]], [pos[i, 1], pos[j, 1]], color=S.GRAY, lw=1.0,
                zorder=1)
cmap = plt.get_cmap("coolwarm")
for i in range(n):
    col = cmap(0.5 + f[i] / 1.05)
    ax.plot(pos[i, 0], pos[i, 1], "o", ms=17, mfc=col, mec=S.INK, mew=0.7, zorder=3)
    ax.text(pos[i, 0], pos[i, 1], str(i + 1), fontsize=8.6, ha="center", va="center",
            color="white", zorder=4, weight="bold")
ax.text(0.975, 1.31, "桥 (3,4)", fontsize=7.6, color=S.GOLD, ha="center")
ax.set_xlim(-0.22, 2.2)
ax.set_ylim(-0.42, 1.62)
ax.axis("off")

ax2 = fig.add_subplot(gs[0, 1])
idx = np.arange(1, 7)
for i in range(n):
    col = cmap(0.5 + f[i] / 1.05)
    ax2.plot([idx[i], idx[i]], [0, f[i]], color=col, lw=1.4, zorder=2)
    ax2.plot(idx[i], f[i], "o", ms=6.5, mfc=col, mec=S.INK, mew=0.6, zorder=3)
ax2.axhline(0, color=S.GRAY, lw=0.8, ls=(0, (4, 3)), zorder=1)
ax2.set_xlim(0.4, 6.6)
ax2.set_ylim(-0.72, 0.62)
ax2.set_xticks([1, 2, 3, 4, 5, 6])
ax2.tick_params(labelsize=8.4)
ax2.set_xlabel("顶点", fontsize=9.4)
ax2.set_ylabel(r"菲德勒向量的分量", fontsize=9.4)
ax2.text(0.4, 0.46, r"$\lambda_2=0.4384$", fontsize=8.6, color=S.DEEP)
ax2.text(2.0, -0.64, "三角形 1", fontsize=7.6, color=S.GRAY, ha="center")
ax2.text(5.0, -0.64, "三角形 2", fontsize=7.6, color=S.GRAY, ha="center")
ax2.axvline(3.5, color=S.LGRAY, lw=0.7, zorder=0)

S.save(fig, "spectrum", "ch08", "fig08-2.png")
