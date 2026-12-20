import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter

# 图 6-3 合成图像在不同秩下的近似


def synth(n=80):
    """由公式生成的合成图像：亮斑、圆盘与一条斜带，再做轻微模糊。"""
    x = np.linspace(-1, 1, n)
    X, Y = np.meshgrid(x, x)
    img = 0.18 * np.ones_like(X)
    img += 0.65 * np.exp(-4.5 * ((X - 0.30) ** 2 + (Y - 0.25) ** 2))
    img += 0.45 * np.exp(-9.0 * ((X + 0.45) ** 2 + (Y + 0.40) ** 2))
    img[(X + 0.20) ** 2 + (Y - 0.10) ** 2 < 0.30 ** 2] = 0.92
    img[np.abs((X + 0.55) + (Y + 0.15)) < 0.10] = 0.55
    img = gaussian_filter(img, 2.0)
    return np.clip(img, 0, 1)


def approx(U, s, Vt, k):
    return U[:, :k] @ np.diag(s[:k]) @ Vt[:k, :]


img = synth()
U, s, Vt = np.linalg.svd(img)
norm = np.linalg.norm(img)

S.setup()
fig, axes = plt.subplots(2, 2, figsize=(5.2, 5.3))
fig.subplots_adjust(left=0.02, right=0.98, top=0.94, bottom=0.02, wspace=0.08, hspace=0.16)

panels = [(None, "原图"), (1, "秩 1"), (5, "秩 5"), (20, "秩 20")]
for ax, (k, name) in zip(axes.ravel(), panels):
    if k is None:
        show = img
        title = name
    else:
        show = approx(U, s, Vt, k)
        err = np.linalg.norm(img - show) / norm
        if err < 0.001:
            title = "%s（相对误差小于 0.1%%）" % name
        else:
            title = "%s（相对误差 %.1f%%）" % (name, err * 100)
    ax.imshow(show, cmap="gray", vmin=0, vmax=1, interpolation="nearest")
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(True)
        sp.set_color(S.LGRAY)
    ax.set_title(title, fontsize=8.6 * 1.28, color=S.DEEP, pad=4)

S.save(fig, "intro", "ch06", "fig06-3.png")
