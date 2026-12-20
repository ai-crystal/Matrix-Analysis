import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

# 图 9-1 二次型 q = 2x1^2 + 2x1x2 + 2x2^2 = 3y1^2 + y2^2 的等高线与两根主轴
fig, ax = S.canvas(6.5, 6.45)
ax.set_aspect("equal")
ax.axis("off")
ax.grid(False)

x0, x1 = -6.4, 3.4
y0, y1 = -5.05, 4.7
x = np.linspace(-3.4, 3.4, 701)
X1, X2 = np.meshgrid(x, x)
Q = 2 * X1**2 + 2 * X1 * X2 + 2 * X2**2
ax.contour(X1, X2, Q, levels=[3.0, 6.0, 9.0],
           colors=[S.DEEP_L, S.DEEP, S.DEEP], linewidths=[1.3, 1.5, 1.5])

# 坐标轴
ax.annotate("", xy=(x1, 0), xytext=(x0, 0),
            arrowprops=dict(arrowstyle="-|>", color=S.GRAY, lw=0.9, mutation_scale=11))
ax.annotate("", xy=(0, y1), xytext=(0, y0),
            arrowprops=dict(arrowstyle="-|>", color=S.GRAY, lw=0.9, mutation_scale=11))
S.label(ax, x1 - 0.1, -0.26, "$x_1$", fs=9.8, color=S.INK, ha="right", va="top")
S.label(ax, 0.26, y1 - 0.1, "$x_2$", fs=9.8, color=S.INK, ha="left", va="top")

# 两根主轴的方向线
r = 3.35
S.line(ax, (-r / np.sqrt(2), -r / np.sqrt(2)), (r / np.sqrt(2), r / np.sqrt(2)),
       color=S.GOLD, lw=1.0, ls=(0, (5, 3)), zorder=1.4, alpha=0.95)
S.line(ax, (r / np.sqrt(2), -r / np.sqrt(2)), (-r / np.sqrt(2), r / np.sqrt(2)),
       color=S.TEAL, lw=1.0, ls=(0, (5, 3)), zorder=1.4, alpha=0.95)

# 等高线 c=3 的两条半轴
p1 = np.array([1.0 / np.sqrt(2), 1.0 / np.sqrt(2)])
p2 = np.array([np.sqrt(3.0 / 2.0), -np.sqrt(3.0 / 2.0)])
S.arrow(ax, (0, 0), tuple(p1), color=S.GOLD, lw=1.9, mutation=10, zorder=5, shrinkA=0, shrinkB=0)
S.arrow(ax, (0, 0), tuple(p2), color=S.TEAL, lw=1.9, mutation=10, zorder=5, shrinkA=0, shrinkB=0)
ax.plot([p1[0]], [p1[1]], "o", ms=4.6, color=S.GOLD, zorder=8)
ax.plot([p2[0]], [p2[1]], "o", ms=4.6, color=S.TEAL, zorder=8)

# 左下角说明
S.label(ax, x0 + 0.15, -2.95, "赭色虚线：方向 (1, 1)，λ = 3",
        fs=8.4, color=S.GOLD, ha="left", va="top")
S.label(ax, x0 + 0.15, -3.35, "对应 c = 3 的半轴长 1.00",
        fs=8.4, color=S.GOLD, ha="left", va="top")
S.label(ax, x0 + 0.15, -3.80, "青色虚线：方向 (1, -1)，λ = 1",
        fs=8.4, color=S.TEAL, ha="left", va="top")
S.label(ax, x0 + 0.15, -4.20, "对应 c = 3 的半轴长 1.73",
        fs=8.4, color=S.TEAL, ha="left", va="top")
S.label(ax, x0 + 0.15, -4.65, "等高线由内到外：c = 3，6，9",
        fs=8.4, color=S.INK, ha="left", va="top")

ax.set_xlim(x0, x1)
ax.set_ylim(y0, y1)
S.save(fig, "geometry", "ch09", "fig09-1.png")
