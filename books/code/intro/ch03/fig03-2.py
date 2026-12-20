import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 3-2 格什戈林圆盘：G 的三行给出三个圆盘，特征值都落在圆盘内
G = np.array([[6.0, 1.0, 0.5],
              [0.8, 4.0, 1.2],
              [0.3, 0.9, 3.0]])
lam = np.sort(np.linalg.eigvals(G).real)
centers = np.diag(G)
radii = np.abs(G).sum(axis=1) - np.abs(centers)

fig, ax = S.canvas(5.6, 4.9)
ax.set_aspect("equal")
ax.grid(False)
ax.axhline(0, color=S.GRAY, lw=0.8, zorder=2)

colors = [S.DEEP, S.TEAL, S.GOLD]
handles = []
for c, r, col, tag in zip(centers, radii, colors, ("1", "2", "3")):
    ax.add_patch(plt.Circle((c, 0.0), r, fill=False, ec=col, lw=1.3, zorder=3))
    ax.add_patch(plt.Circle((c, 0.0), 0.055, color=col, zorder=5))
    handles.append(plt.Line2D([], [], color=col, lw=1.3,
                              label="第 %s 行：圆心 %.0f，半径 %.1f" % (tag, c, r)))

# 特征值：2.340 与 6.506 标在轴下方，4.154 标在轴上方，避开圆盘边界
offsets = {-1: -0.30, 0: 0.95, 1: -0.30}
for k, v in enumerate(lam):
    ax.plot([v], [0.0], marker="x", color=S.RED, markersize=8, mew=1.6, zorder=6)
    dy = offsets[k - 1]
    ax.text(v, dy, "%.3f" % v, fontsize=8.4, color=S.RED,
            ha="center", va="bottom" if dy > 0 else "top", zorder=6)
handles.append(plt.Line2D([], [], color=S.RED, marker="x", ls="none", markersize=8, mew=1.6,
                          label="特征值"))

ax.legend(handles=handles, loc="lower center", ncol=1, fontsize=8.0, frameon=True,
          borderpad=0.5, labelspacing=0.35, handlelength=1.6,
          facecolor="white", edgecolor=S.LGRAY)

ax.set_xlim(1.3, 8.1)
ax.set_ylim(-3.75, 2.35)
ax.set_yticks([-2, -1, 0, 1, 2])
ax.set_xticks([2, 3, 4, 5, 6, 7, 8])
ax.set_xlabel("实部")
ax.set_ylabel("虚部")
ax.set_xlabel("实部", labelpad=2)

S.save(fig, "intro", "ch03", "fig03-2.png")
