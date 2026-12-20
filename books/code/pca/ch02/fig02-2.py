import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
from matplotlib.lines import Line2D

# 图 2-2 协方差矩阵 S=[[4,3],[3,9]] 对应的数据云与等概率椭圆
rng = np.random.default_rng(11)
n = 300
S0 = np.array([[4.0, 3.0], [3.0, 9.0]])
w, V = np.linalg.eigh(S0)
i1 = int(np.argmax(w))
lam1, lam2 = w[i1], w[1 - i1]
u1 = V[:, i1] * (1 if V[1, i1] > 0 else -1)
u2 = np.array([-u1[1], u1[0]])
ang = np.degrees(np.arctan2(u1[1], u1[0]))

Z = rng.standard_normal((n, 2))
Z -= Z.mean(axis=0)
L = np.linalg.cholesky(Z.T @ Z / (n - 1))
Z = Z @ np.linalg.inv(L).T
X = Z @ (u1[:, None] * np.sqrt(lam1)) @ u1[None, :] + Z @ (u2[:, None] * np.sqrt(lam2)) @ u2[None, :]

S.setup()
fig, ax = plt.subplots(figsize=(5.4, 4.75))
fig.subplots_adjust(left=0.135, right=0.975, top=0.975, bottom=0.115)

ax.plot(X[:, 0], X[:, 1], "o", ms=3.4, color=S.DEEP_L, alpha=0.55, mec="none", zorder=2)

for c, ls, lw in ((1.0, (0, (5, 2.5)), 1.1), (2.0, "-", 1.4)):
    e = Ellipse((0, 0), 2 * c * np.sqrt(lam1), 2 * c * np.sqrt(lam2), angle=ang,
                fc="none", ec=S.TEAL, lw=lw, ls=ls, zorder=4)
    ax.add_patch(e)

# 标准差向量：主轴方向上长度 sqrt(lambda)
for vec, lam, lab, off in ((u1, lam1, r"$\sqrt{\lambda_1}$", (1.0, 0.30)),
                           (u2, lam2, r"$\sqrt{\lambda_2}$", (-0.50, 0.80))):
    tip = np.sqrt(lam) * vec
    ax.annotate("", xy=tip, xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=S.GOLD, lw=1.3, shrinkA=0, shrinkB=0),
                zorder=6)
    ax.text(tip[0] + off[0], tip[1] + off[1], lab, fontsize=10.5, color=S.GOLD,
            ha="center", va="center", zorder=7)

ax.axhline(0, color=S.GRAY, lw=0.6, zorder=1)
ax.axvline(0, color=S.GRAY, lw=0.6, zorder=1)
ax.set_xlim(-8.6, 8.6)
ax.set_ylim(-8.6, 8.6)
ax.set_aspect("equal")
ax.set_xlabel("特征 1")
ax.set_ylabel("特征 2")

handles = [Line2D([], [], marker="o", ls="none", color=S.DEEP_L, ms=4.5, label="样本点"),
           Line2D([], [], color=S.TEAL, lw=1.4, label=r"$2\sigma$ 椭圆"),
           Line2D([], [], color=S.TEAL, lw=1.1, ls=(0, (5, 2.5)), label=r"$1\sigma$ 椭圆"),
           Line2D([], [], color=S.GOLD, lw=1.3, label=r"$\sqrt{\lambda_k}\,\mathbf{u}_k$")]
ax.legend(handles=handles, loc="upper left", fontsize=8.6, framealpha=0.92,
          handlelength=1.6, borderpad=0.5, labelspacing=0.35, borderaxespad=0.5)

S.save(fig, "pca", "ch02", "fig02-2.png")
