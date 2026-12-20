import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

# 图 8-1 极坐标网格与面积微元
fig, ax = S.canvas(6.6, 3.4)
ax.set_aspect("equal")
ax.set_xlim(-3.05, 6.6)
ax.set_ylim(-2.95, 2.95)
ax.grid(False)
ax.set_xticks([])
ax.set_yticks([])
for sp in ax.spines.values():
    sp.set_visible(False)

# 同心圆
th = np.linspace(0, 2 * np.pi, 400)
for r in np.arange(0.5, 2.51, 0.5):
    ax.plot(r * np.cos(th), r * np.sin(th), color=S.LGRAY, lw=0.7, zorder=1)
# 射线
for deg in range(0, 360, 30):
    t = np.deg2rad(deg)
    ax.plot([0, 2.5 * np.cos(t)], [0, 2.5 * np.sin(t)], color=S.LGRAY, lw=0.7, zorder=1)

# 深色格子：r 从 2 到 2.5，theta 从 30 度到 60 度
r1, r2 = 2.0, 2.5
tt = np.linspace(np.deg2rad(30), np.deg2rad(60), 60)
xs = np.concatenate([r2 * np.cos(tt), r1 * np.cos(tt[::-1])])
ys = np.concatenate([r2 * np.sin(tt), r1 * np.sin(tt[::-1])])
ax.fill(xs, ys, color=S.DEEP_L, alpha=0.55, zorder=2)
ax.plot(np.append(xs, xs[0]), np.append(ys, ys[0]), color=S.DEEP, lw=1.0, zorder=3)

# 半径标注（放在不同方向，避免互相挤压）
ax.text(1.22 * np.cos(np.deg2rad(215)), 1.22 * np.sin(np.deg2rad(215)), "$r=1$",
        fontsize=7.4 * 1.28, color=S.GRAY, ha="center", va="center")
ax.text(2.14 * np.cos(np.deg2rad(190)), 2.14 * np.sin(np.deg2rad(190)), "$r=2$",
        fontsize=7.4 * 1.28, color=S.GRAY, ha="center", va="center")
ax.text(2.70 * np.cos(np.deg2rad(160)), 2.70 * np.sin(np.deg2rad(160)), "$r=2.5$",
        fontsize=7.4 * 1.28, color=S.GRAY, ha="center", va="center")

# 文字说明
ax.text(3.35, 1.95, "深色格子", fontsize=8.8 * 1.28, color=S.DEEP, weight="bold", ha="left")
ax.text(3.35, 1.35, "$r$ 从 2 到 2.5，$\\theta$ 从 $30^\\circ$ 到 $60^\\circ$",
        fontsize=8.0 * 1.28, color=S.INK, ha="left")
ax.text(3.35, 0.75, "面积 $=\\frac{1}{2}(2.5^2-2^2)\\times\\frac{\\pi}{6}\\approx0.59$",
        fontsize=8.0 * 1.28, color=S.INK, ha="left")
ax.text(3.35, 0.15, "也等于 $\\bar r\\,\\Delta r\\,\\Delta\\theta=2.25\\times0.5\\times\\frac{\\pi}{6}$",
        fontsize=8.0 * 1.28, color=S.INK, ha="left")
ax.text(3.35, -0.75, "小格子越细，这个近似越准，", fontsize=7.8 * 1.28, color=S.GRAY, ha="left")
ax.text(3.35, -1.35, "系数 $r$ 就是极坐标变换的雅可比行列式。", fontsize=7.8 * 1.28, color=S.GRAY, ha="left")

ax.annotate("", xy=(2.25 * np.cos(np.deg2rad(45)) - 0.14, 2.25 * np.sin(np.deg2rad(45)) - 0.14),
            xytext=(3.2, 1.55),
            arrowprops=dict(arrowstyle="-|>", color=S.DEEP, lw=0.9, mutation_scale=9,
                            shrinkA=2, shrinkB=2), zorder=6)

S.save(fig, "intro", "ch08", "fig08-1.png")
