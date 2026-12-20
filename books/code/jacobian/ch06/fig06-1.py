# -*- coding: utf-8 -*-
"""图 6-1　正定与不定的海森：极小点的碗与鞍点的马鞍面（由公式计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import figstyle as S

fig = plt.figure(figsize=(6.8, 2.95))
S.setup()

cmap_deep = LinearSegmentedColormap.from_list("deep", [S.DEEP_XL, S.DEEP_L, S.DEEP])
cmap_gold = LinearSegmentedColormap.from_list("gold", [S.GOLD_L, S.GOLD, S.RED])

t = np.linspace(-1.15, 1.15, 61)
X, Y = np.meshgrid(t, t)

panels = [
    (X ** 2 + 2.0 * Y ** 2, cmap_deep, "极小点：$H=\\mathrm{diag}(2,4)$ 正定", [0, 1, 2, 3, 4]),
    (X ** 2 - Y ** 2, cmap_gold, "鞍点：$H=\\mathrm{diag}(2,-2)$ 不定", [-1.2, -0.6, 0, 0.6, 1.2]),
]

for k, (Z, cmap, note, zt) in enumerate(panels):
    ax = fig.add_subplot(1, 2, k + 1, projection="3d")
    ax.plot_surface(X, Y, Z, cmap=cmap, linewidth=0, antialiased=True, alpha=0.95,
                    rstride=3, cstride=3)
    ax.view_init(elev=24, azim=-56)
    ax.set_xlabel("$x$", labelpad=1)
    ax.set_ylabel("$y$", labelpad=1)
    ax.set_xticks([-1, 0, 1])
    ax.set_yticks([-1, 0, 1])
    ax.set_zticks(zt)
    ax.tick_params(labelsize=8, pad=1)
    ax.set_box_aspect((1, 1, 0.62), zoom=1.10)
    for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
        axis.pane.set_facecolor((1, 1, 1, 0.0))
        axis.pane.set_edgecolor(S.LGRAY)
        axis._axinfo["grid"]["color"] = S.LGRAY
        axis._axinfo["grid"]["linewidth"] = 0.5
    ax.text2D(0.5, -0.13, note, transform=ax.transAxes, ha="center", va="top",
              fontsize=9.2 * 1.1, color=S.INK)
    ax.plot([0], [0], [0], "o", color=S.INK, ms=3.2)

fig.subplots_adjust(left=0.005, right=0.985, top=1.04, bottom=0.17, wspace=0.0)
S.save(fig, "jacobian", "ch06", "fig06-1.png")
