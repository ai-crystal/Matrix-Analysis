import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 3-2 一张合成灰度图的截断 SVD 近似
S.setup()


def make(n=120):
    """合成图像：线性渐变背景 + 圆盘 + 高斯亮斑 + 一条斜带。"""
    y, x = np.mgrid[-1:1:n * 1j, -1:1:n * 1j]
    img = 0.42 + 0.18 * x - 0.08 * y
    r = np.sqrt((x + 0.35) ** 2 + (y - 0.28) ** 2)
    img = img + 0.40 * (r < 0.30)
    img = img + 0.45 * np.exp(-((x - 0.42) ** 2 + (y + 0.38) ** 2) / 0.018)
    band = 0.55 * x + 0.84 * y + 0.05
    img = img + 0.16 * np.exp(-(band ** 2) / 0.0025)
    return np.clip(img, 0.0, 1.0)


img = make()
U, s, Vt = np.linalg.svd(img)
tot = np.sum(s ** 2)

fig, axes = plt.subplots(1, 4, figsize=(6.8, 2.02))
labels = [("原图", None), ("秩 1 近似", 1), ("秩 5 近似", 5), ("秩 20 近似", 20)]
for ax, (name, k) in zip(axes, labels):
    if k is None:
        rep = img
        title = name
    else:
        rep = (U[:, :k] * s[:k]) @ Vt[:k, :]
        err = np.sqrt(np.sum((img - rep) ** 2)) / np.sqrt(tot)
        title = "%s，误差 %.1f%%" % (name, 100 * err)
    ax.imshow(rep, cmap="gray", vmin=0.0, vmax=1.0, interpolation="nearest")
    ax.set_xticks([])
    ax.set_yticks([])
    ax.grid(False)
    for sp in ax.spines.values():
        sp.set_edgecolor(S.LGRAY)
        sp.set_linewidth(0.6)
    ax.set_title(title, fontsize=7.8, pad=3.5)

fig.tight_layout(pad=0.35, w_pad=0.5)
S.save(fig, "spectrum", "ch03", "fig03-2.png")
