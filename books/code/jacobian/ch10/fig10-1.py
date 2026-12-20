# -*- coding: utf-8 -*-
"""图 10-1　逻辑斯蒂映射的倍周期分岔图（数值仿真）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import figstyle as S

fig, ax = S.canvas(6.6, 3.3)

rs = np.linspace(2.6, 4.0, 1500)
for r in rs:
    x = 0.2
    for _ in range(600):
        x = r * x * (1.0 - x)
    pts = []
    for _ in range(80):
        x = r * x * (1.0 - x)
        pts.append(x)
    ax.plot([r] * len(pts), pts, ".", color=S.DEEP, ms=0.6, alpha=0.55, mew=0)

for r0, lab, ha, dx in [(3.0, "$r=3$", "right", -0.012), (3.5699, "$r\\approx3.57$", "left", 0.012)]:
    ax.axvline(r0, color=S.GOLD, lw=0.8, ls="--", zorder=1)
    ax.text(r0 + dx, 1.04, lab, fontsize=9.5, color=S.GOLD, ha=ha, va="bottom")

ax.set_xlim(2.6, 4.0)
ax.set_ylim(0.0, 1.08)
ax.set_xlabel("$r$")
ax.set_ylabel("$x$", rotation=0, labelpad=8)
ax.set_yticks([0.0, 0.25, 0.5, 0.75, 1.0])
ax.set_xticks([2.6, 3.0, 3.4, 3.8, 4.0])
S.save(fig, "jacobian", "ch10", "fig10-1.png")
