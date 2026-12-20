# -*- coding: utf-8 -*-
"""图 3-1　极坐标映射在 (r,theta)=(2, pi/6) 附近把输入小正方形变成曲边平行四边形（由公式计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import matplotlib.pyplot as plt
import figstyle as S

S.setup()
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.9, 3.35))
fig.subplots_adjust(left=0.08, right=0.985, top=0.965, bottom=0.155, wspace=0.26)

r0, t0 = 2.0, np.pi / 6
dr, dt = 0.2, 0.2

# ---------- 左：输入平面 (r, theta) ----------
ax1.plot([r0, r0 + dr, r0 + dr, r0, r0], [t0, t0, t0 + dt, t0 + dt, t0],
         color=S.DEEP, lw=1.5, zorder=4)
ax1.fill([r0, r0 + dr, r0 + dr, r0], [t0, t0, t0 + dt, t0 + dt], color=S.DEEP_XL, alpha=0.7,
         zorder=2)
for (rr, tt, lab, ha, va) in [(r0, t0, "$A$", "right", "top"),
                              (r0 + dr, t0, "$B$", "left", "top"),
                              (r0 + dr, t0 + dt, "$C$", "left", "bottom"),
                              (r0, t0 + dt, "$D$", "right", "bottom")]:
    ax1.plot([rr], [tt], "o", color=S.INK, ms=3.8, zorder=5)
    ax1.text(rr + (0.006 if ha == "left" else -0.006), tt + (0.008 if va == "bottom" else -0.008),
             lab, fontsize=9.0, color=S.INK, ha=ha, va=va)
ax1.annotate("", xy=(r0 + dr, t0 - 0.028), xytext=(r0, t0 - 0.028),
             arrowprops=dict(arrowstyle="<->", color=S.GRAY, lw=0.8, mutation_scale=7,
                             shrinkA=0, shrinkB=0))
ax1.text(r0 + dr / 2, t0 - 0.048, r"$\Delta r=0.2$", fontsize=8.6, color=S.GRAY, ha="center", va="top")
ax1.annotate("", xy=(r0 - 0.022, t0 + dt), xytext=(r0 - 0.022, t0),
             arrowprops=dict(arrowstyle="<->", color=S.GRAY, lw=0.8, mutation_scale=7,
                             shrinkA=0, shrinkB=0))
ax1.text(r0 - 0.038, t0 + dt / 2, r"$\Delta\theta=0.2$", fontsize=8.6, color=S.GRAY,
         ha="right", va="center", rotation=90)
ax1.set_aspect("equal")
ax1.set_xlim(1.925, 2.285)
ax1.set_ylim(0.455, 0.815)
ax1.set_xticks([1.95, 2.05, 2.15, 2.25])
ax1.set_yticks([0.5, 0.6, 0.7, 0.8])
ax1.set_xlabel("$r$")
ax1.set_ylabel(r"$\theta$（弧度）", labelpad=2)

# ---------- 右：输出平面 (x, y) ----------
def F(r, t):
    return np.stack([r * np.cos(t), r * np.sin(t)], axis=-1)

# 精确的像：四条边
s = np.linspace(0, 1, 60)
edge1 = F(r0 + dr * s, t0)
edge2 = F(r0 + dr, t0 + dt * s)
edge3 = F(r0 + dr * (1 - s), t0 + dt)
edge4 = F(r0, t0 + dt * (1 - s))
curve = np.vstack([edge1, edge2, edge3, edge4, edge1[:1]])
ax2.fill(curve[:, 0], curve[:, 1], color=S.DEEP_XL, alpha=0.55, zorder=2)
ax2.plot(curve[:, 0], curve[:, 1], color=S.DEEP, lw=1.5, zorder=4, label="精确的像")
# 线性化：J 的两列
J = np.array([[np.cos(t0), -r0 * np.sin(t0)], [np.sin(t0), r0 * np.cos(t0)]])
c1 = J[:, 0] * dr
c2 = J[:, 1] * dt
P0 = np.array([r0 * np.cos(t0), r0 * np.sin(t0)])
quad = np.array([P0, P0 + c1, P0 + c1 + c2, P0 + c2, P0])
ax2.plot(quad[:, 0], quad[:, 1], color=S.GOLD, lw=1.4, ls="--", zorder=5,
         label="线性化：J 的两列")

ax2.annotate("", xy=P0 + c1, xytext=P0,
             arrowprops=dict(arrowstyle="-|>", color=S.GOLD, lw=1.4, mutation_scale=9,
                             shrinkA=0, shrinkB=0), zorder=6)
ax2.annotate("", xy=P0 + c2, xytext=P0,
             arrowprops=dict(arrowstyle="-|>", color=S.TEAL, lw=1.4, mutation_scale=9,
                             shrinkA=0, shrinkB=0), zorder=6)
ax2.plot([P0[0]], [P0[1]], "o", color=S.INK, ms=4.2, zorder=7)
ax2.text(P0[0] + 0.018, P0[1] - 0.012, "$A$", fontsize=9.0, color=S.INK, ha="left", va="top")
ax2.text(P0[0] + c1[0] + 0.012, P0[1] + c1[1] - 0.004, "$0.2\\,\\mathbf{j}_1$", fontsize=8.8,
         color=S.GOLD, ha="left", va="top")
ax2.text(P0[0] + c2[0] - 0.014, P0[1] + c2[1] + 0.028, "$0.2\\,\\mathbf{j}_2$", fontsize=8.8,
         color=S.TEAL, ha="right", va="bottom")
ax2.set_aspect("equal")
ax2.set_xlim(1.36, 2.08)
ax2.set_ylim(0.86, 1.56)
ax2.set_xticks([1.5, 1.7, 1.9])
ax2.set_yticks([0.9, 1.1, 1.3, 1.5])
ax2.set_xlabel("$x$")
ax2.set_ylabel("$y$", labelpad=1, rotation=0)
ax2.legend(loc="lower left", framealpha=0.95, edgecolor=S.LGRAY, fontsize=8.0,
           handlelength=1.7, borderpad=0.4, labelspacing=0.3, bbox_to_anchor=(0.0, 0.0))

S.save(fig, "jacobian", "ch03", "fig03-1.png")
