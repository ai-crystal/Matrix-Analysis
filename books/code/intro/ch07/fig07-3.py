import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 7-3 复数特征值对应旋转：|lambda|=1 画圆，0.9 倍缩放画螺线
ang = np.deg2rad(30)
R = np.array([[np.cos(ang), -np.sin(ang)], [np.sin(ang), np.cos(ang)]])

S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.4, 3.2))
fig.subplots_adjust(left=0.03, right=0.985, top=0.92, bottom=0.04, wspace=0.10)

cases = [
    (R, 13, "旋转 30 度：|λ| = 1，轨迹是圆"),
    (0.9 * R, 41, "旋转 30 度并缩短：|λ| = 0.9，轨迹是螺线"),
]

for ax, (M, n, title) in zip(axes, cases):
    x = np.array([1.0, 0.0])
    pts = [x.copy()]
    for _ in range(n - 1):
        x = M @ x
        pts.append(x.copy())
    pts = np.array(pts)
    ax.set_aspect("equal")
    ax.set_xlim(-1.18, 1.18)
    ax.set_ylim(-1.18, 1.18)
    ax.set_xticks([-1, 0, 1])
    ax.set_yticks([-1, 0, 1])
    ax.set_title(title, fontsize=8.2 * 1.28, color=S.DEEP, pad=6)
    ax.axhline(0, color=S.GRAY, lw=0.6)
    ax.axvline(0, color=S.GRAY, lw=0.6)
    ax.plot(pts[:, 0], pts[:, 1], "-o", color=S.DEEP, lw=0.9, ms=3.0,
            mfc="white", mew=0.7, zorder=3)
    ax.plot(pts[0, 0], pts[0, 1], "o", ms=5.6, color=S.GOLD, zorder=5)
    ax.annotate("", xy=(pts[:, 0][1], pts[:, 1][1]), xytext=(pts[0, 0], pts[0, 1]),
                arrowprops=dict(arrowstyle="-|>", color=S.GOLD, lw=0.9,
                                connectionstyle="arc3,rad=-0.25",
                                shrinkA=4, shrinkB=4, mutation_scale=9), zorder=4)

S.save(fig, "intro", "ch07", "fig07-3.png")
