# -*- coding: utf-8 -*-
"""图 5-2　一阶微分 df 是线性泛函：只有 dX 沿梯度 G 的分量改变 f（示意）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import figstyle as S

fig, ax = S.canvas(5.6, 3.3)
ax.set_aspect("equal")
ax.axis("off")
ax.grid(False)

ang = np.radians(32.0)
e = np.array([np.cos(ang), np.sin(ang)])      # 梯度方向
t = np.array([-np.sin(ang), np.cos(ang)])     # 等值线方向

# 等值线：与 G 垂直的一族直线
for c in [-0.60, -0.30, 0.0, 0.30, 0.60]:
    p0 = c * e - 0.44 * t
    p1 = c * e + 0.44 * t
    col = S.INK if abs(c) < 1e-9 else S.LGRAY
    lw = 1.25 if abs(c) < 1e-9 else 0.8
    ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=col, lw=lw, zorder=1)

# 梯度 G
G = 0.92 * e
ax.annotate("", xy=G, xytext=(0, 0),
            arrowprops=dict(arrowstyle="-|>", color=S.DEEP, lw=1.6, mutation_scale=12,
                            shrinkA=0, shrinkB=0), zorder=5)
ax.plot([0], [0], "o", color=S.INK, ms=3.6, zorder=6)

# 扰动 dX = a e + b t
a, b = 0.48, 0.40
P = a * e + b * t
F = b * t
ax.annotate("", xy=P, xytext=(0, 0),
            arrowprops=dict(arrowstyle="-|>", color=S.GOLD, lw=1.5, mutation_scale=12,
                            shrinkA=0, shrinkB=0), zorder=4)
# 切向分量：沿等值线的灰箭头
ax.annotate("", xy=F, xytext=(0, 0),
            arrowprops=dict(arrowstyle="-|>", color=S.GRAY, lw=1.5, mutation_scale=11,
                            shrinkA=0, shrinkB=0), zorder=4)
ax.plot([F[0], P[0]], [F[1], P[1]], color=S.TEAL, lw=1.1, ls=":", zorder=3)

ax.text(0.78 * e[0] + 0.02, 0.78 * e[1] + 0.06, r"$G$", fontsize=13.5, color=S.DEEP,
        ha="left", va="bottom")
ax.text(P[0] + 0.02, P[1] + 0.05, r"$\mathrm{d}X$", fontsize=12.5, color=S.GOLD,
        ha="left", va="bottom")
ax.text((F[0] + P[0]) / 2 - 0.03, (F[1] + P[1]) / 2 + 0.04, r"$\mathrm{d}X_{\parallel}$",
        fontsize=11.5, color=S.TEAL, ha="right", va="bottom")
ax.text(F[0] - 0.05, F[1] + 0.07, r"$\mathrm{d}X_{\perp}$", fontsize=11.5, color=S.GRAY,
        ha="right", va="bottom")
ax.text(0.30, -0.40, r"等值线 $f=\mathrm{const}$", fontsize=10.2, color=S.INK,
        ha="left", va="center")

ax.text(-0.94, -0.84, r"$\mathrm{d}f=\mathrm{tr}(G^{\top}\mathrm{d}X)=\langle G,\;\mathrm{d}X\rangle"
        r"$ 只取沿 $G$ 的投影", fontsize=11.2, color=S.INK, ha="left", va="center")
ax.text(-0.94, -1.06, r"沿等值线走 $\mathrm{d}X_{\perp}$：$\mathrm{d}f=0$；沿 $G$ 走 $\mathrm{d}X_{\parallel}$：$\mathrm{d}f$ 最大",
        fontsize=10.2, color=S.GRAY, ha="left", va="center")

ax.set_xlim(-0.98, 1.00)
ax.set_ylim(-1.18, 0.80)
S.save(fig, "jacobian", "ch05", "fig05-2.png")
