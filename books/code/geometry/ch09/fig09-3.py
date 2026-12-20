import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# 图 9-3 正定、半正定、不定三种二次型曲面的形状（由公式计算）
S.setup()
fig = plt.figure(figsize=(6.8, 2.75))
u = np.linspace(-1.3, 1.3, 90)
U, V = np.meshgrid(u, u)
surfs = [
    (U**2 + V**2, "正定\n$z=x_1^2+x_2^2$"),
    (U**2, "半正定\n$z=x_1^2$"),
    (U**2 - V**2, "不定\n$z=x_1^2-x_2^2$"),
]
for k, (Z, cap) in enumerate(surfs):
    ax = fig.add_subplot(1, 3, k + 1, projection="3d")
    ax.plot_surface(U, V, Z, cmap="viridis", rstride=2, cstride=2,
                    linewidth=0, antialiased=True, alpha=0.96, shade=True)
    ax.set_xlim(-1.3, 1.3)
    ax.set_ylim(-1.3, 1.3)
    ax.set_zlim(-1.9, 3.4)
    ax.view_init(elev=24, azim=-60)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_zticks([])
    ax.grid(False)
    ax.set_xlabel("$x_1$", labelpad=-9, fontsize=10)
    ax.set_ylabel("$x_2$", labelpad=-9, fontsize=10)
    for pane in (ax.xaxis.pane, ax.yaxis.pane, ax.zaxis.pane):
        pane.set_facecolor((1, 1, 1, 0))
        pane.set_edgecolor(S.LGRAY)
        pane.set_linewidth(0.5)
    ax.text2D(0.5, -0.10, cap, transform=ax.transAxes, ha="center", va="top",
              fontsize=9.6, color=S.INK, linespacing=1.35)

fig.subplots_adjust(left=0.005, right=0.995, top=1.0, bottom=0.16, wspace=0.0)
S.save(fig, "geometry", "ch09", "fig09-3.png")
