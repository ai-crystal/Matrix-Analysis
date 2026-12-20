# -*- coding: utf-8 -*-
"""图 3-2　极坐标网格：左为整体，右为 (2, pi/6) 附近的放大（由公式计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import matplotlib.pyplot as plt
import figstyle as S

S.setup()
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.9, 3.35))
fig.subplots_adjust(left=0.075, right=0.985, top=0.965, bottom=0.155, wspace=0.24)

P = np.array([2.0 * np.cos(np.pi / 6), 2.0 * np.sin(np.pi / 6)])
win = (1.46, 1.98, 0.74, 1.26)

# ---------- 左：整体网格 ----------
th = np.linspace(0, 2 * np.pi, 400)
for r in [0.5, 1.0, 1.5, 2.0, 2.5, 3.0]:
    ax1.plot(r * np.cos(th), r * np.sin(th), color=S.LGRAY, lw=0.8, zorder=1)
for d in range(0, 360, 15):
    t = np.deg2rad(d)
    ax1.plot([0, 3.3 * np.cos(t)], [0, 3.3 * np.sin(t)], color=S.LGRAY, lw=0.8, zorder=1)
# 高亮 r=2 与 theta=30 度
ax1.plot(2.0 * np.cos(th), 2.0 * np.sin(th), color=S.DEEP_L, lw=1.2, zorder=2)
t30 = np.deg2rad(30)
ax1.plot([0, 3.3 * np.cos(t30)], [0, 3.3 * np.sin(t30)], color=S.DEEP_L, lw=1.2, zorder=2)
ax1.add_patch(plt.Rectangle((win[0], win[2]), win[1] - win[0], win[3] - win[2], fill=False,
                            ec=S.GOLD, lw=1.2, zorder=6))
ax1.plot([P[0]], [P[1]], "o", color=S.INK, ms=4.2, zorder=7)
ax1.annotate("右图的窗口", xy=(win[0] + 0.02, win[3] + 0.02), xytext=(1.15, 1.62),
             fontsize=8.8, color=S.GOLD,
             arrowprops=dict(arrowstyle="-|>", color=S.GOLD, lw=0.8, mutation_scale=8,
                             shrinkA=1.5, shrinkB=2.5))
ax1.text(0.12, -2.95, "$r=2$，$\\theta=30^\\circ$", fontsize=8.6, color=S.DEEP_L,
         ha="left", va="bottom")
ax1.set_aspect("equal")
ax1.set_xlim(-3.35, 3.35)
ax1.set_ylim(-3.35, 3.35)
ax1.set_xticks([-3, -2, -1, 0, 1, 2, 3])
ax1.set_yticks([-3, -2, -1, 0, 1, 2, 3])
ax1.set_xlabel("$x$")
ax1.set_ylabel("$y$", labelpad=1, rotation=0)

# ---------- 右：放大 ----------
for r in np.arange(1.80, 2.21, 0.05):
    ax2.plot(r * np.cos(th), r * np.sin(th), color=S.LGRAY, lw=0.8, zorder=1)
for d in np.arange(18.0, 42.1, 2.0):
    t = np.deg2rad(d)
    ax2.plot([0, 2.4 * np.cos(t)], [0, 2.4 * np.sin(t)], color=S.LGRAY, lw=0.8, zorder=1)
ax2.plot(2.0 * np.cos(th), 2.0 * np.sin(th), color=S.DEEP, lw=1.5, zorder=3)
ax2.plot([0, 2.4 * np.cos(t30)], [0, 2.4 * np.sin(t30)], color=S.DEEP, lw=1.5, zorder=3)
ax2.plot([P[0]], [P[1]], "o", color=S.INK, ms=4.4, zorder=7)
ax2.text(1.872, 1.185, "$r=2$", fontsize=8.8, color=S.DEEP, ha="left", va="center")
ax2.text(1.478, 0.762, "$\\theta=30^\\circ$", fontsize=8.8, color=S.DEEP, ha="left", va="bottom")
ax2.set_aspect("equal")
ax2.set_xlim(win[0], win[1])
ax2.set_ylim(win[2], win[3])
ax2.set_xticks([1.5, 1.6, 1.7, 1.8, 1.9])
ax2.set_yticks([0.8, 0.9, 1.0, 1.1, 1.2])
ax2.set_xlabel("$x$")
ax2.set_ylabel("$y$", labelpad=11, rotation=0)

S.save(fig, "jacobian", "ch03", "fig03-2.png")
