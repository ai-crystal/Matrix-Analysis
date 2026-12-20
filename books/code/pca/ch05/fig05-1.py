import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 5-1 8 个特征的相关矩阵的碎石图与累计方差比例（由块相关矩阵计算）
R = np.full((8, 8), 0.25)
R[:4, :4] = 0.7
R[4:, 4:] = 0.5
np.fill_diagonal(R, 1.0)
w = np.linalg.eigvalsh(R)[::-1]
cum = np.cumsum(w) / w.sum() * 100
k = np.arange(1, 9)

S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.8, 3.15))
fig.subplots_adjust(left=0.085, right=0.98, top=0.94, bottom=0.165, wspace=0.28)

ax = axes[0]
ax.vlines(k, 0, w, color=S.DEEP_L, lw=1.1)
ax.plot(k, w, "o", ms=5.2, color=S.DEEP, mec="white", mew=0.8, zorder=5)
for x, y in zip(k, w):
    ax.text(x + 0.02, y + 0.12, ("%.3f" % y).rstrip("0").rstrip(".") if y < 1 else "%.3f" % y,
            ha="center", va="bottom", fontsize=8.6, color=S.INK)
ax.axhline(1.0, color=S.GOLD, lw=1.0, ls=(0, (5, 3)))
ax.text(7.9, 1.12, r"凯泽门槛 $\lambda=1$", ha="right", va="bottom", fontsize=9.0, color=S.GOLD)
ax.set_xlim(0.4, 8.6)
ax.set_ylim(0, 4.6)
ax.set_xticks(k)
ax.set_xlabel("主成分序号 $k$")
ax.set_ylabel(r"特征值 $\lambda_k$")

ax = axes[1]
ax.plot(k, cum, "-o", ms=4.6, color=S.TEAL, mec="white", mew=0.7, lw=1.3)
for x, y in zip(k, cum):
    ax.text(x, y - 4.0 if x == 1 else y + 3.6, "%.1f" % y, ha="center",
            va="top" if x == 1 else "bottom", fontsize=8.6, color=S.INK, zorder=6,
            bbox=dict(facecolor="white", edgecolor="none", pad=0.6))
for lev, lab in ((85, "85%"), (90, "90%"), (95, "95%")):
    ax.axhline(lev, color=S.GRAY, lw=0.7, ls=(0, (4, 3)))
    ax.text(0.6, lev + 1.4, lab, ha="left", va="bottom", fontsize=8.6, color=S.GRAY)
ax.set_xlim(0.4, 8.6)
ax.set_ylim(40, 110)
ax.set_xticks(k)
ax.set_xlabel("保留的主成分个数 $K$")
ax.set_ylabel("累计方差比例（%）")

S.save(fig, "pca", "ch05", "fig05-1.png")
