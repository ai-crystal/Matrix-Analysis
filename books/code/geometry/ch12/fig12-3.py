import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

# 图 12-3 词向量类比关系的二维示意（坐标是示意值，不是真实词向量）
fig, ax = S.canvas(5.7, 3.9)
ax.set_aspect("equal")
ax.axis("off")
ax.grid(False)

pts = {"man": (1.2, 0.5), "king": (2.6, 1.4), "woman": (0.8, 1.7), "queen": (2.2, 2.6)}
labs = {"man": (1.2, 0.31, "center", "top"),
        "king": (2.71, 1.38, "left", "center"),
        "woman": (0.69, 1.71, "right", "center"),
        "queen": (2.33, 2.64, "left", "center")}
for name, p in pts.items():
    ax.plot([p[0]], [p[1]], "o", ms=6.0, color=S.DEEP, zorder=6)
    x, yy, ha, va = labs[name]
    S.label(ax, x, yy, name, fs=9.8, color=S.INK, ha=ha, va=va)

# 从 man 到 king、从 woman 到 queen 的两个相同平移
S.arrow(ax, pts["man"], pts["king"], color=S.GOLD, lw=1.4, mutation=10, zorder=3,
        shrinkA=3, shrinkB=4)
S.arrow(ax, pts["woman"], pts["queen"], color=S.GOLD, lw=1.4, mutation=10, zorder=3,
        shrinkA=3, shrinkB=4)
S.label(ax, 1.95, 0.72, "平移向量", fs=8.6, color=S.GOLD, ha="center", va="center", rotation=33)

# 从 mans 指向其他词的浅色辅助线
for name in ["king", "woman", "queen"]:
    S.line(ax, pts["man"], pts[name], color=S.LGRAY, lw=0.8, ls=(0, (3, 2)), zorder=1)
# 平行四边形的第四边
S.line(ax, pts["king"], pts["queen"], color=S.TEAL, lw=0.9, ls=(0, (3, 2)), zorder=1)
S.line(ax, pts["woman"], pts["king"], color=S.TEAL, lw=0.9, ls=(0, (3, 2)), zorder=1)

S.label(ax, 0.25, 3.28, r"king $-$ man $+$ woman $\approx$ queen", fs=10.6, color=S.INK, ha="left", va="center")
S.label(ax, 0.25, 2.98, "两条赭色箭头等长同向，构成一个平行四边形", fs=8.8, color=S.GRAY, ha="left", va="center")

ax.set_xlim(0.1, 3.5)
ax.set_ylim(-0.25, 3.62)
S.save(fig, "geometry", "ch12", "fig12-3.png")
