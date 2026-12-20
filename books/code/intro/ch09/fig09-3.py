import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

# 图 9-3 碎石图与累计方差比例（仿真：8 个特征由 2 个公共因子加噪声生成，300 个样本，列已标准化）
rng = np.random.default_rng(11)
n = 300
a1 = np.array([0.85, 0.85, 0.80, 0.80, 0.25, 0.25, 0.20, 0.20])
a2 = np.array([0.20, 0.20, 0.25, 0.25, 0.85, 0.85, 0.80, 0.80])
F = rng.normal(size=(n, 2))
X = F @ np.vstack([a1, a2]) + 0.35 * rng.normal(size=(n, 8))
X = (X - X.mean(axis=0)) / X.std(axis=0, ddof=1)
C = np.corrcoef(X.T)
w = np.linalg.eigvalsh(C)[::-1]
p = len(w)
ratio = w / w.sum()
cum = np.cumsum(ratio)
print(np.round(w, 3), np.round(100 * ratio, 1), np.round(100 * cum, 1))

fig, ax = S.canvas(6.4, 3.3)
fig.subplots_adjust(left=0.095, right=0.905, top=0.95, bottom=0.17)
idx = np.arange(1, p + 1)
ax.bar(idx, 100 * ratio, width=0.62, color=S.DEEP_L, edgecolor=S.DEEP, linewidth=0.6, zorder=2,
       label="单个主成分解释的方差比例")
ax.set_xticks(idx)
ax.set_xticklabels([str(i) for i in idx])
ax.set_xlabel("主成分序号")
ax.set_ylabel("解释方差比例（%）")
ax.set_ylim(0, 74)
for i in range(2):
    ax.text(idx[i], 100 * ratio[i] + 1.6, "%.1f%%" % (100 * ratio[i]), ha="center", va="bottom",
            fontsize=8.2 * S.FS, color=S.DEEP)
ax.text(3.3, 11.5, "后 6 个主成分合计约 11.8%", ha="left", va="center", fontsize=8.0 * S.FS, color=S.GRAY)

ax2 = ax.twinx()
ax2.plot(idx, 100 * cum, color=S.GOLD, marker="o", ms=4.6, lw=1.5, zorder=4,
         label="累计方差比例")
ax2.set_ylim(0, 108)
ax2.set_ylabel("累计比例（%）", color=S.GOLD)
ax2.tick_params(axis="y", colors=S.GOLD)
ax2.spines["right"].set_visible(True)
ax2.spines["right"].set_color(S.GOLD)
ax2.spines["top"].set_visible(False)
ax2.grid(False)
ax2.text(2.45, 45, "前两个累计 %.1f%%" % (100 * cum[1]), ha="left", va="center",
         fontsize=8.2 * S.FS, color=S.GOLD)

S.save(fig, "intro", "ch09", "fig09-3.png")
