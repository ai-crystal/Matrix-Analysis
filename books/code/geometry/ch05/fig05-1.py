import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np


def base(fig, rect, xlim, ylim, title):
    ax = fig.add_axes(rect)
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axhline(0, color=S.GRAY, lw=0.7, zorder=1)
    ax.axvline(0, color=S.GRAY, lw=0.7, zorder=1)
    ax.set_xticks(range(int(np.ceil(xlim[0])), int(xlim[1]) + 1))
    ax.set_yticks(range(int(np.ceil(ylim[0])), int(ylim[1]) + 1))
    ax.tick_params(labelsize=7.2, length=2.0, pad=1.0)
    ax.grid(True, color=S.LGRAY, lw=0.4, alpha=0.45)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_visible(False)
    ax.set_title(title, loc="left", fontsize=9.6, color=S.INK, pad=3)
    return ax


fig, _ = S.canvas(6.8, 3.9)
_.remove()

# (a) 2D: rank 1, plane flattened to a line
ax = base(fig, [0.035, 0.08, 0.43, 0.78], (-0.6, 2.65), (-0.5, 2.55),
          "(a) 平面压成直线")
sq = np.array([[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]], dtype=float)
ax.fill(sq[:, 0], sq[:, 1], color=S.DEEP_XL, alpha=0.6, zorder=2)
ax.plot(sq[:, 0], sq[:, 1], color=S.DEEP_L, lw=1.2, zorder=3)
for p in [(1, 0), (1, 1), (0, 1)]:
    ax.scatter(*p, s=14, color=S.DEEP, zorder=5)
S.label(ax, 1.07, -0.02, "(1,0)", fs=7.4, color=S.DEEP, ha="left", va="top")
S.label(ax, 1.02, 1.10, "(1,1)", fs=7.4, color=S.DEEP, ha="left", va="bottom")
S.label(ax, -0.10, 1.05, "(0,1)", fs=7.4, color=S.DEEP, ha="right", va="bottom")
S.label(ax, 1.35, 0.30, "输入：单位正方形", fs=7.8, color=S.INK, ha="left",
        va="bottom")
S.label(ax, 1.35, 0.02, "A = [[1, 2], [2, 4]]",
        fs=7.6, color=S.INK, ha="left", va="bottom")

# (b) 3D: rank 2, space flattened to a plane
ax3 = fig.add_axes([0.47, 0.0, 0.52, 0.95], projection="3d")
ax3.set_box_aspect((1, 1, 1.2))
ax3.computed_zorder = False
# unit cube edges (input) in light gray dashed
cube = np.array([[0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0],
                 [0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1]], dtype=float)
edges = [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4),
         (0, 4), (1, 5), (2, 6), (3, 7)]
for i, j in edges:
    ax3.plot(*zip(cube[i], cube[j]), color=S.GRAY, lw=0.7, ls="--", alpha=0.8,
             zorder=1)
# image parallelogram: spanned by c1=(1,0,1), c2=(1,1,2) with c3=c2-c1
c1 = np.array([1.0, 0, 1])
c2 = np.array([1.0, 1, 2])
c3 = c2 - c1
v0 = np.zeros(3)
v1 = c2 - c1
v2 = 2 * c2 - c1
v3 = 2 * c2
quad = np.array([v0, v1, v2, v3, v0])
ax3.plot_trisurf([v0[0], v1[0], v2[0], v3[0]], [v0[1], v1[1], v2[1], v3[1]],
                 [v0[2], v1[2], v2[2], v3[2]], triangles=[[0, 1, 2], [0, 2, 3]],
                 color=S.GOLD_L, alpha=0.55, linewidth=0, shade=False, zorder=4)
ax3.plot(quad[:, 0], quad[:, 1], quad[:, 2], color=S.GOLD, lw=1.4, zorder=5)
for vec, lab, col, off in [(c1, r"$B\mathbf{e}_1$", S.DEEP, (0.10, -0.28, 0.12)),
                           (c2, r"$B\mathbf{e}_2$", S.DEEP, (0.14, 0.10, 0.12)),
                           (c3, r"$B\mathbf{e}_3$", S.PLUM, (-0.32, 0.16, 0.10))]:
    ax3.quiver(0, 0, 0, *vec, color=col, lw=1.4, arrow_length_ratio=0.10,
               zorder=8)
    ax3.text(vec[0] + off[0], vec[1] + off[1], vec[2] + off[2], lab, fontsize=9.2,
             color=col, zorder=9,
             bbox=dict(facecolor="white", alpha=0.78, edgecolor="none", pad=1.2))
ax3.text2D(0.0, 0.865, "像：平面 $z=x+y$，维数 2", transform=ax3.transAxes,
           fontsize=8.4, color=S.INK, zorder=9)
ax3.set_xlim(0, 2.3)
ax3.set_ylim(0, 2.4)
ax3.set_zlim(0, 4.3)
ax3.set_xticks([0, 1, 2])
ax3.set_yticks([0, 1, 2])
ax3.set_zticks([0, 1, 2, 3, 4])
ax3.tick_params(labelsize=6.8, pad=0.3)
ax3.view_init(elev=16, azim=-68)
ax3.set_title(r"(b) 空间压成平面（$B$ 的像）", loc="left", fontsize=9.6,
              color=S.INK, pad=0, y=0.98)
ax3.set_title(r"(b) 空间压成平面（$B$ 的像）", loc="left", fontsize=9.6,
              color=S.INK, pad=0)

S.save(fig, "geometry", "ch05", "fig05-1.png")
