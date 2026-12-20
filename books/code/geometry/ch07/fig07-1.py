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


fig, _ = S.canvas(6.8, 3.7)
_.remove()

# (a) 投影到直线 span{(1,1)}
ax = base(fig, [0.04, 0.08, 0.43, 0.82], (-0.6, 3.7), (-0.9, 2.9),
          "(a) 投影到直线 span{(1,1)}")
u = np.array([1.0, 1.0])
t = np.linspace(-0.7, 2.55, 10)
ax.plot(t * u[0], t * u[1], color=S.DEEP_L, lw=1.4, zorder=2)
b = np.array([3.0, 1.0])
p = np.array([2.0, 2.0])
e = b - p
S.arrow(ax, (0, 0), tuple(u), color=S.DEEP, lw=1.3, shrinkA=0, shrinkB=0,
        mutation=9, zorder=5)
S.arrow(ax, (0, 0), tuple(b), color=S.GOLD, lw=1.3, shrinkA=0, shrinkB=0,
        mutation=9, zorder=5)
S.arrow(ax, (0, 0), tuple(p), color=S.TEAL, lw=1.5, shrinkA=0, shrinkB=0,
        mutation=9, zorder=6)
S.arrow(ax, tuple(p), tuple(b), color=S.RED, lw=1.2, ls="--", shrinkA=0,
        shrinkB=0, mutation=8, zorder=6)
ud = u / np.linalg.norm(u)
ed = e / np.linalg.norm(e)
s = 0.28
m1, m2, m3 = p + s * ed, p + s * ed + s * ud, p + s * ud
ax.plot([m1[0], m2[0], m3[0]], [m1[1], m2[1], m3[1]], color=S.GRAY, lw=0.8,
        zorder=4)
S.label(ax, 1.32, 0.98, r"$\mathbf{u}=(1,1)$", fs=7.8, color=S.DEEP, ha="left",
        va="top")
S.label(ax, 0.95, 2.28, r"$\mathbf{p}=(2,2)$", fs=7.8, color=S.TEAL, ha="left",
        va="top")
S.label(ax, 2.72, 0.42, r"$\mathbf{b}=(3,1)$", fs=7.8, color=S.GOLD, ha="left",
        va="top")
S.label(ax, 2.62, 1.60, r"$\mathbf{e}=(1,-1)$", fs=7.6, color=S.RED, ha="left",
        va="center")
S.label(ax, -0.45, 2.82, r"$\mathbf{p}=\frac{\mathbf{u}^{\mathrm{T}}\mathbf{b}}{\mathbf{u}^{\mathrm{T}}\mathbf{u}}\mathbf{u}$",
        fs=8.2, color=S.TEAL, ha="left", va="top")

# (b) 投影到平面 span{(1,1,0),(0,1,1)}
ax3 = fig.add_axes([0.49, 0.0, 0.50, 0.95], projection="3d")
ax3.set_box_aspect((1, 1, 0.9))
ax3.computed_zorder = False
e1 = np.array([1.0, 1.0, 0.0]) / np.sqrt(2)
e2 = np.array([-0.5, 0.5, 1.0]) / np.sqrt(1.5)
S_, T_ = (-0.3, 1.8), (-1.4, 0.8)
pts = [s_ * e1 + t_ * e2 for s_ in S_ for t_ in T_]
poly = np.array([pts[0], pts[1], pts[3], pts[2], pts[0]])
ax3.plot_trisurf(poly[:-1, 0], poly[:-1, 1], poly[:-1, 2],
                 triangles=[[0, 1, 2], [0, 2, 3]], color=S.GOLD_L, alpha=0.55,
                 linewidth=0, shade=False, zorder=2)
ax3.plot(poly[:, 0], poly[:, 1], poly[:, 2], color=S.GOLD, lw=1.2, zorder=3)
b3 = np.array([1.0, 0.0, 0.0])
p3 = np.array([2.0, 1.0, -1.0]) / 3
a1 = np.array([1.0, 1.0, 0.0])
a2 = np.array([0.0, 1.0, 1.0])
for vec, col in [(a1, S.GRAY), (a2, S.GRAY)]:
    ax3.quiver(0, 0, 0, *vec, color=col, lw=1.1, arrow_length_ratio=0.10,
               zorder=4)
ax3.quiver(0, 0, 0, *b3, color=S.DEEP, lw=1.4, arrow_length_ratio=0.10, zorder=6)
ax3.quiver(0, 0, 0, *p3, color=S.TEAL, lw=1.6, arrow_length_ratio=0.14, zorder=7)
ax3.plot([p3[0], b3[0]], [p3[1], b3[1]], [p3[2], b3[2]], color=S.RED, lw=1.2,
         ls="--", zorder=8)
kw = dict(fontsize=8.8, zorder=9,
          bbox=dict(facecolor="white", alpha=0.8, edgecolor="none", pad=1.0))
ax3.text(1.02, -0.08, 0.02, r"$\mathbf{b}=(1,0,0)$", color=S.DEEP, **kw)
ax3.text(0.15, 0.05, -0.62, r"$\mathbf{p}=(\frac{2}{3},\frac{1}{3},-\frac{1}{3})$",
         color=S.TEAL, **kw)
ax3.text2D(0.0, 0.865, r"平面 span$\{(1,1,0),(0,1,1)\}$", transform=ax3.transAxes,
           fontsize=8.2, color=S.INK, zorder=9)
ax3.set_xlim(-0.8, 2.0)
ax3.set_ylim(-1.0, 1.8)
ax3.set_zlim(-1.4, 0.9)
ax3.set_xticks([-0.5, 0, 0.5, 1.0, 1.5, 2.0])
ax3.set_yticks([-1, 0, 1, 2])
ax3.set_zticks([-1, 0])
ax3.tick_params(labelsize=6.6, pad=0.2)
ax3.view_init(elev=18, azim=-62)
ax3.set_title(r"(b) 投影到子空间 $C(A)$", loc="left", fontsize=9.6, color=S.INK,
              pad=0, y=0.98)

S.save(fig, "geometry", "ch07", "fig07-1.png")
