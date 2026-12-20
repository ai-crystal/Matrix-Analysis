import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

# 图 4-2 相容方程组的解集是一条仿射直线，最小范数解是离原点最近的点
S.setup()
fig = plt.figure(figsize=(5.0, 4.05))
ax = fig.add_subplot(111, projection="3d")

t = np.linspace(-0.45, 1.55, 40)
line = np.array([1.0 - t, t, 2.0 - t])
ax.plot(line[0], line[1], line[2], color=S.DEEP, lw=1.6)
ax.plot([0], [0], [0], marker="o", ms=5.0, color=S.INK)
ax.plot([0], [1], [1], marker="o", ms=6.0, color=S.RED)
ax.plot([1], [0], [2], marker="s", ms=5.0, color=S.GOLD)
ax.plot([0, 0], [0, 1], [0, 1], color=S.RED, lw=1.1, ls=(0, (4, 3)))

handles = [
    Line2D([], [], color=S.DEEP, lw=1.6, label=r"解集 $\mathbf{x}(t)$"),
    Line2D([], [], color=S.RED, marker="o", ls="none", ms=5.0,
           label=r"最小范数解 $\mathbf{x}^{+}$"),
    Line2D([], [], color=S.GOLD, marker="s", ls="none", ms=4.6, label=r"特解 $\mathbf{x}(0)$"),
    Line2D([], [], color=S.INK, marker="o", ls="none", ms=4.6, label="原点"),
]
ax.legend(handles=handles, frameon=False, fontsize=7.8, loc="upper left",
          bbox_to_anchor=(0.02, 0.98), handlelength=1.4, labelspacing=0.55)

ax.set_xlim(-0.8, 1.7)
ax.set_ylim(-0.8, 1.7)
ax.set_zlim(0.2, 2.8)
ax.set_xlabel(r"$x_1$", fontsize=9.2, labelpad=-5)
ax.set_ylabel(r"$x_2$", fontsize=9.2, labelpad=-5)
ax.set_zlabel(r"$x_3$", fontsize=9.2, labelpad=-5)
ax.tick_params(labelsize=7.0, pad=-2)
ax.view_init(elev=16, azim=-72)
ax.set_box_aspect((1, 1, 1.1))
ax.grid(True)

fig.subplots_adjust(left=0.0, right=0.93, top=1.0, bottom=0.0)
S.save(fig, "spectrum", "ch04", "fig04-2.png")
