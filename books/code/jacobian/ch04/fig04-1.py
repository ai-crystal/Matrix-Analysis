# -*- coding: utf-8 -*-
"""图 4-1　极坐标的面积微元：左为 r=1、2、3 处同样 dr、dθ 的扇环，右为 r=2 处的放大（由公式计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import matplotlib.pyplot as plt
import figstyle as S

S.setup()
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.9, 3.25))
fig.subplots_adjust(left=0.07, right=0.985, top=0.965, bottom=0.155, wspace=0.26)


def sector(r0, r1, t0, t1, n=60):
    t = np.linspace(t0, t1, n)
    inner = np.stack([r0 * np.cos(t), r0 * np.sin(t)], axis=-1)
    outer = np.stack([r1 * np.cos(t), r1 * np.sin(t)], axis=-1)
    return np.vstack([inner, outer[::-1], inner[:1]])


t0, t1 = 0.55, 0.65
dr = 0.1
# ---------- 左 ----------
cols = [S.DEEP, S.GOLD, S.TEAL]
for i, r in enumerate([1.0, 2.0, 3.0]):
    poly = sector(r, r + dr, t0, t1)
    ax1.fill(poly[:, 0], poly[:, 1], color=cols[i], alpha=0.45, zorder=3)
    ax1.plot(poly[:, 0], poly[:, 1], color=cols[i], lw=1.2, zorder=4)
    tm = 0.5 * (t0 + t1)
    px, py = (r + dr) * np.cos(tm), (r + dr) * np.sin(tm)
    tx, ty = (r + 0.42) * np.cos(tm), (r + 0.42) * np.sin(tm)
    ax1.plot([px, tx], [py, ty], color=S.GRAY, lw=0.6, zorder=2)
    ax1.text(tx + 0.06, ty - 0.02, "$r=%g$" % r, fontsize=8.8, color=cols[i], ha="left", va="center")
ax1.text(2.02, 0.10, "同样 $\\mathrm{d}r=\\mathrm{d}\\theta=0.1$\n"
                     "面积分别为\n"
                     "$0.0105$、$0.0205$、$0.0305$", fontsize=8.6, color=S.GRAY,
         ha="left", va="bottom", linespacing=1.5,
         bbox=dict(facecolor="white", edgecolor="none", pad=2.0))
ax1.set_aspect("equal")
ax1.set_xlim(-0.25, 3.55)
ax1.set_ylim(-0.25, 2.35)
ax1.set_xticks([0, 1, 2, 3])
ax1.set_yticks([0, 1, 2])
ax1.set_xlabel("$x$")
ax1.set_ylabel("$y$", labelpad=1, rotation=0)

# ---------- 右：r=2 处的放大 ----------
r = 2.0
poly = sector(r, r + dr, t0, t1)
ax2.fill(poly[:, 0], poly[:, 1], color=S.GOLD, alpha=0.30, zorder=3)
ax2.plot(poly[:, 0], poly[:, 1], color=S.GOLD, lw=1.4, zorder=4)

tm = 0.5 * (t0 + t1)
p_in = np.array([r * np.cos(tm), r * np.sin(tm)])
p_out = np.array([(r + dr) * np.cos(tm), (r + dr) * np.sin(tm)])
ax2.annotate("", xy=p_out, xytext=p_in,
             arrowprops=dict(arrowstyle="<->", color=S.INK, lw=0.9, mutation_scale=8,
                             shrinkA=0.5, shrinkB=0.5), zorder=6)
ax2.text(1.742, 1.203, "$\\mathrm{d}r$", fontsize=8.8, color=S.INK, ha="left", va="bottom")
# 内弧（r=2）用红色加粗，标出弧长 r dθ
tt = np.linspace(t0, t1, 60)
ax2.plot(r * np.cos(tt), r * np.sin(tt), color=S.RED, lw=2.4, zorder=5)
ax2.text(1.512, 1.075, "$r\\,\\mathrm{d}\\theta=0.2$", fontsize=8.8, color=S.RED,
         ha="left", va="center")
ax2.plot([1.596, 1.640], [1.095, 1.122], color=S.RED, lw=0.7, zorder=6)
ax2.text(1.548, 1.262, "$r=2$", fontsize=8.8, color=S.RED, ha="left", va="center")
ax2.set_aspect("equal")
ax2.set_xlim(1.50, 1.88)
ax2.set_ylim(0.96, 1.34)
ax2.set_xticks([1.5, 1.6, 1.7, 1.8])
ax2.set_yticks([1.0, 1.1, 1.2, 1.3])
ax2.set_xlabel("$x$")
ax2.set_ylabel("$y$", labelpad=1, rotation=0)

S.save(fig, "jacobian", "ch04", "fig04-1.png")
