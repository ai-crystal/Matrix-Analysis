import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 8-2 非负矩阵分解的几何（左）与 3 个词、4 篇文档例子的分解结果（右）
# 左：数据点由两个非负基向量 w1、w2 的非负组合生成（仿真示意）
rng = np.random.default_rng(3)
W0 = np.array([[1.0, 0.25], [0.2, 1.0]])
Hh = rng.uniform(0, 1, (2, 260)) ** 1.4
P = (W0 @ Hh).T

S.setup()
fig = plt.figure(figsize=(6.8, 3.3))
ax = fig.add_axes([0.065, 0.15, 0.36, 0.80])

xmax, ymax = 1.45, 1.30
for j, c in ((0, S.DEEP), (1, S.TEAL)):
    w = W0[:, j]
    ax.plot([0, xmax], [0, w[1] / w[0] * xmax], color=c, lw=1.4)
# 锥形区域：两条射线之间、坐标轴范围内的部分
ax.fill([0, xmax, xmax, ymax * W0[0, 1] / W0[1, 1], 0],
        [0, W0[1, 0] / W0[0, 0] * xmax, ymax, ymax, 0],
        color=S.DEEP_XL, alpha=0.55, lw=0, zorder=1)
ax.plot(P[:, 0], P[:, 1], "o", ms=3.4, color=S.GOLD, alpha=0.85, mec="none", zorder=4)
ax.text(1.10, 0.16, "$\\mathbf{w}_1$", fontsize=10.0, color=S.DEEP)
ax.text(0.16, 1.12, "$\\mathbf{w}_2$", fontsize=10.0, color=S.TEAL)
p = W0 @ np.array([0.95, 0.85])
ax.plot([p[0], p[0] - 0.95 * W0[0, 0]], [p[1], p[1] - 0.95 * W0[1, 0]], ls=(0, (2, 2)),
        color=S.GRAY, lw=0.8, zorder=3)
ax.plot([p[0], p[0] - 0.85 * W0[0, 1]], [p[1], p[1] - 0.85 * W0[1, 1]], ls=(0, (2, 2)),
        color=S.GRAY, lw=0.8, zorder=3)
ax.plot(p[0], p[1], "o", ms=5.0, color=S.INK, zorder=5)
ax.annotate("$\\mathbf{x}=h_1\\mathbf{w}_1+h_2\\mathbf{w}_2$", xy=(p[0], p[1]),
            xytext=(0.99, 1.235), fontsize=9.0, color=S.INK, ha="left",
            arrowprops=dict(arrowstyle="-|>", color=S.GRAY, lw=0.8,
                            connectionstyle="arc3,rad=-0.15"))
ax.set_xlim(-0.02, 1.45)
ax.set_ylim(-0.02, 1.30)
ax.set_aspect("equal")
ax.set_xlabel("第 1 个词的计数")
ax.set_ylabel("第 2 个词的计数")
ax.set_title("(a) 数据点落在非负锥里", loc="left", fontsize=9.6, color=S.INK, pad=4)

# 右：3 个词 × 4 篇文档的计数矩阵与 NMF 的分解结果（乘性更新，L1 惩罚 0.5）
X = np.array([[24.0, 19.0, 9.0, 4.0], [4.0, 9.0, 19.0, 24.0], [8.0, 9.0, 11.0, 12.0]])
Wf = np.array([[0.667, 0.100], [0.111, 0.600], [0.222, 0.300]])
Hf = np.array([[36.0, 27.0, 9.0, 0.0], [0.0, 10.0, 30.0, 40.0]])


def heat(axh, M, fmt, vmax, fs=8.4):
    cmap = plt.get_cmap("Blues")
    axh.imshow(M, cmap=cmap, vmin=0, vmax=vmax, aspect="auto")
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            v = M[i, j]
            axh.text(j, i, fmt % v, ha="center", va="center", fontsize=fs,
                     color="white" if v > 0.62 * vmax else S.INK)
    axh.set_xticks([])
    axh.set_yticks([])
    axh.grid(False)
    for sp in axh.spines.values():
        sp.set_visible(False)


y0, hh = 0.34, 0.32
cw = 0.040
axx = fig.add_axes([0.495, y0, 4 * cw, hh])
heat(axx, X, "%.0f", 24.0)
axw = fig.add_axes([0.690, y0, 2 * cw, hh])
heat(axw, Wf, "%.2f", 0.70, fs=7.6)
axh2 = fig.add_axes([0.805, y0, 4 * cw, hh])
heat(axh2, Hf, "%.0f", 40.0, fs=8.0)
fig.text(0.672, y0 + hh / 2, "$\\approx$", fontsize=14, color=S.INK, ha="center", va="center")
fig.text(0.787, y0 + hh / 2, "$\\times$", fontsize=12, color=S.INK, ha="center", va="center")
fig.text(0.497, 0.89, "(b) 计数矩阵的秩 2 分解", fontsize=9.6, color=S.INK)
fig.text(0.497, y0 + hh + 0.02, "$X$", fontsize=9.2, color=S.GRAY)
fig.text(0.692, y0 + hh + 0.02, "$W$", fontsize=9.2, color=S.GRAY)
fig.text(0.807, y0 + hh + 0.02, "$H$", fontsize=9.2, color=S.GRAY)

S.save(fig, "pca", "ch08", "fig08-2.png")
