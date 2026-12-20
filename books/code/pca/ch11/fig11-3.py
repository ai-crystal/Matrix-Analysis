import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 11-3 方差大的方向不一定与标签有关
# 仿真：两类各 60 个样本；x1 与类别无关，取 N(0, 1)；x2 = 类别中心（-0.30 或 +0.30）+ N(0, 0.05)。
# 随机种子 15。样本第一主成分占 92.0% 的方差，但几乎就是 x1；x2 方向只占 8.0%，两类在此完全分开。
rng = np.random.default_rng(15)
n = 60
y = np.r_[np.zeros(n), np.ones(n)].astype(int)
x1 = rng.normal(0, 1, 2 * n)
x2 = np.where(y == 1, 0.30, -0.30) + rng.normal(0, 0.05, 2 * n)
X = np.c_[x1, x2]
Xc = X - X.mean(0)
w, V = np.linalg.eigh(Xc.T @ Xc / (len(X) - 1))
w, V = w[::-1], V[:, ::-1]
u1 = V[:, 0] * np.sign(V[:, 0][0])
u2 = V[:, 1] * np.sign(V[:, 1][1])
share = w / w.sum()

S.setup()
fig, ax = plt.subplots(figsize=(5.9, 3.55))
fig.subplots_adjust(left=0.095, right=0.975, top=0.975, bottom=0.145)
box = dict(boxstyle="round,pad=0.3", fc="white", ec=S.LGRAY, lw=0.6, alpha=0.94)

for cl, col, name in ((0, S.DEEP, "类别 A"), (1, S.GOLD, "类别 B")):
    ax.plot(X[y == cl, 0], X[y == cl, 1], "o", ms=4.2, color=col, alpha=0.8, mec="none", label=name)

ax.annotate("", xy=1.15 * u1, xytext=(-1.15 * u1),
            arrowprops=dict(arrowstyle="<|-|>", color=S.GRAY, lw=1.3, mutation_scale=10), zorder=2)
ax.annotate("", xy=0.42 * u2, xytext=(-0.42 * u2),
            arrowprops=dict(arrowstyle="<|-|>", color=S.RED, lw=1.5, mutation_scale=10), zorder=2)

ax.text(0.42, 0.585, "第一主成分：%.1f%% 的方差，与类别无关" % (100 * share[0]), fontsize=8.8,
        color=S.INK, ha="left", va="center", bbox=box)
ax.text(-1.50, -0.585, "第二主成分：%.1f%% 的方差，两类完全分开" % (100 * share[1]), fontsize=8.8,
        color=S.RED, ha="left", va="center", bbox=box)

ax.set_xlabel("$x_1$")
ax.set_ylabel("$x_2$")
ax.set_xlim(-1.75, 3.35)
ax.set_ylim(-0.72, 0.72)
ax.legend(loc="lower right", fontsize=8.8, frameon=True, framealpha=0.95, edgecolor=S.LGRAY,
          handletextpad=0.3, borderpad=0.45, ncol=1, columnspacing=1.0, bbox_to_anchor=(0.995, 0.005))

S.save(fig, "pca", "ch11", "fig11-3.png")
z = Xc @ u1
best = 0
for t in np.sort(z):
    p = (z > t).astype(int)
    best = max(best, (p == y).mean(), ((1 - p) == y).mean())
print("lam", w.round(4), "share", share.round(4), "u1", u1.round(4), "u2", u2.round(4))
print("best acc on PC1", round(best, 3))
print("x2 class0", x2[y == 0].min().round(3), x2[y == 0].max().round(3),
      "class1", x2[y == 1].min().round(3), x2[y == 1].max().round(3))
