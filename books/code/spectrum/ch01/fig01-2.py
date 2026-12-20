import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 1-2 秩为 0、1、2 的二维线性变换
S.setup()
fig, axes = plt.subplots(1, 3, figsize=(6.8, 2.62))

g = np.linspace(-1, 1, 21)
t = np.linspace(-1, 1, 60)

mats = [
    (np.zeros((2, 2)), "秩 0", "平面压成一点"),
    (np.array([[1.0, 2.0], [2.0, 4.0]]) / 3.0, "秩 1", "平面压成直线"),
    (np.array([[1.0, -1.0], [1.0, 1.0]]), "秩 2", "平面仍是平面"),
]

for k, (ax, (M, t1, t2)) in enumerate(zip(axes, mats)):
    ax.set_aspect("equal")
    ax.set_xlim(-2.35, 2.35)
    ax.set_ylim(-2.35, 2.35)
    ax.grid(False)
    ax.set_xticks([-2, 0, 2])
    ax.set_yticks([-2, 0, 2])
    ax.tick_params(labelsize=7.2, length=2.2, pad=1.5)
    ax.set_title(t1 + "　" + t2, fontsize=8.4, pad=4.5, color=S.INK)

    # 原来的单位正方形（虚线参考）
    ax.plot([-1, -1, 1, 1, -1], [-1, 1, 1, -1, -1], color=S.GRAY, lw=0.8,
            ls=(0, (4, 3)), zorder=1)

    if k == 0:
        ax.plot([0], [0], marker="o", ms=5.0, color=S.DEEP, zorder=5)
        ax.annotate("全部落到原点", xy=(0.12, 0.12), xytext=(0.55, 1.35),
                    fontsize=7.4, color=S.DEEP,
                    arrowprops=dict(arrowstyle="-|>", color=S.DEEP, lw=0.8))
        ax.text(-1.0, -1.55, "虚线：原单位正方形", fontsize=6.9, color=S.GRAY)
        continue

    # 网格线
    for c in g:
        pts = np.vstack([np.full_like(t, c), t])
        P = M @ pts
        ax.plot(P[0], P[1], color=S.GOLD, lw=(2.4 if k == 1 else 0.55), alpha=(0.28 if k == 1 else 0.75), zorder=2)
        pts = np.vstack([t, np.full_like(t, c)])
        P = M @ pts
        ax.plot(P[0], P[1], color=S.GOLD, lw=(2.4 if k == 1 else 0.55), alpha=(0.28 if k == 1 else 0.75), zorder=2)

    # 单位正方形边界
    sq = np.array([[-1, -1, 1, 1, -1], [-1, 1, 1, -1, -1]], dtype=float)
    Q = M @ sq
    ax.plot(Q[0], Q[1], color=S.DEEP, lw=(1.1 if k == 1 else 1.6), zorder=4)

    if k == 1:
        u = np.array([1.0, 2.0]) / np.sqrt(5)
        ax.annotate("像空间：一条直线", xy=(1.15 * u[0], 1.15 * u[1]),
                    xytext=(-2.25, 1.78), fontsize=7.4, color=S.RED,
                    arrowprops=dict(arrowstyle="-|>", color=S.RED, lw=0.8))
    if k == 2:
        ax.text(-2.25, 1.78, "面积变为 2 倍", fontsize=7.4, color=S.DEEP)

fig.tight_layout(pad=0.4, w_pad=1.0)
S.save(fig, "spectrum", "ch01", "fig01-2.png")
