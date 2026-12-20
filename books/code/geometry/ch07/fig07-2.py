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
    ax.set_title(title, loc="left", fontsize=9.4, color=S.INK, pad=3)
    return ax


fig, _ = S.canvas(6.8, 3.8)
_.remove()

# (a) 三点拟合直线
ax = base(fig, [0.04, 0.08, 0.43, 0.82], (-0.3, 2.5), (0.2, 3.4),
          "(a) 三点与最小二乘直线")
xs = np.linspace(-0.05, 2.25, 50)
ax.plot(xs, 2.0 / 3 + xs, color=S.DEEP, lw=1.4, zorder=3)
pts = [(0.0, 1.0), (1.0, 1.0), (2.0, 3.0)]
for x0, y0 in pts:
    yl = 2.0 / 3 + x0
    ax.plot([x0, x0], [y0, yl], color=S.RED, lw=1.1, ls="--", zorder=2)
    ax.scatter([x0], [y0], s=26, color=S.GOLD, zorder=5)
S.label(ax, 0.04, 1.14, "(0,1)", fs=7.4, color=S.GOLD, ha="left", va="bottom")
S.label(ax, 1.10, 0.94, "(1,1)", fs=7.4, color=S.GOLD, ha="left", va="center")
S.label(ax, 1.93, 3.08, "(2,3)", fs=7.4, color=S.GOLD, ha="right", va="bottom")
S.label(ax, 0.08, 2.95, r"$y=\frac{2}{3}+x$", fs=8.2, color=S.DEEP, ha="left",
        va="center")
S.label(ax, 0.08, 2.62, "残差平方和 = 2/3", fs=7.6, color=S.INK, ha="left",
        va="center")
S.label(ax, 0.08, 2.32, "红色虚线：残差", fs=7.4, color=S.RED, ha="left",
        va="center")
S.label(ax, 2.42, 0.45, "x", fs=8.4, color=S.INK, ha="center", va="center")
S.label(ax, -0.18, 3.05, "y", fs=8.4, color=S.INK, ha="center", va="center")

# (b) 三维列空间、投影与误差
ax3 = fig.add_axes([0.48, 0.0, 0.51, 0.95], projection="3d")
ax3.set_box_aspect((1, 1.7, 2.0))
ax3.computed_zorder = False
a1 = np.array([1.0, 1.0, 1.0])
a2 = np.array([0.0, 1.0, 2.0])
B = np.array([1.0, 1.0, 3.0])
xhat = np.array([2.0 / 3, 1.0])
P = B - xhat[0] * a1 - xhat[1] * a2
E = B - P
S_, T_ = (-0.05, 1.02), (-0.1, 1.32)
corners = [s * a1 + t * a2 for s in S_ for t in T_]
poly = np.array([corners[0], corners[1], corners[3], corners[2], corners[0]])
ax3.plot_trisurf(poly[:-1, 0], poly[:-1, 1], poly[:-1, 2],
                 triangles=[[0, 1, 2], [0, 2, 3]], color=S.GOLD_L, alpha=0.45,
                 linewidth=0, shade=False, zorder=2)
ax3.plot(poly[:, 0], poly[:, 1], poly[:, 2], color=S.GOLD, lw=1.0, zorder=3)
for vec, col in [(a1, S.GRAY), (a2, S.GRAY)]:
    ax3.quiver(0, 0, 0, *vec, color=col, lw=1.1, arrow_length_ratio=0.10,
               zorder=4)
ax3.quiver(0, 0, 0, *B, color=S.DEEP, lw=1.4, arrow_length_ratio=0.09, zorder=6)
ax3.quiver(0, 0, 0, *P, color=S.TEAL, lw=1.6, arrow_length_ratio=0.11, zorder=7)
ax3.plot([P[0], B[0]], [P[1], B[1]], [P[2], B[2]], color=S.RED, lw=1.3, ls="--",
         zorder=8)
kw = dict(fontsize=8.6, zorder=10,
          bbox=dict(facecolor="white", alpha=0.8, edgecolor="none", pad=1.0))
ax3.text(0.30, 2.15, 3.30, r"$\mathbf{b}=(1,1,3)$", color=S.DEEP, **kw)
ax3.text(0.02, 1.95, 2.62, r"$\mathbf{p}=(\frac{2}{3},\frac{5}{3},\frac{8}{3})$",
         color=S.TEAL, **kw)
ax3.text(0.42, 1.20, 2.58, r"$\mathbf{e}$", color=S.RED, **kw)
ax3.text(0.86, 1.62, 0.55, r"$\mathbf{a}_2$", color=S.GRAY, **kw)
ax3.text(0.62, 0.45, 0.80, r"$\mathbf{a}_1$", color=S.GRAY, **kw)
ax3.text2D(0.0, 0.865, r"列空间 span$\{(1,1,1),(0,1,2)\}$（平面）", transform=ax3.transAxes,
           fontsize=8.0, color=S.INK, zorder=9)
ax3.set_xlim(-0.15, 1.45)
ax3.set_ylim(-0.15, 2.5)
ax3.set_zlim(0.0, 3.9)
ax3.set_xticks([0, 1])
ax3.set_yticks([0, 1, 2])
ax3.set_zticks([0, 1, 2, 3])
ax3.tick_params(labelsize=6.6, pad=0.2)
ax3.view_init(elev=18, azim=-58)
ax3.set_title(r"(b) $\mathbf{b}$ 投影到列空间", loc="left", fontsize=9.4,
              color=S.INK, pad=0, y=0.97)

S.save(fig, "geometry", "ch07", "fig07-2.png")
