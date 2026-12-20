import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 9-2 合成测试图像的 SVD 截断重构
# 96×96 图像：渐变背景、圆盘、圆环、条纹块与三角形，全部由下面的解析式算出，不是照片。
def test_image(m=96):
    t = np.linspace(0, 1, m)
    x, y = np.meshgrid(t, t[::-1])
    img = 0.16 + 0.30 * x + 0.10 * y
    img += 0.55 * ((x - 0.30) ** 2 + (y - 0.36) ** 2 < 0.19 ** 2)
    r = np.sqrt((x - 0.70) ** 2 + (y - 0.68) ** 2)
    img += 0.45 * ((r > 0.135) & (r < 0.165))
    blk = (x > 0.50) & (x < 0.90) & (y > 0.14) & (y < 0.40)
    img += 0.32 * blk * (0.5 + 0.5 * np.sin(2 * np.pi * 11 * (x + 0.4 * y)))
    tri = (y < 0.30) & (y > 0.10) & (np.abs(x - 0.24) < 0.10 * (0.30 - y) / 0.20)
    img -= 0.42 * tri
    return np.clip(img, 0, 1)


A = test_image(96)
U, s, Vt = np.linalg.svd(A, full_matrices=False)
cum = np.cumsum(s ** 2) / (s ** 2).sum()

S.setup()
fig, axes = plt.subplots(1, 4, figsize=(6.6, 2.15))
fig.subplots_adjust(left=0.012, right=0.988, top=0.985, bottom=0.13, wspace=0.05)

panels = [(A, "原图")]
for k in (1, 5, 20):
    Ak = (U[:, :k] * s[:k]) @ Vt[:k]
    panels.append((Ak, "k = %d　能量 %.1f%%" % (k, 100 * cum[k - 1])))

for ax, (img, lab) in zip(axes, panels):
    ax.imshow(np.clip(img, 0, 1), cmap="gray", vmin=0, vmax=1, interpolation="bilinear")
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.text(0.5, -0.045, lab, transform=ax.transAxes, ha="center", va="top",
            fontsize=8.4, color=S.INK)

S.save(fig, "pca", "ch09", "fig09-2.png")
for k in (1, 2, 5, 10, 20, 30):
    Ak = (U[:, :k] * s[:k]) @ Vt[:k]
    print(k, "energy %.4f" % cum[k - 1], "rel err %.4f" % (np.linalg.norm(A - Ak) / np.linalg.norm(A)))
print("sigma", s[:6].round(2))
