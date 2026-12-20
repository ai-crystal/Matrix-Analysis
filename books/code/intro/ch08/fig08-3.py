import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 8-3 逻辑斯谛映射的不动点与迭代：r=2.5 收敛，r=3.2 失稳
S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.9, 3.3))
fig.subplots_adjust(left=0.065, right=0.985, top=0.92, bottom=0.14, wspace=0.22)

cases = [
    (2.5, 0.50, 24, "r = 2.5：不动点 0.6 稳定"),
    (3.2, 0.40, 14, "r = 3.2：不动点 0.6875 不稳定"),
]

for ax, (r, x0, n, title) in zip(axes, cases):
    xs = np.linspace(0, 1, 400)
    ax.plot(xs, r * xs * (1 - xs), color=S.DEEP, lw=1.4, zorder=3)
    ax.plot([0, 1], [0, 1], ls="--", color=S.GRAY, lw=0.9, zorder=2)
    # 蛛网迭代
    x = x0
    px, py = [x0], [0.0]
    for _ in range(n):
        y = r * x * (1 - x)
        px += [x, y]
        py += [y, y]
        x = y
    ax.plot(px, py, color=S.GOLD, lw=0.8, zorder=4)
    # 不动点
    xf = 1 - 1 / r
    ax.plot([xf], [xf], "o", ms=5.2, color=S.RED, zorder=6)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 0.92)
    ax.set_xticks([0, 0.5, 1])
    ax.set_yticks([0, 0.5])
    ax.set_xlabel("$x_k$")
    ax.set_ylabel("$x_{k+1}$")
    ax.set_title(title, fontsize=8.4 * 1.28, color=S.DEEP, pad=6)
    ax.text(0.03, 0.84, "红点：不动点", fontsize=7.2 * 1.28, color=S.RED, ha="left")

S.save(fig, "intro", "ch08", "fig08-3.png")
