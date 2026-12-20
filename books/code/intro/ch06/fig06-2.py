import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
from scipy.ndimage import gaussian_filter

# 图 6-2 合成图像的奇异值衰减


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


img = synth()
s = np.linalg.svd(img, compute_uv=False)
k = np.arange(1, len(s) + 1)
energy = np.cumsum(s ** 2) / np.sum(s ** 2)

fig, ax = S.canvas(6.2, 3.1)
ax.semilogy(k, s, color=S.DEEP, lw=1.4)
ax.plot(k, s, "o", ms=3.0, mfc="white", mec=S.DEEP, mew=0.8)
ax.set_xlim(0, 82)
ax.set_ylim(1e-17, 1e2)
ax.set_xlabel("奇异值序号 $k$")
ax.set_ylabel("奇异值大小（对数刻度）")
ax.set_xticks([1, 10, 20, 30, 40, 50, 60, 70, 80])

k3 = int(np.searchsorted(energy, 0.99)) + 1
k8 = int(np.searchsorted(energy, 0.9995)) + 1
ax.plot([k3], [s[k3 - 1]], "o", ms=6.0, color=S.GOLD, zorder=5)
ax.plot([k8], [s[k8 - 1]], "o", ms=6.0, color=S.GOLD, zorder=5)
ax.annotate("前 %d 个奇异值\n占 %.1f%% 的能量" % (k3, energy[k3 - 1] * 100),
            xy=(k3, s[k3 - 1]), xytext=(11, 8.0),
            fontsize=8.0 * 1.28, color=S.GOLD,
            arrowprops=dict(arrowstyle="-", color=S.GOLD, lw=0.7, shrinkA=1, shrinkB=3))
ax.annotate("前 %d 个占 %.2f%%" % (k8, energy[k8 - 1] * 100),
            xy=(k8, s[k8 - 1]), xytext=(15, 0.35),
            fontsize=8.0 * 1.28, color=S.GOLD,
            arrowprops=dict(arrowstyle="-", color=S.GOLD, lw=0.7, shrinkA=1, shrinkB=3))
ax.annotate("尾部 $10^{-15}$ 量级\n来自舍入误差", xy=(62, s[61]), xytext=(45, 1e-7),
            fontsize=7.6 * 1.28, color=S.GRAY,
            arrowprops=dict(arrowstyle="-", color=S.GRAY, lw=0.7, shrinkA=1, shrinkB=3))

S.save(fig, "intro", "ch06", "fig06-2.png")
