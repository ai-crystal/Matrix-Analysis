import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 9-3 合成测试图像的奇异值谱与累计能量（与图 9-2 同一张 96×96 图像）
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
s = np.linalg.svd(A, compute_uv=False)
E = s ** 2
cum = np.cumsum(E) / E.sum()
kk = np.arange(1, len(s) + 1)

S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.6, 2.85))
fig.subplots_adjust(left=0.095, right=0.985, top=0.96, bottom=0.175, wspace=0.26)

ax = axes[0]
ax.semilogy(kk[:40], s[:40], "-o", ms=3.4, lw=1.2, color=S.DEEP)
ax.axhline(s[0] * 1e-2, color=S.GRAY, lw=0.8, ls="--")
ax.text(39.4, s[0] * 1e-2 * 1.35, r"$\sigma_1$ 的 1%", fontsize=8.6, color=S.GRAY,
        ha="right", va="bottom")
ax.set_xlabel("奇异值序号 $k$")
ax.set_ylabel("奇异值 $\\sigma_k$（对数轴）")
ax.set_xlim(0, 41)
ax.set_ylim(0.12, 120)

ax = axes[1]
ax.plot(kk[:40], 100 * cum[:40], "-", lw=1.5, color=S.DEEP)
for k, tx, ty in ((1, 4.2, 89.6), (5, 9.0, 95.0), (20, 21.0, 97.6)):
    ax.plot([k], [100 * cum[k - 1]], "o", ms=5, color=S.GOLD, zorder=5)
    ax.annotate("$k$=%d，%.1f%%" % (k, 100 * cum[k - 1]), xy=(k, 100 * cum[k - 1]),
                xytext=(tx, ty), fontsize=8.6, color=S.INK, ha="left", va="center",
                arrowprops=dict(arrowstyle="-", color=S.GRAY, lw=0.6, shrinkA=1, shrinkB=3))
ax.set_xlabel("保留的奇异值个数 $k$")
ax.set_ylabel("累计能量（%）")
ax.set_xlim(0, 41)
ax.set_ylim(86, 101.5)

S.save(fig, "pca", "ch09", "fig09-3.png")
print("cum", (100 * cum[[0, 1, 4, 9, 19, 29, 39]]).round(2))
print("s1", s[0].round(2), "n s>1% s1", int((s > 0.01 * s[0]).sum()))
