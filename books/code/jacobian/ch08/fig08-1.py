# -*- coding: utf-8 -*-
"""图 8-1　差分误差随步长 h 的变化：f(x) = x^2 sin x 在 x = 1 处（由公式计算，双精度）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import figstyle as S

fig, ax = S.canvas(6.1, 3.35)

f = lambda x: x ** 2 * np.sin(x)
exact = 2.0 * np.sin(1.0) + np.cos(1.0)
hs = np.logspace(-16, -1, 41)
fwd = np.abs((f(1 + hs) - f(1)) / hs - exact)
cen = np.abs((f(1 + hs) - f(1 - hs)) / (2 * hs) - exact)

ax.loglog(hs, fwd, "-o", ms=3.2, lw=1.1, color=S.GOLD, label="前向差分，误差 $O(h)$")
ax.loglog(hs, cen, "-s", ms=3.2, lw=1.1, color=S.TEAL, label="中心差分，误差 $O(h^2)$")

# 两条曲线各自的误差最小处
i = int(np.argmin(cen))
j = int(np.argmin(fwd))
ax.plot([hs[i]], [cen[i]], "o", color=S.TEAL, ms=7.0, mfc=S.WHITE, mew=1.4, zorder=6)
ax.plot([hs[j]], [fwd[j]], "o", color=S.GOLD, ms=7.0, mfc=S.WHITE, mew=1.4, zorder=6)

eps = np.finfo(float).eps
ax.axhline(eps, color=S.GRAY, lw=0.9, ls=":")
S.label(ax, 2e-6, 2.7e-16, r"机器精度 $\varepsilon\approx2.2\times10^{-16}$", fs=7.6, color=S.GRAY,
        ha="left", va="bottom")
S.label(ax, 2e-6, 6e-15, "自动微分：本例误差为 0", fs=7.8, color=S.DEEP, ha="left", va="bottom")

ax.set_xlim(1e-16, 1.5)
ax.set_ylim(1e-16, 3.0)
ax.set_xlabel("步长 $h$")
ax.set_ylabel("导数的绝对误差")
ax.legend(loc="lower left", bbox_to_anchor=(0.0, 0.10), framealpha=0.97, edgecolor=S.LGRAY,
          fontsize=8.4, handlelength=1.9)
S.save(fig, "jacobian", "ch08", "fig08-1.png")
