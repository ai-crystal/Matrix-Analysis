import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 12-1 一个小型词-上下文共现矩阵的奇异值与词向量的二维投影
# 9 个词 × 7 个上下文词（说、戴、住、吃、甜、香、的）的计数表由设定的搭配概率抽样得到
# （每行总次数 120～240，随机种子 0），不是真实语料统计，只用于演示 SVD 给词排坐标的机制。
WORDS = ["国王", "王后", "王子", "王冠", "城堡", "苹果", "香蕉", "葡萄", "西瓜"]
CTX = ["说", "戴", "住", "吃", "甜", "香", "的"]
PROFILE = {
    "国王": ([0.49, 0.07, 0.14, 0, 0, 0, 0.30], 240),
    "王后": ([0.43, 0.15, 0.11, 0, 0, 0, 0.30], 180),
    "王子": ([0.53, 0.06, 0.11, 0, 0, 0, 0.30], 150),
    "王冠": ([0.00, 0.66, 0.04, 0, 0, 0, 0.30], 120),
    "城堡": ([0.03, 0.03, 0.64, 0, 0, 0, 0.30], 130),
    "苹果": ([0, 0, 0, 0.35, 0.25, 0.10, 0.30], 220),
    "香蕉": ([0, 0, 0, 0.39, 0.21, 0.10, 0.30], 170),
    "葡萄": ([0, 0, 0, 0.35, 0.28, 0.07, 0.30], 140),
    "西瓜": ([0, 0, 0, 0.31, 0.35, 0.04, 0.30], 120),
}
rng = np.random.default_rng(0)
W = np.zeros((len(WORDS), len(CTX)))
for i, w in enumerate(WORDS):
    p, N = PROFILE[w]
    p = np.array(p, float)
    W[i] = rng.multinomial(N, p / p.sum())
U, s, Vt = np.linalg.svd(W, full_matrices=False)
E = U[:, :2] * np.sqrt(s[:2])
energy = (s ** 2) / (s ** 2).sum()

S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.7, 3.35), gridspec_kw=dict(width_ratios=[1.0, 1.32]))
fig.subplots_adjust(left=0.075, right=0.985, top=0.955, bottom=0.145, wspace=0.28)
box = dict(boxstyle="round,pad=0.3", fc="white", ec=S.LGRAY, lw=0.6, alpha=0.94)

ax = axes[0]
cols = [S.DEEP] * 4 + [S.LGRAY] * 3
ax.bar(np.arange(1, len(s) + 1), s, width=0.62, color=cols, edgecolor="none")
ax.set_xticks(np.arange(1, len(s) + 1))
ax.set_xlabel("奇异值序号")
ax.set_ylabel("奇异值")
ax.set_ylim(0, 262)
ax.text(0.035, 0.955, "(a) 奇异值", transform=ax.transAxes, fontsize=9.2, color=S.INK,
        ha="left", va="top", bbox=box)
ax.text(0.965, 0.955, "前 4 个占 %.1f%% 的能量" % (100 * energy[:4].sum()), transform=ax.transAxes,
        fontsize=8.8, color=S.INK, ha="right", va="top", bbox=box)

ax = axes[1]
ax.axhline(0, color=S.LGRAY, lw=0.8, zorder=1)
ax.axvline(0, color=S.LGRAY, lw=0.8, zorder=1)
for i, w in enumerate(WORDS):
    ax.plot(E[i, 0], E[i, 1], "o", ms=4.8, color=S.DEEP, zorder=4)
# 标注位置（数据坐标）：手工排开，避免相互遮挡
POS = {
    "国王": (-8.55, 5.55, "left", "bottom"),
    "王后": (-6.45, 3.95, "right", "bottom"),
    "王子": (-5.10, 3.55, "left", "bottom"),
    "城堡": (-3.45, 2.05, "right", "bottom"),
    "王冠": (-2.20, 0.78, "left", "top"),
    "苹果": (-5.75, -7.10, "right", "top"),
    "香蕉": (-4.55, -5.80, "right", "top"),
    "葡萄": (-3.10, -4.80, "left", "top"),
    "西瓜": (-2.60, -3.60, "left", "bottom"),
}
for i, w in enumerate(WORDS):
    tx, ty, ha, va = POS[w]
    ax.annotate(w, xy=(E[i, 0], E[i, 1]), xytext=(tx, ty), fontsize=8.8, color=S.INK,
                ha=ha, va=va, zorder=6,
                arrowprops=dict(arrowstyle="-", color=S.GRAY, lw=0.55, shrinkA=1.0, shrinkB=2.5))
ax.text(0.965, 0.035, "(b) 词向量的二维投影", transform=ax.transAxes, fontsize=9.2, color=S.INK,
        ha="right", va="bottom", bbox=box)
ax.set_xlabel("第 1 个奇异方向上的坐标")
ax.set_ylabel("第 2 个奇异方向上的坐标")
ax.set_xlim(-10.2, 0.4)
ax.set_ylim(-8.3, 7.6)

S.save(fig, "pca", "ch12", "fig12-1.png")
print("W", W.astype(int).tolist())
print("s", s.round(1), "energy4", energy[:4].sum().round(4))
for i, w in enumerate(WORDS):
    d = np.linalg.norm(E - E[i], axis=1)
    d[i] = 1e9
    print(w, E[i].round(2), "nearest", WORDS[int(d.argmin())])
