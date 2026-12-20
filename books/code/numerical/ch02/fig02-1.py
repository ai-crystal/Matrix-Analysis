import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

# 图 2-1 二维单位球在 1、2、无穷范数下的形状
S.setup()
fig, ax = S.canvas(4.9, 4.9)
ax.set_aspect("equal")

t = np.linspace(0, 2 * np.pi, 600)
# p = 1 的菱形
x1 = np.sign(np.cos(t)) * np.abs(np.cos(t)) ** 2
y1 = np.sign(np.sin(t)) * np.abs(np.sin(t)) ** 2
ax.plot(x1, y1, color=S.DEEP, lw=1.8, label=r"$\|x\|_1=1$（菱形）", zorder=3)
ax.plot(np.cos(t), np.sin(t), color=S.GOLD, lw=1.8,
        label=r"$\|x\|_2=1$（圆）", zorder=4)

# p = inf 的正方形
sq_x = [1, 1, -1, -1, 1]
sq_y = [1, -1, -1, 1, 1]
ax.plot(sq_x, sq_y, color=S.TEAL, lw=1.8, label=r"$\|x\|_\infty=1$（正方形）",
        zorder=2)

for px, py in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
    ax.plot([px], [py], marker="o", ms=3.8, color=S.INK, zorder=6)
ax.text(0.0, -1.40, "四条半轴端点 $(\\pm1,0)$、$(0,\\pm1)$ 是三条曲线共有的点",
        fontsize=7.4, ha="center", va="center", color=S.INK)

ax.axhline(0, color=S.GRAY, lw=0.6, zorder=1)
ax.axvline(0, color=S.GRAY, lw=0.6, zorder=1)
ax.set_xlim(-1.35, 1.35)
ax.set_ylim(-1.62, 1.35)
ax.set_xlabel(r"$x_1$", fontsize=10.5)
ax.set_ylabel(r"$x_2$", fontsize=10.5)
ax.set_xticks([-1, 0, 1])
ax.set_yticks([-1, 0, 1])
ax.tick_params(labelsize=8.8)
ax.legend(loc="upper center", bbox_to_anchor=(0.48, -0.125), ncol=3,
          frameon=False, fontsize=8.0, handlelength=1.3, columnspacing=0.8,
          handletextpad=0.4)
fig.subplots_adjust(bottom=0.24)

S.save(fig, "numerical", "ch02", "fig02-1.png")
