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

# (a) 投影到直线 span{(2,1)}
ax = base(fig, [0.04, 0.08, 0.44, 0.82], (-1.9, 5.1), (-1.3, 4.6),
          "(a) 投影到直线")
a = np.array([2.0, 1.0])
t = np.linspace(-0.9, 2.3, 10)
ax.plot(t * a[0], t * a[1], color=S.DEEP_L, lw=1.4, zorder=2)
n = np.array([-1.0, 2.0])
t = np.linspace(-0.8, 1.6, 10)
ax.plot(t * n[0], t * n[1], color=S.TEAL, lw=1.2, ls="--", zorder=2)
b = np.array([3.0, 4.0])
p = np.array([4.0, 2.0])
e = b - p
S.arrow(ax, (0, 0), tuple(a), color=S.DEEP, lw=1.3, shrinkA=0, shrinkB=0,
        mutation=9, zorder=5)
S.arrow(ax, (0, 0), tuple(b), color=S.GOLD, lw=1.3, shrinkA=0, shrinkB=0,
        mutation=9, zorder=5)
S.arrow(ax, (0, 0), tuple(p), color=S.TEAL, lw=1.5, shrinkA=0, shrinkB=0,
        mutation=9, zorder=6)
S.arrow(ax, tuple(p), tuple(b), color=S.RED, lw=1.2, ls="--", shrinkA=0,
        shrinkB=0, mutation=8, zorder=6)
# 直角记号（在 p 处，边沿 a 与 e 方向）
ud = a / np.linalg.norm(a)
ed = e / np.linalg.norm(e)
s = 0.32
m1, m2, m3 = p + s * ud, p + s * ud + s * ed, p + s * ed
ax.plot([m1[0], m2[0], m3[0]], [m1[1], m2[1], m3[1]], color=S.GRAY, lw=0.8,
        zorder=4)
S.label(ax, 2.12, 0.82, r"$\mathbf{a}=(2,1)$", fs=7.8, color=S.DEEP, ha="left",
        va="top")
S.label(ax, 3.08, 3.75, r"$\mathbf{b}=(3,4)$", fs=7.8, color=S.GOLD, ha="left",
        va="bottom")
S.label(ax, 4.95, 1.55, r"$\mathbf{p}=(4,2)$", fs=7.8, color=S.TEAL, ha="right",
        va="top")
S.label(ax, 3.28, 3.12, r"$\mathbf{e}=\mathbf{b}-\mathbf{p}$", fs=7.6, color=S.RED,
        ha="left", va="bottom")
S.label(ax, -1.85, 4.32, "零空间方向 (-1,2)", fs=7.4, color=S.TEAL, ha="left",
        va="center")

# (b) 投影到平面 x+y-z=0
ax3 = fig.add_axes([0.49, 0.0, 0.50, 0.95], projection="3d")
ax3.set_box_aspect((1, 1, 0.9))
ax3.computed_zorder = False
e1 = np.array([1.0, -1.0, 0.0]) / np.sqrt(2)
e2 = np.array([1.0, 1.0, 2.0]) / np.sqrt(6)
A_, B_ = (-1.3, 1.3), (0.2, 2.6)
corners = [a_ * e1 + b_ * e2 for a_ in A_ for b_ in B_]
order = [0, 1, 3, 2, 0]
poly = np.array([corners[i] for i in order])
ax3.plot_trisurf(poly[:-1, 0], poly[:-1, 1], poly[:-1, 2],
                 triangles=[[0, 1, 2], [0, 2, 3]], color=S.GOLD_L, alpha=0.6,
                 linewidth=0, shade=False, zorder=2)
ax3.plot(poly[:, 0], poly[:, 1], poly[:, 2], color=S.GOLD, lw=1.2, zorder=3)
b3 = np.array([1.0, 1.0, 1.0])
p3 = b3 - (b3 @ np.array([1.0, 1.0, -1.0])) / 3 * np.array([1.0, 1.0, -1.0])
n3 = np.array([1.0, 1.0, -1.0])
ax3.quiver(0, 0, 0, *b3, color=S.DEEP, lw=1.4, arrow_length_ratio=0.10, zorder=6)
ax3.quiver(0, 0, 0, *p3, color=S.TEAL, lw=1.6, arrow_length_ratio=0.12, zorder=7)
ax3.plot([p3[0], b3[0]], [p3[1], b3[1]], [p3[2], b3[2]], color=S.RED, lw=1.2,
         ls="--", zorder=8)
lab_kw = dict(fontsize=9.0, zorder=8,
              bbox=dict(facecolor="white", alpha=0.8, edgecolor="none", pad=1.2))
ax3.text(1.08, 1.02, 1.02, r"$\mathbf{b}=(1,1,1)$", color=S.DEEP, **lab_kw)
ax3.text(0.78, 0.72, 1.42, r"$\mathbf{p}=(\frac{2}{3},\frac{2}{3},\frac{4}{3})$", color=S.TEAL,
         **lab_kw)
ax3.text(1.15, 1.20, 0.78, r"$\mathbf{e}$", color=S.RED, **lab_kw)
ax3.text2D(0.0, 0.865, r"平面 $x+y-z=0$（秩 2）", transform=ax3.transAxes,
           fontsize=8.4, color=S.INK, zorder=9)
ax3.set_xlim(-1.0, 2.2)
ax3.set_ylim(-1.0, 2.2)
ax3.set_zlim(0.0, 2.4)
ax3.set_xticks([-1, 0, 1, 2])
ax3.set_yticks([-1, 0, 1, 2])
ax3.set_zticks([0, 1, 2])
ax3.tick_params(labelsize=6.8, pad=0.3)
ax3.view_init(elev=20, azim=-58)
ax3.set_title(r"(b) 投影到平面（$P=I-\frac{\mathbf{n}\mathbf{n}^{\mathrm{T}}}{\mathbf{n}^{\mathrm{T}}\mathbf{n}}$）",
              loc="left", fontsize=9.4, color=S.INK, pad=0, y=0.98)

S.save(fig, "geometry", "ch05", "fig05-3.png")
