# -*- coding: utf-8 -*-
"""图 2-1　方向导数：梯度与单位方向的点积（由公式计算，f=x^2+2y^2，点 (1,1)）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
import figstyle as S

S.setup()
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.9, 3.05))
fig.subplots_adjust(left=0.085, right=0.985, top=0.965, bottom=0.165, wspace=0.30)

# ---------- 左：几何 ----------
P = np.array([1.0, 1.0])
g = np.array([2.0, 4.0])
gn = np.linalg.norm(g)
th = np.deg2rad(110.0)
v = np.array([np.cos(th), np.sin(th)])
dv = g @ v
sc = 0.22

xs = np.linspace(-0.1, 1.75, 300)
ys = np.linspace(0.5, 2.15, 300)
X, Y = np.meshgrid(xs, ys)
F = X ** 2 + 2.0 * Y ** 2
cs = ax1.contour(X, Y, F, levels=[1.5, 3.0, 6.0], colors=[S.LGRAY, S.DEEP_L, S.LGRAY],
                 linewidths=[0.8, 1.2, 0.8], zorder=1)
ax1.text(0.30, 0.70, "$f=1.5$", fontsize=8.4, color=S.GRAY, ha="left", va="center")
ax1.text(1.63, 0.70, "$f=3$", fontsize=8.4, color=S.DEEP_L, ha="left", va="center")
ax1.text(0.12, 1.84, "$f=6$", fontsize=8.4, color=S.GRAY, ha="left", va="center")

g_arrow = g * sc
v_arrow = v * 0.78
proj = (dv * sc) * v
ax1.annotate("", xy=P + g_arrow, xytext=P,
             arrowprops=dict(arrowstyle="-|>", color=S.GOLD, lw=1.6,
                             mutation_scale=12, shrinkA=0, shrinkB=0), zorder=6)
ax1.annotate("", xy=P + v_arrow, xytext=P,
             arrowprops=dict(arrowstyle="-|>", color=S.TEAL, lw=1.4,
                             mutation_scale=11, shrinkA=0, shrinkB=0), zorder=6)
# 投影（沿 v 方向，略向右错开以免被 v 箭头盖住）与垂线
off = 0.045 * np.array([-v[1], v[0]])
p0 = P + off
p1 = P + proj + off
ax1.plot([p0[0], p1[0]], [p0[1], p1[1]], color=S.RED, lw=2.4,
         solid_capstyle="butt", zorder=5)
ax1.plot([(P + g_arrow)[0], p1[0]], [(P + g_arrow)[1], p1[1]],
         color=S.GRAY, lw=0.8, ls="--", zorder=4)
# 角度弧
ang_g = np.rad2deg(np.arctan2(g[1], g[0]))
ax1.add_patch(Arc(P, 0.62, 0.62, theta1=ang_g, theta2=110.0, color=S.GRAY, lw=0.8, zorder=3))
ax1.text(1.035, 1.56, r"$\theta$", fontsize=9.6, color=S.INK, ha="center", va="center")
# 点与标注
ax1.plot([P[0]], [P[1]], "o", color=S.INK, ms=4.6, zorder=7)
ax1.text(1.04, 0.74, "P=(1,1)", fontsize=9.0, color=S.INK, ha="left", va="center")
ax1.text(1.46, 1.95, r"$\nabla f=(2,4)$", fontsize=9.4, color=S.GOLD, ha="left", va="bottom")
ax1.text(0.73, 1.80, r"$\mathbf{v}$", fontsize=9.6, color=S.TEAL, ha="right", va="center")
ax1.text(0.73, 1.48, r"$\nabla f\cdot\mathbf{v}=3.07$", fontsize=8.8, color=S.RED,
         ha="right", va="center")

ax1.set_aspect("equal")
ax1.set_xlim(-0.06, 1.78)
ax1.set_ylim(0.55, 2.18)
ax1.set_xticks([0, 0.5, 1.0, 1.5])
ax1.set_yticks([0.6, 1.0, 1.4, 1.8])
ax1.set_xlabel("$x$")
ax1.set_ylabel("$y$", labelpad=11, rotation=0)

# ---------- 右：方向导数随角度变化 ----------
deg = np.linspace(0.0, 360.0, 721)
val = gn * np.cos(np.deg2rad(deg - ang_g))
ax2.plot(deg, val, color=S.DEEP, lw=1.6)
ax2.axhline(0.0, color=S.LGRAY, lw=0.8)
for d, c in [(0.0, S.TEAL), (45.0, S.PLUM), (90.0, S.TEAL), (ang_g, S.GOLD)]:
    yv = gn * np.cos(np.deg2rad(d - ang_g))
    ax2.plot([d], [yv], "o", color=c, ms=4.4, zorder=5)
ax2.plot([ang_g, ang_g], [0.0, gn], color=S.GOLD, lw=0.8, ls=":", zorder=2)
ax2.text(ang_g + 4, 5.05, r"峰值 $|\nabla f|=4.472$，$\theta=63.4^\circ$", fontsize=9.0,
         color=S.INK, ha="left", va="center")
ax2.text(4, -4.55, "沿坐标轴与 $45^\\circ$ 方向：\n"
                   r"$\theta=0^\circ$：2.00" "\n"
                   r"$\theta=45^\circ$：4.24" "\n"
                   r"$\theta=90^\circ$：4.00", fontsize=8.8, color=S.GRAY,
         ha="left", va="bottom", linespacing=1.5)
ax2.set_xlim(0, 360)
ax2.set_ylim(-5.2, 6.0)
ax2.set_xticks([0, 90, 180, 270, 360])
ax2.set_yticks([-4, -2, 0, 2, 4])
ax2.set_xlabel(r"方向 $\mathbf{v}$ 与 $x$ 轴的夹角 $\theta$（度）")
ax2.set_ylabel(r"$\mathrm{D}_{\mathbf{v}}f$", labelpad=2)

S.save(fig, "jacobian", "ch02", "fig02-1.png")
